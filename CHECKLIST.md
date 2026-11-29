# Initialization checklist — reviewed Windows evidence (01D)
PASS is scoped to individual check. READY is not PASS. Evidence folder: `docs/evidence/verify-20261129T182331424613Z/`; review: `docs/acceptance/01D-evidence-review.md`.

| ID | Requirement | Status | Evidence / reason |
|---|---|---|---|
| I01 | Source read and extracted, 366 feature IDs | PASS | Previous source/index/static evidence retained; source not changed by 01D |
| I02 | Rules, docs, repository layout | PASS | 01B baseline, docs update; Owner Git status shows structure |
| I03 | Frontend dependency installation / lock | PASS | results.json npm-lock, npm-ci.txt, uploaded package-lock v3 |
| I04 | Frontend build, lint, typecheck, unit tests | PASS | frontend-build/lint/types/unit.txt; 4 tests; npm-audit.txt zero vulnerabilities |
| I05 | Backend live health/version/OpenAPI and negative readiness, API unit tests | PASS | prior 01B live API; current backend-unit.txt 6 tests, smoke.txt, 1 warning |
| I06 | Real PostgreSQL and migration | PASS | db-integration.txt, compose-ps.txt |
| I07 | Docker images and Compose startup | PASS | docker-build.txt, compose-up.txt, compose-ps.txt |
| I08 | Browser frontend with real API and smoke | PASS | smoke.txt, playwright-e2e.txt 1 passed |
| I09 | Python lint and clean dependency installation | PASS | runtime/dev install, manifest, pip-check, backend-lint, python-audit; hashed locks |
| I10 | GitHub Actions actual run | NOT_RUN | No remote, no commits; verify actual CI on authorized commit |
| I11 | Secret hygiene and README | READY | secret-check.txt 299 text files; actual staged review, binary/private evidence handling pending; README updated in patch |
| I12 | Owner acceptance and handover | READY | HANDOVER.md updated; no explicit Owner approval |

G0.0–G0.1: 9/12 PASS, 2 READY, 1 NOT_RUN. Separately, automated verifier 40/42 PASS (two NOT_RUN), zero FAIL/BLOCKED. Not product completion. All 366 feature IDs and 9 product gates TODO; G0 NOT accepted. D01–D08, E01–E10, 18 MVP requirements and source release rules remain mandatory.
