# Find, ask a person, connect

[portnorth_connect.py](portnorth_connect.py) lets your own agent search PortNorth, ask a person about one
server, and use that server's tools. Copy the file into your project. It needs `pip install "mcp>=2.4"`.
How to pass it to LangChain, OpenAI Agents SDK, Pydantic AI and Google ADK:
[frameworks.md](../../docs/frameworks.md#use-what-was-found-find-ask-a-person-connect)

Read this before you use it:

- **PortNorth has not tested the servers it finds.** One may be broken, unsafe or gone. The code cannot tell
  you whether a server is trustworthy.
- **Your program connects only after a person approves the exact address.** The PortNorth service itself never
  contacts a listed server.
- **One approval covers all tools of that server**, for as long as the object lives. Make one object for each
  user. If a tool may write or send something, put `call_mcp_tool` behind another approval.
- **Sign-in through a browser (OAuth) is not supported.** Keys come from your code and go only to the address
  you set them for.
- It refuses addresses inside your own network when you connect. It looks the name up once and does not check
  it again later, so do not rely on it alone to protect an internal network.

Tests, which use only servers on your own machine:

```bash
pip install "mcp>=2.4" pytest fastapi uvicorn
pytest test_connect.py
```
