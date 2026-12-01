# Tasks — 01D final / next scope
| Task | Status | Evidence |
|---|---|---|
| 01 Audit | PASS | Windows environment |
| 02 Documentation | PASS (prepared) | Source extraction, final docs patch; apply locally |
| 03 Structure | PASS | GitHub tree |
| 04 Frontend | PASS | Windows + CI |
| 05 Backend | PASS | Windows + CI |
| 06 Docker | PASS | 3 healthy containers + smoke |
| 07 Tests/CI | PASS | 40 local and remote CI |
| 08 Verify | PASS | Evidence review and Owner acceptance |
| 01D closeout | READY | Apply patch, review staged docs, commit, check CI, tag |
| 02 | NOT_STARTED | docs/prompts/MASTER_PROMPT_02.md; schema/device model/graph contract only |

No product feature IDs marked PASS. Do not begin numeric solver before subsequent approval.

## MP02A candidate (current)
| Task | State |
|---|---|
| MP02-01 | READY baseline evidence, ADR review pending |
| MP02-02 | READY local unit-tested |
| MP02-03 | READY local unit-tested |
| MP02-04 | READY data validator only |
| MP02-05 | NOT_STARTED |
| MP02-06 | NOT_STARTED (adapter only) |
| MP02-07 | NOT_STARTED |
| MP02-08 | READY 12 reference proposals, review pending |
| MP02-09 | BLOCKED until Windows / CI |
| MP02-10 | NOT_RUN final Owner acceptance |

## MP02B current
| MP02 ID | State |
|---|---|
| 01 | baseline verified earlier; MP02A CI Owner-confirmed only |
| 02–04 | MP02A reviewed; Windows verifier supplied, CI Owner-confirmed; NUL check added |
| 05 | READY code, BLOCKED real PostgreSQL execution here |
| 06 | READY code + HTTP unit contract tests; real API/DB integration pending |
| 07 | NOT_STARTED (MP02C) |
| 08 | READY 12 reference proposals; electrical review pending |
| 09 | local unit evidence; Windows/CI pending |
| 10 | NOT_RUN final Owner acceptance |

## MP02B fix01
- MP02-05/06: Owner real PostgreSQL cases 01..08 PASS before test-only fix.
- MP02-09: BLOCKED by backend-unit errors; stable pytest case IDs implemented; Windows rerun and CI pending. MP02-10 NOT_RUN.
