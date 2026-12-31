# PortNorth plugin

Lets your AI look for an existing public tool when a task needs something that it cannot do. Free, no sign-in, no key. Beta.

## Install

Claude Code, in a terminal (2.1.292 or later):

```bash
claude plugin install portnorth --marketplace k00ki/portnorth
```

Or inside a session: `/plugin install portnorth --marketplace k00ki/portnorth`

Codex:

```bash
codex plugin marketplace add k00ki/portnorth
codex plugin add portnorth@portnorth
```

Then start a new session.

## What gets installed

| Part | What it is | What it does |
|---|---|---|
| Search | A connection to a remote MCP server at `portnorth.ai`, with the tools `search_capabilities` and `get_capability` | Finds listed tools for a problem and shows the record of one. Read-only |
| Suggestions | One text file, the skill `find-existing-tools` | Tells your AI when a search is worth it, to ask you first, and what to leave out of the search |

There is no program, no hook and no script in it. Nothing runs on your computer.

## What it may do

- **Sent to PortNorth:** the search phrase that your AI writes, the id of an entry it opens and, for a setup, the name of your
  program. If you ask what changed in servers you use, their ids and a date. Your chat, files and code are not part of a call. The skill tells your AI to leave out names, numbers and anything confidential. That is an instruction to
  the AI, not a technical barrier.
- **Asking you first:** the skill tells your AI to ask before it searches, unless you asked for a tool or switched on
  automatic search in your own words. Your program may also ask before it uses a tool, depending on your settings.
- **Never:** it does not install, connect or run a tool that it finds.
- **Recorded:** what we keep of a call is in the [privacy policy](https://portnorth.ai/pages/privacy). We do not store
  the text of searches made through this plugin, nor your list of servers.

Nearly all listed tools are untested by us, and similar entries appear even when none fits. You decide whether to use one. We
have not shown that an AI solves more tasks with this plugin.

## Check that it works

1. **The connection.** Ask: "Search PortNorth for an MCP server that adds subtitles to a video." Your AI should use PortNorth and
   name a few servers.
2. **Its own suggestion.** Ask for something ordinary that your AI cannot do well alone, without naming PortNorth, for example: "I
   have a folder of scanned contracts and need to search their text. How should I do it?" It may offer to look for a tool.
   It may also not: the AI decides, and silence is not a fault.

## Remove it

Claude Code:

```bash
claude plugin uninstall portnorth@portnorth
claude plugin marketplace remove portnorth
```

Codex:

```bash
codex plugin remove portnorth@portnorth
codex plugin marketplace remove portnorth
```

To pause it in Claude Code: `claude plugin disable portnorth@portnorth`

## License

The files are under the [MIT license](LICENSE). The PortNorth name and logo are not. The plugin contains no code of others.
Claude Code and Codex are products of Anthropic and OpenAI, who neither made nor endorse this plugin.

[Privacy](https://portnorth.ai/pages/privacy) · [Report a problem](https://github.com/k00ki/portnorth/issues) · hello@portnorth.ai
