# Source transcription — v1.0

SHA-256: `dcd5c9646e2482563b1292cbf6fb16568810b29257bda997e4c552597091bfad`

Original DOCX is authoritative. Paragraph/table identifiers are generated locators, not original IDs. Layout and dynamic page fields remain in DOCX.

<a id="src-p001"></a>
**SRC-P001** — ĐỀ ÁN SẢN PHẨM  /  KẾ HOẠCH KỸ THUẬT  /  TIÊU CHÍ NGHIỆM THU

<a id="src-p002"></a>
**SRC-P002** — ELECTROHOME
CLOUD 3D

<a id="src-p003"></a>
**SRC-P003** — Nền tảng thiết kế, mô phỏng điện dân dụng, phân tích an toàn và dự toán thi công trên đám mây

<a id="src-p004"></a>
**SRC-P004** — BÁO CÁO ĐỊNH HƯỚNG TRIỂN KHAI & CHECKLIST NGHIỆM THU

<a id="src-p005"></a>
**SRC-P005** — Phiên bản 1.0  |  29/11/2026
Trạng thái: kế hoạch đề xuất, chưa triển khai và chưa có kết quả kiểm thử.

<a id="src-p006"></a>
**SRC-P006** — Phạm vi tài liệu

<a id="src-p007"></a>
**SRC-P007** — 22 phân hệ • 340 đầu mục gốc và các yêu cầu Cloud bổ sung • 18 tháng định hướng • cổng nghiệm thu theo phiên bản • checklist có bằng chứng và trạng thái.

<a id="src-p008"></a>
**SRC-P008** — Nguyên tắc: đồ họa chân thực, tính toán có thể kiểm chứng, giá có nguồn, hạ tầng tiết kiệm, không đánh đồng cảnh báo mô phỏng với chứng nhận an toàn điện.

<a id="src-p009"></a>
**SRC-P009** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p010"></a>
**SRC-P010** — 01. Tóm tắt điều hành & bản đồ tài liệu

<a id="src-p011"></a>
**SRC-P011** — ElectroHome Cloud 3D là sản phẩm SaaS cho phép người dùng tạo công trình, bố trí thiết bị, dựng mạng điện ảo, mô phỏng trạng thái, nhận cảnh báo và xuất dự toán theo giá thị trường Việt Nam. Sản phẩm đầu tiên hướng tới đào tạo và lập dự toán sơ bộ, sau đó mới mở rộng sang kỹ thuật công trình đã được thẩm định.

## SRC-T01

| Locator | Quyết định | Phương án chốt |
|---|---|---|
| SRC-T01-R02 | Khách hàng đầu tiên | Sinh viên, trường nghề, thợ điện, nhà thầu nhỏ; thử nghiệm với 5–10 người trước. |
| SRC-T01-R03 | MVP | Một nhà mẫu, 30 loại/mẫu thiết bị cơ bản, nguồn một pha, thiết kế 2D/3D, tính tải, cảnh báo đào tạo, BOM, xuất dự toán. |
| SRC-T01-R04 | Kiến trúc | Web-first, Hybrid Cloud; CPU worker cho bài toán nặng; GPU streaming là tùy chọn trả phí sau. |
| SRC-T01-R05 | Điểm khác biệt | Thiết bị có thông số, giá có nguồn, kết quả mô phỏng có thể truy vết, trải nghiệm đồ họa chân thực. |
| SRC-T01-R06 | Điều kiện bán | Nghiệm thu MVP, có khách thử nghiệm trả phí, quy trình hỗ trợ, dữ liệu có quyền sử dụng. |
| SRC-T01-R07 | Ngoài phạm vi MVP | BIM đầy đủ, thiết kế thi công được chứng nhận, mô phỏng xác suất cháy, hồ quang chuyên sâu, Marketplace, IoT thật, GPU streaming. |

<a id="src-p012"></a>
**SRC-P012** — Mục lục theo trang

## SRC-T02

| Locator | Trang | Nội dung |
|---|---|---|
| SRC-T02-R02 | 3–5 | Phạm vi, luồng nghiệp vụ, kiến trúc và dữ liệu |
| SRC-T02-R03 | 6–9 | Mô phỏng điện, đồ họa, Cloud, thị trường và dự toán |
| SRC-T02-R04 | 10–13 | Bảo mật, phát triển, ngân sách, tiêu chí chất lượng |
| SRC-T02-R05 | 14–24 | Checklist nghiệm thu 22 phân hệ, ánh xạ đầu mục 001–340 |
| SRC-T02-R06 | 25–27 | Cổng phát hành, kiểm thử E2E, hồ sơ nghiệm thu và nguồn tham khảo |

<a id="src-p013"></a>
**SRC-P013** — Các ngưỡng số liệu trong tài liệu là mục tiêu kiểm thử đề xuất. Chỉ được công bố là kết quả thực tế sau khi có báo cáo benchmark và biên bản xác nhận.

<a id="src-p014"></a>
**SRC-P014** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p015"></a>
**SRC-P015** — 02. Phạm vi và yêu cầu nghiệp vụ

<a id="src-p016"></a>
**SRC-P016** — Luồng nghiệp vụ chuẩn

<a id="src-p017"></a>
**SRC-P017** — Tạo công trình → Thiết kế mặt bằng → Chọn SKU/thiết bị → Bố trí và tạo kết nối → Kiểm tra mô hình → Chạy mô phỏng → Xem cảnh báo → Bóc tách vật tư → Chọn bảng giá → Xuất dự toán → Lưu phiên bản.

## SRC-T03

| Locator | Vai trò | Quyền và kết quả cần có |
|---|---|---|
| SRC-T03-R02 | Người học | Thực hành trong môi trường ảo, xem giải thích, nộp bài và nhận điểm. |
| SRC-T03-R03 | Thợ điện / nhà thầu | Thiết kế sơ bộ, kiểm tra dữ liệu, xuất BOM và báo giá theo dự án. |
| SRC-T03-R04 | Kỹ sư thẩm định | Duyệt đặc tính, bộ quy tắc, bộ test; xem giới hạn mô hình và nguồn dữ liệu. |
| SRC-T03-R05 | Nhà cung cấp | Cập nhật SKU, catalogue, giá, đơn vị, thuế và tồn kho theo quyền. |
| SRC-T03-R06 | Quản trị viên | Duyệt dữ liệu, quản lý tài khoản, phân quyền, chi phí và nhật ký. |
| SRC-T03-R07 | Chủ nhà | Xem mô hình, ngân sách, bản báo giá và các lưu ý; không sử dụng mô phỏng thay nghiệm thu. |

<a id="src-p018"></a>
**SRC-P018** — Các phiên bản sản phẩm

## SRC-T04

| Locator | Phiên bản | Phạm vi | Không đưa vào |
|---|---|---|---|
| SRC-T04-R02 | P0 / Prototype | Mạch ảo và một phòng, kiểm chứng solver. | Giá thật tự động, thanh toán. |
| SRC-T04-R03 | P1 / MVP | Một nhà, 30 mẫu thiết bị, BOM, nhập bảng giá, cảnh báo giới hạn. | 3 pha, GPU, IoT thật. |
| SRC-T04-R04 | P2 / Beta | 100 SKU có nguồn, 5 nhà mẫu, cloud worker, đào tạo thử nghiệm. | Chứng nhận thiết kế thi công. |
| SRC-T04-R05 | P3 / v1.0 | Tài khoản trả phí, 300 SKU, 10 nhà mẫu, báo cáo và giám sát. | Tính năng nâng cao chưa được thẩm định. |
| SRC-T04-R06 | P4 / Expansion | GPU tùy chọn, AI, Solar, IoT, Marketplace, 2.000 SKU mục tiêu. | Chỉ mở module khi qua cổng riêng. |

<a id="src-p019"></a>
**SRC-P019** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p020"></a>
**SRC-P020** — 03. Kiến trúc hệ thống và luồng xử lý

<a id="src-p021"></a>
**SRC-P021** — MVP dùng modular monolith: một API FastAPI, PostgreSQL, một worker khi cần, web React/Three.js và object storage. Không triển khai Kubernetes hay hai engine đồ họa trước khi chứng minh nhu cầu.

## SRC-T05

| Locator | Lớp | Công nghệ / nhiệm vụ |
|---|---|---|
| SRC-T05-R02 | Client | React + TypeScript + Vite, Konva cho 2D, Three.js/R3F cho 3D; Web Worker/WASM khi cần. |
| SRC-T05-R03 | API | FastAPI, REST; WebSocket/SSE cho tiến độ; kiểm tra quyền tại từng tài nguyên. |
| SRC-T05-R04 | Compute | Python/NumPy/SciPy cho solver tham chiếu; chuyển lõi đã kiểm chứng sang C++/WASM nếu benchmark cần. |
| SRC-T05-R05 | Worker | Celery + Redis hoặc RabbitMQ; task có idempotency key, timeout, retry hữu hạn và hủy tác vụ. |
| SRC-T05-R06 | Data | PostgreSQL; object storage R2/S3 tương thích; URL có quyền, CDN cho asset được phép công khai. |
| SRC-T05-R07 | GPU tùy chọn | Unreal Engine + Pixel Streaming/WebRTC; signaling, TURN khi cần; cấp phát theo phiên độc lập. |
| SRC-T05-R08 | Vận hành | Docker Compose, CI/CD, metrics, logs, backup; scale ngang và Kubernetes ở giai đoạn mở rộng. |

<a id="src-p022"></a>
**SRC-P022** — Luồng dữ liệu bắt buộc

<a id="src-p023"></a>
**SRC-P023** — • Client gửi project revision + simulation config → API kiểm tra schema/quyền → tạo job → worker nhận snapshot bất biến → lưu kết quả kèm model version → client nhận tiến độ và kết quả.

<a id="src-p024"></a>
**SRC-P024** — • Render client lấy trạng thái tính toán đã chuẩn hóa; FPS không được ảnh hưởng bước tính vật lý. Cloud GPU chỉ nhận snapshot và thao tác được cấp quyền.

<a id="src-p025"></a>
**SRC-P025** — • Mọi bản dự toán sử dụng BOM từ cùng revision, price snapshot bất biến; cập nhật giá mới tạo phiên bản mới, không sửa báo giá cũ.

<a id="src-p026"></a>
**SRC-P026** — • Khi cloud lỗi: lưu bản nháp local, hiển thị trạng thái offline/queued, không hiển thị kết quả cũ như kết quả mới.

<a id="src-p027"></a>
**SRC-P027** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p028"></a>
**SRC-P028** — 04. Mô hình dữ liệu, API và quản lý mã nguồn

## SRC-T06

| Locator | Nhóm dữ liệu | Trường / quy tắc chính |
|---|---|---|
| SRC-T06-R02 | Project | project_id, organization_id, revision, schema_version, unit_system, timestamps; optimistic locking. |
| SRC-T06-R03 | Geometry | building, floor, room, wall, transform, mesh_id; đơn vị SI; ID ổn định giữa 2D và 3D. |
| SRC-T06-R04 | Electrical graph | device_instance, terminal, node, cable, circuit, phase, source, protection; liên kết port rõ ràng. |
| SRC-T06-R05 | Product & asset | SKU, manufacturer, model, dimensions, rating, datasheet, asset_hash, license, verified_status. |
| SRC-T06-R06 | Price | SKU, supplier, region, unit, currency, tax_included, valid_at, source, stock_status. |
| SRC-T06-R07 | Result | job_id, revision_id, solver_version, scenario, assumptions, warnings, error, result_hash. |
| SRC-T06-R08 | Estimate | BOM revision, price_snapshot, rounding, tax, labor, contingency, totals, missing_items. |
| SRC-T06-R09 | Cloud & auth | tenant, role, session, quota, usage_events, invoice, audit, retention. |

<a id="src-p029"></a>
**SRC-P029** — API tối thiểu

<a id="src-p030"></a>
**SRC-P030** — POST /projects; GET/PATCH /projects/{id}; POST /projects/{id}/revisions; GET /products; POST /simulations; GET /simulations/{id}; POST /simulations/{id}/cancel; POST /estimates; GET /estimates/{id}/export; POST /prices/import. Mọi endpoint ghi dữ liệu kiểm tra schema, quyền, revision và lỗi có mã.

<a id="src-p031"></a>
**SRC-P031** — Cấu trúc repository

<a id="src-p032"></a>
**SRC-P032** — apps/web • services/api • services/worker • packages/project-schema • packages/electrical-core • packages/thermal-core • packages/device-sdk • packages/cost-engine • assets/manifests • infra/compose • tests/{unit,integration,reference,e2e,performance} • docs/adr.

<a id="src-p033"></a>
**SRC-P033** — Branch chính được bảo vệ; mỗi thay đổi có issue, PR, test CI và review. Không commit secret, file build, database thật, asset không có giấy phép. Version schema và solver được ghi vào từng kết quả.

<a id="src-p034"></a>
**SRC-P034** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p035"></a>
**SRC-P035** — 05. Thiết kế bộ máy mô phỏng điện – nhiệt

<a id="src-p036"></a>
**SRC-P036** — Chiến lược triển khai

<a id="src-p037"></a>
**SRC-P037** — Bắt đầu bằng solver AC xác lập RMS một pha, mô hình nguồn và tải đơn giản, mạng điện dạng graph. DC hoặc ba pha, chuyển tiếp, sóng hài và mô hình chi tiết sẽ chỉ được bổ sung khi có bộ test tham chiếu. Không dùng animation thay cho kết quả solver.

## SRC-T07

| Locator | Bộ máy | Phạm vi và kiểm chứng |
|---|---|---|
| SRC-T07-R02 | Electrical | Giải mạng điện theo giả thiết được công bố; kiểm tra cân bằng nút, điện áp, dòng, công suất và trạng thái hở mạch. |
| SRC-T07-R03 | Device model | Tách rating, tải danh định và hành vi; không tự suy diễn tham số chưa có. Khi thiếu dữ liệu, báo UNKNOWN. |
| SRC-T07-R04 | Protection | Đặc tính thiết bị bảo vệ từ tài liệu nhà sản xuất đã duyệt; kiểm tra tác động bằng dữ liệu tham chiếu, không dùng ngưỡng tùy tiện. |
| SRC-T07-R05 | Thermal | Mô hình nhiệt tập trung có điều kiện môi trường, tham số vật liệu và giới hạn; mô hình chi tiết cần dữ liệu thực nghiệm. |
| SRC-T07-R06 | Fault & Safety | Kịch bản ảo do chuyên gia duyệt; kết quả là cảnh báo điều kiện, không dự đoán tỷ lệ cháy nổ hoặc bảo đảm an toàn. |
| SRC-T07-R07 | Energy | Tích phân công suất theo thời gian; biểu giá có phiên bản, vùng áp dụng, thuế; so sánh bằng cùng kịch bản. |

<a id="src-p038"></a>
**SRC-P038** — Chuẩn kiểm chứng kỹ thuật

<a id="src-p039"></a>
**SRC-P039** — • Bộ test vàng: mạch tải đơn giản, mạch nhiều nhánh, hở mạch, đổi trạng thái, mất dữ liệu. So sánh với tính tay và công cụ tham chiếu như ngspice trong phạm vi tương thích [1].

<a id="src-p040"></a>
**SRC-P040** — • Mục tiêu sai lệch đại lượng xác lập ≤1% với bộ test đơn giản đã duyệt (hoặc ngưỡng tuyệt đối cho giá trị gần 0); kịch bản khác dùng dung sai do kỹ sư phê duyệt.

<a id="src-p041"></a>
**SRC-P041** — • Mỗi quy tắc an toàn phải có nguồn, phiên bản, phạm vi, test đúng/sai/thiếu dữ liệu và người duyệt. Đối chiếu QCVN 12:2014/BXD, các phần TCVN 7447 phù hợp và văn bản hiện hành [2].

<a id="src-p042"></a>
**SRC-P042** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p043"></a>
**SRC-P043** — 06. Đồ họa chân thực và ngân sách hiệu năng

<a id="src-p044"></a>
**SRC-P044** — Đồ họa Web sử dụng PBR, ánh sáng bake, shadow có giới hạn, HDRI, LOD và texture nén. Thiết bị dùng model chung cho các SKU tương tự, cổng điện và thuộc tính kỹ thuật tách riêng khỏi hình học.

## SRC-T08

| Locator | Chỉ tiêu | Mục tiêu MVP / cách đo |
|---|---|---|
| SRC-T08-R02 | Thiết bị tham chiếu | Laptop Windows 11, i5/Ryzen 5, RAM 8 GB, GPU tích hợp WebGL2; High: RAM 16 GB, RTX 3060 hoặc tương đương. |
| SRC-T08-R03 | Cảnh chuẩn | Nhà 100 m², 30 mẫu thiết bị, 50 instance, 4–6 phòng; camera path 60 giây. |
| SRC-T08-R04 | FPS Low/High | P95 frame time ≤33,3 ms (30 FPS) trên máy phổ thông; ≤16,7 ms (60 FPS) trên máy High. |
| SRC-T08-R05 | Mở giao diện | P75 ≤3 giây trên mạng 50 Mbps; đo cold cache, ghi browser và phần cứng. |
| SRC-T08-R06 | Cảnh tương tác | P75 ≤10 giây ở chế độ Low trên mạng 50 Mbps; tải phần còn lại bất đồng bộ. |
| SRC-T08-R07 | RAM | Working set trình duyệt cho cảnh chuẩn ≤2 GB mục tiêu; ghi peak RAM/VRAM và không tăng bất thường sau 10 lượt mở/đóng. |
| SRC-T08-R08 | Thao tác | P95 phản hồi UI cục bộ ≤100 ms; solver tách worker, kết quả hiển thị bất đồng bộ. |
| SRC-T08-R09 | Asset | GLB, Meshopt/Draco, KTX2 [3]; LOD, instancing, frustum culling; kiểm tra sai tỷ lệ, port, material, license. |

<a id="src-p045"></a>
**SRC-P045** — Ngân sách dung lượng mục tiêu

<a id="src-p046"></a>
**SRC-P046** — Trang chủ 1–3 MB; ứng dụng lõi 20–50 MB; một cảnh Low/Medium 40–100 MB truyền tải tùy cache; thư viện dài hạn khoảng 17–44 GB (500 model riêng, 2.000 SKU, 100 nhà mẫu). Desktop chỉ đóng gói lõi, tải asset theo yêu cầu. Chưa tính engine Unreal, bản sao, backup và dữ liệu khách hàng.

<a id="src-p047"></a>
**SRC-P047** — Không đánh đổi tính đúng kỹ thuật để tăng FPS. Tự động giảm LOD, độ phân giải hoặc hiệu ứng; người dùng có quyền khóa chất lượng.

<a id="src-p048"></a>
**SRC-P048** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p049"></a>
**SRC-P049** — 07. Cloud Computing và tối ưu chi phí

## SRC-T09

| Locator | Chế độ | Thiết kế |
|---|---|---|
| SRC-T09-R02 | Local | Dựng 3D và mô phỏng cơ bản tại client; lưu cache; không gọi GPU cloud. |
| SRC-T09-R03 | Hybrid (mặc định) | Client render; tác vụ nặng qua API/worker. Giá, dự án, báo cáo và tài nguyên trên Cloud. |
| SRC-T09-R04 | Cloud Ultra (sau MVP) | Unreal Pixel Streaming [4], session riêng, giới hạn thời gian, xác nhận chi phí trước khi bắt đầu; có fallback về local. |
| SRC-T09-R05 | Scaling | Scale worker theo độ dài queue, CPU/RAM, thời gian chờ; scale GPU theo số phiên, giới hạn ngân sách và quota. |
| SRC-T09-R06 | Storage/CDN | Asset có hash và immutable cache; R2 không tính egress trực tiếp theo tài liệu [5], vẫn có phí lưu trữ và request. |

<a id="src-p050"></a>
**SRC-P050** — Chỉ tiêu vận hành thử nghiệm

<a id="src-p051"></a>
**SRC-P051** — • Load test 50 người đồng thời trong 30 phút: API đọc P95 ≤500 ms, ghi P95 ≤800 ms (không bao gồm solver); tỷ lệ lỗi 5xx <1%; ghi rõ endpoint mix và hạ tầng.

<a id="src-p052"></a>
**SRC-P052** — • Tác vụ tính toán nhẹ: P95 ≤2 giây trên cảnh chuẩn; tác vụ nặng trả job ID, có progress/cancel/timeout, không khóa giao diện.

<a id="src-p053"></a>
**SRC-P053** — • Cloud GPU: mục tiêu 1080p/30 FPS, P95 độ trễ input-to-display ≤150 ms ở mạng thử nghiệm 50 Mbps; thử kết nối lại, mất mạng, cô lập phiên và giải phóng GPU.

<a id="src-p054"></a>
**SRC-P054** — • Cảnh báo ngân sách 70/90/100%; hard cap không cấp phiên mới khi vượt hạn mức; không tự bật chế độ phát sinh phí.

<a id="src-p055"></a>
**SRC-P055** — Chi phí theo phiên (giả định lập ngân sách)

<a id="src-p056"></a>
**SRC-P056** — C_GPU = số giờ người dùng / (số phiên độc lập đã benchmark × hệ số sử dụng) × đơn giá GPU/giờ. Ví dụ 100 người × 5 giờ, 1 phiên/GPU, hiệu suất 75%, giá giả định 19.000đ/giờ: khoảng 12,67 triệu đồng/tháng riêng GPU. Cần cộng lưu trữ, mạng, thuế, phiên nhàn rỗi, dịch vụ phụ trợ. Không coi đây là báo giá nhà cung cấp hiện hành.

<a id="src-p057"></a>
**SRC-P057** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p058"></a>
**SRC-P058** — 08. Giá thị trường, BOM và dự toán

<a id="src-p059"></a>
**SRC-P059** — Nguồn dữ liệu ưu tiên: hợp tác 3–5 nhà cung cấp, file Excel được phép dùng, API chính hãng, catalogue có quyền sử dụng. Không thu thập trái điều khoản hoặc đưa giá ước tính vào hệ thống như giá đã xác minh.

## SRC-T10

| Locator | Bước | Tiêu chí xử lý |
|---|---|---|
| SRC-T10-R02 | Chuẩn hóa | SKU chính xác, đơn vị m/cuộn/cái, quy đổi, kích thước, mã hàng, thuế, khu vực, thời hạn. |
| SRC-T10-R03 | Kiểm duyệt | Dữ liệu sai hoặc trùng bị tách ra; giá thiếu nguồn hoặc quá hạn được gắn cờ; không mặc định bằng 0. |
| SRC-T10-R04 | Bóc tách | Từ thiết bị instance, chiều dài tuyến và quy tắc phụ kiện được khai báo; không suy ra lượng dây chỉ từ diện tích. |
| SRC-T10-R05 | Dự toán | Chi phí vật tư = tổng số lượng × giá; nhân công theo hạng mục hoặc m²; vận chuyển, thuế, dự phòng tách dòng. |
| SRC-T10-R06 | Snapshot | Ghi revision công trình, nguồn và ngày giá, chính sách làm tròn; đổi giá tạo dự toán mới. |
| SRC-T10-R07 | Xuất hồ sơ | Excel/PDF có định dạng dễ đọc, tổng khớp với API, ghi thiếu dữ liệu, giả định và phạm vi không bao gồm. |

<a id="src-p060"></a>
**SRC-P060** — Ví dụ minh họa 100 m² – không phải báo giá thị trường hiện hành

## SRC-T11

| Locator | Khoản mục | Giá trị giả định (đ) |
|---|---|---|
| SRC-T11-R02 | Vật tư | 21.990.000 |
| SRC-T11-R03 | Nhân công | 12.000.000 |
| SRC-T11-R04 | Dự phòng 5% trên 33.990.000 | 1.699.500 |
| SRC-T11-R05 | Tổng (chưa cộng thuế chưa nằm trong đơn giá) | 35.689.500 |

<a id="src-p061"></a>
**SRC-P061** — Nghiệm thu: tối thiểu 3 BOM mẫu có tính tay đối chứng; 100% dòng có số lượng/đơn vị/nguồn giá hoặc cờ thiếu; tổng khớp đến 1 đồng theo chính sách làm tròn. Hệ thống không được tự chọn vật tư rẻ hơn khi không đáp ứng tiêu chí kỹ thuật đã xác minh.

<a id="src-p062"></a>
**SRC-P062** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p063"></a>
**SRC-P063** — 09. Bảo mật, pháp lý và kiểm định

## SRC-T12

| Locator | Nhóm | Yêu cầu bắt buộc |
|---|---|---|
| SRC-T12-R02 | Xác thực | Mật khẩu băm an toàn hoặc provider; HTTPS; giới hạn đăng nhập; MFA cho admin; token hết hạn. |
| SRC-T12-R03 | Cách ly dữ liệu | Kiểm tra quyền theo tenant và project ở backend; kiểm thử truy cập ID của tenant khác, file riêng tư và job khác. |
| SRC-T12-R04 | Tải tệp | Giới hạn dung lượng, MIME và schema; chống path traversal, tải file độc hại; không chạy nội dung upload. |
| SRC-T12-R05 | Secrets | Lưu trong secret manager/env, không Git; rotation, quyền tối thiểu; log không chứa token hoặc dữ liệu nhạy cảm. |
| SRC-T12-R06 | Thanh toán | Webhook có xác minh chữ ký, chống replay, idempotency; đối soát, hoàn tiền và điều kiện sử dụng rõ ràng. |
| SRC-T12-R07 | Sao lưu | Backup database hằng ngày, object versioning phù hợp; thử restore; RPO ≤24h, RTO ≤4h mục tiêu MVP. |
| SRC-T12-R08 | Kỹ thuật điện | Dữ liệu đã duyệt, quy tắc có nguồn, ghi phạm vi; không xuất chứng chỉ hoặc cam kết an toàn công trình. |
| SRC-T12-R09 | Bản quyền | Danh mục license asset, code, datasheet, ảnh, tên thương hiệu; rà soát quyền thương mại và engine trước phát hành. |
| SRC-T12-R10 | Dữ liệu cá nhân | Chính sách riêng tư, tối thiểu hóa dữ liệu, xóa/xuất dữ liệu theo quyền và quy định áp dụng; đánh giá pháp lý trước bán. |

<a id="src-p064"></a>
**SRC-P064** — Nguyên tắc chặn phát hành

<a id="src-p065"></a>
**SRC-P065** — Chặn ngay khi phát hiện lỗi sai kết quả kỹ thuật trọng yếu, lỗi phân quyền, mất dữ liệu, giá hoặc tổng tiền sai, thiếu quyền tài nguyên, hoặc Cloud có thể tự phát sinh phí ngoài giới hạn. Các chức năng chưa được xác minh phải tắt bằng feature flag và gắn nhãn thử nghiệm.

<a id="src-p066"></a>
**SRC-P066** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p067"></a>
**SRC-P067** — 10. Kế hoạch phát triển 18 tháng và nhân lực

## SRC-T13

| Locator | Giai đoạn | Sản phẩm bàn giao | Cổng nghiệm thu |
|---|---|---|---|
| SRC-T13-R02 | T1–2 / P0 | Schema, solver tham chiếu, 10–30 model logic, prototype 1 phòng. | G0: test vàng, review phạm vi. |
| SRC-T13-R03 | T3–4 / P1 | Nhà 3D, 2D editor, kéo thả, mạng điện, mô phỏng. | G1a: luồng thiết kế–chạy. |
| SRC-T13-R04 | T5–6 / P1 | Cảnh báo đào tạo, mô hình nhiệt giới hạn, test chuyên môn. | G1b: giới hạn mô hình rõ. |
| SRC-T13-R05 | T7–8 / P1 | BOM, import giá, dự toán, xuất báo cáo. | G1: MVP E2E đầy đủ. |
| SRC-T13-R06 | T9–10 / P2 | Worker, cache, object storage, pilot, 100 SKU và 5 nhà mẫu. | G2: tải, backup, UAT. |
| SRC-T13-R07 | T11–12 / P3 | Tài khoản, thanh toán, 300 SKU, 10 nhà mẫu, hỗ trợ. | G3: phát hành thương mại giới hạn. |
| SRC-T13-R08 | T13–14 / P4 | Cloud GPU thử nghiệm, streaming, quota. | G4a: chi phí, latency, cô lập. |
| SRC-T13-R09 | T15–16 / P4 | AI, phòng thực hành, quản lý lớp. | G4b: nội dung/AI đã duyệt. |
| SRC-T13-R10 | T17–18 / P4 | Pilot Solar, IoT, Marketplace. | G4c: từng module qua cổng riêng. |

<a id="src-p068"></a>
**SRC-P068** — Nhân lực và nhịp làm việc

<a id="src-p069"></a>
**SRC-P069** — Bạn phụ trách kiến trúc, web/backend, Cloud và quản lý sản phẩm; kỹ sư điện duyệt mô hình/quy tắc; 3D artist xây asset; QA kiểm thử độc lập; phụ trách kinh doanh lấy nguồn giá và khách thử nghiệm. Sprint 2 tuần: lập kế hoạch, phát triển, demo, review kết quả, cập nhật backlog và rủi ro.

<a id="src-p070"></a>
**SRC-P070** — 18 tháng là định hướng cho bản giới hạn, không phải cam kết hoàn thành 340+ tính năng. Khi làm một mình, ưu tiên một luồng E2E có thể bán; chỉ nâng phạm vi khi có nhân lực và dữ liệu.

<a id="src-p071"></a>
**SRC-P071** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p072"></a>
**SRC-P072** — 11. Ngân sách, doanh thu và kiểm chứng thị trường

## SRC-T14

| Locator | Hạng mục | Ngân sách giả định |
|---|---|---|
| SRC-T14-R02 | Prototype tự làm | 1–5 triệu; giới hạn asset miễn phí hợp lệ, VPS nhỏ. |
| SRC-T14-R03 | Beta | 15–60 triệu; đồ họa, chuyên môn, kiểm thử và marketing; chưa đủ lương đội ngũ. |
| SRC-T14-R04 | Thương mại nhỏ | 50–200 triệu; cần tách dự toán nhân sự, kiểm định, pháp lý. |
| SRC-T14-R05 | Hạ tầng Hybrid ban đầu | 0,3–1,3 triệu/tháng; chưa gồm GPU/AI, vượt quota và thuế. |
| SRC-T14-R06 | GPU | Thuê theo giờ có quota, chi phí thực đo trước khi niêm yết. |
| SRC-T14-R07 | Giá thuê bao thử nghiệm | Student 79k; Technician 149k; Pro 299k; Business 999k/tháng; GPU 49k/giờ chỉ là giả thuyết. |

<a id="src-p073"></a>
**SRC-P073** — Kế hoạch xác thực nhu cầu

<a id="src-p074"></a>
**SRC-P074** — • Phỏng vấn ít nhất 10 người thuộc nhóm mục tiêu, thu thập 5 quy trình thiết kế/báo giá thực tế đã ẩn thông tin; xác định 3 vấn đề lặp lại.

<a id="src-p075"></a>
**SRC-P075** — • Mời tối thiểu 5 người làm trọn luồng MVP; ghi thời gian, tỷ lệ hoàn thành, lỗi và mức sẵn sàng trả phí. Mục tiêu ≥4/5 hoàn thành tác vụ không cần người hỗ trợ.

<a id="src-p076"></a>
**SRC-P076** — • Thử bán ít nhất 3 gói/đơn hàng pilot thực sự; không dùng lượt đăng ký miễn phí làm bằng chứng doanh thu.

<a id="src-p077"></a>
**SRC-P077** — • Theo dõi conversion, retention, chi phí hỗ trợ, CAC, ARPU, gross margin; với Cloud GPU đo cost/session và lợi nhuận gộp mỗi giờ trước khi mở bán.

<a id="src-p078"></a>
**SRC-P078** — Điều kiện tiếp tục đầu tư

<a id="src-p079"></a>
**SRC-P079** — Chỉ mở rộng asset và GPU khi có nhu cầu được xác thực, số liệu sử dụng, dự toán chi phí được duyệt và không có lỗi chặn phát hành. Nếu khách chỉ cần dự toán, tập trung BOM và báo giá trước; nếu họ cần đào tạo, ưu tiên lab và bài tập.

<a id="src-p080"></a>
**SRC-P080** — KẾ HOẠCH TRIỂN KHAI

<a id="src-p081"></a>
**SRC-P081** — 12. Quy tắc Definition of Done (DoD)

<a id="src-p082"></a>
**SRC-P082** — Không tính hoàn thành vì đã viết code, có giao diện hoặc chạy demo. Một đầu mục chỉ được đánh dấu PASS khi tất cả tiêu chí sau đạt và có bằng chứng gắn với phiên bản build.

## SRC-T15

| Locator | ID | Điều kiện hoàn thành | Bằng chứng |
|---|---|---|---|
| SRC-T15-R02 | D01 | Yêu cầu và phạm vi được ghi rõ, có acceptance criteria và trường hợp lỗi. | Issue/PR, tài liệu yêu cầu |
| SRC-T15-R03 | D02 | Chức năng hoạt động từ giao diện/API thật, không dùng mock làm kết quả sản xuất. | Video hoặc log E2E |
| SRC-T15-R04 | D03 | Unit, integration và test hồi quy liên quan PASS; test dữ liệu thiếu/sai. | CI report, test ID |
| SRC-T15-R05 | D04 | Kết quả kỹ thuật, tiền và dữ liệu đối chiếu với nguồn tham chiếu; không vượt phạm vi xác minh. | Golden tests, review chuyên môn |
| SRC-T15-R06 | D05 | Đạt mục tiêu hiệu năng tương ứng; không lỗi nghiêm trọng, mất dữ liệu hay lộ quyền. | Benchmark, security test |
| SRC-T15-R07 | D06 | Có thông báo lỗi, trạng thái loading/empty/offline; truy cập và thao tác cơ bản hợp lý. | UAT checklist |
| SRC-T15-R08 | D07 | Tài liệu sử dụng, API/schema, license, migration và rollback được cập nhật. | README, ADR, migration log |
| SRC-T15-R09 | D08 | Code review, version/tag, người nghiệm thu ký xác nhận; release note ghi giới hạn. | PR, tag, biên bản |

<a id="src-p083"></a>
**SRC-P083** — Trạng thái checklist

<a id="src-p084"></a>
**SRC-P084** — TODO: chưa thực hiện; DOING: đang làm; BLOCKED: có trở ngại; READY: chờ kiểm thử; PASS: đủ DoD và bằng chứng; FAIL: kiểm thử không đạt; N/A: không áp dụng có phê duyệt và lý do. READY không phải PASS. N/A không dùng để bỏ qua yêu cầu bắt buộc.

<a id="src-p085"></a>
**SRC-P085** — Tiến độ phiên bản = số đầu mục PASS / số đầu mục bắt buộc đã chốt × 100%. Đầu mục có nhiều test chỉ PASS nếu mọi test bắt buộc đều PASS. Các bảng dưới đây dùng nhóm ID để nghiệm thu theo cụm; tất cả đầu mục trong nhóm phải được đối chiếu riêng trước khi đánh PASS.

<a id="src-p086"></a>
**SRC-P086** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p087"></a>
**SRC-P087** — 13. Checklist phân hệ 01–02

<a id="src-p088"></a>
**SRC-P088** — 01. Home Designer  |  001–015  |  P1/P2

## SRC-T16

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T16-R02 | 001–005 | Tạo, sửa, lưu nhà/phòng/tầng; 2D→3D; kích thước không âm, đơn vị nhất quán. | Test 1 nhà, 2 tầng; sai số kích thước theo schema. | TODO |
| SRC-T16-R03 | 006–010 | Tường/sàn/trần, cửa, nội thất, nhà mẫu và vật liệu hiển thị đúng, không mất dữ liệu. | Ảnh 2D/3D + round-trip. | TODO |
| SRC-T16-R04 | 011–015 | Nhập mặt bằng có kiểm tra định dạng; đo, sao chép, lưu mẫu; hỗ trợ loại công trình công bố. | File mẫu hợp lệ/lỗi, test sao chép. | TODO |

<a id="src-p089"></a>
**SRC-P089** — 02. Photorealistic 3D  |  016–035  |  P1/P4

## SRC-T17

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T17-R02 | 016–021 | Dựng hình thiết bị, PBR, ánh sáng, bóng và phản chiếu; ngày/đêm đúng cấu hình. | Ảnh đối chiếu asset; review artist. | TODO |
| SRC-T17-R03 | 022–028 | Camera, di chuyển, zoom, xuyên tường, mặt cắt, tháo rời; không xuyên sai geometry. | Video camera path, test thao tác. | TODO |
| SRC-T17-R04 | 029–032 | Sơ đồ, heatmap, hiệu ứng và âm thanh khớp trạng thái solver; thiếu dữ liệu có nhãn. | Test đồng bộ UI–result. | TODO |
| SRC-T17-R05 | 033–035 | Low/Medium/High/Ultra, ảnh và video xuất đúng; không khóa giao diện. | Benchmark mục 06; file xuất. | TODO |

<a id="src-p090"></a>
**SRC-P090** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p091"></a>
**SRC-P091** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p092"></a>
**SRC-P092** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p093"></a>
**SRC-P093** — 14. Checklist phân hệ 03–04

<a id="src-p094"></a>
**SRC-P094** — 03. Device Library  |  036–062  |  P1/P4

## SRC-T18

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T18-R02 | 036–040 | Nguồn, bảo vệ, cầu chì, dây/cáp, ống có SKU, rating, port, đơn vị và nguồn. | Duyệt catalogue và schema. | TODO |
| SRC-T18-R03 | 041–049 | Công tắc, ổ cắm, đèn và gia dụng có kích thước, model tải, thông số/giới hạn. | 10 mẫu đối chiếu datasheet. | TODO |
| SRC-T18-R04 | 050–056 | Động cơ, tủ, đo lường, tiếp địa, Solar, lưu trữ, dự phòng có hành vi đã duyệt. | Test từng nhóm khi mở bán. | TODO |
| SRC-T18-R05 | 057–062 | Smart Home, cảm biến, điều khiển, sạc, phụ kiện, mẫu tùy chỉnh; validate dữ liệu. | Test CRUD/port; dữ liệu chưa duyệt có nhãn. | TODO |

<a id="src-p095"></a>
**SRC-P095** — 04. Electrical Designer  |  063–085  |  P1/P3

## SRC-T19

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T19-R02 | 063–070 | Kéo thả, tọa độ, sơ đồ nguyên lý/đơn tuyến/đấu nối; tuyến dây và chiều dài nhất quán. | 3 dự án fixture; đối chiếu đo hình học. | TODO |
| SRC-T19-R03 | 071–079 | Vai trò dây, vật liệu/tiết diện, tủ, nhánh, nguồn một/ba pha, tiếp địa đúng schema. | Test graph, kiểm tra thiếu thông số. | TODO |
| SRC-T19-R04 | 080–085 | Chiếu sáng, ổ cắm, dự phòng, kết nối hợp lệ/thiếu; đồng bộ 2D–3D không sai ID. | Round-trip; test nối/hủy nối/undo. | TODO |

<a id="src-p096"></a>
**SRC-P096** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p097"></a>
**SRC-P097** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p098"></a>
**SRC-P098** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p099"></a>
**SRC-P099** — 15. Checklist phân hệ 05–06

<a id="src-p100"></a>
**SRC-P100** — 05. Electrical Engine  |  086–110  |  P0/P4

## SRC-T20

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T20-R02 | 086–095 | AC/DC theo phạm vi, U/I/P/Q/S/PF, tổng tải và đồng thời; không dùng giả thiết ẩn. | Golden test, dung sai mục 05. | TODO |
| SRC-T20-R03 | 096–104 | Điện trở, sụt áp, tổn hao, dòng khởi động, tải thời gian, mất nguồn, ba pha, sóng hài. | Test tham chiếu riêng từng tính năng; tắt phần chưa duyệt. | TODO |
| SRC-T20-R04 | 105–110 | Dung lượng nguồn, kiểm tra dây/bảo vệ, monitor và lịch sử; lưu phiên bản kết quả. | Review kỹ sư, replay có hash. | TODO |

<a id="src-p101"></a>
**SRC-P101** — 06. Device Controller  |  111–125  |  P1/P2

## SRC-T21

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T21-R02 | 111–114 | Bật/tắt công tắc, đèn, bảo vệ và cắm/rút ảo; sự kiện ảnh hưởng graph đúng. | E2E và log trạng thái. | TODO |
| SRC-T21-R03 | 115–119 | Điều hòa, quạt, bếp, bơm, dimmer theo model thiết bị; giá trị ngoài dải bị từ chối. | Test biên, test mỗi nhóm. | TODO |
| SRC-T21-R04 | 120–125 | Lịch, nhiều thiết bị, standby, chu trình, pause/resume, tăng tốc thời gian; không lệch solver. | Replay với seed/config cố định. | TODO |

<a id="src-p102"></a>
**SRC-P102** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p103"></a>
**SRC-P103** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p104"></a>
**SRC-P104** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p105"></a>
**SRC-P105** — 16. Checklist phân hệ 07–08

<a id="src-p106"></a>
**SRC-P106** — 07. Safety Engine  |  126–150  |  P1/P4

## SRC-T22

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T22-R02 | 126–137 | Kịch bản sự cố ảo: quá tải, ngắn mạch, rò, nhiệt, cách điện, mối nối, hồ quang, điện áp, mất pha, đất, lỗi bảo vệ. | Bộ fixture chuyên gia duyệt; không dùng cho tạo sự cố thật. | TODO |
| SRC-T22-R03 | 138–140 | MCB, RCCB/RCBO, phối hợp bảo vệ; dùng đặc tính đã xác minh; thiếu dữ liệu → UNKNOWN. | Datasheet + test tham chiếu. | TODO |
| SRC-T22-R04 | 141–147 | Phát hiện bất thường, mức cảnh báo, vị trí, giải thích, nội dung kiểm tra, lịch sử. | Test đúng/sai/thiếu; không dự đoán % cháy. | TODO |
| SRC-T22-R05 | 148–150 | Bài tập an toàn, quy tắc có nguồn/phiên bản, báo cáo ghi giới hạn. | Biên bản duyệt kỹ sư + PDF. | TODO |

<a id="src-p107"></a>
**SRC-P107** — 08. Thermal Engine  |  151–162  |  P2/P4

## SRC-T23

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T23-R02 | 151–154 | Nhiệt độ dây/thiết bị, tổn hao nhiệt, biến thiên theo thời gian; ghi giả thiết và đơn vị. | Reference test do kỹ sư duyệt. | TODO |
| SRC-T23-R03 | 155–158 | Môi trường, lắp đặt, tản nhiệt, điểm nóng; thiếu tham số không tạo số giả. | Test sensitivity, UNKNOWN. | TODO |
| SRC-T23-R04 | 159–162 | Heatmap, biểu đồ, cảnh báo giới hạn, so sánh thiết kế; dữ liệu khớp solver. | Ảnh + dữ liệu export + đối chiếu. | TODO |

<a id="src-p108"></a>
**SRC-P108** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p109"></a>
**SRC-P109** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p110"></a>
**SRC-P110** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p111"></a>
**SRC-P111** — 17. Checklist phân hệ 09–10

<a id="src-p112"></a>
**SRC-P112** — 09. Energy Engine  |  163–176  |  P2/P3

## SRC-T24

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T24-R02 | 163–167 | Điện năng thiết bị/phòng/tầng/nhà theo thời gian; tổng phân cấp khớp. | Fixture 24 giờ và nhiều thiết bị. | TODO |
| SRC-T24-R03 | 168–170 | Biểu giá theo phiên bản, vùng, bậc thang/tùy chỉnh; thuế và đơn vị rõ. | Đối chiếu 3 hóa đơn giả định. | TODO |
| SRC-T24-R04 | 171–176 | So sánh, dự báo, tải lớn, lịch dùng, tiết kiệm, báo cáo; ghi giả thiết. | Replay kịch bản và PDF. | TODO |

<a id="src-p113"></a>
**SRC-P113** — 10. Market Engine  |  177–196  |  P1/P3

## SRC-T25

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T25-R02 | 177–183 | Danh mục SKU/nhà cung cấp; API, Excel, catalogue và nguồn cho phép; validate và chống trùng. | Import 100 dòng đúng/sai/trùng. | TODO |
| SRC-T25-R03 | 184–187 | Lịch cập nhật, lịch sử, so sánh giá và lọc vùng; giữ snapshot cũ. | Test update/rollback/source. | TODO |
| SRC-T25-R04 | 188–193 | Giá lẻ/sỉ, chiết khấu, thuế, vận chuyển và tồn kho; không trộn đơn vị. | Fixture nhiều nhà cung cấp. | TODO |
| SRC-T25-R05 | 194–196 | Tương đương kỹ thuật có duyệt; datasheet, nguồn và ngày giá hiển thị; thiếu giá được cảnh báo. | Review SKU, test giá cũ/thiếu. | TODO |

<a id="src-p114"></a>
**SRC-P114** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p115"></a>
**SRC-P115** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p116"></a>
**SRC-P116** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p117"></a>
**SRC-P117** — 18. Checklist phân hệ 11–12

<a id="src-p118"></a>
**SRC-P118** — 11. Cost Engine  |  197–222  |  P1/P3

## SRC-T26

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T26-R02 | 197–203 | BOM thiết bị, dây, ống, phụ kiện; nhóm phòng/tầng/công trình; không đếm đôi. | 3 BOM mẫu tính tay. | TODO |
| SRC-T26-R03 | 204–211 | Vật tư, nhân công, vận chuyển, dự phòng, phát sinh, thuế, tổng tiền đúng. | Sai lệch ≤1đ theo làm tròn. | TODO |
| SRC-T26-R04 | 212–218 | So sánh phương án/phân khúc, tối ưu ngân sách có ràng buộc, cảnh báo, báo giá/mua hàng. | Test ràng buộc và dữ liệu thiếu. | TODO |
| SRC-T26-R05 | 219–222 | Excel, PDF, Word theo phạm vi; lưu phiên bản báo giá độc lập, tổng khớp API. | 3 file xuất + test snapshot. | TODO |

<a id="src-p119"></a>
**SRC-P119** — 12. AI Assistant  |  223–237  |  P4

## SRC-T27

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T27-R02 | 223–228 | Hỏi đáp, gợi ý, giải thích solver/cảnh báo và đọc datasheet có nguồn; từ chối xác nhận an toàn. | 30 câu test, review kỹ sư. | TODO |
| SRC-T27-R03 | 229–235 | Báo cáo, tiết kiệm, chi phí, đọc mặt bằng, bố trí, tìm thiết bị; thay đổi thiết kế cần xác nhận. | Test hallucination/nguồn/giới hạn. | TODO |
| SRC-T27-R04 | 236–237 | Giọng nói và hướng dẫn dùng; quyền riêng tư, quota; không tự gửi dữ liệu bí mật. | UAT, security và chi phí. | TODO |

<a id="src-p120"></a>
**SRC-P120** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p121"></a>
**SRC-P121** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p122"></a>
**SRC-P122** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p123"></a>
**SRC-P123** — 19. Checklist phân hệ 13–14

<a id="src-p124"></a>
**SRC-P124** — 13. Smart Home & IoT  |  238–252  |  P4

## SRC-T28

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T28-R02 | 238–244 | Thiết kế, cảm biến, công tắc ảo, If–Then, kịch bản, voice, lịch; chạy sandbox. | Test trigger, conflict, lịch. | TODO |
| SRC-T28-R03 | 245–250 | ESP32/STM32, MQTT, Home Assistant, dữ liệu thật được cấp quyền và digital sync. | Lab điện áp thấp, auth, ACK; không điều khiển tải nguy hiểm. | TODO |
| SRC-T28-R04 | 251–252 | Mất kết nối, trạng thái stale, digital twin; không tự lệnh lại khi reconnect. | Test disconnect/reconnect, fail-safe. | TODO |

<a id="src-p125"></a>
**SRC-P125** — 14. Solar Energy  |  253–268  |  P4

## SRC-T29

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T29-R02 | 253–257 | Thiết kế mái, bố trí pin, nắng, bóng che, sản lượng với nguồn thời tiết/giả thiết. | Test địa điểm/mái mẫu, review. | TODO |
| SRC-T29-R03 | 258–263 | Inverter, lưu trữ, sạc/xả, hòa lưới/độc lập/Hybrid theo mô hình duyệt. | Test cân bằng năng lượng và giới hạn. | TODO |
| SRC-T29-R04 | 264–268 | Cân bằng, chi phí, hoàn vốn, so sánh và báo cáo; giá/biểu giá có phiên bản. | Đối chiếu 3 kịch bản, PDF. | TODO |

<a id="src-p126"></a>
**SRC-P126** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p127"></a>
**SRC-P127** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p128"></a>
**SRC-P128** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p129"></a>
**SRC-P129** — 20. Checklist phân hệ 15–16

<a id="src-p130"></a>
**SRC-P130** — 15. Virtual Laboratory  |  269–286  |  P4

## SRC-T30

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T30-R02 | 269–277 | Lab ảo: đấu nối, thiết kế, phụ tải, sơ đồ, tìm lỗi, dự toán, tủ và Solar theo mục tiêu học. | Giảng viên duyệt từng bài. | TODO |
| SRC-T30-R03 | 278–282 | Độ khó, auto judge, giải thích lỗi, điểm và tiến độ; test đáp án hợp lệ khác nhau. | 10 bài chấm đối chiếu. | TODO |
| SRC-T30-R04 | 283–286 | Lớp, tạo đề, thi và game kỹ sư; phân quyền, lưu bài và kết quả. | UAT lớp pilot, kiểm tra gian lận cơ bản. | TODO |

<a id="src-p131"></a>
**SRC-P131** — 16. Project Management  |  287–304  |  P1/P4

## SRC-T31

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T31-R02 | 287–294 | Nhiều dự án, khách/nhà thầu/nhân viên, quyền, chia sẻ, cộng tác và bình luận. | Test tenant, conflict và quyền. | TODO |
| SRC-T31-R03 | 295–297 | Lịch sử, restore phiên bản, backup; kết quả gắn revision. | Restore drill + test revision. | TODO |
| SRC-T31-R04 | 298–304 | Tiến độ, vật tư, chi phí thực, đối chiếu, hồ sơ nghiệm thu, bảo trì, bảo hành. | UAT công trình mẫu; không giả lập chứng nhận. | TODO |

<a id="src-p132"></a>
**SRC-P132** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p133"></a>
**SRC-P133** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p134"></a>
**SRC-P134** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p135"></a>
**SRC-P135** — 21. Checklist phân hệ 17–18

<a id="src-p136"></a>
**SRC-P136** — 17. Marketplace  |  305–318  |  P4

## SRC-T32

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T32-R02 | 305–309 | Gian hàng, đăng SKU/asset/mẫu và giỏ hàng; kiểm duyệt quyền, nguồn và tồn kho. | UAT nhà cung cấp, license. | TODO |
| SRC-T32-R03 | 310–315 | Yêu cầu báo giá, nhiều nhà cung cấp, so sánh, kết nối nhà thầu, đánh giá. | Test luồng RFQ và chống đánh giá giả. | TODO |
| SRC-T32-R04 | 316–318 | Đơn hàng, hoa hồng, quảng bá có ghi nhãn; đối soát và xử lý khiếu nại. | Test tiền và chính sách, audit. | TODO |

<a id="src-p137"></a>
**SRC-P137** — 18. Administration  |  319–340  |  P1/P3

## SRC-T33

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T33-R02 | 319–327 | Đăng ký/đăng nhập, MFA, hồ sơ, gói, thanh toán, license, hạn, thiết bị. | Test quyền, expiry, webhook replay. | TODO |
| SRC-T33-R03 | 328–334 | Admin, thống kê người dùng/doanh thu, tài nguyên, giá, thông báo, phản hồi. | Đối chiếu số liệu, admin role. | TODO |
| SRC-T33-R04 | 335–340 | Cập nhật, đa ngôn ngữ, offline có giới hạn, đồng bộ, audit, bảo mật và backup. | Test nâng version, restore, security. | TODO |

<a id="src-p138"></a>
**SRC-P138** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p139"></a>
**SRC-P139** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p140"></a>
**SRC-P140** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p141"></a>
**SRC-P141** — 22. Checklist phân hệ 19–20

<a id="src-p142"></a>
**SRC-P142** — 19. Cloud Computing  |  C01–C06  |  P2/P3

## SRC-T34

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T34-R02 | C01–C02 | API tạo job, worker xử lý bất biến; kết quả gắn đúng project/revision; retry không nhân đôi. | Integration test kill/retry/cancel. | TODO |
| SRC-T34-R03 | C03–C04 | Queue, cache, CDN, storage; tải theo nhu cầu, private assets có auth; invalidation đúng. | Load test, test ACL và cache. | TODO |
| SRC-T34-R04 | C05–C06 | Scale worker và giới hạn tài nguyên; quota theo tenant; trạng thái khi Cloud lỗi. | k6, chaos test, log quota. | TODO |

<a id="src-p143"></a>
**SRC-P143** — 20. Cloud Rendering  |  C07–C12  |  P4

## SRC-T35

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T35-R02 | C07–C08 | Unreal mở đúng schema và asset; streaming WebRTC hoạt động; kiểm tra hình ảnh/trạng thái. | Video + test round-trip. | TODO |
| SRC-T35-R03 | C09–C10 | Mỗi phiên cô lập, login/session token, input đúng quyền; latency theo mục 07. | Test hai phiên, network benchmark. | TODO |
| SRC-T35-R04 | C11–C12 | Giá và xác nhận trước khi chạy, đo giờ, auto stop/reconnect, quota và fallback. | Đối soát 10 phiên; test mất mạng. | TODO |

<a id="src-p144"></a>
**SRC-P144** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p145"></a>
**SRC-P145** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p146"></a>
**SRC-P146** — MA TRẬN NGHIỆM THU  /  MỌI TRẠNG THÁI BAN ĐẦU: TODO

<a id="src-p147"></a>
**SRC-P147** — 23. Checklist phân hệ 21–22

<a id="src-p148"></a>
**SRC-P148** — 21. Performance Engine  |  C13–C18  |  P1/P4

## SRC-T36

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T36-R02 | C13–C14 | LOD, instancing, culling, compression; asset đạt budget; tải tiến dần. | Bundle report, camera benchmark. | TODO |
| SRC-T36-R03 | C15–C16 | Tách worker/renderer, adaptive resolution; FPS không đổi kết quả kỹ thuật. | So sánh result hash Low/High. | TODO |
| SRC-T36-R04 | C17–C18 | Phát hiện khả năng máy và mạng; điều chỉnh có quyền người dùng; không tự bật GPU trả phí. | Test cấu hình thấp/mạng yếu; UX. | TODO |

<a id="src-p149"></a>
**SRC-P149** — 22. Validation & Infrastructure  |  C19–C26  |  P0/P4

## SRC-T37

| Locator | ID | Tiêu chí PASS (tất cả điều kiện) | Bằng chứng cần nộp | TT |
|---|---|---|---|---|
| SRC-T37-R02 | C19–C20 | Bộ test vàng, reviewer kỹ thuật, quy tắc có nguồn và version; report giới hạn. | Sign-off + CI reference tests. | TODO |
| SRC-T37-R03 | C21–C22 | CI/CD, migration, rollback và giám sát; lỗi có correlation ID. | Staging deployment, rollback drill. | TODO |
| SRC-T37-R04 | C23–C24 | Security, backup/restore, audit và RPO/RTO; kiểm tra license/data retention. | Security report, restore log. | TODO |
| SRC-T37-R05 | C25–C26 | SLO, alert CPU/GPU/queue, budget hard cap, cost/session; incident runbook. | Alert drill, báo cáo chi phí. | TODO |

<a id="src-p150"></a>
**SRC-P150** — Người thực hiện: __________________  Người nghiệm thu: __________________  Ngày: __________

<a id="src-p151"></a>
**SRC-P151** — Ghi chú / link bằng chứng / lỗi còn mở: ____________________________________________________

<a id="src-p152"></a>
**SRC-P152** — RELEASE GATES

<a id="src-p153"></a>
**SRC-P153** — 24. Cổng nghiệm thu và quyết định phát hành

## SRC-T38

| Locator | Cổng | Chỉ được PASS khi | Trạng thái |
|---|---|---|---|
| SRC-T38-R02 | G0 – Prototype | Schema version hóa; ≥10 test vàng được duyệt PASS; 1 phòng có thể lưu và chạy; không mock kết quả solver. | TODO |
| SRC-T38-R03 | G1a – Design | Nhà mẫu 100 m², 30 mẫu thiết bị; bố trí/kết nối, save/load, 2D/3D, điều khiển ảo E2E PASS. | TODO |
| SRC-T38-R04 | G1b – Simulation | Mô phỏng tải cơ bản và cảnh báo đào tạo có test đúng/sai/thiếu; review kỹ sư; nhãn giới hạn. | TODO |
| SRC-T38-R05 | G1 – MVP | G1a/G1b PASS; 3 BOM mẫu, import giá, PDF/Excel; 18 đầu mục MVP đạt; không lỗi chặn. | TODO |
| SRC-T38-R06 | G2 – Beta | 100 SKU có nguồn, 5 nhà mẫu; tải 50 user, backup/restore, UAT ≥4/5; bảo mật tenant PASS. | TODO |
| SRC-T38-R07 | G3 – v1.0 | 300 SKU, 10 nhà mẫu; billing, quyền, support; 3 pilot trả tiền; rollback và tài liệu PASS. | TODO |
| SRC-T38-R08 | G4a – GPU | Benchmark FPS/latency/cost, 10 phiên đối soát, quota, cô lập, reconnect và stop PASS. | TODO |
| SRC-T38-R09 | G4b/c – Expansion | AI/Lab/Solar/IoT/Marketplace có nghiệm thu riêng; chỉ phát hành module đủ dữ liệu và review. | TODO |

<a id="src-p154"></a>
**SRC-P154** — Điều kiện bắt buộc trước mỗi release

<a id="src-p155"></a>
**SRC-P155** — • 100% tiêu chí bắt buộc của scope phiên bản PASS, không còn lỗi P0/P1; lỗi nhẹ có người chịu trách nhiệm và kế hoạch xử lý.

<a id="src-p156"></a>
**SRC-P156** — • Có bản build/tag cố định, CI xanh, tài liệu sử dụng, release note và hướng dẫn rollback; xác nhận người phụ trách sản phẩm và QA, kỹ sư điện đối với kết quả kỹ thuật.

<a id="src-p157"></a>
**SRC-P157** — • Mỗi nhóm ID phải tách ra thành issue con khi triển khai; không đánh PASS chung nếu còn đầu mục con chưa đạt. Các đầu mục P4 không làm giảm tiến độ MVP khi nằm ngoài scope đã chốt.

<a id="src-p158"></a>
**SRC-P158** — END-TO-END ACCEPTANCE

<a id="src-p159"></a>
**SRC-P159** — 25. Kịch bản kiểm thử tích hợp và MVP

## SRC-T39

| Locator | Test ID | Thao tác / dữ liệu | Kết quả PASS |
|---|---|---|---|
| SRC-T39-R02 | E01 | Tạo nhà 100 m², 4–6 phòng; thêm, sửa, xóa thiết bị, nối dây. | 2D/3D và graph nhất quán; lưu/mở lại đúng. |
| SRC-T39-R03 | E02 | Bật/tắt tải ảo, đổi trạng thái; chạy test tham chiếu. | U/I/P đúng dung sai, trạng thái khớp; dữ liệu thiếu báo UNKNOWN. |
| SRC-T39-R04 | E03 | Chạy kịch bản sự cố ảo đã duyệt. | Cảnh báo đúng fixture; vị trí/giới hạn rõ; không xác suất cháy. |
| SRC-T39-R05 | E04 | Bóc tách vật tư, nhập bảng giá hợp lệ và lỗi. | BOM đúng số lượng, giá thiếu được gắn cờ; không tính thiếu thành 0. |
| SRC-T39-R06 | E05 | Xuất Excel/PDF và cập nhật giá. | Tổng khớp, nguồn/ngày rõ; báo giá cũ không thay đổi. |
| SRC-T39-R07 | E06 | Reload, mất mạng khi lưu, chạy lại job. | Không mất dữ liệu đã lưu; có retry/idempotency và trạng thái rõ. |
| SRC-T39-R08 | E07 | User B thử truy cập project/job/file của user A. | Bị từ chối; log không rò dữ liệu. |
| SRC-T39-R09 | E08 | Benchmark cảnh chuẩn, 10 lần mở/đóng, 50 user beta. | Đạt mục tiêu mục 06–07 hoặc chặn release tương ứng. |
| SRC-T39-R10 | E09 | Backup và restore staging, deploy rollback. | Dữ liệu kiểm tra khớp; RPO/RTO được đo. |
| SRC-T39-R11 | E10 | Pilot người dùng thật tự làm thiết kế→dự toán. | ≥4/5 hoàn thành; lỗi nghiêm trọng bằng 0. |

<a id="src-p160"></a>
**SRC-P160** — 18 đầu mục bắt buộc của MVP

<a id="src-p161"></a>
**SRC-P161** — □ Nhà mẫu  □ 30 mẫu thiết bị  □ Kéo thả  □ Dây 2D  □ Đồng bộ 2D/3D  □ Bật/tắt ảo  □ Tính U/I/P  □ Phụ tải  □ Cảnh báo quá tải đào tạo  □ Hiển thị cảnh báo  □ BOM  □ Import giá và dự toán  □ Lưu/mở  □ PDF/Excel  □ VPS triển khai  □ Lazy loading  □ Benchmark  □ Kiểm chứng solver.

<a id="src-p162"></a>
**SRC-P162** — Chưa có kết quả thực tế: tất cả các mục và test trên đều ở trạng thái TODO.

<a id="src-p163"></a>
**SRC-P163** — HỒ SƠ NGHIỆM THU

<a id="src-p164"></a>
**SRC-P164** — 26. Hồ sơ bàn giao, theo dõi và nguồn tham khảo

<a id="src-p165"></a>
**SRC-P165** — Mẫu ghi nhận nghiệm thu (sao chép cho từng issue)

## SRC-T40

| Locator | Trường | Nội dung điền |
|---|---|---|
| SRC-T40-R02 | Feature ID / phiên bản | ____________________________ |
| SRC-T40-R03 | Người thực hiện / người duyệt | ____________________________ |
| SRC-T40-R04 | Build / commit / môi trường | ____________________________ |
| SRC-T40-R05 | Test ID / dữ liệu kiểm thử | ____________________________ |
| SRC-T40-R06 | Kết quả kỳ vọng / thực tế | ____________________________ |
| SRC-T40-R07 | Link CI / video / log / báo cáo | ____________________________ |
| SRC-T40-R08 | Trạng thái / lỗi còn mở | TODO / _____________________ |
| SRC-T40-R09 | Ngày duyệt / chữ ký | ____________________________ |

<a id="src-p166"></a>
**SRC-P166** — Nguồn kỹ thuật tham khảo (kiểm tra 29/11/2026)

<a id="src-p167"></a>
**SRC-P167** — [1] ngspice – Documentation: https://ngspice.sourceforge.io/docs.html

<a id="src-p168"></a>
**SRC-P168** — [2] CSDL tiêu chuẩn xây dựng – QCVN 12:2014/BXD, ghi nhận còn hiệu lực: https://tieuchuanxaydung.vsqi.gov.vn/quychuan/view?sohieu=QCVN+12%3A2014%2FBXD. Cần kiểm tra lại hiệu lực và các phần TCVN phù hợp trước phát hành.

<a id="src-p169"></a>
**SRC-P169** — [3] Three.js – GLTFLoader: https://threejs.org/docs/pages/GLTFLoader.html ; KTX2Loader: https://threejs.org/docs/pages/KTX2Loader.html

<a id="src-p170"></a>
**SRC-P170** — [4] Epic Games – Pixel Streaming hosting/networking: https://dev.epicgames.com/documentation/en-us/unreal-engine/hosting-and-networking-guide-for-pixel-streaming-in-unreal-engine

<a id="src-p171"></a>
**SRC-P171** — [5] Cloudflare R2 – Pricing: https://developers.cloudflare.com/r2/pricing/

<a id="src-p172"></a>
**SRC-P172** — Phạm vi kiểm chứng tài liệu: đã đối chiếu nguồn kỹ thuật trên; chưa xác minh bảng giá vật tư theo SKU, báo giá GPU hiện hành, mô hình vật lý hay benchmark. Các số liệu chi phí và dung lượng là giả định. Không phải hồ sơ thiết kế điện thi công.

## word/header1.xml

ELECTROHOME CLOUD 3D  /  PROJECT BLUEPRINT                                      v1.0 • 29.11.2026

## word/footer1.xml

Tài liệu kế hoạch • Chưa nghiệm thu  |
