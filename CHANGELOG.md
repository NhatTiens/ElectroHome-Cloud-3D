# Changelog
## 0.1.0 — initialization candidate (29/11/2026)
- Imported original DOCX and generated full body transcription and source/requirement matrices (366 product IDs).
- Created 16 root documents, module boundaries, ADR, audit and evidence.
- Added minimal React/TS/Vite/Tailwind Dashboard and API adapter; FastAPI liveness/readiness/version, correlation IDs, SQLAlchemy and Alembic initial migration.
- Added Compose, private PostgreSQL network and volume, Dockerfiles, CI, pytest, Vitest, Playwright, smoke and DB verification scripts.
- Actual verification: 5 API tests, Uvicorn HTTP 200/503, compile, Alembic head and static checks. Registry, database, Docker, frontend and CI blockers remain. No phase sign-off; no product features started.

## 0.1.0 — verification candidate 01B (no release/tag)
- Preserved original archive, source DOCX and feature matrix; verified source checksum.
- Preserved HTTPException headers (405 Allow) and added regression test; 6 API tests and live HTTP recheck PASS.
- Added cross-platform verification runner, exact Python manifest checker, limited Git/path/token checker, 3 verifier tests. Runner captures per-step status and logs; offline run correctly exits 1.
- Dockerfile/CI now require genuine hash-pinned Python runtime/dev locks. CI includes manifest/pip checks, npm/Python audits and verifier tests. E2E verifies actual HTTP responses; DB integration also checks current_database().
- B01–B03 remain BLOCKED; no lockfiles fabricated. No Windows, Docker, PostgreSQL, frontend or CI acceptance.

## 0.1.0 — 01C Security Hardening (Windows, 30/11/2026 Vietnam time)
- Owner resolved environment and generated npm/Python locks; targeted dependency upgrades recorded in ADR-008. Final audit reports zero known npm/Python vulnerabilities; no test criteria lowered.
- Windows final verification: 40/42 PASS; 0 FAIL/BLOCKED, CI and owner acceptance NOT_RUN. Frontend 4 tests, backend 6 (one deprecation warning), verifier 3, E2E 1; Docker/DB/migration/smoke PASS.

## 0.1.0 — 01D documentation candidate
- Reviewed two uploaded ZIPs and cross-checked results, exit logs, manifests and lockfiles. Created evidence summary, updated status/checklist/decisions/handover and supporting docs. No application code or dependency files changed by 01D; no Windows re-execution, no commit, push, release/tag or new phase.

## 0.1.0 — 01D Owner acceptance (30/11/2026)
- Owner committed and pushed private main; screenshot CI run 46296794333 success (3 jobs, 2m31s), commit 16f3021; Owner explicitly accepted G0.0–G0.1.
- Added final acceptance record and next Master Prompt; updated current status. No application code, locks, tests or product IDs changed. Final docs commit/tag pending; three CI warnings and traceability limits recorded.

## MP02A candidate — 2026-12-01 (unreleased)
- Baseline CI and tag confirmed by Owner evidence. Added versioned data contract, device and graph validation, generated JSON/TS, synthetic fixture, API adapter, 34 new unit tests, 12 draft golden cases. No dependencies or database migration changed; no public project API or UI yet.
