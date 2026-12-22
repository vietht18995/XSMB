---
name: analysisnewxs
description: Phân tích dữ liệu XSMB thuần thống kê thực chứng v2 (đủ 6 trụ cột từ scripts/xsmb_engine.py) và đưa ra danh sách ứng viên Lô, STL, Xiên 2, Lô nhiều nháy, Đề, Tổng/Đầu-Đít và 3 Càng kèm cảnh báo bẫy Gan. Dùng khi người dùng gõ /analysisnewxs.
---
# Skill `/analysisnewxs` — Phân Tích Dữ Liệu XSMB Thực Chứng v2

Skill này chuyên phân tích **thuần dữ liệu số học lịch sử** (không trộn tin tức sự kiện; tin sự kiện tách riêng ở `/analysisnewevent`) và đưa ra các ứng viên số có xác suất/điểm hội tụ cao nhất từ `scripts/xsmb_engine.py`.

## Quy Trình Thực Hiện

1. **Kiểm tra dữ liệu nguồn:**
   - Đọc từ `data/xsmb_2014_2026_cache.json` (đảm bảo đã có kỳ quay gần nhất; nếu sau `18h35 UTC+7` mà thiếu kỳ hôm nay thì chạy `python3 scripts/auto_update_xsmb.py --no-excel` trước).

2. **Chạy Engine phân tích toàn diện (`scripts/xsmb_engine.py`):**
   - Chạy với `--top-de 35` để có đủ bảng chấm điểm cho cả nhóm Đề tinh gọn lẫn dàn rộng:
     ```bash
     python3 scripts/xsmb_engine.py --top-de 35
     ```
   - Truyền thêm `--target YYYY-MM-DD` nếu phân tích cho một ngày cụ thể, và `--audit-picks <danh_sách_số>` nếu có dàn chốt kỳ trước cần đối soát công khai.

3. **Trình bày đầy đủ 6 trụ cột thống kê v2 (kèm số mẫu `N` & tỷ lệ thực tế):**
   - **Trụ 1 — Câm Đầu / Câm Đuôi kỳ liền trước:** Tỷ lệ bật lại trên 3 khung (`2014–2026`, riêng `2026`, và đúng thứ quay mục tiêu).
   - **Trụ 2 — Pascal (`ĐB+G1`, `ĐB`) & Cầu kẹp `X-AB-X`:** Kèm tỷ lệ thực tế của Pascal `ĐB+G1` trong năm `2026`.
   - **Trụ 3 — Quét 107 vị trí giải (`ĐB[0..4]..G7.4[0..1]`):** Lọc đồng thời chuỗi thông hiện tại (STL `>=7d`, BTL `>=5d`, Chạm `>=4d`, Tổng `>=3d`, Càng `>=3d`) VÀ hiệu suất cả năm `2026` / `30d`.
   - **Trụ 4 — Bạc nhớ sau Đề mới nhất:** Đối chiếu cả khung 13 năm (`2014–2026`) lẫn khung gần (`2023–2026`).
   - **Trụ 5 — Hồ sơ Đài quay hôm nay theo Thứ (`2026`):** Top Lô, Top STL, Top Xiên 2, Top `>=2` nháy, Đầu/Đuôi/Tổng/Bộ/Càng mạnh nhất của đúng nhà đài.
   - **Trụ 6 — Nhịp Gan–Nóng & Cảnh báo Bẫy Gan:** Báo đúng mốc `cur / max 13 năm` thật từ engine (tuyệt đối không gọi gan `20–40d` là "kỷ lục 13 năm").

4. **Đưa ra danh sách số gợi ý thuần thống kê:**
   - **Lô:** Top BTL, 2–3 cặp STL chủ lực, 2–4 cặp Xiên 2, Top ứng viên `>=2` nháy (loại Lô gan `>=12d` khỏi chủ lực).
   - **Đề:** Top BTĐ / STĐ / Tứ thủ và danh sách Đề nhịp ấm cao điểm nhất (loại bẫy Đề đại gan `>=280d` khỏi chủ lực).
   - **Tổng / Chạm / Đầu–Đít & 3 Càng:** Nêu rõ Top Tổng, Chạm, Đầu–Đít và Top 3–4 Càng chủ lực.
   - **Lưu ý xác suất nền `2026`:** Ghi rõ `BTL ~23.8%`, `STL ~41.9%`, `Đề 1 số = 1%`, `3 Càng 1 số = 0.1%`, không cam kết chắc thắng.
