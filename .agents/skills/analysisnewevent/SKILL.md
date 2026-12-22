---
name: analysisnewevent
description: Tìm kiếm, tổng hợp dòng sự kiện thời sự đúng ngày hiện tại (UTC+7), trích xuất các bộ số gắn liền sự kiện và kiểm định chéo qua scripts/xsmb_engine.py để lọc số hợp cầu và loại bẫy gan. Dùng khi người dùng gõ /analysisnewevent.
---
# Skill `/analysisnewevent` — Phân Tích Dòng Sự Kiện & Lọc Số Tham Chiếu Trong Ngày

Skill này chuyên quét tin tức **đúng ngày hiện tại theo giờ Việt Nam (`UTC+7`)**, ánh xạ sự kiện sang con số và kiểm chứng chéo với cầu thống kê từ `scripts/xsmb_engine.py` theo nguyên tắc **tie-breaker (lớp lọc phụ, không ép ngược cầu)**.

## Quy Trình Thực Hiện

1. **Xác định đúng ngày hiện tại (`UTC+7`):**
   - Kiểm tra ngày dương lịch/âm lịch đúng ngày hôm nay tại Việt Nam (`Asia/Ho_Chi_Minh`).
   - **Cấm tái chế sự kiện ngày cũ:** Tuyệt đối không dùng lại tin tức hay con số sự kiện của ngày hôm qua/hôm kia.

2. **Tìm kiếm tin tức thời sự trong ngày bằng `google_search`:**
   - Quét tối thiểu 4 mảng đúng ngày hôm nay:
     - Chính trị — Xã hội — Hành chính trong nước.
     - Kinh tế — Giá vàng — Hạ tầng — Nông sản/Thị trường.
     - Thời tiết — Thiên văn — Kỷ niệm lịch sử ngày này năm xưa.
     - Thể thao (bóng đá Việt Nam/quốc tế) & Tin thế giới nổi bật.
   - Ghi rõ mốc ngày/sự kiện và con số cụ thể rút ra từ tin đã kiểm chứng.

3. **Kiểm định chéo bộ số sự kiện qua `scripts/xsmb_engine.py`:**
   - Gửi toàn bộ các con số 2 chữ số rút ra từ sự kiện vào cờ `--events`:
     ```bash
     python3 scripts/xsmb_engine.py --events <ds_số_sự_kiện> --top-de 35
     ```
   - Đọc điểm Lô, điểm Đề, số ngày gan, cầu STL/BTL/Chạm/Tổng của từng con số.

4. **Phân loại & Chốt nhóm số sự kiện theo 3 tầng minh bạch:**
   - **Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker đưa sang `/reportallxs`):** Trùng cầu thống kê tốt (Lô điểm cao / STL cầu thông / Đề điểm cao nhịp ấm).
   - **Tầng 2 — Tham Khảo Phụ:** Điểm trung bình, nhịp gan an toàn, chỉ lót nhẹ.
   - **Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép đánh):** Lô gan `>=12d` hoặc `0.0đ`, Đề đại gan `>=280d`.

5. **Trình bày báo cáo sự kiện rõ ràng:**
   - Mục 1: Tóm tắt ngắn gọn dòng sự kiện nổi bật hôm nay (ghi đúng ngày).
   - Mục 2: Bảng đối chiếu `Số sự kiện | Nguồn tin | Điểm Lô (v2) | Điểm Đề (v2) | Kết luận lọc`.
   - Mục 3: Gợi ý gọn nhóm **Lô sự kiện hợp cầu** & **Đề sự kiện hợp cầu** (nhấn mạnh chỉ là lớp lọc phụ, sẵn sàng gộp vào `/reportallxs`).
