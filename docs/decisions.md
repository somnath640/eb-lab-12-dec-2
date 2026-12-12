# Decision log (2026-12-12)
| # | Decision | Reason | Rejected |
|---|---|---|---|
| 1 | Agent-facing copilot | Human reviews every draft; access levels give a test | Customer-facing |
| 2 | 1 hour budget | User answer A2 | Full 8-phase scope |
| 3 | Shared build, own repo each | A3 | - |
| 4 | Streamlit + CLI | Sources visible; CLI repeatable | CLI-only, notebook |
| 5 | Synthetic ~40 docs, English, access levels | Planted traps with known answers | Public docs, 150 docs |
| 6 | API key in .env | `ant` CLI not installed | Browser sign-in |
| 7 | Haiku 5.5 + Sonnet 5.5 | User choice C2 | Haiku+Opus |
| 8 | $3 cap | User choice C3 | $10/$25 |
| 9 | Local bge-small + MiniLM re-ranker, no comparison | Time | 3-model shortlist |
| 10 | LLM judge cut | Time; groundedness = code citation check only | Judge |
| 11 | 24-question golden set (14 dev/10 test) | Time | 80 |
| 12 | ~10 simulated override ratings by user | D4 | 30 / omit |
| 13 | P95 6 s normal path | D2 | 4 s, 10 s |
| 14 | Python 3.14 venv (no uv); torch CPU installs fine | Env facts | uv + 3.11 |
