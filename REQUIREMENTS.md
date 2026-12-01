# Requirements traceability
Official source: [DOCX transcription](docs/reference/SOURCE.md), original DOCX beside it. Every nonempty body paragraph and table row has a generated SRC locator in `docs/reference/source-index.csv` (including nonrequirements for preservation). `docs/requirements-matrix.csv` retains 001–340 and C01–C26 individually, with exact original group criteria and evidence. Original source gives ranges, not individual descriptions: IDs inherit group criteria until Owner clarifies mapping; do not claim distinct subfeatures or PASS grouped criteria. D01–D08, E01–E10, release gates, MVP list, operational budgets, security and source assumptions remain in transcription. All product IDs TODO.

## Initialization requirements (Master Prompt 01)
| ID | Acceptance |
|---|---|
| I01 | Source extracted; 40 tables; all 366 IDs |
| I02 | Rules, docs and repository layout |
| I03 | Frontend dependency installation |
| I04 | Frontend build, lint, typecheck, unit tests |
| I05 | Backend live health/version/error tests |
| I06 | PostgreSQL real connection and migration |
| I07 | Docker images and Compose startup |
| I08 | Frontend real browser/API E2E |
| I09 | Python lint |
| I10 | CI execution on GitHub |
| I11 | Secret hygiene and README |
| I12 | Owner acceptance and handover |

## Scope
G0.0–G0.1 only: source audit, docs, repository, minimal real dashboard/API, PostgreSQL connectivity/migration, Compose, CI/testing, no simulation or commercial features. Requirements in the Master Prompt also govern the initialization; AGENTS preserves mandatory rules.

## Explicit MVP acceptance items (source §25; generated IDs)
All TODO, independent from init acceptance.

| ID | Original item |
|---|---|
| MVP-01 | Nhà mẫu |
| MVP-02 | 30 mẫu thiết bị |
| MVP-03 | Kéo thả |
| MVP-04 | Dây 2D |
| MVP-05 | Đồng bộ 2D/3D |
| MVP-06 | Bật/tắt ảo |
| MVP-07 | Tính U/I/P |
| MVP-08 | Phụ tải |
| MVP-09 | Cảnh báo quá tải đào tạo |
| MVP-10 | Hiển thị cảnh báo |
| MVP-11 | BOM |
| MVP-12 | Import giá và dự toán |
| MVP-13 | Lưu/mở |
| MVP-14 | PDF/Excel |
| MVP-15 | VPS triển khai |
| MVP-16 | Lazy loading |
| MVP-17 | Benchmark |
| MVP-18 | Kiểm chứng solver |

Initialization requirements reviewed in docs/acceptance/01D-final-acceptance.md; next phase requirements are proposed child IDs in docs/prompts/MASTER_PROMPT_02.md. Original product IDs remain TODO.

## MP02A candidate
Child tasks and source locator/test trace in docs/acceptance/MP02A-baseline-and-evidence.md. No original ID status changed. No claim of G0 or MVP acceptance.

## MP02B traceability
MP02-05/06 -> SRC-T06-R02/R04/R05, SRC-P030/P033; see ADR-003, project-api-v1.md and MP02B evidence summary. Candidate only; no grouped product ID/gate marked PASS.
