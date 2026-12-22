---
name: updatenewxs
description: Lấy và đồng bộ dữ liệu kết quả XSMB mới nhất từ xoso.com.vn vào data/xsmb_2014_2026_cache.json, tự động dựng lại index.html, cập nhật 2 ma trận theo dõi trong docs/ và đẩy lên GitHub. Dùng khi người dùng gõ /updatenewxs hoặc chỉ muốn cập nhật dữ liệu xổ số mới nhất.
---
# Skill `/updatenewxs` — Lấy & Đồng Bộ Dữ Liệu XSMB Mới Nhất

Skill này chỉ tập trung vào **lấy dữ liệu mới, đồng bộ hệ thống và tóm tắt kết quả kỳ quay mới nhất** (không chạy bảng chốt số dài dòng; dùng `/analysisnewxs`, `/analysisnewevent` hoặc `/reportallxs` cho các bước phân tích tiếp theo).

## Quy Trình Thực Hiện

1. **Đồng bộ dữ liệu XSMB & dựng lại giao diện web (`index.html`):**
   - Chạy lệnh chuẩn (chuẩn múi giờ `UTC+7` / `Asia/Ho_Chi_Minh`):
     ```bash
     python3 scripts/auto_update_xsmb.py --no-excel
     ```
   - Đọc kết quả stdout để xác nhận ngày quay mới nhất vừa tải (`Giải ĐB`, `Đề`, `Càng`, `Tổng`, `Giải Nhất`, `Ký hiệu`, tổng số kỳ `2014–2026` và số kỳ năm hiện tại).

2. **Lấy số liệu ma trận cập nhật & kiểm tra câm/nhiều nháy:**
   - Chạy:
     ```bash
     python3 scripts/xsmb_engine.py --section summary && python3 scripts/xsmb_engine.py --section gan && python3 scripts/xsmb_engine.py --section matrix
     ```
   - Nếu trong hội thoại ngay trước đó có dàn chốt của kỳ vừa mở thưởng, có thể truyền thêm `--audit-picks <danh_sách_số>` để đối soát nhanh Trúng/Trượt thẳng thắn (cấm "nhận vơ").

3. **Cập nhật 2 ma trận lịch sử & đồng bộ GitHub (khi có kỳ quay mới):**
   - Cập nhật đồng bộ:
     - `docs/ma_tran_cang_3_lich_su.md` (hàng tuần hiện tại, bảng Gan Càng kèm Max 13 năm, tần suất Càng theo Thứ).
     - `docs/so_do_tong_the_su_kien_trung_hop.md` (hàng tuần hiện tại, sơ đồ Mermaid, bảng Gan Tổng kèm Max 13 năm).
   - Kiểm tra đồng bộ remote trước khi đẩy (`git fetch origin`, xử lý nếu GitHub Actions đã push `data/` và `index.html`), sau đó commit & `git push origin main`.

4. **Trình bày kết quả ngắn gọn, súc tích:**
   - Bảng tóm tắt kỳ mới nhất: `Ngày`, `Thứ / Nhà đài`, `Giải ĐB`, `Đề`, `Càng`, `Tổng`, `Bộ`, `Giải Nhất`, `Ký hiệu`, `Lô >1 nháy`, `Đầu câm / Đuôi câm`, tổng số kỳ trong kho.
   - Xác nhận trạng thái `data/xsmb_2014_2026_cache.json`, `index.html`, 2 file ma trận `docs/` và mã commit đã push lên `origin/main`.
   - Đối soát nhanh kỳ vừa qua (nếu có dàn chốt trước đó) và gợi ý bước tiếp theo (`/analysisnewxs`, `/analysisnewevent`, `/reportallxs`).
