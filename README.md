<img src="assets/icon.png" alt="" width="72">

# PortNorth Capability Search

[한국어](README.ko.md)

Your agent needs a tool it does not have. Describe the problem in plain English, and PortNorth searches
more than 100,000 listed MCP servers for ones that may solve it: what each says it does, how to connect,
and what nobody has checked.

Free, no sign-up, no API key, read-only. In beta.

**Try it now** in the search box at **[portnorth.ai](https://portnorth.ai/)**, or paste this into a terminal:

```bash
curl "https://portnorth.ai/api/v1/search?q=send+a+message+to+a+slack+channel&limit=3&ref=repository"
```

## Connect your agent

One address, Streamable HTTP, no sign-in:

```
https://portnorth.ai/api/v1/mcp?ref=repository
```

| Program | Quickest way |
|---|---|
| Claude (web, desktop, Cowork) | Open [Plugins](https://claude.ai/customize/plugins), search for **PortNorth** and select **Add** (search and suggestions) |
| Claude Code | `claude plugin install portnorth --marketplace k00ki/portnorth` (search and suggestions) |
| Codex | `codex plugin marketplace add k00ki/portnorth && codex plugin add portnorth@portnorth` (search and suggestions) |
| Cursor | [Open the install link](https://cursor.com/link/mcp/install?name=portnorth&config=eyJ1cmwiOiJodHRwczovL3BvcnRub3J0aC5haS9hcGkvdjEvbWNwP3JlZj1yZXBvc2l0b3J5In0%3D) |
| VS Code (Copilot) | [Open the install link](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522portnorth%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fportnorth.ai%252Fapi%252Fv1%252Fmcp%253Fref%253Drepository%2522%257D), or [add it by hand](docs/connect.md#vs-code) |
| OpenClaw | `openclaw mcp add portnorth --url "https://portnorth.ai/api/v1/mcp?ref=repository" --transport streamable-http` |
| ChatGPT | [Add it in the settings](docs/connect.md#chatgpt) |
| Your own code | [HTTP](docs/http-api.md), [Python](examples) or [your framework](docs/frameworks.md): LangChain, OpenAI, Claude, Vercel AI SDK and others |

Added it in Claude? It also reaches Claude Code when you sign in there with the same account, so do not install it twice.

For Claude, Claude Code and Codex this is one plugin: the search, and a short text (a skill) that tells your AI when a
search is worth it. Your AI may search without asking you first. It holds no program. What it may do, how to check it and how to remove
it: **[plugins/portnorth](plugins/portnorth)**. All other ways above add the search only. To have only the search in
Claude Code or Codex too, or added PortNorth there before: [docs/connect.md](docs/connect.md#claude-code)

Every program, step by step, with what we have run ourselves and what we only read in the official
documentation: **[docs/connect.md](docs/connect.md)**

Setting up another MCP server, such as Slack, GitHub or Google Calendar? See [setups by tool and by AI
program](https://portnorth.ai/pages/mcp-setup), with what to do before you add each one.

Then ask your agent something like:

- Is there an existing MCP server that extracts tables from PDF files?
- Find MCP servers that convert currencies, and tell me which declare a key.
- Show the full record of the second result, with its source and what is unknown.
- Find an MCP server that adds subtitles to a video, and show me how to add it to Claude Code. Do not add it yet.

## What comes back

The first of three results for "send a message to a slack channel", on 28 December 2026:

```json
{
  "id": "company_docs:com.slack/mcp",
  "name": "Slack",
  "description": "Search Slack messages, files, channels and people, read channels and threads, send messages and draft them. Run by Slack. Needs an MCP client backed by a regis…",
  "connect": {"type": "streamable-http", "url": "https://mcp.slack.com/mcp"},
  "authentication": "required",
  "evidence": {"state": "discovered"},
  "matched": ["send", "message", "slack", "channel"]
}
```

Five real cases and how to read them, including one where nothing clearly fits:
**[docs/usage-examples.md](docs/usage-examples.md)**. Complete answers: [docs/example-results.md](docs/example-results.md)

**Watch it:** [30-second demo in ChatGPT](assets/demo-30s.mp4), without sound.

| Tool | What it does |
|---|---|
| `search_capabilities` | Finds listed MCP servers for a problem described in English: 10 candidates in a line or two each, or up to 20 |
| `get_capability` | Gives one of them in full, and the file or command to add it to Claude Code, Claude Desktop, Codex, Cursor, Gemini CLI, VS Code or Windsurf (tried only in Claude Code, Codex and Gemini CLI) |
| `what_changed` | For servers you already use: which were withdrawn, moved or need a new key since a date |

## Guides by problem

A few servers each, compared from their own documentation. We did not run these servers.

- [Extract tables from a PDF](https://portnorth.ai/pages/pdf-table-extraction), with the silent errors we measured in eight PDF engines
- [Read web pages and scrape sites](https://portnorth.ai/pages/web-page-to-markdown), with or without an API key
- [Automate a browser](https://portnorth.ai/pages/browser-automation): Playwright, Chrome DevTools or a cloud browser
- [Convert Word, PDF and Markdown](https://portnorth.ai/pages/document-conversion), and what a conversion loses
- [Give an agent read-only access to PostgreSQL](https://portnorth.ai/pages/read-only-database-access), with a role we tested

## When to use it, and when not

| Worth a search | Not needed |
|---|---|
| Your agent cannot do something, and you do not know whether a tool for it exists | Your agent can already do it, such as summarising a text |
| The work happens in an outside service, and you want to know whether you can connect to it | You want a fact or news: use web search |
| You are about to write a connector and want to see first what is there | You already know which server you want |

**How is this different from asking the AI or searching the web?** A search returns, in one structured answer,
listed servers with the address or package to connect to, the source of each entry and what is unknown. That
is all we claim: whether it leads to better work is not shown. More: [docs/overview.md](docs/overview.md)

## Before you rely on it

- **Nearly all entries are untested by us.** `discovered` means only that a public source lists the server.
  It may be broken, unsafe or gone.
- **Order says nothing about quality.** It is likeness of text; when the question names a company whose own
  server we know, short answers move that server towards the top. Check that it does your task. Similar entries
  appear even when none fits.
- **A setup is not a recommendation.** It may run the maker's code on your computer, and a complete setup does not
  mean that the server works. Setups were tried in Claude Code, Codex and Gemini CLI, not in the other programs.
- **We have not shown that it makes agents better.** In our own experiments so far, agents with it did not
  solve more tasks than agents without it.
- **A search only shows information.** It never installs, connects to or runs a listed server. Check the source
  yourself before you do.
- **If you want your own agent to connect to a server it found**, there is an
  [example file](examples/connect-with-approval) for that. It runs in your program and connects only after a
  person has seen and approved the address. One approval covers all tools of that server. It does not support
  sign-in through a browser (OAuth), and it does not make an untested server safe.

Limits and test results in full: [portnorth.ai/pages/capability-search](https://portnorth.ai/pages/capability-search)

## Privacy

There is no account. We do not store your IP address. Since 31 December 2026 we keep the text of searches for at
most 30 days, without who asked, to see which problems we answer badly. Searches that carry `ref=repository`, as in
the examples here, are left out. To refuse in any case, add `keep=no` to the address. During a limited observation
we also record that a call happened, with the name of the calling program and, for most programs, a code made from
the IP address. What exactly, and for how long: [docs/privacy.md](docs/privacy.md)

## Help

[Questions](docs/faq.md) · [Troubleshooting](docs/troubleshooting.md) · [Report a problem or ask for a
feature](../../issues/new/choose) · hello@portnorth.ai

## About this repository

It holds connection files, the plugin, examples and documentation. The service is hosted, and its source code is not
here. The files are under the [MIT license](LICENSE). The PortNorth name and logo are not.
The server data comes from the [official MCP Registry](https://registry.modelcontextprotocol.io) (public
domain, CC0), from the public documentation of a few companies and, for some servers that neither lists, from npm.
