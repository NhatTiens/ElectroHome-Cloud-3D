# Initialization checklist — final review
| ID | Requirement | Status | Evidence / limits |
|---|---|---|---|
| I01 | Source extraction and 366 IDs | PASS | Source/index retained |
| I02 | Rules/docs/layout | PASS | 01D patch and GitHub tree screenshot |
| I03 | Frontend dependencies/lock | PASS | Windows npm ci + verified locks |
| I04 | Frontend build/lint/types/unit | PASS | Windows logs + CI frontend |
| I05 | Backend health/version/API tests | PASS | Windows logs + CI backend |
| I06 | PostgreSQL/migration | PASS | db-integration, compose-ps, CI smoke |
| I07 | Docker build/start | PASS | Windows logs + CI smoke |
| I08 | Real browser/API/smoke | PASS | Windows smoke + Playwright |
| I09 | Python lint/clean installs | PASS | Windows logs + CI backend |
| I10 | Remote CI | PASS | run 46296794333, 16f3021, 3/3 jobs; final docs commit CI still pending |
| I11 | Secret hygiene and README | PASS (limited scope) | 299-file Windows scan; precommit scan 77 files + .env ignored; independent exhaustive review not established (B08) |
| I12 | Owner acceptance/handover | PASS | explicit Owner acceptance; handover in this patch |

42 evidence records: 40 local PASS, 1 remote CI PASS, 1 Owner approval. No raw logs altered. Internal initialization accepted. Before final tag, review Git index/source, CI warnings, final commit CI and release notes. Independent QA/reviewer and electrical approval are not implied by Owner approval. D01–D08 and product release gates remain mandatory for their scope; G0 TODO.

## MP02A — separate candidate, not G0 acceptance
- [x] Baseline tag/HEAD and 40 local checks + CI #2–#4 verified from Owner evidence.
- [x] Schema/device/graph implementation and 40 local pytest results, 3 verifier tests.
- [x] JSON/TS export and 12 draft golden reference cases.
- [ ] Locked Windows tests including generator drift, Ruff and new Docker build/import.
- [ ] Persistence, optimistic locking, API, UI, E2E.
- [ ] New CI and MP02 Owner review/acceptance.
- [ ] G0 approved solver reference execution; separate scope.

## MP02B — candidate, not final acceptance
- [x] Migration 0002 added; 0001 unchanged; offline SQL compilation.
- [x] JSONB persistence, CAS, immutable repository history and registry implemented.
- [x] Local API contract, NUL, review rejection and dependency-unavailable tests.
- [ ] Run real DB integration MP02B-DB-01..08 under Docker (including isolated migration rollback/upgrade and concurrent writers).
- [ ] Locked Windows verifier and remote CI for exact new commit.
- [ ] MP02C browser create/save/reopen/conflict E2E and MP02D Owner review.

## MP02B fix01 evidence
- [x] Owner supplied log: all 8 real DB integration cases passed before this test-only fix.
- [ ] Windows backend unit regression: 55 passed, 2 errors before fix; rerun required.
- [ ] Final full verifier and exact-commit CI; MP02 acceptance remains pending.
