# Roadmap — source §10, §24
| Gate | Target and condition | Status |
|---|---|---|
| G0.0–G0.1 | Init only; Master Prompt 01 DoD | ACCEPTED (Owner; final tag pending) |
| G0 | T1–2 P0: versioned schema, ≥10 approved golden tests, 1 room saved/run, no mock solver | TODO |
| G1a | T3–4: 100 m² house, 30 models, placement/wiring/save/load/2D/3D/control E2E | TODO |
| G1b | T5–6: load & training warnings, positive/negative/missing tests, engineer review and limitations | TODO |
| G1 | T7–8: G1a/b, 3 BOM fixtures, price import, PDF/Excel, 18 MVP items, no blocker | TODO |
| G2 | T9–10: 100 sourced SKU, 5 homes, 50 users, backup/restore, UAT ≥4/5, tenant tests | TODO |
| G3 | T11–12: 300 SKU, 10 homes, billing, access, support, 3 paying pilots, rollback/docs | TODO |
| G4a | T13–14: GPU benchmark FPS/latency/cost, 10 sessions reconciled, quota/isolation/reconnect/stop | TODO |
| G4b | T15–16: AI/Lab/class, independent content/AI review | TODO |
| G4c | T17–18: Solar/IoT/Marketplace pilot; separate acceptance for each | TODO |
Source combined G4b/c in gate table; split according to §10 without removing shared conditions. 18 months is directional, not delivery promise. All original release conditions D01–D08 and §24 retained in SOURCE.md.

Current note: v0.1.0 tag confirmed; G0.0–G0.1 accepted. MP02A candidate within proposed G0.2–G0.3; original gate G0 remains TODO.

## MP02B current
MP02A reviewed; MP02B persistence/API candidate, real DB/CI validation pending. Next MP02C UI, MP02D acceptance. Gate G0 remains TODO; solver and engineering golden tests separate.
