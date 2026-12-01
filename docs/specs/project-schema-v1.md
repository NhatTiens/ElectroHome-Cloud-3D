# Project schema v1.0.0 (MP02A)
Source: SRC-T06-R02/R03/R05; SRC-P033. See ADR-002. Authoritative model: `packages/project-schema/electrohome_schema/models.py`; generated `project-v1.schema.json` and `apps/web/src/contracts/project-v1.ts`. TS and JSON Schema describe structural fields; Pydantic also verifies references, timestamps and integrity.

- IDs are lowercase canonical UUID-shaped strings; entity IDs unique within a snapshot (project/org, buildings, floors, rooms, walls, definition IDs, instance IDs, terminal IDs, graph nodes/cables/circuits). Port IDs are scoped to `(definition ID, version)` and must be unique there; repeated definition ID with distinct versions is allowed. Optional mesh IDs reference future assets; external catalogue/asset lookup is NOT implemented. All names are trimmed and bounded; metadata source/licence required. Definition version content cannot be changed retroactively once persistence is added; enforce at revision write, not by trusting a client.
- Unit system `SI`. Right-handed coordinate convention: X/Y floor plane, Z up; position relative to parent, floor elevation relative to building; device transform relative to room when assigned, otherwise project. Rotation radians about X/Y/Z; future renderer must document order (proposed extrinsic XYZ), no geometry renderer now. Length/dimensions m, voltage V RMS, current A RMS, power W, resistance ohm, frequency Hz. Future reactive/apparent fields var/VA reserved, not calculated. Finite numeric values only, positive dimensions/ratings except zero allowed for nonnegative fields. Negative coordinates allowed. Numerical bounds ±1e9 are defensive parser limits, not electrical ratings.
- `schema_version` exactly `1.0.0`. No older versions yet; registry empty. Unknown version or fields rejected, no silent field dropping. Required data absent rejects; optional rating and operating parameters normalize absent to null (UNKNOWN). Timestamp strings UTC `YYYY-MM-DDTHH:mm:ss.ffffffZ`; updated cannot precede created. Revision positive integer, immutable history and monotonic server assignment are future persistence rules.
- Parse with `parse_snapshot(bytes)`: UTF-8, max 1,048,576 bytes, duplicate keys and NaN/Infinity rejected. Array bounds and total primary entity limit; structural references verified. `snapshot_hash` SHA-256 of complete canonical snapshot, including timestamps, revision and explicit nulls; UTF-8, sorted object keys, compact separators, Python float serialization, -0.0 normalized, list order significant, no self hash field. Same semantic snapshot under this runtime hashes the same regardless of JSON key order; not portable canonicalization across arbitrary languages or Python changes. Frozen model is shallow; validation repeats on hash and diagnostics.
- `Provenance` distinguishes SYNTHETIC_TRAINING_ONLY, UNVERIFIED, REVIEWED (requires reviewer and datasheet reference; no independent review verification yet). Null ratings are never filled from guessed manufacturer specs. Fixture is synthetic, not wiring instructions or proof of safe installation.
- Transport-neutral adapter `services/api/app/project_contract.py` provides schema/revision/hash and data diagnostics; no HTTP route, DB persistence, authentication, or electrical calculation. Server limits/auth/transactional revision enforcement remain MP02B work.

## Regenerate / check on verified Windows
From repository root, with the verified dev environment active:
```powershell
$env:PYTHONPATH = "$PWD\packages\project-schema;$PWD\packages\electrical-core"
py -3.13 -m electrohome_schema.export --root . --check
```
If a minor-version generator difference appears, regenerate without `--check` only under locked dependencies, inspect the diff and rerun tests. Never skip the drift check.


## MP02B update
Parser and canonical serialization reject Unicode NUL and invalid Unicode; server rejects user REVIEWED status, uses fixed local org, and persists immutable definition fingerprints across all revisions/projects. See ADR-003. Old transport-only limitations above describe MP02A. No schema field changes or version bump.
