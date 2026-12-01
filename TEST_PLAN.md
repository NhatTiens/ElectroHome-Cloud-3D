# Test plan
Init tests: API health/version, error envelope for 404 and request IDs (validation handler present; endpoint-specific validation tests deferred until typed inputs exist); readiness missing/down config and actual connection under Compose; migration revision + query; frontend API parsing success/failure using labeled test fetch; browser Playwright through nginx checks real health/ready/version and API status; build/lint/types; smoke script verifies API via frontend proxy, actual readiness, DB revision. CI requires npm ci with a genuine lockfile, npm checks, pip install, Ruff/Pytest, Compose smoke and Playwright. No PASS without logs. Product tests D01–D08, E01–E10 and golden tests remain TODO, not scope of initialization.

## 01B additions
- API 405 regression verifies Allow and correlation ID; run Pytest (6 tests).
- Verifier subprocess/gating/redaction unit tests: `python -m unittest discover -s tests/verification -v` (3 tests).
- E2E awaits actual HTTP /health, /api/v1/version, /ready responses before and after retry. DB integration checks current_database, migration head, metadata table.
- Run scripts/verify_initialization.py for actual lock installation, dependency audit and full system evidence. Review secret scan limitations and run independent Git history review. CI remote run and owner acceptance separate.

## 01D reviewed execution (Windows)
Evidence `docs/evidence/verify-20261129T182331424613Z`: 40 PASS, zero FAIL/BLOCKED, CI and Owner acceptance NOT_RUN. Vitest 4/4; Pytest 6/6 (1 TestClient deprecation warning); verifier 3/3 (intentional FAIL/BLOCKED fixture messages are not actual suite failures); Playwright 1/1; npm/Python audits, Docker build/Compose, DB and migration, smoke PASS. No change to tests by 01D. Re-run full verifier after code/lock changes; CI must pass for actual authorized commit. See acceptance summary for reviewed inputs and limits.

## Final evidence supplement
CI screenshot run 46296794333, 16f3021: backend 32s, frontend 26s, smoke 1m54s, total 2m31s; 3/3 jobs successful; frontend report 4/4. Three warning annotations not fully inspected. Owner explicitly accepted. Raw local results remain 40/42; combined records 42/42. Final documentation commit CI pending; no new tests run by this patch.

## MP02A verification
Existing pytest discovers 34 new tests in services/api/tests/test_project_contract.py; contract drift test checks generated artifacts. Existing Ruff step covers new packages; DB integration additionally verifies package import inside real API container. Run complete verifier; preserve baseline 40+2 semantics. Local candidate: 40 pytest and 3 verifier tests PASS under preinstalled dependencies; locked tests, lint, audits, Docker and browser pending. 12 proposed solver golden cases not executed.

## MP02B candidate tests
`services/api/tests/test_project_routes.py`: typed HTTP validation and invalid data/errors (no mocked persistence). Existing `tests/integration/check_db.py` now checks real head migration and tests HTTP/DB isolated schema: MP02B-DB-01 head, 02 additive upgrade, 03 create/read, 04 history/conflict, 05 rollback, 06 concurrent/reconnect, 08 cross-project definition conflict, 07 isolated downgrade/upgrade. Already wired to verifier and CI. Require actual execution; offline migration SQL compilation is not DB integration. MP02C browser E2E still pending.
