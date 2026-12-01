# Project state — Initialization accepted (01D final)
- v0.1.0 internal development baseline; G0.0–G0.1 ACCEPTED by Owner on 30/11/2026. Tag not yet created; finalize docs commit and CI before tagging.
- Windows verifier `verify-20261129T182331424613Z`: 40 PASS, 0 FAIL/BLOCKED, 2 NOT_RUN; preserved raw records. CI screenshot run 46296794333, main, short commit 16f3021: Success, 3/3 jobs. Owner explicitly accepted. Aggregate 42/42 evidence records.
- B01–B03 and B07 closed for Windows; B05 remote CI closed for observed commit. B08 limited secret review, B09 deprecation, B10 exact historical source hash, B11 three CI warnings remain open; no claim of exhaustive security or independent QA.
- Original DOCX, 366 product IDs and nine product gates unchanged. Gate G0 TODO. Next proposed scope: Master Prompt 02 (G0.2–G0.3 schema, device model and graph contract only), NOT_STARTED. No implementation in this patch.
- Before 02: apply docs patch; verify Git diff, full CI commit SHA and source/lock consistency, commit docs with Owner authorization, CI green for final commit, tag/push v0.1.0 if approved. Work on a new branch thereafter; no cloud costs or database deletion.

## MP02A — current state (supersedes pending tag notes above)
- v0.1.0 tag and clean branch verified at full SHA 85dd1a027e4152d5c29d7bdbaae4e231caa274c1; owner Windows 40 local PASS and CI #2–#4 green at that commit. Initialization ACCEPTED; baseline condition for MP02 satisfied.
- MP02A candidate: project schema v1, device data contract, graph diagnostics, generated JSON/TS, adapter and 12-case golden plan. Local unit test evidence only; pending Windows locked-environment verification.
- No new HTTP project endpoints, persistence/revisions, frontend panel or numeric solver. No phase acceptance or commit/push. Gate G0 TODO. See docs/acceptance/MP02A-baseline-and-evidence.md.

## MP02B candidate (current; supersedes pending notes above)
- Source baseline MP02A archive commit f36b1c0e8bf9e22b378ee4ec29d2a1ae89114fd0. Owner provided 40-step Windows PASS and confirmed CI success for MP02A in chat; actual run URL/warning text not independently obtained. Baseline tag remains v0.1.0 at 85dd1a0.
- MP02B implements local project JSONB persistence, 0002 migration, immutable application revisions, CAS, definition version registry, six API operations and Unicode/review checks. Local code/unit evidence only; real PostgreSQL migration/concurrency/API tests, locked Windows verifier and remote CI remain pending. No numeric solver or UI changes; G0 TODO, product IDs unchanged.

## MP02B fix01 (current)
- Owner verifier verify-20261201T180551145999Z: 39 PASS, 1 FAIL (backend-unit), 0 BLOCKED, 2 NOT_RUN. Owner supplied log confirms real DB cases MP02B-DB-01..08 all PASS, including isolated downgrade/upgrade. Pytest summary: 55 passed, 2 errors, 1 warning; original traceback missing from pasted excerpt.
- Explicit short parameter IDs for bad-payload cases; oversized 1 MiB + 1 payload and HTTP 413 assertions unchanged. Suspected long node ID issue, not yet confirmed on Windows. Re-run full verifier; review actual traceback if failure persists. No new CI or acceptance yet.
