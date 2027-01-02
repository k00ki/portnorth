# PortNorth plugin

Lets your AI look for an existing public tool when a task needs something that it cannot do. Free, no sign-in, no key. Beta.

How to add, pause and remove it in each program: [PortNorth plugin guide](https://github.com/k00ki/portnorth/blob/main/docs/plugin.md)

## What is in it

| Part | What it is | What it does |
|---|---|---|
| Search | A connection to a remote MCP server at `portnorth.ai`, with the tools `search_capabilities` and `get_capability` | Finds listed tools for a problem and shows the record of one. Read-only |
| Suggestions | One text file, the skill `find-existing-tools` | Tells your AI when a search is worth it and what to leave out of the search |

It contains no program and no script. Nothing runs on your computer.

## What it may do

- **Sent to PortNorth:** the search phrase that your AI writes, the id of an entry it opens and, for a setup, the name of your
  program. If you ask what changed in servers you use, their ids and a date. Your chat, files and code are not part of a call. The skill tells your AI to leave out names, numbers and anything confidential. That is an instruction to
  the AI, not a technical barrier.
- **It may search without asking you:** the skill tells your AI to ask first, but do not rely on it. In our own test on 1 January
  2027 (an imitation of the plugin, one small model) all 15 searches were made without asking. Your program may ask you before
  it uses a tool, depending on your settings.
- **Never:** it does not set up, connect or run a tool that it finds.
- **Recorded:** what we keep of a call is in the [privacy policy](https://portnorth.ai/pages/privacy). We do not store
  the text of searches made through this plugin, nor your list of servers.

Nearly all listed tools are untested by us, and similar entries appear even when none fits. You decide whether to use one. We
have not shown that an AI solves more tasks with this plugin.

## Check that it works

1. **The connection.** Ask: "Search PortNorth for an MCP server that adds subtitles to a video." Your AI should use PortNorth and
   name a few servers.
2. **Its own suggestion.** Ask for something ordinary that your AI cannot do well alone, without naming PortNorth, for example: "I
   have a folder of scanned contracts and need to search their text. How should I do it?" It may look for a tool, with or without asking you.
   It may also not: the AI decides, and silence is not a fault.

## License

The files are under the [MIT license](LICENSE). The PortNorth name and logo are not. The plugin contains no code of others.
Claude Code and Codex are products of Anthropic and OpenAI, who neither made nor endorse this plugin.

[Privacy](https://portnorth.ai/pages/privacy) · [Report a problem](https://github.com/k00ki/portnorth/issues) · hello@portnorth.ai
