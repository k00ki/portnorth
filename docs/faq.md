# Questions

**What is an MCP server?**
A small service that gives an AI program an extra ability, such as reading a calendar or converting a file.
[MCP](https://modelcontextprotocol.io) is the open standard for connecting them.

**Does PortNorth do the task for me?**
No. It tells you or your agent which existing servers may do it and how to connect. You decide.

**Does it install or run the servers it finds?**
No. It never contacts them.

**Are the results safe?**
We do not know. Nearly all are untested by us. Look at the publisher, the source and the permissions first,
and do not give a server credentials only because it appeared here.

**Is the first result the best one?**
Not necessarily. The order is likeness of text. We do not sell places in it.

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
No.

**Where does the data come from, and how fresh is it?**
From the official MCP Registry, checked for changes every six hours, and from the public documentation of a
few companies. Each full record shows its source and when we last saw it.

**How do I add, correct or remove my server?**
Servers in the official MCP Registry appear by themselves, so there is nothing to register with us. To correct
or remove an entry, open an issue or write to hello@portnorth.ai.

**Can I see the source code?**
Not of the service. This repository holds only connection files, examples and documentation.
