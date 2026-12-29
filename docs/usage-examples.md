# Using it: five real cases

All results are real answers of the service on 29 December 2026, shortened to the parts that matter. The list
changes, so you will see other entries. **We have tested none of these servers, and showing one here is not a
recommendation.** Descriptions were written by the publishers, unless we say otherwise.

The complete JSON of a search and of a full record is in [example-results.md](example-results.md).

## 1. You know the problem, but no tool

> I need subtitles for a video. Search PortNorth for MCP servers that can do this.

The agent searches for `add subtitles to a video`. The first three of five results:

| Name | What it says it does | Sign-in or key |
|---|---|---|
| AwesomeVideo | Add subtitles & captions to video: 34 styles, MP4+SRT/VTT, transcribe, translate, dub | unknown |
| Renderra Subtitles | Add captions to a video: burned in or as .srt/.vtt files, in 20 languages. From 2 cents a minute | unknown |
| CaptionPro | Subtitles for your own video: transcribe, fix words, export SRT, VTT or an MP4 with captions | unknown |

**How to read it.** All three describe the right job. `unknown` means that nobody told us, so expect that you
may need an account. One names a price in its description. For the others we do not know. All three are remote
services, so your video would leave your computer.

**Next.** "Show the full record of the second one." Then open the publisher's website before you connect it.

## 2. The first result is not always the one you want

> Is there an MCP server that can read messages in my Slack channels?

The search is `read messages in my Slack channels`. The first two results:

| Name | `id` | Sign-in or key |
|---|---|---|
| Awesome MCP for Slack Bot | `mcp_registry:xyz.awesome-mcp/slack-bot` | unknown |
| Slack | `company_docs:com.slack/mcp` | required |

**How to read it.** The second comes from Slack's own documentation: its `id` begins with `company_docs:`.
The first comes from another publisher. It stands higher only because its text is closer to the question.
Before you give any server access to your messages, look at who runs it.

**Next.** "Which of these is run by Slack itself, and what does it need?" The record says that Slack's server
needs a sign-in and an MCP client backed by a registered Slack app, so not every program can use it.

## 3. A condition matters

> Find a way for you to query my Postgres database without being able to change it.

The search is `query a Postgres database without changing it`. Two of the five results:

| Name | What it says it does |
|---|---|
| pgport | Read-only SQL queries against a PostgreSQL database |
| database | Query **and modify** PostgreSQL, MySQL, SQL Server, Oracle or MongoDB databases |

**How to read it.** Both match "query" and "Postgres". Only the description shows that the second one can
change data, which is what you wanted to rule out. "Read-only" is also only what the publisher says.

**Next.** Make the database itself refuse changes, with a role that may only read. Our
[guide](https://portnorth.ai/pages/read-only-database-access) shows one that we tested.

## 4. Nothing clearly fits

> Reserve a table for me at a restaurant in Lisbon.

The search is `reserve a table at a restaurant in Lisbon`. It returns five restaurant reservation servers, and
this line:

```json
{"named_by_none": ["lisbon"]}
```

**How to read it.** No result mentions Lisbon. Some of them may cover it all the same, but nothing here says so.

**Next.** A good answer is: "I found reservation servers, but none that says it covers Lisbon." Check one
publisher's website, or book in the usual way. Do not connect a server only because it came first.

## 5. No search needed

> Summarize this paragraph in one sentence: The meeting moved to Friday because the room was booked.

We asked ChatGPT this on 28 December 2026, with PortNorth installed but not chosen for the question. It answered directly,
without a search. That is right: PortNorth is for abilities that your agent lacks.

## Before you connect anything you found

1. Who publishes it? Check the `id`, the website and the repository in the full record.
2. Where does it run? A remote address receives your data. A package runs on your computer with your rights.
3. What does it ask for? Give a server only the access that the task needs.
4. What is `unknown`? Find it out from the publisher, or choose another.
5. Try it first with data that you could afford to lose or to show.

## Sentences to copy

- Search PortNorth for an MCP server that can *do this*. Say which are untested and what is unknown.
- Show the full record of the second result, with its source.
- Which of these come from the company itself?
- Which of these run on my own computer?
- If none of them clearly fits, say so instead of choosing one.
