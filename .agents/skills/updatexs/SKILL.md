---
name: updatexs
description: >-
  Đồng bộ tự động các kỳ quay XSMB còn thiếu từ xoso.com.vn vào data/xsmb_2014_2026_cache.json,
  tự động dựng lại bảng điều khiển index.html, cập nhật 2 ma trận theo dõi và chạy luôn
  quy trình phân tích thực chứng v2 (đối soát kỳ trước + 6 trụ cột + chốt số).
  Kích hoạt khi người dùng gõ /updatexs hoặc yêu cầu cập nhật kết quả xổ số.
---

# Skill `/updatexs` — Đồng Bộ Tự Động XSMB, Rebuild Dashboard & Phân Tích v2

Khi người dùng gọi `/updatexs` hoặc yêu cầu cập nhật dữ liệu XSMB, thực hiện trọn bộ quy trình gồm **đồng bộ + cập nhật ma trận + phân tích thực chứng v2**:

1. **Chạy trình đồng bộ portable (tự động build lại `index.html`):**
   - Chế độ nhanh cho Cloud (chỉ cập nhật JSON + `index.html`, không cần `openpyxl`):
     ```bash
     python scripts/auto_update_xsmb.py --no-excel
     ```
   - Hoặc chế độ đầy đủ (cập nhật JSON + xuất 2 file Excel + `index.html`):
     ```bash
     python scripts/auto_update_xsmb.py
     ```
2. **Kiểm tra dữ liệu mới:** Đọc kết quả stdout (các ngày vừa tải thêm, Giải ĐB, Đề, Càng, Tổng, Giải Nhất, tổng số kỳ quay hiện tại).
3. **Cập nhật 2 tài liệu ma trận** (khi có kỳ quay mới):
   - Chạy `python scripts/xsmb_engine.py --section matrix` để lấy đúng hàng tuần mới, bảng Gan Càng/Tổng và tần suất thứ.
   - Cập nhật `docs/ma_tran_cang_3_lich_su.md` và `docs/so_do_tong_the_su_kien_trung_hop.md`.
   - Kiểm tra đồng bộ `origin/main` (`git fetch origin`) và commit/push các tệp đã cập nhật (`data/`, `index.html`, `docs/`).
4. **Chạy Engine Phân Tích Thực Chứng v2 (`scripts/xsmb_engine.py`):**
   - Chạy `python scripts/xsmb_engine.py` cho ngày mục tiêu tiếp theo (kèm `--audit-picks <danh_sách_số>` nếu có dàn chốt từ kỳ trước, và `--events <số>` nếu có sự kiện/tham chiếu).
5. **Trình bày báo cáo gộp chuẩn mực** gồm:
   - Bảng tóm tắt kỳ mới vừa cập nhật (`Ngày`, `Thứ/Đài`, `Giải ĐB`, `Đề`, `Càng`, `Tổng`, `Giải Nhất`, tổng số kỳ, xác nhận `index.html` & GitHub).
   - **Đối soát thẳng thắn kỳ trước** (nếu có dàn chốt: ghi rõ cả Trúng & Trượt).
   - **Tín hiệu kỹ thuật 6 trụ cột** (Câm Đầu/Đuôi, Pascal & Cầu kẹp, Cầu `107` vị trí, Bạc nhớ sau Đề mới nhất, Hồ sơ Đài theo Thứ, Gan & Nhịp Đề).
   - **Bảng chốt số phân tầng** (Lô: BTL / STL / Xiên 2 / `>=2` nháy — Đề: BTĐ / STĐ / Tứ thủ / Dàn `10–16` số / Tổng-Đầu-Đuôi — 3 Càng).
   - **Cảnh báo bẫy Gan & xác suất ngẫu nhiên nền `2026`.**
