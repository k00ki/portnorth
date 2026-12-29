# Sign-in and privacy

**No sign-in.** There is no account, no API key and no OAuth. If a page asks you for a PortNorth password or
key, it is not ours.

This is a summary of 29 December 2026. The binding text, which may be newer, is at
[portnorth.ai/pages/privacy](https://portnorth.ai/pages/privacy).

## In short

- Your question is used to answer you. We do not store it.
- Your IP address reaches our server, as on any website. We do not store it. We do store a code made from it
  for most programs, see below.
- We do not sell the records and give single records to nobody.
- To stop being recorded, disconnect PortNorth or stop calling it.

## General search, by MCP or HTTP

We want to know whether agents use this service without being asked to by us. So we record calls to `/api/v1`
during one observation. It began on 27 December 2026 and ends after 30 days of running time.

| We record | We do not record |
|---|---|
| Time, kind of request, tool, MCP or GET, success, duration | Your question or its language |
| Number of results | The entry you open |
| Name and version of the calling program | Your IP address |
| A code made from IP address and program name with a secret key, but not for names we know from the Claude and ChatGPT apps | Cookies or other headers |
| The tag in the address, such as `ref=repository` | Anything else from your conversation |
| Whether it was one of our own checks | |

The code tells us that two calls came from the same place, not from whom.

**How long.** Single records and the key are deleted within 7 days after the observation ends. Daily counts are
kept.

**Where.** The records are on a server that we rent from Amazon Web Services. Daily totals and reports, without
single records, are also kept in a private repository at GitHub.

To limit the number of requests, another code made from the IP address is held in memory and not stored.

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
