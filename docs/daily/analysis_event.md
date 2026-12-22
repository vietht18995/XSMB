# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `22/12/2026 23:32 UTC+7` | **Ngày mục tiêu:** **Thứ Ba 22/12/2026 (Đài Quảng Ninh)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(12), VnExpress Kinh doanh(12), VnExpress Thể thao(12), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Lịch sử Việt Nam 00:00]** Ngày thành lập Quân đội Nhân dân Việt Nam (22/12/1944) (Kỷ niệm 82 năm) — Số rút ra: `22, 12, 82, 44`
- **[VietNamNet 23:03]** Công an TPHCM tiếp nhận 26 công dân bị Mỹ trục xuất — Số rút ra: `26`
- **[Dân Trí 22:44]** Cuộc sống ở nơi lạnh nhất thế giới
- **[Tuổi Trẻ 22:29]** Phu nhân Ngô Phương Ly tham dự các hoạt động ngoại giao văn hóa tại Thái Lan — Số rút ra: `22, 12, 50`
- **[Tuổi Trẻ 22:08]** Cựu Thủ tướng Netanyahu từng muốn tấn công Iran ngay trước khi mất quyền
- **[Dân Trí 22:07]** Bộ trưởng Ukraine sắp từ chức, thông báo sẽ gia nhập quân đội — Số rút ra: `22, 12`
- **[Tuổi Trẻ 22:05]** Tổng thống Zelensky cải tổ ngoại giao quy mô lớn, chọn đại sứ mới tại Mỹ
- **[Dân Trí 22:02]** 3 đối tượng phá két sắt trộm tiền công đức ở Phú Thọ
- **[Tuổi Trẻ 21:53]** Để du lịch Việt Nam tăng tốc, doanh nghiệp phải xanh hơn, số hóa sâu hơn — Số rút ra: `45, 50`
- **[Dân Trí 21:52]** Thông điệp xúc động của thẩm phán Mỹ với người ngồi tù oan 20 năm — Số rút ra: `20`
- **[Tuổi Trẻ 21:49]** 'Hoàng tử ballad' Shayne Ward ăn nem, đeo túi bún đậu mắm tôm sau Sao nhập ngũ concert day 3
- **[Tuổi Trẻ 21:46]** TP.HCM sẵn sàng tăng 2-3 lần lượng hàng phục vụ Tết, siết chất lượng hàng siêu thị, chợ... — Số rút ra: `30, 10`

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`91`** | [VnExpress Thể thao 18:25] Cuộc đua 91 m kéo dài hơn 160 năm ở Anh | `2.0đ` (`1d`) | `13.0đ` (`T0, 23d`) | **Hợp cầu Đề** |
| **`19`** | [VnExpress 17:16] Bà chủ TH True Milk và người nhà nắm gần 19% vốn Ngân hàng Bắc Á | `4.0đ` (`3d`) | `13.0đ` (`T0, 159d`) | **Hợp cầu Đề** |
| **`17`** | [VnExpress 17:14] Điểm tin 17h: Hà Nội cấm xe ôm công nghệ chạy xăng vào vùng phát thải thấp | TP HCM dự kiến không bắt buộc đổi xe xăng đạt chuẩn | `3.5đ` (`3d`) | `12.5đ` (`T8, 50d`) | **Hợp cầu Đề** |
| **`82`** | Kỷ niệm 82 năm — Ngày thành lập Quân đội Nhân dân Việt Nam (22/12/1944) | `1.5đ` (`5d`) | `10.0đ` (`T0, 258d`) | **Hợp cầu Đề** |
| **`44`** | Năm 1944 — Ngày thành lập Quân đội Nhân dân Việt Nam (22/12/1944) | `1.5đ` (`8d`) | `10.0đ` (`T8, 96d`) | **Hợp cầu Đề** |
| **`26`** | [VietNamNet 23:03] Công an TPHCM tiếp nhận 26 công dân bị Mỹ trục xuất | `2.0đ` (`9d`) | `10.0đ` (`T8, 43d`) | **Hợp cầu Đề** |
| **`12`** | Tháng 12 | `-2.0đ` (`16d`) | `9.5đ` (`T3, 22d`) | **Hợp cầu Đề (CẤM Lô gan)** |
| **`31`** | [VnExpress Kinh doanh 13:23] Vinatex lãi cao nhất trong 31 năm | `6.0đ` (`6d`) | `3.5đ` (`T4, 463d`) | **Hợp cầu Lô (CẤM Đề đại gan)** |
| **`40`** | [VnExpress Kinh doanh 07:08] Việt Nam vươn xa đến đâu sau 40 năm Đổi mới? | `5.5đ` (`3d`) | `7.5đ` (`T4, 228d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `15` | [VnExpress Thể thao 11:44] Man City có thể biết số phận vụ 115 cáo buộc vào ngày 20/1 | `2.5đ` (`1d`) | `8.5đ` (`33d`) |
| `23` | [VietNamNet 20:25] Xác minh ngôi mộ tập thể nghi chôn cất 23 liệt sĩ | `1.0đ` (`0d`) | `7.5đ` (`14d`) |
| `60` | [VnExpress Thể thao 18:25] Cuộc đua 91 m kéo dài hơn 160 năm ở Anh | `2.5đ` (`0d`) | `7.0đ` (`31d`) |
| `22` | Ngày 22/12/2026 | `0.0đ` (`0d`) | `6.0đ` (`90d`) |
| `20` | [Dân Trí 21:52] Thông điệp xúc động của thẩm phán Mỹ với người ngồi tù oan 20 năm | `1.5đ` (`6d`) | `6.0đ` (`17d`) |
| `77` | [Tuổi Trẻ 21:27] Đối thủ chính trị lớn nhất của Tổng thống Thổ Nhĩ Kỳ đối mặt án tù đến... 377 năm | `1.5đ` (`0d`) | `5.0đ` (`12d`) |
| `02` | [Dân Trí 21:08] Lãnh đạo Lâm Đồng yêu cầu tập trung thi công 2 cao tốc trọng điểm | `0.5đ` (`1d`) | `5.0đ` (`26d`) |
| `13` | [Tuổi Trẻ 21:14] Bảng xếp hạng V-League sau vòng 13: Nam Định xây chắc ngôi đầu | `2.0đ` (`9d`) | `4.5đ` (`121d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- Không có số sự kiện nào dính bẫy gan nặng hôm nay.
