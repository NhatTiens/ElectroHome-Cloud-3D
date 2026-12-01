# Decisions
- ADR-001: Modular monolith, no cloud resources or complex infrastructure during init.
- ADR-002: Same-origin proxy, real DB readiness, no public DB; initial migration only.
- ADR-003: Exact direct dependency versions; npm transitive lock and Python clean install verification blocked pending registry access. Python runtime 3.13, Node 22. Stable candidate versions, not claims of latest or security audit. Tailwind included; Zustand/graphics deferred until relevant, no stack replacement.
- ADR-004: Source uses grouped acceptance for IDs, preserve group criteria, no invented individual descriptions. Owner to confirm detailed decomposition when implementing. Source uses `infra/compose`; prompt uses `infrastructure/`, latter adopted; gate G4b/c split as §10. Source cloud worker queue choice deferred; no Redis needed now.
- ADR-005: Dashboard Vietnamese; docs mix English and Vietnamese for development; no owner preference specified. Repository archive is new isolated workspace, no existing Windows repo access. No commits/push.

- ADR-006 (01B): Use uv 0.10.0 in temporary tooling venv to generate universal Python 3.13 runtime/dev requirements with hashes (dev constrained by runtime). Retain existing locks, verify clean install, manifest pins and pip check. Docker/CI fail closed without real locks; no manual synthetic locks. pip-audit 2.9.0 is a candidate audit tool, not yet installed/verified. No global install or new production stack.
- ADR-007 (01B): Cross-platform Python verifier captures per-step logs/status; no automatic owner acceptance. Limited Git token/path scan does not replace full secret/history audit. Git init used only in isolated verification copy; no staging/commit/push. E2E awaits live HTTP GETs before DOM assertions.

## 01C–01D additions
- ADR-008: Resolve disclosed dependency vulnerabilities with targeted exact pins, not `npm audit fix --force`, audit ignores or disabled tests. Verified frontend changes ESLint 9.39.5, typescript-eslint 8.74.0, Playwright 1.65.1, PostCSS 8.5.34, Vite 6.4.6, Vitest 5.1.2. React 19.0.0, TypeScript 5.8.2, Tailwind 3.4.17 retained. Backend FastAPI 0.165.0, explicit Starlette 1.10.0, pydantic-settings 2.14.2, pytest 9.0.3; other pins retained. Source of exact versions: uploaded manifests/locks. Both audits and all local checks PASS per Windows evidence. No architecture change; audit is time-bound. TestClient deprecation tracked B09.
- ADR-009: Final Acceptance uses reviewed Owner-supplied evidence; never claim local execution by reviewer. Keep raw evidence local until reviewed; publish only approved summaries or sanitized artifacts. Docs-only patch with guarded application (backup, dependency hash and baseline document checks). Proposed private remote and main branch require Owner authorization for Git mutations. Remote CI and explicit acceptance remain separate.

- ADR-010: Owner acceptance is explicit; 40 historical local checks + CI screenshot + Owner approval recorded separately, no rewrite of verifier JSON. Internal baseline tag only after final docs commit CI green and review; no public/commercial release. QA/electrical sign-off not inferred.
- ADR-011 (proposed scope for 02): G0.2–G0.3 versioned schema, device model and graph contract; numeric solver deferred to later explicit prompt. Preserve original grouped IDs and exact gates; use child acceptance IDs without marking original groups PASS.

- ADR-002 (MP02A candidate): Pydantic authoritative model; generated JSON/TS, UUID-shaped IDs, SI, UTC and Python canonical hash; bounded parser; graph diagnostic semantics and two local Docker build contexts. Proposed choices, not original requirement text. See docs/adr/0002-versioned-project-contract.md.

## MP02B
ADR-003: PostgreSQL JSONB + immutable application revisions; full snapshot PATCH expected revision, transaction CAS and deferred pointer FK; global local-catalogue version hashes. No production auth; reject client REVIEWED; allow diagnostic drafts. Tests isolate migration downgrade to generated schema. History latest 100 entries, no list/search in this increment. These are implementation decisions, not new source requirements.
