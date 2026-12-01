# AGENTS — ElectroHome Cloud 3D
Read this file, PROJECT_STATE.md, TASKS.md and HANDOVER.md before editing. Read source and ADRs; inspect existing files and git status. Owner approves scope and gates.
1. Work only in the current approved phase; do not delete or change working features without justification; avoid duplicate code.
2. Never represent mock output as real. Mocks only for labeled tests/prototypes. Never fabricate logs, PASS, market prices, electrical standards or device specifications.
3. No hardcoded secrets/passwords/tokens; no secrets in Git or logs. Never commit, push, rewrite history, install system software or incur cloud cost without approval.
4. Document architectural decisions and stack deviations; pin dependencies; test every feature; do not disable tests or weaken acceptance criteria. Update state, checklist, tasks, changelog and handover after every change.
5. No PASS until all required tests and evidence exist; READY is not PASS. Record BLOCKED/NOT_RUN and commands. Keep original requirement IDs and gates; split grouped IDs when implementing, no invented mapping.
6. Use only licensed assets/data; record source, license, verification and version. Never present simulation as building safety certification. Document electrical/thermal assumptions, limits and reviewer; missing data is UNKNOWN. AI explains only, never replaces engineering calculation.
7. No electrical engine, 3D, AI, marketplace, GPU, microservices or Kubernetes during G0.0–G0.1. No phase advance before owner acceptance.
8. Production readiness requires real dependencies, not fake success. No changes to existing working repository without inspecting it first. Never skip tests or silently change scope.
9. Preserve original DOCX in docs/reference and all requirements. Conflicts or missing data go in DECISIONS.md or KNOWN_ISSUES.md. Do not claim source read unless accessed.

Current scope MP02A/B under Master Prompt 02: data contracts and local persistence/API/UI only. Initialization accepted; no solver, 3D, AI or cloud expansion. Baseline evidence recorded, all subsequent changes require testing and owner review.


MP02B current: verify migration/transaction/API on real PostgreSQL before claiming PASS. MP02A CI success Owner-reported, not independently inspected. No development beyond MP02 scope. Never downgrade Owner DB or delete volume; rollback tests only isolated schema.
