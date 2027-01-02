# Troubleshooting

First check whether the service answers:

```bash
curl "https://portnorth.ai/api/v1/search?q=convert+currencies&limit=1&ref=repository"
```

If you get JSON, the service works and the problem is in the connection settings.

| What you see | What to do |
|---|---|
| `no matches found` in the terminal | Put the address in quotation marks. The shell read the `?` as a wildcard |
| Claude Code: the server has a "url" but no "type" | Add `"type": "http"` to the entry in `.mcp.json` |
| Claude Code: it warned about a URL without a transport, or the server fails to start | The address was saved as a program. Run `claude mcp remove portnorth`, then add it again with `--transport http` |
| Claude Code: it is missing in another folder | It was added to one project only. Add it again with [`--scope user`](connect.md#claude-code) |
| Claude Code: pending approval | Start `claude` in the project folder and approve the server |
| The program asks for a login or a key | Choose no authentication. PortNorth has none |
| Opening the MCP address in a browser shows an error | That is normal: it is for programs. Use the search address above |
| Connected, but the agent never uses it | Ask directly: "Search PortNorth for an MCP server that …". In ChatGPT, choose it with `@` |
| No result fits | Describe the problem in other words, in English. It may also be that nothing listed fits |
| `No entry with this id` | Copy the whole `id`, including the part before the colon |
| 429 | Too many requests from one address. Over MCP: 120 per minute, 120 at once. Over plain HTTP: 60 per minute, 30 at once. An agent framework sends several per task. Wait for the number of seconds in `Retry-After` |
| 503 | The index is loading or busy. Try again after some seconds |
| A server from the results does not work | We do not run it. Ask its publisher, whose links are in the full record |

Still stuck? [Open an issue](../../../issues/new/choose) or write to hello@portnorth.ai. Leave out passwords,
keys and private questions: issues are public.
