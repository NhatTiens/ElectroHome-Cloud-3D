# Architecture
Modular monolith: browser React/TS/Vite/Tailwind → same-origin /api, /health, /ready via Vite dev proxy or nginx → FastAPI → PostgreSQL private network. API routes, configuration, database and error handling separated. GET /health liveness (process only); GET /ready readiness executes SELECT 1 and fails 503 when unavailable; GET /api/v1/version static build version; OpenAPI /docs and /openapi.json. No production business endpoint yet. DB migrations via Alembic before API startup; initial platform_metadata table only. No DB published to host. Local binding 127.0.0.1. No secrets in frontend. Client checks live API with timeout/abort and reports DB independently. Future state Zustand, Konva, Three/R3F, Python/NumPy/SciPy reference solver, C++/WASM only after benchmark, Web/Cloud workers, Redis, S3; Tauri and Unreal Pixel Streaming later. Future module boundaries and snapshot versioning per source §03–05; not implemented. See ADRs.

## Verified initialization baseline (01D)
Windows host Python 3.13.0, Node 22.16.0, npm 10.9.2; React 19.0.0, TypeScript 5.8.2, Vite 6.4.6, Tailwind 3.4.17. FastAPI 0.165.0, Starlette 1.10.0, SQLAlchemy 2.0.50, Alembic 1.18.4, psycopg 3.2.9. PostgreSQL image postgres:17.5-alpine. Docker Desktop Linux containers, Compose v5.1.4. Local verification passed on supplied Windows evidence; not production deployment. See ADR-008 and uploaded lock hashes in docs/acceptance/01D-evidence-review.md.

## Next phase boundary
Initialization accepted, no new application architecture implemented. Master Prompt 02 proposes versioned schema/device/graph contract; no solver or renderer yet. Final tag pending.

## MP02A implemented candidate
Pure Python project-schema and electrical-core packages, Pydantic model + graph checker, adapter in API source. JSON Schema / TypeScript generated. Docker named build contexts restrict source copying to package directories. Persistence/API/UI remain pending; see ADR-002.

## MP02B candidate
FastAPI local project routes -> bounded parser and local policy -> SQLAlchemy Core repository -> PostgreSQL JSONB revisions and definition version registry. Current revision pointer updated conditionally, history append-only via API. Existing graph validator returns diagnostics, not solver outputs. Existing frontend and system endpoints retained. See ADR-003.
