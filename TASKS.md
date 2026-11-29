# Tasks — only G0.0–G0.1 (01D)
| Task | Status | Evidence / next action |
|---|---|---|
| 01 Audit | PASS | Windows platform/version logs; B01–B03 resolved on Windows |
| 02 Documentation | READY | Docs patch prepared; apply, review original grouped requirements and decisions |
| 03 Structure | PASS | Baseline structure and Owner git status |
| 04 Frontend | PASS | Windows clean install, lint, types, 4 unit tests, build, audit, E2E |
| 05 Backend | PASS | Windows hashed locks, manifest checks, lint, 6 unit tests, real DB/migration, audit |
| 06 Docker | PASS | Build, compose up and 3 healthy containers |
| 07 Testing/CI | READY | All 40 local steps PASS; actual remote CI and staged secret review outstanding |
| 08 Verify | READY | Evidence ZIPs reviewed; apply docs, CI and explicit owner sign-off pending |

After acceptance only: Owner may issue Master Prompt 02 for next G0 subphase (schema requirements and versioned project schema). Do not implement solver/3D until explicitly approved.
