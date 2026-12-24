# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `24/12/2026 23:12 UTC+7` | **Ngày mục tiêu:** **Thứ Năm 24/12/2026 (Đài Hà Nội)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(12), VnExpress Kinh doanh(12), VnExpress Thể thao(12), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Dân Trí 22:59]** Đánh bom liều chết rung chuyển đám tang ở Pakistan, 27 người thiệt mạng — Số rút ra: `27, 12`
- **[Tuổi Trẻ 22:56]** Sáng 25-12, Long Thành đón chuyến bay then chốt đo mức độ sẵn sàng, khoảng 200 lượt khách giả định — Số rút ra: `25, 12`
- **[Tuổi Trẻ 22:52]** Techcombank International - ngân hàng đầu tiên được cấp phép thành lập tại Trung tâm Tài chính Quốc tế Việt Nam
- **[Tuổi Trẻ 22:50]** Đêm Noel hiếm hoi có siêu trăng gần Trái đất nhất sau 239 năm — Số rút ra: `39, 56, 40`
- **[VietNamNet 22:47]** Khởi tố thanh niên nhiều lần giao cấu với bé gái 15 tuổi quen qua TikTok — Số rút ra: `15, 25`
- **[Dân Trí 22:41]** Thủ tướng: Chính sách tiền tệ ưu tiên hàng đầu là ổn định vĩ mô
- **[Tuổi Trẻ 22:26]** CLB Công An Hà Nội được gỡ lệnh cấm đăng ký cầu thủ?
- **[Tuổi Trẻ 22:23]** Hà Nội lung linh trong đêm Giáng sinh, dòng người vui chơi kín các phố trung tâm — Số rút ra: `12, 16`
- **[VietNamNet 22:21]** Cháy nhà 4 tầng trong hẻm ở TPHCM, 4 người bị thương
- **[VietNamNet 22:14]** Tìm thấy túi xách chứa hơn 5 tỷ đồng khách bỏ quên ở sân bay Tân Sơn Nhất — Số rút ra: `05`
- **[Dân Trí 22:11]** Ukraine giải thích lý do đình trệ sản xuất tên lửa đạn đạo tầm bắn 1.000km
- **[Tuổi Trẻ 22:10]** Thủ tướng: Ngành ngân hàng phải góp phần làm cho doanh nghiệp Việt Nam mạnh hơn

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`39`** | [Tuổi Trẻ 22:50] Đêm Noel hiếm hoi có siêu trăng gần Trái đất nhất sau 239 năm | `8.5đ` (`2d`) | `8.5đ` (`T2, 22d`) | **Hợp cầu Lô** |
| **`34`** | [VnExpress Kinh doanh 15:55] Chứng khoán giảm 34 điểm xuống thấp nhất hơn 16 tháng | `3.5đ` (`9d`) | `11.0đ` (`T7, 26d`) | **Hợp cầu Đề** |
| **`13`** | [Dân Trí 21:19] Bé gái 13 tuổi nguy kịch sau khi uống 4 ống thuốc diệt chuột mua trên mạng | `2.0đ` (`0d`) | `10.5đ` (`T4, 123d`) | **Hợp cầu Đề** |
| **`43`** | [Tuổi Trẻ 21:17] Giá vàng ngày Giáng sinh hồi phục gần 43 USD/ounce, SJC tăng 1 triệu đồng/lượng | `4.5đ` (`3d`) | `8.5đ` (`T7, 126d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `03` | [VnExpress Kinh doanh 21:29] Hộ doanh thu vượt 3 tỷ đồng chưa phải đổi cách tính thuế ngay năm nay | `3.0đ` (`3d`) | `9.0đ` (`5d`) |
| `35` | [Dân Trí 21:44] Không khí Giáng sinh ở Tiểu chủng viện 135 năm tuổi kiến trúc châu Âu | `1.0đ` (`0d`) | `8.0đ` (`2d`) |
| `60` | [VnExpress 13:27] Hủy 160 bằng cử nhân của Đại học Kinh Bắc | `3.0đ` (`2d`) | `7.0đ` (`33d`) |
| `10` | [Dân Trí 21:42] Hưng Yên, Quảng Ninh chốt môn thi thứ ba vào lớp 10 | `1.5đ` (`5d`) | `6.5đ` (`145d`) |
| `15` | [VietNamNet 22:47] Khởi tố thanh niên nhiều lần giao cấu với bé gái 15 tuổi quen qua TikTok | `4.0đ` (`3d`) | `3.0đ` (`35d`) |
| `50` | [Dân Trí 21:29] Hà Nội chi 50 tỷ đồng hỗ trợ chuyển đổi số, đối tượng nào được nhận? | `1.5đ` (`0d`) | `6.0đ` (`209d`) |
| `05` | [VietNamNet 22:14] Tìm thấy túi xách chứa hơn 5 tỷ đồng khách bỏ quên ở sân bay Tân Sơn Nhất | `1.5đ` (`3d`) | `5.5đ` (`198d`) |
| `25` | [Tuổi Trẻ 22:56] Sáng 25-12, Long Thành đón chuyến bay then chốt đo mức độ sẵn sàng, khoảng 200 lượt khách giả định | `0.0đ` (`0d`) | `4.5đ` (`38d`) |
| `16` | [VnExpress Kinh doanh 15:55] Chứng khoán giảm 34 điểm xuống thấp nhất hơn 16 tháng | `1.5đ` (`6d`) | `4.0đ` (`18d`) |
| `24` | Ngày 24/12/2026 | `2.5đ` (`2d`) | `3.5đ` (`278d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`12`** (Tháng 12): **Bẫy Gan: Lô gan 18d**
- **`27`** ([Dân Trí 22:59] Đánh bom liều chết rung chuyển đám tang ở Pakistan, 27 người thiệt mạng): **Bẫy Gan: Đề đại gan 340d**
- **`30`** ([VnExpress Thời sự 15:05] 30 người giải cứu du khách Síp bị thương trong rừng Măng Đen): **Bẫy Gan: Đề đại gan 308d**
