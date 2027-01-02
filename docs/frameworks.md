# Connect your own agent to PortNorth

PortNorth is a plain MCP server and a plain HTTP address. Free, no key, no sign-in, read-only.
**You do not need a PortNorth package.** Pick the row that matches what you already use.

- MCP (Streamable HTTP): `https://portnorth.ai/api/v1/mcp?ref=repository`
- HTTP: `https://portnorth.ai/api/v1/search?q=...&ref=repository`, described in [http-api.md](http-api.md)

`?ref=repository` in the examples tells us that a call came from this page, and that we must not keep the text of the search. If
you remove it, add `?keep=no` instead to refuse.

It finds MCP servers by the task they should do. Nearly all of them are untested by us, similar
entries appear even when none fits, and a search never connects to or runs one. If your agent
should also use what it finds, see [connect-with-approval](../examples/connect-with-approval).

## No library at all

### curl

```bash
curl -G "https://portnorth.ai/api/v1/search" --data-urlencode "q=read text in a scanned PDF" -d limit=3 -d ref=repository
```

### Python, standard library

```python
import json
from urllib.parse import urlencode
from urllib.request import urlopen

ask = urlencode({"q": "read text in a scanned PDF", "limit": 3, "ref": "repository"})
with urlopen("https://portnorth.ai/api/v1/search?" + ask, timeout=10) as answer:
    found = json.load(answer)

for server in found["results"]:
    print(server["name"], "|", server["connect"], "| sign-in:", server["authentication"])
if not found["results"]:
    print(found["message"])
```

### TypeScript, built-in fetch (Node 22, Deno, Bun)

```ts
type Found = {
  results: { id: string; name: string; description: string; authentication: string; connect: { type: string; url?: string; package?: string } }[];
  message?: string;
};

const ask = new URLSearchParams({ q: "read text in a scanned PDF", limit: "3", ref: "repository" });
const answer = await fetch(`https://portnorth.ai/api/v1/search?${ask}`, { signal: AbortSignal.timeout(10_000) });
if (!answer.ok) throw new Error(`PortNorth answered ${answer.status}`);
const found = (await answer.json()) as Found;

for (const s of found.results) console.log(s.name, "|", s.connect.url ?? s.connect.package, "| sign-in:", s.authentication);
if (!found.results.length) console.log(found.message);
```

## The model provider connects for you

Nothing to install beyond the provider's own SDK. Your search words then pass through the provider.

### OpenAI, Responses API (Python)

```python
from openai import OpenAI

answer = OpenAI().responses.create(
    model="gpt-6.3-astra",
    tools=[{"type": "mcp", "server_label": "portnorth", "require_approval": "never",
            "server_url": "https://portnorth.ai/api/v1/mcp?ref=repository"}],
    input="Which MCP servers can read text in a scanned PDF?",
)
print(answer.output_text)
```

`require_approval` is `always` if you leave it out. The three PortNorth tools only read.

### Claude, Messages API (Python, beta)

```python
import anthropic

answer = anthropic.Anthropic().beta.messages.create(
    model="claude-opus-5-6",
    max_tokens=1000,
    betas=["mcp-client-2025-11-20"],
    mcp_servers=[{"type": "url", "name": "portnorth",
                  "url": "https://portnorth.ai/api/v1/mcp?ref=repository"}],
    tools=[{"type": "mcp_toolset", "mcp_server_name": "portnorth"}],
    messages=[{"role": "user", "content": "Which MCP servers can read text in a scanned PDF?"}],
)
print(answer.content)
```

## Your framework already speaks MCP

### Official MCP SDK, Python (`pip install "mcp>=2.4"`)

```python
import asyncio

from mcp import Client


async def main():
    async with Client("https://portnorth.ai/api/v1/mcp?ref=repository") as portnorth:
        found = await portnorth.call_tool(
            "search_capabilities", {"query": "read text in a scanned PDF"})
        print(found.content[0].text)


asyncio.run(main())
```

### Official MCP SDK, TypeScript (`npm install @modelcontextprotocol/client`)

```ts
import { Client, StreamableHTTPClientTransport } from "@modelcontextprotocol/client";

const portnorth = new Client({ name: "my-agent", version: "1.0.0" });
await portnorth.connect(new StreamableHTTPClientTransport(new URL("https://portnorth.ai/api/v1/mcp?ref=repository")));
const found = await portnorth.callTool({ name: "search_capabilities", arguments: { query: "read text in a scanned PDF" } });
console.log(found.content);
await portnorth.close();
```

### LangChain, Python (`pip install "langchain[mcp]"`, beta)

```python
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter


async def main(model, own_tools):
    async with MCPAdapter("https://portnorth.ai/api/v1/mcp?ref=repository") as portnorth:
        agent = create_agent(model, [*own_tools, *await portnorth.list_tools()])
        return await agent.ainvoke({"messages": [{"role": "user", "content": "..."}]})
```

### LangChain, TypeScript (`npm install langchain @langchain/mcp-adapters`)

```ts
import { createAgent } from "langchain";
import { MCPAdapter } from "@langchain/mcp-adapters";

const portnorth = new MCPAdapter({ servers: { portnorth: { url: "https://portnorth.ai/api/v1/mcp?ref=repository" } } });
const agent = createAgent({ model, tools: await portnorth.listTools() });
// after the last call: await portnorth.close();
```

### Vercel AI SDK (`npm install ai @ai-sdk/mcp`)

```ts
import { generateText, isStepCount } from "ai";
import { createMCPClient } from "@ai-sdk/mcp";

const portnorth = await createMCPClient({
  transport: { type: "http", url: "https://portnorth.ai/api/v1/mcp?ref=repository", redirect: "error" },
});
const { text } = await generateText({ model, tools: await portnorth.tools(), stopWhen: isStepCount(5), prompt });
await portnorth.close();
```

### Mastra (`npm install @mastra/mcp`)

```ts
import { Agent } from "@mastra/core/agent";
import { MCPClient } from "@mastra/mcp";

const portnorth = new MCPClient({ servers: { portnorth: { url: new URL("https://portnorth.ai/api/v1/mcp?ref=repository") } } });
const agent = new Agent({ id: "helper", name: "helper", instructions, model, tools: await portnorth.listTools() });
```

### OpenAI Agents SDK, Python (`pip install openai-agents`)

```python
from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp


async def main():
    async with MCPServerStreamableHttp(
        name="portnorth", params={"url": "https://portnorth.ai/api/v1/mcp?ref=repository"},
    ) as portnorth:
        agent = Agent(name="helper", mcp_servers=[portnorth])
        return (await Runner.run(agent, "...")).final_output
```

### Pydantic AI (`pip install "pydantic-ai-slim[mcp]"`)

```python
from pydantic_ai import Agent
from pydantic_ai.capabilities import MCP

agent = Agent(model, capabilities=[MCP("https://portnorth.ai/api/v1/mcp?ref=repository")])
```

### Google ADK (`pip install "google-adk[mcp]"`)

```python
from google.adk.tools.mcp_tool import McpToolset, StreamableHTTPConnectionParams

portnorth = McpToolset(connection_params=StreamableHTTPConnectionParams(
    url="https://portnorth.ai/api/v1/mcp?ref=repository"))
# Agent(..., tools=[portnorth])
```

### CrewAI (`pip install crewai`)

```python
from crewai import Agent

agent = Agent(role="helper", goal="...", backstory="...",
              mcps=["https://portnorth.ai/api/v1/mcp?ref=repository"])
```

### LlamaIndex (`pip install llama-index-tools-mcp`)

```python
from llama_index.tools.mcp import BasicMCPClient, McpToolSpec

portnorth = McpToolSpec(BasicMCPClient("https://portnorth.ai/api/v1/mcp?ref=repository"))
# tools = await portnorth.to_tool_list_async()
```

### n8n

Add an **MCP Client Tool** node to your AI Agent, set the endpoint to
`https://portnorth.ai/api/v1/mcp?ref=repository`, the transport to HTTP Streamable and the
authentication to None. No community node is needed.

## Use what was found: find, ask a person, connect

Copy [portnorth_connect.py](../examples/connect-with-approval/portnorth_connect.py) into your project
(`pip install "mcp>=2.4"`). It gives any Python framework three functions, and nothing is contacted
until a person approved the exact address.

```python
from portnorth_connect import PortNorth, ask_in_terminal

tools = PortNorth(approve=ask_in_terminal).tools()
```

| Framework | How to pass them |
|---|---|
| LangChain | `create_agent(model, tools, checkpointer=...)`, with `PortNorth(approve=interrupt)` from `langgraph.types`; resume with `Command(resume=offer["address"])` |
| OpenAI Agents SDK | `[function_tool(t, strict_mode=False) for t in tools]` |
| Pydantic AI, Google ADK | `Agent(..., tools=tools)` |

Read the [limits](../examples/connect-with-approval/README.md) first: the servers are untested, and one approval covers all
tools of a server.

## What was checked

On 2026-12-28 every framework example was run unchanged against a local copy of PortNorth, with a
scripted stand-in for the AI model and no internet: LangChain 1.7.1 (Python) and 1.6.14
(TypeScript), Vercel AI SDK 7.1.21, Mastra 1.91.0, OpenAI Agents SDK 0.30.0, Pydantic AI 2.84.0,
Google ADK 2.17.1, CrewAI 1.15.56, LlamaIndex MCP tools 0.7.0, the MCP SDKs 2.4.1 (Python) and
2.6.0 (TypeScript), plain Python, plain TypeScript and curl. This shows that they connect and return
results, not that an AI model uses them well.

**Not run**: the OpenAI and Claude API examples and n8n. They follow the official documentation or
the source of the current release.

One agent run usually makes 3 to 6 requests. Over MCP the limit is 120 a minute per network address, with
room for 120 at once; above it the answer is HTTP 429 with a `Retry-After` header.
