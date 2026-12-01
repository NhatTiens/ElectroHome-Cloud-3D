# MP02A baseline and candidate evidence — 2026-12-01
Baseline owner-provided ZIP (git archive commit comment): 85dd1a027e4152d5c29d7bdbaae4e231caa274c1. Owner terminal: feature/g0-project-schema tracks origin; clean, HEAD and dereferenced v0.1.0 match full SHA. Windows run verify-20261201T102300730238Z: 40 PASS, 0 FAIL/BLOCKED, 2 NOT_RUN. Earlier Docker failure was resolved; retain both original logs. Owner screenshot: Initialization CI #2 main 2m10s, #3 tag v0.1.0 1m54s, #4 feature/g0-project-schema 1m58s, all green at 85dd1a0; #1 earlier 16f3021 green. See private repository Actions; no individual run URLs for #2–#4 supplied. B11 warning texts not supplied; no independent remote access. Owner accepted initialization, not MP02. Baseline condition satisfied for starting development. Original DOCX 40 tables and matrix 366 rows retained; no product requirement PASS claimed.

Candidate is an uncommitted source-copy change, not a Git commit. The attached update manifest carries baseline and target SHA-256 for modified/new files and normalized baseline dependency hashes. Local Python 3.13, Pydantic 2.13.5, FastAPI 0.128.2, SQLAlchemy 2.0.50, pytest 9.0.2; locked versions differ. Actual tests: 40 pytest PASS (6 prior + 34 new), 3 verifier unittest PASS; generated standalone TS contract compiles with global tsc. No Docker, PostgreSQL server, Ruff, psycopg, full locked frontend or backend install, new security audit, new remote CI or E2E verification performed here. No mocked DB evidence. Raw test output in delivery ZIP evidence directory, not intended for Git. No source commit/push performed.

| Task | Source locator / test | Candidate status |
|---|---|---|
| MP02-01 | SRC-T06-R02–R05 / baseline log, ADR-002 | READY: baseline verified from supplied evidence; ADR review pending |
| MP02-02 | SRC-T06-R02/R03 / test_mp02_schema_roundtrip, hash, invalid_field, invalid_geometry, parser, contract_artifacts_match | READY: local unit PASS, locked environment and Docker import pending |
| MP02-03 | SRC-T06-R05, SRC-T07-R03/R04 / test_mp02_missing_electrical_input_is_unknown, review_evidence_required, duplicate_definition_version | READY: three synthetic definitions, no commercial catalogue; persistence immutability pending |
| MP02-04 | SRC-T06-R04 / test_mp02_roles_and_missing_terminals, parallel_edges_and_order, unsupported_phase_and_island, no_source_and_multiple_sources | READY: data contract; source reachability and full graph engine deferred |
| MP02-05 | SRC-T06-R02, SRC-P030 / PostgreSQL revision integration | NOT_STARTED |
| MP02-06 | SRC-P030 / typed HTTP API, errors, regression | NOT_STARTED (adapter only) |
| MP02-07 | SRC-T13-R02 / real browser save/open | NOT_STARTED |
| MP02-08 | SRC-P039/P040 / 12-case manifest | READY, review pending; all solver tests NOT_RUN |
| MP02-09 | existing CI/verifier + new package lint/import | BLOCKED pending Windows verification and remote CI for new code |
| MP02-10 | all above / owner review | NOT_RUN, full phase not accepted |

All nine product gates and 366 product IDs remain TODO. No D01–D08 or E01–E10 release acceptance claimed. No numerical solver, 3D renderer, protection calculation, safety certification, price, production auth, or cloud resource.
