# What PortNorth Search is

**A search engine that AI agents use to find tools they do not have.** You or your agent describe a problem
in plain English. PortNorth answers with existing MCP servers that may solve it: what each one says it does,
how to connect to it, where the entry comes from, and what nobody has checked.

The tool you need may already exist without you knowing its name, its maker or even what such a tool is
called. That is the case PortNorth is made for.

- **Wide:** more than 100,000 listed servers, from the official MCP Registry, from the public
  documentation of a few companies and some from npm.
- **Made for agents:** one address, three read-only tools, short structured answers.
- **Nothing to sign up for:** free, no account, no API key. In beta since 28 December 2026.

## Three ways to use it

| You want to | Do this |
|---|---|
| Look around first | Type a problem into the search box at [portnorth.ai](https://portnorth.ai/) |
| Give it to your agent | [Connect it](connect.md): one command or one address |
| Build it into your program | Use the [HTTP API](http-api.md) or [your framework](frameworks.md) |

## When it is worth a search

- Your agent cannot do something, and you do not know whether a tool for it exists.
- The work happens in an outside service, such as a chat, accounting or shop system, and you want to know
  whether there is a way to connect to it.
- You are about to write a connector yourself and want to see first what is already there.
- You need more than a name: the address or package, the publisher, the version and the source.

## When it will not help

- **Your agent can already do the task.** Summarising a text or writing a small script needs no search.
- **You want an answer, not a tool.** For facts and news, use web search.
- **You already know the server you want.** Go straight to its publisher.
- **You need a recommendation or a tested choice.** We have tested almost none of the entries. The order says
  nothing about quality: it is likeness of text, and a company whose own server we know moves up in short answers
  when the question names it.
- **You need the tool to be connected for you.** PortNorth only shows information. Connecting, signing in and
  paying, if needed, are up to you.

## What we know, and what we do not

- When a fitting server was in our list, it was among the first five results for about 84% of 122 test
  questions. AI systems wrote and graded those questions, so real use may differ.
- For 129 of 156 questions that nothing listed could answer, similar entries appeared all the same.
- **We have not shown that PortNorth makes an agent better.** In our own experiments so far, agents with it
  did not solve more tasks than agents without it.

The current figures are at [portnorth.ai/pages/capability-search](https://portnorth.ai/pages/capability-search).

## Next

[Real searches, and how to read them](usage-examples.md) · [Connect your agent](connect.md) ·
[Questions](faq.md) · [Privacy](privacy.md)
