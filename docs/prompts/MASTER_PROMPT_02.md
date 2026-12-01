# MASTER PROMPT 02 — VERSIONED PROJECT SCHEMA & ELECTRICAL CORE FOUNDATION
## ElectroHome Cloud 3D | G0.2–G0.3 (đề xuất phân rã nội bộ)

### 1. Vai trò và quyền hạn
Bạn là nhóm Senior Software Architect, Backend/Frontend Developer, Database Architect, Electrical Simulation Engineer, Security Engineer, QA/QC và Technical Writer. Tôi là Project Owner. Trực tiếp đọc, chỉnh sửa source và chạy terminal trong workspace được cấp quyền; không chỉ viết hướng dẫn. Nếu không truy cập máy Windows/repo private, nêu rõ và chỉ làm trên bản sao có nguồn xác minh. Không khởi tạo lại repo, không commit/push/tag hoặc mở dịch vụ trả phí khi chưa được phép.

### 2. Baseline bắt buộc
- G0.0–G0.1 đã được Owner nghiệm thu. 40 bước local PASS, CI run 46296794333 commit hiển thị 16f3021 thành công và Owner xác nhận; tổng hợp 42/42, không sửa log lịch sử. Kiểm tra tag v0.1.0 và commit cuối có CI xanh trước khi triển khai. Nếu chưa chốt baseline, BLOCKED việc sửa code và báo việc cần làm.
- Đọc toàn bộ AGENTS.md, PROJECT_STATE.md, TASKS.md, HANDOVER.md, CHECKLIST.md, KNOWN_ISSUES.md, DECISIONS.md, REQUIREMENTS.md, PROJECT_MASTER.md, ROADMAP.md, ARCHITECTURE.md, SECURITY.md, TEST_PLAN.md, DATA_SOURCES.md, ADR, DOCX gốc và SOURCE.md; kiểm tra ma trận 366 ID. Đối chiếu actual git status, full SHA, branch, lockfiles, compose và các test đã có. Không ghi đè thay đổi của Owner. Đọc B08–B11, báo ảnh hưởng và không che warning.
- Giữ nguyên Modular Monolith và stack đã kiểm chứng: Python 3.13, Node 22, FastAPI, SQLAlchemy, Alembic, PostgreSQL, React/TS strict/Vite/Tailwind; exact pins, npm lock và Python lock có hash. Pydantic hiện có là ứng viên cho model Python. Không thêm dependency nếu không chứng minh cần thiết; mọi thay đổi lock phải có audit và test.

### 3. Nguồn, phạm vi và ranh giới
Đề án v1.0: SRC-T06-R02–R05/R07 (Project, Geometry, Electrical graph, Product/asset, Result); SRC-P030/P033 (API/version/review); SRC-P037–P041, SRC-T07-R02–R04 (solver và giới hạn); SRC-T13-R02, SRC-T38-R02 (Gate G0); SRC-T15 (D01–D08); SRC-T18-R02/R03, SRC-T19-R03/R04, SRC-T20-R02 (nhóm yêu cầu liên quan). Giữ nguyên ID gốc 001–340, C01–C26; ID MP02 bên dưới là điều kiện con đề xuất, không gán chức năng riêng cho ID gốc khi chưa được xác nhận. Không đánh PASS toàn bộ nhóm ID.

Phạm vi 02: schema có version, quy ước đơn vị và ID, geometry tối thiểu, catalogue logic và graph contract, validation, revision lưu/mở thật trên PostgreSQL, API và màn hình kỹ thuật tối thiểu để kiểm chứng E2E. Mô hình nguồn/tải/công tắc/đường dây chỉ ở mức dữ liệu/hành vi cấu hình; chưa giải U/I/P. Chuẩn bị đặc tả golden test cho solver sau. G0.2/G0.3 là mốc đề xuất, không thay đổi cổng gốc. P0 của đề án còn yêu cầu 10–30 model logic, solver tham chiếu, ít nhất 10 golden test được duyệt PASS và một phòng lưu/chạy thật; 02 không được tuyên bố đạt G0.

Ngoài phạm vi: solver số NumPy/SciPy (prompt riêng tiếp theo), mô phỏng nhiệt/cháy, tác động bảo vệ thật, giá, điện năng, BOM, 2D/3D editor đầy đủ, AI, GPU, IoT, Marketplace, Redis/worker, Kubernetes, microservices, tài khoản thương mại. Không tính toán giả, không hiển thị kết quả U/I/P giả, không dùng đồ thị/trạng thái dữ liệu làm chứng nhận an toàn.

### 4. Task 01 — Audit và chốt hợp đồng dữ liệu (MP02-01)
- Lưu audit gồm commit SHA, dependency hashes, trạng thái repo, versions, test baseline và bằng chứng. Chạy `py -3.13 scripts/verify_initialization.py` trên Windows hoặc lệnh tương đương đã được kiểm chứng; nếu không chạy được ghi BLOCKED/NOT_RUN. Không sửa code khi baseline chưa được xác minh.
- Tạo docs/adr/ ADR schema và docs/specs/project-schema-v1.md, docs/specs/electrical-graph-v1.md; quy định ownership của từng package, đơn vị SI/RMS, hệ tọa độ, mapping JSON/Python/TS, schema versioning, compatibility/migration, canonical serialization/hash và lỗi có mã. Trình bày rõ những quyết định không có trong đề án, đưa vào DECISIONS.md, không gọi là yêu cầu gốc.
- Phân rã MP02-01..10 theo locator nguồn, phạm vi và bằng chứng; ghi mọi thiếu dữ liệu vào KNOWN_ISSUES.md. Không tự duyệt tham số điện, catalogue hay tiêu chuẩn.

### 5. Task 02 — Project Schema (MP02-02)
- Tạo package `packages/project-schema/` thực sự import được trong Python API và Docker/CI; dùng một nguồn chuẩn (đề xuất Pydantic v2 + JSON Schema export, TS contract kiểm tra/generated) tránh hai bộ validator thủ công lệch nhau. Không thêm toolchain phức tạp. Ghi lý do nếu chọn phương án khác.
- Project: project_id, organization_id (ngữ cảnh local development rõ ràng, không giả lập auth), revision, schema_version, unit_system, timestamps UTC; building/floor/room/wall, transform, mesh_id tùy chọn, stable ID. UUID/string ID theo quy ước nhất quán; tọa độ/độ dài SI (m), điện áp V RMS, dòng A RMS, điện trở Ω, công suất W/var/VA, tần số Hz. Không trộn đơn vị; số hữu hạn, kích thước dương, tọa độ có thể âm; giới hạn payload và số phần tử có lý do.
- Schema v1 có validation trường bắt buộc, type/enum, duplicate ID, reference integrity, unknown version, unknown fields theo chính sách được ghi rõ. Không im lặng bỏ trường/giá trị. Explicit migration registry cho tương lai, từ chối version không hỗ trợ. Không tạo version giả chỉ để demo migration.
- JSON round-trip bảo toàn semantic data và stable ID. Hash canonical xác định phạm vi, sorting, encoding, numeric normalization và timestamp handling; không hash trường hash của chính nó. Test cùng snapshot cho cùng hash, thay đổi nội dung cho hash khác.

### 6. Task 03 — Device Model & Catalogue contract (MP02-03)
- Phân tách device definition/version, instance, rating, operating parameters, terminal/port, behavior/state; manufacturer/model/SKU, dimensions, datasheet/source/license/verified_status, asset reference nếu có. Phiên bản definition bất biến trong snapshot; không cập nhật model cũ làm sai revision.
- Hỗ trợ tối thiểu các loại logic phục vụ một pha: nguồn AC, tải trở, công tắc, dây/kết nối, node/junction. Có thể chuẩn bị catalogue 10 model logic đào tạo khác nhau khi có ý nghĩa và nguồn/phạm vi rõ, không tạo bản sao đếm số. Mục tiêu 10–30 model logic thuộc P0, không ép tạo SKU giả trong 02.
- Dữ liệu tổng hợp phục vụ test/đào tạo phải có nhãn synthetic/training-only và nguồn giả thiết; không giả mạo datasheet/giá/rating hãng. Thiếu tham số báo UNKNOWN; không tự điền công suất/rating/tần số. Thiết bị bảo vệ chỉ contract metadata nếu chưa có đường cong đã duyệt; không tự đặt ngưỡng tác động. Tách trạng thái OFF, OPEN, UNKNOWN và UNSUPPORTED nếu phù hợp; ghi semantics rõ.

### 7. Task 04 — Electrical Graph contract & validator (MP02-04)
- Device instances → terminals → nodes → cables/circuits; source, conductor roles L/N/PE, phase single-phase, terminal IDs, orientation/connection metadata; kiểm tra references, duplicate edges, dangling/missing terminals, incompatible roles theo quy tắc được duyệt. PE không được mặc định làm đường dòng tải. Không suy diễn N/PE nối nhau hay an toàn từ cấu trúc graph.
- Phân biệt cấu trúc JSON sai (reject) với graph hợp lệ nhưng thiếu dữ liệu/chưa thể solve (structured diagnostic). Mạch hở, tải không cấp nguồn, island, chu trình không mặc định là lỗi cấu trúc; không đánh đồng graph connected với đang có điện. Báo trường hợp nhiều nguồn/ba pha/loại không hỗ trợ theo scope; không auto-connect hoặc sửa dữ liệu người dùng ngầm.
- Kết quả validation deterministic: code, severity, path/entity ID, message, missing_inputs; sort ổn định. Tách schema/graph checker khỏi FastAPI/ORM; `packages/electrical-core/` chỉ có graph contract/helper thực sự cần thiết. Không tạo hàm solver giả hoặc trả số 0 thay UNKNOWN.

### 8. Task 05 — Persistence và revision (MP02-05)
- SQLAlchemy model và Alembic migration mới sau 0001, không sửa migration đã nghiệm thu. Chọn lưu snapshot JSONB hoặc mô hình bảng có lý do; project/revision immutable, unique constraints, revision monotonic, version/hash, created_at. Current revision pointer và optimistic locking thực hiện transaction nguyên tử, không mất cập nhật. Không sửa/xóa snapshot cũ khi PATCH.
- Test PostgreSQL thật: create, read, update, stale revision conflict, concurrent writers, round-trip sau restart/reconnect, invalid write rollback. Migration upgrade từ baseline, downgrade/upgrade chỉ trong DB test cô lập có backup; không chạy destructive rollback trên DB Owner. Không dùng SQLite để thay thế tiêu chí integration PostgreSQL.

### 9. Task 06 — FastAPI contract (MP02-06)
- Đề xuất `POST /api/v1/projects`, `GET /api/v1/projects/{id}`, `PATCH /api/v1/projects/{id}`, `POST /api/v1/projects/{id}/revisions` nếu cần; `GET /api/v1/projects/{id}/revisions/{revision}`, endpoint validation schema/graph (ghi ADR nếu khác). Cần chọn ngữ nghĩa PATCH và POST revision nhất quán, không tạo endpoint trùng hành vi. GET catalogue có thể thêm nếu phục vụ E2E thực tế.
- API typed request/response và OpenAPI; structured errors 400/422 invalid, 404 missing, 409 stale revision, 413 payload limit theo contract; correlation ID, không log raw secret/payload nhạy cảm. Validation trước commit; no silent defaults cho tham số điện.
- Auth/tenant production chưa có; chỉ local loopback dev, project ownership context rõ ràng, không tin organization_id tùy ý từ client là chứng minh quyền. Không tuyên bố multi-tenant an toàn; document giới hạn, không expose Internet. Giữ /health, /ready, /api/v1/version và proxy cũ hoạt động.

### 10. Task 07 — Frontend technical validation panel (MP02-07)
- Giữ Dashboard cũ. Thêm màn hình developer/local prototype đơn giản để tạo/mở một phòng từ schema thật, nhập hoặc chỉnh JSON/thông tin tối thiểu, save revision thật, hiển thị version/hash/diagnostics và reload; tải mẫu training-only được gắn nhãn. Không xây editor 3D hoặc giả lập trạng thái điện. Loading/error/empty/conflict rõ; retry không tạo revision trùng; không báo saved khi API thất bại. TS strict, validate contract, không dùng localStorage thay persistence PostgreSQL.
- E2E Playwright gửi API thật: tạo phòng, mở lại, sửa, save, reload, kiểm tra revision/hash/ID, lỗi dữ liệu và stale revision; test thất bại khi backend mất kết nối. Không mock kết quả tích hợp.

### 11. Task 08 — Chuẩn bị solver và golden-test plan (MP02-08)
- Tạo docs/specs/solver-reference-plan.md và tests/reference/ manifest kế hoạch. AC xác lập RMS một pha; nguồn lý tưởng/tải trở ban đầu, sau đó mở rộng theo review; quy ước phasor/dấu công suất, KCL/KVL, power balance, ground reference, topology singular, missing input, tolerance tuyệt đối gần 0 và ≤1% cho đại lượng xác lập đơn giản đã duyệt (SRC-P040). Không coi spec là solver đã chạy.
- Ít nhất 10 case đề xuất với expected data tính tay hoặc công cụ tham chiếu được ghi nguồn/phương pháp, trạng thái REVIEW_PENDING: một tải, song song, nối tiếp, nhiều nhánh, công tắc mở/đóng, mất nguồn, node cô lập, thiếu R/nguồn, graph không hỗ trợ, sụt áp trên dây có R đã cho. Có thể bổ sung conservation/sign/reference tests. Kỹ sư điện duyệt expected/tolerance; không lấy chính solver làm oracle. Không ghi PASS golden solver test trong 02. Chỉ schema/graph tests thực sự chạy được có PASS.

### 12. Task 09 — Kiểm thử và CI (MP02-09)
- Unit: schema/version/round-trip, ID/ref, invalid unit/nonfinite, device metadata/UNKNOWN, topology/diagnostic, canonical hash; property/boundary tests phù hợp. API integration: validation/error, real PostgreSQL revision conflict/transaction/migration, existing endpoint regressions. Frontend unit/TS/lint/build và E2E thật. Mọi case có test ID, fixture, expected, actual, status và evidence. Không xóa hay hạ audit level/test của 01.
- Chạy full initialization verifier trên môi trường đủ, các test mới phải được wired vào pytest/npm/CI, không chỉ nằm ngoài discovery. Kiểm tra npm audit --audit-level=low, pip-audit, secret scan, migration, smoke và browser. CI phải chạy actual remote sau Owner cho phép commit/push; báo 3 cảnh báo cũ và cảnh báo mới. Đo validation/persistence fixture với payload size, hardware, P50/P95 nếu phù hợp; không tuyên bố benchmark toàn sản phẩm.
- Logs thực tế ở docs/evidence/; summary đã loại bí mật vào docs/acceptance/. Ghi full Git SHA (và dirty diff/hash nếu chưa commit), dependency hashes, UTC, OS, commands, exit codes, totals. Không gửi raw logs/ZIP/.env lên Git. Nếu thiếu công cụ/registry, BLOCKED/NOT_RUN kèm lệnh Windows; không tạo log giả.

### 13. Task 10 — Tài liệu và bàn giao (MP02-10)
- Cập nhật AGENTS.md chỉ để phản ánh scope đã duyệt, PROJECT_STATE.md, TASKS.md, CHECKLIST.md, CHANGELOG.md, DECISIONS.md, KNOWN_ISSUES.md, HANDOVER.md, ARCHITECTURE.md, README.md, REQUIREMENTS.md, TEST_PLAN.md, DATA_SOURCES.md, SECURITY.md và ADR/schema docs theo thay đổi thực tế. Giữ nguyên lịch sử init, DOCX, 366 ID, D01–D08, E01–E10 và các gate gốc.
- Mapping MP02 → test ID → source locator → evidence, trạng thái PASS/FAIL/BLOCKED/NOT_RUN/READY. N/A chỉ có Owner duyệt và lý do; không dùng thay tiêu chí bắt buộc. Ghi các quyết định không có chỉ dẫn và tác động.

### 14. Definition of Done — Master Prompt 02
| ID | Điều kiện bắt buộc | Bằng chứng |
|---|---|---|
| MP02-01 | Baseline v0.1.0 được đối chiếu, phạm vi/ADR được ghi rõ | Git SHA, audit, ADR |
| MP02-02 | Schema version hóa, export contract, ID/units/round-trip/invalid/version tests | JSON Schema, unit test logs |
| MP02-03 | Device definition/instance/port/rating/UNKNOWN đúng contract; provenance rõ | Fixtures và unit test |
| MP02-04 | Graph validation deterministic, missing/reference/incompatible roles và unsupported cases đúng | Graph tests |
| MP02-05 | Lưu revision thật, optimistic locking, migration và rollback test trên DB cô lập | PostgreSQL integration logs |
| MP02-06 | API typed, errors và OpenAPI, không phá endpoint cũ | API tests |
| MP02-07 | Một phòng tạo/lưu/mở lại và diagnostics qua API thật; E2E thành công | Playwright logs |
| MP02-08 | Golden plan ≥10 case có nguồn/phương pháp và reviewer pending/approved trung thực; chưa tính solver PASS | Reference plan |
| MP02-09 | Full regression, unit/integration/E2E, lint/build/typecheck, audit và CI bắt buộc PASS | logs, run URL, SHA |
| MP02-10 | Tài liệu cập nhật, giới hạn/issue rõ, review và Owner nghiệm thu | docs, PR/review, acceptance |

Không chấp nhận chỉ vì code chạy demo. Không còn lỗi chặn, không mất dữ liệu hoặc lộ quyền; review các issue còn mở. Với D01–D08, ghi evidence tương ứng, không tuyên bố product release nếu thiếu QA/engineering sign-off. Các tính năng và kiểm chứng điện ngoài scope vẫn TODO; Gate G0 chỉ PASS khi schema version hóa, ≥10 golden solver tests được duyệt và PASS, một phòng lưu/chạy thật, không mock, có review phạm vi P0 gồm model logic. 02 chỉ bàn giao nền dữ liệu, chưa đủ Gate G0.

### 15. Báo cáo cuối phiên và cách làm việc
Trả về: (1) Audit workspace và baseline; (2) yêu cầu gốc/ID con; (3) file tạo/sửa/xóa và cây repo; (4) ADR + schema/API; (5) migration + rollback; (6) lệnh đã thực thi; (7) số test, kết quả và log thực tế; (8) bảng MP02-01..10; (9) test coverage/rủi ro và các giới hạn; (10) cách chạy Windows; (11) việc Owner phải duyệt; (12) HANDOVER cho prompt tiếp theo. Không tự ý chuyển sang numeric solver, UI 3D hay Gate G1a. Không tự tạo commit/push/tag.

BẮT ĐẦU MASTER PROMPT 02: audit baseline và tài liệu, sau đó triển khai từng task theo thứ tự trong phạm vi được duyệt. Nếu baseline chưa chốt, chỉ audit và báo BLOCKED, không sửa source nghiệp vụ.
