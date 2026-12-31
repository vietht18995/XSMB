# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `31/12/2026 16:58 UTC+7` | **Ngày mục tiêu:** **Thứ Năm 31/12/2026 (Đài Hà Nội)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(12), VnExpress Kinh doanh(12), VnExpress Thể thao(12), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Tuổi Trẻ 16:49]** Công an TP.HCM cảnh báo không chia sẻ video, bài viết vi phạm của Tần Nguyễn
- **[Dân Trí 16:32]** Chuyển tiền đặt du thuyền đón năm mới ở TPHCM, đến nơi mới biết bị lừa
- **[Dân Trí 16:30]** HD SAISON chia cổ tức bằng tiền tỷ lệ 55% — Số rút ra: `55`
- **[Dân Trí 16:30]** Gợi ý loạt AI TV vừa đẹp mắt, vừa hiểu ý cả nhà
- **[Dân Trí 16:28]** Thế giới chuẩn bị đón năm mới 2027
- **[Dân Trí 16:28]** Ép nhân viên đi làm ngày nghỉ Tết, doanh nghiệp bị phạt tới 40 triệu đồng — Số rút ra: `40, 83, 10, 20`
- **[Tuổi Trẻ 16:27]** Mỹ chính thức rút khỏi UNESCO, để lại khoản nợ hơn 750 triệu USD — Số rút ra: `50`
- **[Dân Trí 16:26]** Chứng khoán tăng phiên cuối năm 2026, cổ phiếu ngân hàng hút dòng tiền — Số rút ra: `31, 12, 80, 17`
- **[Tuổi Trẻ 16:24]** Đình Bắc, Lê Giang Patrik đua Quả bóng vàng: Thước đo nào cho giá trị thực?
- **[VnExpress Kinh doanh 16:20]** Ông Trump ký luật cấm ôtô Trung Quốc — Số rút ra: `30, 12`
- **[Dân Trí 16:20]** Trường ĐH Kinh tế - Luật: IELTS từ 6.0 được quy đổi thành 10 điểm tiếng Anh — Số rút ra: `10, 30`
- **[Dân Trí 16:19]** Hà Nội tạm cấm, hạn chế phương tiện nhiều tuyến đường trong đêm giao thừa — Số rút ra: `18, 31, 12, 30`

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`20`** | [VnExpress Thời sự 16:17] Hà Nội gỡ vướng mặt bằng gần 20 năm trong 20 ngày | `5.9đ` (`3d`) | `7.5đ` (`T2, 26d`) | **Hợp cầu cả Lô & Đề** |
| **`50`** | [Tuổi Trẻ 16:27] Mỹ chính thức rút khỏi UNESCO, để lại khoản nợ hơn 750 triệu USD | `0.0đ` (`0d`) | `8.7đ` (`T5, 216d`) | **Hợp cầu Đề** |
| **`86`** | [VnExpress Thể thao 11:54] Lautaro Martinez: 'Bàn thắng của tôi sẽ được nhớ mãi như Maradona năm 1986' | `5.3đ` (`4d`) | `0.7đ` (`T4, 38d`) | **Hợp cầu Lô** |
| **`10`** | [Dân Trí 16:20] Trường ĐH Kinh tế - Luật: IELTS từ 6.0 được quy đổi thành 10 điểm tiếng Anh | `0.0đ` (`0d`) | `7.2đ` (`T1, 152d`) | **Hợp cầu Đề** |
| **`05`** | [VnExpress Kinh doanh 15:55] Chứng khoán giảm gần 205 điểm trong năm 2026 | `-1.2đ` (`10d`) | `6.0đ` (`T5, 205d`) | **Hợp cầu Đề** |
| **`11`** | [VnExpress Thời sự 15:16] Công trường APEC Phú Quốc cần thêm 11.000 lao động | `1.1đ` (`2d`) | `5.8đ` (`T2, 18d`) | **Hợp cầu Đề** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `19` | [VietNamNet 14:25] Cô gái 19 tuổi bị đánh khi đi bộ trên vỉa hè ở Hà Nội | `0.5đ` (`1d`) | `5.2đ` (`168d`) |
| `55` | [Dân Trí 16:30] HD SAISON chia cổ tức bằng tiền tỷ lệ 55% | `1.5đ` (`7d`) | `4.1đ` (`194d`) |
| `26` | [VietNamNet 16:01] 26 người Thái Lan thuê chung cư ở Hà Nội để hoạt động cá độ bóng đá | `2.1đ` (`5d`) | `3.8đ` (`52d`) |
| `72` | [VietNamNet 15:44] Từ di vật mang dòng chữ Việt, Đội K72 lần tìm hài cốt liệt sĩ ở Campuchia | `0.0đ` (`0d`) | `3.6đ` (`51d`) |
| `52` | [VnExpress 13:20] Vingroup đăng ký thêm 36.252 tỷ đồng tri ân người có công | `2.3đ` (`5d`) | `2.4đ` (`110d`) |
| `40` | [Dân Trí 16:28] Ép nhân viên đi làm ngày nghỉ Tết, doanh nghiệp bị phạt tới 40 triệu đồng | `1.1đ` (`2d`) | `2.6đ` (`237d`) |
| `13` | [VnExpress 14:00] Coca-Cola Foodmarks vinh danh 13 hàng quán giữ tinh hoa ẩm thực Huế | `1.5đ` (`5d`) | `0.9đ` (`130d`) |
| `36` | [Tuổi Trẻ 16:00] Vingroup đề xuất bổ sung kinh phí đền ơn đáp nghĩa thêm hơn 36.000 tỉ đồng | `1.1đ` (`4d`) | `-2.1đ` (`4d`) |
| `37` | [Tuổi Trẻ 16:10] CSGT TP.HCM xử lý 337 trường hợp xe khách vi phạm dịp cận Tết | `0.8đ` (`1d`) | `1.0đ` (`13d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`31`** (Ngày 31/12/2026): **Bẫy Gan: Đề đại gan 472d**
- **`12`** (Tháng 12): **Bẫy Gan: Lô gan 25d**
- **`30`** ([VnExpress Thời sự 12:49] TP HCM hạn chế xe gần 30 đường để bắn pháo hoa): **Bẫy Gan: Đề đại gan 315d**
