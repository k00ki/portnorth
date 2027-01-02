<img src="assets/icon.png" alt="" width="72">

# PortNorth Capability Search

[English](README.md)

AI 에이전트에게 필요한 도구가 없을 때, 해결할 문제를 영어 문장으로 적으면 공개된 MCP 서버 10만여 개에서
맞을 만한 것을 찾아 줍니다. 각 서버가 스스로 밝힌 기능, 연결 방법, 아직 아무도 확인하지 않은 점을 함께
보여 줍니다.

무료이고, 가입과 API 키가 필요 없으며, 정보를 읽기만 합니다. 현재 베타입니다.

**바로 해 보기.** [portnorth.ai](https://portnorth.ai/)의 검색창에 영어로 적거나, 터미널에 붙여 넣으세요.

```bash
curl "https://portnorth.ai/api/v1/search?q=send+a+message+to+a+slack+channel&limit=3&ref=repository"
```

검색어는 영어로 적어야 합니다. 연결된 AI에게는 한국어로 부탁해도 됩니다. 검색할 때 영어로 바꾸라고 함께
말해 주면 더 확실합니다.

## 연결하기

주소는 하나입니다. Streamable HTTP 방식이고 로그인이 없습니다.

```
https://portnorth.ai/api/v1/mcp?ref=repository
```

| 프로그램 | 가장 빠른 방법 |
|---|---|
| Claude (웹, 데스크톱 앱, Cowork) | [플러그인](https://claude.ai/customize/plugins)에서 **PortNorth**를 찾아 추가 (검색과 추천) |
| Claude Code | `claude plugin install portnorth --marketplace k00ki/portnorth` (검색과 추천) |
| Codex | `codex plugin marketplace add k00ki/portnorth && codex plugin add portnorth@portnorth` (검색과 추천) |
| Cursor | [설치 링크 열기](https://cursor.com/link/mcp/install?name=portnorth&config=eyJ1cmwiOiJodHRwczovL3BvcnRub3J0aC5haS9hcGkvdjEvbWNwP3JlZj1yZXBvc2l0b3J5In0%3D) |
| VS Code (Copilot) | [설치 링크 열기](https://vscode.dev/redirect?url=vscode%3Amcp%2Finstall%3F%257B%2522name%2522%253A%2522portnorth%2522%252C%2522type%2522%253A%2522http%2522%252C%2522url%2522%253A%2522https%253A%252F%252Fportnorth.ai%252Fapi%252Fv1%252Fmcp%253Fref%253Drepository%2522%257D) 또는 [직접 추가](docs/connect.md#vs-code) |
| OpenClaw | `openclaw mcp add portnorth --url "https://portnorth.ai/api/v1/mcp?ref=repository" --transport streamable-http` |
| ChatGPT | [설정에서 추가](docs/connect.md#chatgpt) |
| 직접 만드는 프로그램 | [HTTP](docs/http-api.md), [Python](examples), [쓰고 있는 프레임워크](docs/frameworks.md)(LangChain, OpenAI, Claude, Vercel AI SDK 등) |

Claude에서 추가했다면 같은 계정으로 로그인한 Claude Code에도 들어갑니다. 두 번 설치하지 마세요.

Claude, Claude Code, Codex에는 플러그인 하나로 들어갑니다. 검색 연결과, 언제 찾아볼 만한지 AI에게 알려 주는
짧은 글(스킬)이 함께 있습니다. AI가 먼저 묻지 않고 검색할 수 있습니다. 실행되는 프로그램은 없습니다. 무엇을 할 수 있는지, 확인하는 방법과 제거하는
방법은 [docs/plugin.md](docs/plugin.md)(영어)에 있습니다. 위의 다른 방법은 검색만 추가합니다.

프로그램별 자세한 순서와, 직접 실행해 본 것과 공식 문서로만 확인한 것의 구분은
[docs/connect.md](docs/connect.md)(영어)에 있습니다.

연결한 뒤 이렇게 물어보세요.

- PDF에서 표를 뽑아 주는 MCP 서버가 있는지 찾아 줘.
- 환율을 계산하는 MCP 서버를 찾고, 키가 필요하다고 밝힌 것을 알려 줘.
- 두 번째 결과의 전체 기록을 출처와 모르는 점까지 보여 줘.
- 영상에 자막을 넣는 MCP 서버를 찾아서 Claude Code에 연결하는 방법을 보여 줘. 아직 연결하지는 마.

30초 시연 영상(소리 없음): [assets/demo-30s.mp4](assets/demo-30s.mp4)

실제 검색 다섯 가지와 결과 읽는 법: [docs/usage-examples.md](docs/usage-examples.md)(영어)

## 언제 쓰고, 언제 쓰지 않나

| 찾아볼 만할 때 | 필요 없을 때 |
|---|---|
| AI가 못 하는 일이 있고, 그런 도구가 있는지 모를 때 | 글 요약처럼 AI가 이미 할 수 있는 일일 때 |
| 외부 서비스 안에서 하는 일이라, 연결할 방법이 있는지 알고 싶을 때 | 사실이나 뉴스를 알고 싶을 때(웹 검색이 낫습니다) |
| 연결 프로그램을 직접 만들기 전에, 이미 있는지 보고 싶을 때 | 쓸 서버를 이미 알 때 |

**AI에게 그냥 묻거나 웹에서 찾는 것과 무엇이 다른가요?** 목록에 있는 서버를 연결 주소나 패키지, 출처, 모르는
점과 함께 정리된 답 하나로 돌려줍니다. 여기까지가 저희가 말할 수 있는 전부입니다. 일을 더 잘하게 된다는 것은
확인되지 않았습니다. 자세히: [docs/overview.md](docs/overview.md)(영어)

## 쓰기 전에 알아 둘 점

- **거의 모든 항목은 저희가 시험하지 않았습니다.** `discovered`는 공개된 목록에 있다는 뜻일 뿐입니다.
  고장 났거나, 위험하거나, 사라졌을 수 있습니다.
- **순서는 품질이 아닙니다.** 글의 비슷함입니다. 질문에 회사 이름이 있고 그 회사가 직접 운영하는 서버를 우리가 알면,
  짧은 답에서 그 서버를 위쪽으로 올립니다. 하려는 일을 하는지는 확인하세요.
  맞는 것이 없어도 비슷한 항목이 나옵니다.
- **연결 설정은 추천이 아닙니다.** 만든 사람의 프로그램이 내 컴퓨터에서 실행될 수 있고, 설정이 완성됐다고 서버가
  작동한다는 뜻은 아닙니다. Claude Code, Codex, Gemini CLI에서만 시험했고 다른 프로그램에서는 시험하지 않았습니다.
- **에이전트가 더 나아진다는 것은 증명되지 않았습니다.** 지금까지 저희 실험에서는 PortNorth를 쓴
  에이전트가 쓰지 않은 에이전트보다 과제를 더 해결하지 못했습니다.
- **검색은 정보만 보여 줍니다.** 검색할 때 목록에 있는 서버를 설치하거나, 접속하거나, 실행하지 않습니다. 쓰기 전에 출처를
  직접 확인하세요.
- **직접 만든 에이전트가 찾은 서버에 연결까지 하게 하려면** [예제 파일](examples/connect-with-approval)을 쓸 수
  있습니다. 여러분의 프로그램 안에서 돌며, 사람이 주소를 보고 승인해야만 연결합니다. 한 번 승인하면 그 서버의
  모든 도구에 적용됩니다. 브라우저 로그인(OAuth)은 지원하지 않고, 시험하지 않은 서버를 안전하게 만들어 주지도
  않습니다.

한계와 시험 결과 전체(영어): [portnorth.ai/pages/capability-search](https://portnorth.ai/pages/capability-search)

## 인증과 개인정보

계정이 없습니다. IP 주소는 저장하지 않습니다. 2026년 12월 31일부터, 어떤 문제에 답을 잘 못하는지 알기 위해 검색
문구를 누가 물었는지 없이 최대 30일 보관합니다. 이 저장소의 예시처럼 `ref=repository`가 붙은 검색은 보관하지
않습니다. 언제든 거절하려면 주소에 `keep=no`를 붙이세요. 정해진 관측 기간에는 호출이 있었다는 사실과 호출한
프로그램의 이름, 그리고 대부분의 프로그램은 IP 주소로 만든 코드도 기록합니다. 정확한 항목과 보관 기간은
[docs/privacy.md](docs/privacy.md)(영어)에 있습니다.

## 도움말

[자주 묻는 질문](docs/faq.md) · [문제 해결](docs/troubleshooting.md) · [오류 신고와 기능
요청](../../issues/new/choose) · hello@portnorth.ai (한국어로 쓰셔도 됩니다)

## 이 저장소에 대하여

연결 파일, 예제, 설명서만 있습니다. 서비스는 저희 서버에서 운영하며 소스 코드는 여기에 없습니다. 파일은
[MIT 라이선스](LICENSE)로 쓸 수 있습니다. PortNorth 이름과 로고는 제외입니다. 서버 정보는
[공식 MCP 등록소](https://registry.modelcontextprotocol.io)(CC0)와 몇몇 회사의 공개 문서, 그리고 두 곳에 없는 일부 서버는 npm에서 가져옵니다.
