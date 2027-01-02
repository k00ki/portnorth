# Questions

**What is an MCP server?**
A small service that gives an AI program an extra ability, such as reading a calendar or converting a file.
[MCP](https://modelcontextprotocol.io) is the open standard for connecting them.

**When should I use it, and when not?**
Use it when your agent lacks an ability and you do not know whether a tool for it exists. Do not use it for
what your agent can already do, for facts and news, or when you already know the server.
[More](overview.md#when-it-is-worth-a-search)

**How is it different from asking the AI, or from a web search?**
It returns listed servers in one structured answer, with the address or package to connect to, the source and
what is unknown. An AI without a search answers from what it learned earlier. A web search covers far more than
MCP servers and is often the better choice. We have not shown that PortNorth leads to better results.

**How is it different from the official MCP Registry?**
The registry is our main source. PortNorth lets you search it by problem and lets an agent do that by itself.
It also holds a few servers that companies document and some that are only on npm, which the registry does not list.

**Does it make my agent better?**
We have not shown that. In our own experiments so far, agents with it did not solve more tasks than agents
without it.

**Will my agent use it by itself?**
Sometimes. That depends on the program and the model. To be sure, ask: "Search PortNorth for an MCP server
that …"

**Does PortNorth do the task for me?**
No. It tells you or your agent which existing servers may do it and how to connect. You decide.

**Does it install or run the servers it finds?**
No. It never contacts them.

**Are the results safe?**
We do not know. Nearly all are untested by us. Look at the publisher, the source and the permissions first,
and do not give a server credentials only because it appeared here.

**Can a description contain orders to my agent?**
Yes. Publishers write the descriptions. We remove some clear cases when we answer and miss others. Your agent
should treat them as data. Every answer says so.

**Is the first result the best one?**
Not necessarily. The order is likeness of text; when the question names a company whose own server we know, short answers move
that server towards the top. It says nothing about quality. We do not sell places in it.

**How can I see whether an entry comes from the company itself?**
An `id` that begins with `company_docs:` comes from the company's own documentation. For other entries the
full record shows the publisher and the repository. A company name in a title proves nothing.

**Why do I get results when nothing fits?**
The search returns the most similar entries, whatever they are. In our tests, candidates appeared for 129 of
156 questions that nothing listed could answer. Read the descriptions, and look at `named_by_none`.

**What does `discovered` mean?**
A public source lists the server, and we publish no test of it. The other states are explained
[here](https://portnorth.ai/pages/capability-search).

**Which languages can I search in?**
English. Your agent can translate your request first.

**Does it cost anything?**
No. A server that you find may cost money. The price is usually unknown to us.

**Do you store my question?**
Not when the address carries `ref=repository`, as the examples here do, or `keep=no`. Of other searches we keep the
text since 31 December 2026, for at most 30 days and without who asked, to improve the search. What else we record is on the
[privacy page](privacy.md).

**How many requests can I make?**
Over MCP 120 per minute from one address, 120 at once. Over plain HTTP 60 per minute, 30 at once. One task of an agent can take several.

**Where does the data come from, and how fresh is it?**
From the official MCP Registry, checked for changes every six hours, from the public documentation of a
few companies and, for some other servers, from npm. Each full record shows its source and when we last saw it.

**How do I add, correct or remove my server?**
Servers in the official MCP Registry appear by themselves, so there is nothing to register with us. To correct
or remove an entry, open an issue or write to hello@portnorth.ai.

**Can I see the source code?**
Not of the service. This repository holds only connection files, examples and documentation.
