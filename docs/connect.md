# Connect your agent

The address is the same everywhere. It uses Streamable HTTP and has no sign-in:

```
https://portnorth.ai/api/v1/mcp?ref=repository
```

Keep the quotation marks in terminal commands: some shells treat the `?` as a wildcard.

`ref=repository` only tells us that the address came from this repository.

## What we checked

All instructions were compared with each product's official documentation on 28 December 2026.

| Program | Run by us | Official documentation |
|---|---|---|
| [Claude Code](#claude-code), the plugin | Added, connected, one search, removed: version 2.1.358 on Linux, 30 December 2026, plugin 0.1.1, with a scripted stand-in for the AI model and our test tag in the address | [Plugins](https://code.claude.com/docs/en/plugins/install) |
| [Claude Code](#claude-code), the search only | Yes, version 2.1.358, against a local copy of the service | [MCP](https://code.claude.com/docs/en/mcp) |
| [Claude apps](#claude-apps) | The search only: yes, both tools. The plugin: no | [Custom connectors](https://claude.com/docs/connectors/custom/add-unlisted) |
| [ChatGPT](#chatgpt) | Yes, on the web with a Plus plan | [Connect and test](https://developers.openai.com/plugins/deploy/connect-chatgpt) |
| [Codex](#codex), the plugin | Added, connected, one search, removed: version 0.180.0 on Linux, 30 December 2026, plugin 0.1.1, with a scripted stand-in for the AI model and our test tag in the address | [Plugins](https://learn.chatgpt.com/docs/plugins) |
| [Codex](#codex), the search only | No, documentation only | [MCP](https://learn.chatgpt.com/docs/extend/mcp) |
| [Cursor](#cursor) | No, documentation only | [MCP](https://docs.grok.com/build/agents-window/mcp), [install links](https://docs.grok.com/build/agents-window/mcp/install-links) |
| [VS Code](#vs-code) | No, documentation only | [MCP servers](https://code.visualstudio.com/docs/agent-customization/mcp-servers), [install links](https://code.visualstudio.com/api/extension-guides/ai/mcp) |
| [OpenClaw](#openclaw) | No, documentation only | [MCP](https://docs.openclaw.ai/cli/mcp) |
| [HTTP](http-api.md) and [Python](../examples) | Yes | |
| [Agent frameworks](frameworks.md) | Most of them, see the end of that page | |

To check that it works, ask your agent: "Search PortNorth for an MCP server that adds subtitles to a video."
The answer should name a few servers and say that they are untested.

Something wrong or out of date? [Tell us](../../../issues/new/choose).

## Claude Code

The plugin adds the search and a skill, a short text that tells Claude when a search is worth it. Claude may
search without asking you first. It is there in all your projects:

```bash
claude plugin install portnorth --marketplace k00ki/portnorth
```

This needs version 2.1.292 or later. In a session, `/plugin install portnorth --marketplace k00ki/portnorth` does the
same. [What it contains, may do and how to remove it](../plugins/portnorth)

If you added PortNorth before in the way below, remove that first, or Claude may see the search twice:
`claude mcp remove portnorth`.

### The search only

```bash
claude mcp add --transport http portnorth "https://portnorth.ai/api/v1/mcp?ref=repository"
```

This adds it to the current project only. Check it there with `claude mcp get portnorth`.

If it does not appear in another folder, that is the reason. To have it in all your projects:

```bash
claude mcp add --scope user --transport http portnorth "https://portnorth.ai/api/v1/mcp?ref=repository"
```

Do not leave out `--transport http`: without it Claude Code saves the address as a program to start.

To share it with your team, save [configs/claude-code.mcp.json](../configs/claude-code.mcp.json) as `.mcp.json`
in the project's main folder. Claude Code asks each person for approval before it uses the server.

## Claude apps

1. Open [Plugins](https://claude.ai/customize/plugins).
2. Search for **PortNorth** and select **Add**.

This adds the search and a short text that tells Claude when a search is worth it. Claude may search without asking you first. On a Team or
Enterprise plan, an owner decides whether you see the directory. These two steps come from Claude's documentation. We
have not run them ourselves.

If you added PortNorth as a custom connector before, remove that first, or Claude may see the search twice. If you
sign in to Claude Code with the same account, the plugin is there too.

### Add the search only

On a Free, Pro, Max or Ultra plan (Free allows one custom connector):

1. Open [Connectors](https://claude.ai/customize/connectors).
2. Select **Add**, then **Add custom connector**.
3. Enter the address and continue. If it asks how to connect, choose **No sign-in**.
4. Select **Add**.

On a Team or Enterprise plan, an owner adds it in the organization settings.

## ChatGPT

1. Open [ChatGPT Plugins](https://chatgpt.com/plugins) on the web.
2. Select the plus button, then **Add custom MCP server**.
3. Enter a name, such as `PortNorth`, and the address. Choose no authentication.
4. Read the risk warning and confirm. Select **Create as a plugin**, then install it.
5. In a new conversation, type `@` and choose the plugin.

[A silent recording](https://portnorth.ai/media/chatgpt-demo.mp4) (3:43) shows eight questions in ChatGPT with
PortNorth added this way.

If you do not see **Add custom MCP server**, your account or workspace does not allow it.

## Codex

The plugin adds the search and the same skill:

```bash
codex plugin marketplace add k00ki/portnorth
codex plugin add portnorth@portnorth
```

[What it contains, may do and how to remove it](../plugins/portnorth). The Codex IDE extension has no plugins: use
the way below.

### The search only

```bash
codex mcp add portnorth --url "https://portnorth.ai/api/v1/mcp?ref=repository"
```

Or add this to `~/.codex/config.toml`. The Codex command line, the IDE extension and the ChatGPT desktop app
share that file.

```toml
[mcp_servers.portnorth]
url = "https://portnorth.ai/api/v1/mcp?ref=repository"
```

Check it with `codex mcp list`.

## Cursor

Cursor's documentation now calls the product Grok Build. The files and links below keep the Cursor name.

[Open the install link](https://cursor.com/link/mcp/install?name=portnorth&config=eyJ1cmwiOiJodHRwczovL3BvcnRub3J0aC5haS9hcGkvdjEvbWNwP3JlZj1yZXBvc2l0b3J5In0%3D). Cursor asks before it adds the server. If the browser does not open
Cursor, paste this into the address bar:

```
cursor://anysphere.cursor-deeplink/mcp/install?name=portnorth&config=eyJ1cmwiOiJodHRwczovL3BvcnRub3J0aC5haS9hcGkvdjEvbWNwP3JlZj1yZXBvc2l0b3J5In0%3D
```

Or save [configs/cursor.mcp.json](../configs/cursor.mcp.json) as `.cursor/mcp.json` in a project, or as
`~/.cursor/mcp.json` for all projects:

```json
{
  "mcpServers": {
    "portnorth": {
      "url": "https://portnorth.ai/api/v1/mcp?ref=repository"
    }
  }
}
```

## VS Code

With GitHub Copilot:

1. Run **Chat: Open Customizations** from the Command Palette and select **MCP Servers**.
2. Select **Add Server**, choose **HTTP** and enter the address.
3. Enter `portnorth` as the server ID.
4. Select **Global**, then **Copilot Global**.

Or [open the install link](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522portnorth%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fportnorth.ai%252Fapi%252Fv1%252Fmcp%253Fref%253Drepository%2522%257D). It shows the server's details, and you decide whether to install it.

To share it with your team, save [configs/vscode.mcp.json](../configs/vscode.mcp.json) as `.mcp.json` in the
project's main folder:

```json
{
  "mcpServers": {
    "portnorth": {
      "type": "http",
      "url": "https://portnorth.ai/api/v1/mcp?ref=repository",
      "tools": ["*"]
    }
  }
}
```

Claude Code reads the same file name but skipped this entry in our test, because of the `tools` line. If your
team uses both programs, share the Claude Code file and add PortNorth to VS Code by hand.

VS Code advises against the older `.vscode/mcp.json` for new setups. If your company manages Copilot, it may
have to allow MCP servers first.

## OpenClaw

```bash
openclaw mcp add portnorth --url "https://portnorth.ai/api/v1/mcp?ref=repository" --transport streamable-http
```

If the OpenClaw Gateway is running, add `--no-probe`: the command refuses to test the connection while it
runs. Check the saved settings with `openclaw mcp status --verbose`.

## Any other MCP client

Give it the address above, with the transport "Streamable HTTP" (some programs call it "HTTP") and no
authentication. For a program that cannot use MCP, there is a plain [HTTP API](http-api.md). To build it into your own agent, see [frameworks.md](frameworks.md).
