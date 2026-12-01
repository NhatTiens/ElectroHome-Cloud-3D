# Known issues
- B01: Docker/Compose/PostgreSQL server absent in current sandbox; no actual DB/migration/container verification.
- B02: DNS to npm registry fails; npm lockfile cannot be generated/verified, frontend installation/build/test blocked. Do not fabricate lock.
- B03: psycopg driver and Ruff absent; no clean Python install or lint verification until package access. API process tests may run with existing deps.
- B04: Source groups 340 + 26 IDs; individual semantics within each range not provided. Preserve grouping; owner/engineer to approve split before product implementation.
- B05: no GitHub remote or Windows workspace access; CI run and real Windows test pending.
- B06: source benchmarks, cost assumptions and electrical standards are not independently verified in this phase; no product claims.

## 01B update
- B01 unchanged: Docker, PostgreSQL and Windows unavailable; no real DB/Compose results.
- B02 confirmed by npm offline cache miss and live EAI_AGAIN. No package-lock.json.
- B03 confirmed by uv offline cache miss and online timeout; Ruff unavailable. No requirements.lock.txt or requirements-dev.lock.txt; Dockerfile intentionally requires real runtime lock.
- B05 unchanged: isolated Git initialized only for limited checks (zero tracked files, no remote or commit); no Windows repo/history or CI evidence.
- B07: new verifier and universal lock flow have been tested only in offline sandbox/gating paths. Online resolver, clean install, pip-audit and Windows execution still need validation; no claim of compatibility until tested.
- B08: limited token/path scan is not a complete secret audit; review actual Git index, full history and evidence before sharing. UI checkbox state is not a substitute for test logs.

## 01D review — supersedes historical status above
| ID | Status | Evidence / next action |
|---|---|---|
| B01 | CLOSED (Windows) | docker-version, compose-up, compose-ps, db-integration PASS |
| B02 | CLOSED (Windows) | npm lock v3 supplied, npm ci / frontend tests / audit PASS |
| B03 | CLOSED (Windows) | Both real hashed locks, clean install and lint PASS |
| B04 | OPEN | Owner/engineer to approve individual semantics of grouped requirements before implementing |
| B05 | OPEN | Windows evidence received; actual remote/CI and exact commit still absent |
| B06 | OPEN / future scope | Technical data, market sources, electrical review and benchmarks not validated |
| B07 | CLOSED (Windows) | Online resolver and 40 local checks PASS; other platforms not universally verified |
| B08 | OPEN | 299 text-file secret scan limited; stage review, binary and private logs review pending; no history yet |
| B09 | OPEN / nonblocking warning | backend-unit.txt: StarletteDeprecationWarning for httpx with TestClient; 6 tests PASS. Evaluate httpx2 in a separate approved dependency change; no suppression or untested migration now. |
| B10 | OPEN / traceability | Original verifier does not emit source/lock hashes at execution. Uploaded hashes establish review snapshot, not proof of exact run inputs; capture commit and actual CI for release. |

Evidence: `docs/evidence/verify-20261129T182331424613Z` and docs/acceptance/01D-evidence-review.md. Sandbox limitations remain distinct from Windows results. GitHub Actions and Owner sign-off NOT_RUN.

## 01D final — current status supersedes historical entries
- B05 CLOSED for observed private remote and CI run 46296794333; final docs commit CI still pending.
- B08 OPEN, limited secret scan PASS (77 precommit text files; .env ignored); no exhaustive binary/password/history review evidenced. Keep private, inspect Git contents before tag and record reviewer.
- B09 OPEN, TestClient deprecation; no suppression. B10 OPEN, original Windows verifier lacks source hash; CI screenshot ties CI to abbreviated commit 16f3021, not proof of original Windows inputs. Record full SHA locally.
- B11 OPEN, three CI annotations/warnings shown; actual texts not supplied. Owner/next agent to review and triage before tag, fix blockers if any. B04/B06 unchanged. Owner acceptance recorded; no tag yet.

## MP02A current
- B05 baseline CI #2–#4 success at 85dd1a0; new code CI pending. B08–B11 retained; warning text not supplied.
- B12: local runtime differs from locked dependency versions; Docker/Postgres/ruff/psycopg and full app tests unavailable here. Validate generated contract and named build contexts in Windows. No audit or CI claim for candidate.
- B13: graph diagnostics do not determine source reachability, floating voltages, energized state or safety. Full graph engine and numerical solver deferred.
- B14: server persistence, immutable definition version across snapshots, org authorization, HTTP payload enforcement and revision conflict handling pending. No public project API yet.

## MP02B review
- CR-01: NUL/invalid Unicode rejected at parser/canonicalization; local tests PASS. CR-02: definition hash registry implemented, pending real PostgreSQL cross-project and rollback tests. CR-03: server rejects REVIEWED until authorized reviewer workflow; engineering review still unavailable. CR-04 reachability deferred. CR-05 historical notes superseded by current sections. CR-06 Owner reports MP02A CI success, exact run URL/details not provided.
- B12/B14: local dependencies differ from lock; Docker/PostgreSQL/psycopg/Ruff not present. Real integration and locked verifier/CI pending. No production auth, public deployment, database-level append-only permissions or tamper-proof log. History capped at latest 100; no paging or listing. Proxy may return 413 before API. Storage limits/retention and backup policy future work. B08–B11 and electrical review remain open.

## MP02B fix01 — backend-unit Windows errors (open)
Owner log: 55 passed, 2 errors, 1 warning; only tail of oversized case name is present. Extremely long pytest node ID is a plausible cause, not confirmed without full traceback. Short stable parameter IDs implemented; Windows full verifier and CI needed to close. Do not suppress tests.
