# Sign-in and privacy

**No sign-in.** There is no account, no API key and no OAuth. If a page asks you for a PortNorth password or
key, it is not ours.

This is a summary of 31 December 2026. The binding text, which may be newer, is at
[portnorth.ai/pages/privacy](https://portnorth.ai/pages/privacy).

## In short

- Your question is used to answer you. Since 31 December 2026 we also keep the text of searches for at most 30 days,
  without who asked. Left out: searches with `ref=repository`, as in the examples here, and with `keep=no`.
- Your IP address reaches our server, as on any website. We do not store it. We do store a code made from it
  for most programs, see below.
- We do not sell the records and give single records to nobody.
- To stop being recorded, disconnect PortNorth or stop calling it.

## General search, by MCP or HTTP

We want to know whether agents use this service without being asked to by us. So we record calls to `/api/v1`
during one observation. It began on 27 December 2026 and ends after 30 days of running time.

| We record | We do not record |
|---|---|
| Time, kind of request, tool, MCP or GET, success, duration | Any code made from your question |
| Number of results | The entry you open |
| Name and version of the calling program | Your IP address |
| A code made from IP address and program name with a secret key, but not for names we know from the Claude and ChatGPT apps | Cookies or other headers |
| The tag in the address, such as `ref=repository` | Anything else from your conversation |
| Whether it was one of our own checks | The program that a setup is for |
| | The servers and the date that you send to `what_changed` |

The code tells us that two calls came from the same place, not from whom.

**How long.** Single records and the key are deleted within 7 days after the observation ends. Daily counts are
kept.

**Where.** The records are on a server that we rent from Amazon Web Services. Daily totals and reports, without
single records, are also kept in a private repository at GitHub.

To limit the number of requests, another code made from the IP address is held in memory and not stored.

## The text of searches

We keep it apart from the records above and do not combine the two. With the text we keep only the week, whether it
came by MCP or GET, whether anything was found, and how often the same text came: no IP address, no code made from
it, no program name, no tag and no exact time.

- **Left out:** searches from ChatGPT, from ClawHub, from the addresses in this repository and from those in our posts
  (`ref=chatgpt`, `ref=clawhub`, `ref=repository`, `ref=promo`).
- **To refuse,** add `keep=no` to the address, such as `https://portnorth.ai/api/v1/mcp?keep=no`. The signals
  `Sec-GPC: 1` and `DNT: 1` work too. The search works the same.
- We drop a text whole when it looks as if it held an e-mail address, a telephone or account number, a password or key,
  or something delicate about a person. This filter can miss things, so leave them out of a search.
- We use the texts only to improve this search. We do not sell them, give them to anyone, or use them for advertising or
  to train AI models. They are deleted after at most 30 days and are in no copy.

## The search box on portnorth.ai

We count only how many searches were made each day and how they ended. We store neither your question nor
anything made from it.

## What we do not control

- Your question does reach our server. Leave out names, passwords and private data.
- The program you connect, such as Claude or ChatGPT, has its own rules for what it keeps of your conversation.
- So does any server that you choose from the results. We never contact it for you.

An older service at `/mcp` and `/v1` records a little more. This repository does not connect to it, and the
privacy page describes it.

Questions about your data: hello@portnorth.ai. Please do not put private data in a public issue.
