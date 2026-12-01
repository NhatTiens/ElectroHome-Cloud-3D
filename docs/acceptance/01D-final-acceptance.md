# Biên bản nghiệm thu nội bộ G0.0–G0.1 — ElectroHome Cloud 3D
Ngày ghi nhận: 30/11/2026 (Việt Nam). Version mục tiêu: v0.1.0. Owner acceptance: ACCEPTED. Git tag: PENDING.

## Bằng chứng
- Windows run `verify-20261129T182331424613Z`: 40 PASS, 0 FAIL, 0 BLOCKED, 2 NOT_RUN. Hai ZIP đã đối chiếu, hash và đủ 42 dòng lịch sử tại `01D-evidence-review.md`.
- CI: [run 46296794333](https://github.com/NhatTiens/ElectroHome-Cloud-3D/actions/runs/46296794333), workflow Initialization CI #1, main, commit hiển thị `16f3021`, Success. Backend 32s, frontend 26s, smoke 1m54s, tổng 2m31s, 3/3 job xanh, 4/4 test frontend. Nguồn: ảnh Owner cung cấp, không phải truy cập repo riêng tư. SHA đầy đủ chưa được cung cấp. Ba cảnh báo chưa đọc đầy đủ.
- Owner xác nhận trong cuộc trò chuyện: “Tôi xác nhận nghiệm thu G0.0–G0.1. Hãy hoàn thiện tài liệu nghiệm thu, hướng dẫn chốt Git Tag v0.1.0 và xây dựng MASTER PROMPT 02 đầy đủ để tiếp tục dự án ElectroHome Cloud 3D.”

| Nhóm | PASS | Nguồn |
|---|---:|---|
| Local verifier | 40 | results.json + logs |
| GitHub Actions | 1 | screenshot / run URL |
| Owner acceptance | 1 | xác nhận trực tiếp |
| Tổng hợp | 42 | không phải lần chạy verifier mới |

## Phạm vi và giới hạn
Nghiệm thu nội bộ nền tảng: frontend/backend, PostgreSQL/Alembic, Compose, kiểm thử và lockfile, audit tại thời điểm chạy, tài liệu. Không phải chứng nhận an toàn/bảo mật tuyệt đối. Chưa có sign-off QA độc lập; chưa có review kỹ sư điện (không có kết quả điện trong scope). B08–B11 vẫn theo dõi. Không suy diễn rằng CI mới chứng minh hash source của lần Windows trước đó. Không tự tạo chữ ký hay tag. Gate G0 vẫn TODO; 366 ID sản phẩm TODO.

## Chốt baseline
Áp dụng patch docs, kiểm tra `git diff`, giữ lockfile, đối chiếu SHA đầy đủ của 16f3021, kiểm tra ba warning CI và nội dung Git, commit/push docs khi Owner đồng ý, chờ CI xanh cho commit cuối. Tạo annotated tag v0.1.0 đúng commit đã review và CI PASS. Không force push/move tag. Ghi full commit SHA và URL run mới vào hồ sơ bàn giao hoặc release note. Nếu cần rollback, checkout tag trong worktree/branch riêng; không reset --hard hoặc xóa volume. Không phát hành thương mại.

## Bàn giao
Master Prompt 02 chuẩn bị tại `docs/prompts/MASTER_PROMPT_02.md`, chưa thực thi. Phạm vi đề xuất G0.2–G0.3, không phải Gate mới của đề án gốc.
