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
