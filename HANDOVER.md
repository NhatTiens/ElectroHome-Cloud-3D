# Handover — accepted initialization, Master Prompt 02 prepared
1. Read AGENTS.md, PROJECT_STATE.md, TASKS.md, HANDOVER.md, CHECKLIST.md, KNOWN_ISSUES.md, DECISIONS.md, REQUIREMENTS.md, ROADMAP.md and official DOCX + SOURCE.md. Inspect actual workspace/Git before editing.
2. Owner accepted G0.0–G0.1. Windows run 40/42 local PASS, remote CI 3/3 at 16f3021, explicit Owner acceptance: 42/42 aggregate. Original logs remain immutable. Evidence summary: docs/acceptance/01D-final-acceptance.md.
3. Exact dependency snapshot in docs/acceptance/01D-evidence-review.md. Preserve verified locks, .env and DB volume. Python 3.13, Node 22, no stack changes without decision. Both audits passed at that time.
4. Final docs commit and CI, v0.1.0 tag pending. Owner performs Git mutations. Verify full SHA and no unreviewed app changes; record CI warnings B11 and maintain B08–B10. No independent QA claim.
5. Next prompt: docs/prompts/MASTER_PROMPT_02.md. Proposed G0.2–G0.3 scope, schema/device/graph data only. No numeric solver, full 2D/3D or production auth yet. Product G0 and all 366 IDs TODO. Golden tests and one-room run are later requirements, not accepted now.
6. Keep branch main stable; new phase branch after tag. No force push, DB deletion or paid cloud. If blockers arise, report evidence and preserve acceptance criteria.

## MP02A current handover
Baseline verified from supplied Git/Windows/CI evidence. Candidate delivered by hash-guarded patch, not committed. Apply on feature/g0-project-schema only; run full verifier, review actual outputs and warnings. Do not change dependency locks or suppress tests. Next increment MP02B: new Alembic migration, immutable PostgreSQL snapshots, atomic optimistic revision update, version immutability check, bounded typed API and UI. Never mark MP02 complete until real PostgreSQL, browser E2E and CI PASS with Owner review.
