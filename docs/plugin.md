# Add, pause and remove the PortNorth plugin

What the plugin contains, sends and records: [its README](../plugins/portnorth/README.md).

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
