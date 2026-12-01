# Project persistence / API v1 — MP02B candidate
Source: MP02-05/06, SRC-T06-R02/R04/R05 and SRC-P030/P033. See ADR-003. Local developer mode only. Existing /health, /ready and /api/v1/version unchanged (service baseline version 0.1.0 until accepted release).

All POST/PATCH bodies are a complete ProjectSnapshot v1.0.0 JSON object, Content-Type application/json. Use existing training-only `tests/reference/fixtures/one-room-v1.json`. Project UUID must be new for each POST; local organization ID is `00000000-0000-0000-0000-000000000002`. Initial revision 1; provided timestamps must be valid but are replaced by server timestamps on create/update. PATCH must preserve project ID and contain current revision from GET. Server preserves original created_at, increments revision and generates updated_at (not earlier than old time). No partial merge and no automatic conflict retry. For lost response, GET first and reconcile. Duplicate POST returns 409, never silently creates a second project. Revision history immutable through public API. No delete route.

| Method / path (prefix /api/v1/projects) | Success | Behavior |
|---|---|---|
| POST /validate | 200 | Parse, check local constraints, hash and graph diagnostics; no DB write; not a definition-registry preflight |
| POST (base) | 201 | Create project + rev 1 transactionally |
| GET /{project_id} | 200 | Current immutable snapshot |
| PATCH /{project_id} | 200 | Full snapshot save, conditional on expected revision |
| GET /{project_id}/revisions | 200 | Latest 100 revision metadata, descending |
| GET /{project_id}/revisions/{revision} | 200 | Exact historical revision |

SnapshotResponse: `snapshot`, `snapshot_hash` (SHA-256), `diagnostics` (code, severity, entity_id, path, message, missing_inputs), `solver_status: NOT_IMPLEMENTED`. History: `revisions` array and `limit: 100`. Every entry includes revision, schema_version, snapshot_hash, created_at. OpenAPI generated at /docs on direct API port. API errors use `error: {code, message, request_id}` and X-Request-ID. 422 structural data/invalid org/unauthorized review/invalid ID, 409 duplicate/stale/definition conflict, 404 missing, 413 payload too large, 415 non-JSON, 503 unavailable DB. 500 integrity/unexpected server issue. Generic messages avoid raw inputs/credentials. Graph ERROR does not mean structural invalid or unsafe certification; save as draft with diagnostic. Validation may succeed while later persistence rejects definition version conflicts. Direct API accepts at most 1 MiB JSON; web proxy may independently return 413. No solver, production auth or public deployment.

From PowerShell, after starting Compose, inspect the API at http://localhost:8000/docs. To validate fixture without writing:
```powershell
Invoke-RestMethod -Method Post -Uri http://localhost:8000/api/v1/projects/validate -ContentType application/json -InFile tests/reference/fixtures/one-room-v1.json
```
Use the isolated integration test rather than writing temporary test projects into the Owner DB. `docker compose exec -T api python -` expects the contents of `tests/integration/check_db.py` on stdin (verifier already passes them). Actual PostgreSQL acceptance still required; no SQLite surrogate. UI remains unchanged until MP02C.
