---
name: reportallxs
description: "Tổng hợp kết quả phân tích số học và sự kiện để xuất bảng chốt lựa chọn cuối cùng đầy đủ 8 hạng mục: BTL, STL, BTĐ, STĐ, Tổng đề, Đầu đít, 3 càng và dàn 26 số đề (lọc nhịp ấm từ scripts/xsmb_engine.py). Dùng khi người dùng gõ /reportallxs."
---
# Skill `/reportallxs` — Báo Cáo Tổng Kết & Chốt Số Cuối Cùng (8 Hạng Mục)

Skill này tổng hợp toàn bộ tín hiệu từ thống kê thực chứng v2 (`scripts/xsmb_engine.py`) và lớp lọc phụ sự kiện trong ngày (nếu đã chạy `/analysisnewevent` hoặc người dùng cung cấp số sự kiện) để xuất **bảng chốt lựa chọn cuối cùng sắc gọn, đầy đủ đúng 8 hạng mục bắt buộc**.

## Quy Trình Thực Hiện

1. **Đảm bảo dữ liệu & lấy bảng điểm Đề rộng từ Engine:**
   - Kiểm tra dữ liệu trong `data/xsmb_2014_2026_cache.json` là kỳ mới nhất (`UTC+7`).
   - Chạy lệnh chuẩn với `--top-de 35` (kèm `--events <số>` nếu trong phiên đã có số sự kiện hợp cầu):
     ```bash
     python3 scripts/xsmb_engine.py --top-de 35
     ```

2. **Quy tắc lọc 8 hạng mục chuẩn kỷ luật v2:**
   - **1. BTL (Bạch thủ Lô):** `1–2` số cao điểm nhất từ bảng chấm điểm Lô, nhịp chín (`gan 2–7d` hoặc đang chạy cầu cứng), **loại Lô gan `>=12d`**.
   - **2. STL (Song thủ Lô):** `2–3` cặp chủ lực (hội tụ cầu vị trí `>=7d` / hiệu suất `2026` cao / Pascal `ĐB+G1` / Đài theo Thứ / Bạc nhớ) + tối đa `1` cặp lót sự kiện nếu hợp cầu.
   - **3. BTĐ (Bạch thủ Đề):** `1` số Đề nhịp ấm có điểm hội tụ cao nhất (không lấy Đề đại gan `>=280d`).
   - **4. STĐ (Song thủ Đề):** `1` cặp gồm `BTĐ` + số Á quân / số đảo mạnh nhất.
   - **5. Tổng đề:** Top `3–4` Tổng trọng tâm (nêu rõ số cầu `3d`, tần suất Đài, mức gan so với Max 13 năm).
   - **6. Đầu đít:** Top `3–4` **Đầu Đề** mạnh/gan và Top `3–4` **Đít (Đuôi) Đề** mạnh/gan.
   - **7. 3 càng:** Top `3–4` Càng chủ lực (Đài + Cầu `3d` + Bạc nhớ) và dàn **`8–12` số 3 Càng** ghép với nhóm Đề tinh gọn.
   - **8. 26 số đề:** Chọn **chính xác 26 số Đề** (không trùng, đếm đủ 26 số) lấy theo thứ tự điểm từ cao xuống thấp của `xsmb_engine.py --top-de 35`, **loại bỏ hoàn toàn bẫy Đề đại gan `>=280d`** (và ưu tiên tie-breaker số sự kiện nếu bằng điểm). Trình bày rõ thành 2 tầng (vd: `10` số cối/chủ lực + `16` số lót) để dễ phân bổ vốn.

3. **Cấu trúc bản báo cáo cuối cùng:**
   - **Tiêu đề rõ ngày & nhà đài quay** (VD: `Thứ Ba 22/12/2026 — Đài Quảng Ninh`).
   - **Bảng tổng hợp chốt 8 hạng mục:** `BTL` | `STL` | `BTĐ` | `STĐ` | `Tổng đề` | `Đầu đít` | `3 càng` | `26 số đề`.
   - **Khối copy nhanh dàn `26 số đề`** (định dạng gọn `XX, XX, ...`, kiểm đếm đúng `26` số).
   - **Cảnh báo bẫy Gan & Xác suất nền `2026`:** Lô gan `>=12d`, Đề đại gan `>=280d`, xác suất nền (`BTL ~23.8%`, `STL ~41.9%`, `Đề 26 số = 26%`, `3 Càng 1 số = 0.1%`), tỷ lệ ăn tham chiếu (`Lô 22.5/80`, `Đề 1/84`, `3 Càng 1/800`).
