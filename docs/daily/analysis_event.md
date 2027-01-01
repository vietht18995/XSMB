# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `01/01/2027 15:54 UTC+7` | **Ngày mục tiêu:** **Thứ Sáu 01/01/2027 (Đài Hải Phòng)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(12), VnExpress Thể thao(10), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Dân Trí 15:31]** Doanh số xe máy toàn cầu năm 2026 vượt hơn 70 triệu chiếc — Số rút ra: `70, 11, 17, 56`
- **[Dân Trí 15:31]** Thuê người bán vé số giả danh thủ trưởng cảnh sát để lừa “chạy” việc
- **[Dân Trí 15:26]** Vệ tinh của sao Thổ hé lộ môi trường có thể hỗ trợ sự sống
- **[VietNamNet 15:25]** Nhà ga T2 Nội Bài được Skytrax trao chứng nhận 4 sao
- **[Dân Trí 15:25]** Vào siêu thị Nguyễn Kim trộm camera, người đàn ông trốn truy nã suốt 18 năm — Số rút ra: `18, 13`
- **[Dân Trí 15:19]** TPHCM sáp nhập trung tâm y tế 32 năm tuổi vào Bệnh viện Nhân dân Gia Định — Số rút ra: `32`
- **[Dân Trí 15:17]** Từ 2027, ngân hàng quy mô lớn phải có tổng tài sản trên 500.000 tỷ đồng
- **[VietNamNet 15:16]** Lộ diện từ ngón tay cụt một đốt, siêu trộm miền Tây sa lưới
- **[Dân Trí 15:12]** Người đàn ông lạc từ TPHCM sang Đồng Nai sau khi té đập đầu xuống nền nhà
- **[Tuổi Trẻ 15:11]** Lãnh đạo Đài Loan phản ứng với ngôn từ của Tổng thống Trump ngay ngày đầu năm mới
- **[Dân Trí 15:11]** Yêu cầu mới với các ứng dụng giao hàng khi hoạt động ở vùng phát thải thấp
- **[Dân Trí 15:10]** Vợ ôm nợ, nghẹn ngào cùng chồng liệt nửa người đón Tết trong viện — Số rút ra: `12, 58`

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`20`** | [Tuổi Trẻ 15:09] Nhập cảnh 20 giây ở Tân Sơn Nhất: Nhanh đến bất ngờ | `1.1đ` (`4d`) | `10.9đ` (`T2, 27d`) | **Hợp cầu Đề** |
| **`32`** | [Dân Trí 15:19] TPHCM sáp nhập trung tâm y tế 32 năm tuổi vào Bệnh viện Nhân dân Gia Định | `2.2đ` (`3d`) | `10.6đ` (`T5, 68d`) | **Hợp cầu Đề** |
| **`01`** | Ngày 01/01/2027 | `0.9đ` (`0d`) | `9.6đ` (`T1, 63d`) | **Hợp cầu Đề** |
| **`10`** | [VnExpress 14:00] 10 ngôi sao cần hồi sinh để cứu vãn mùa giải | `0.8đ` (`1d`) | `9.1đ` (`T1, 153d`) | **Hợp cầu Đề** |
| **`29`** | [VnExpress Thời sự 08:18] Chủ tịch Hà Nội: Năm 2027 nâng thu nhập bình quân lên 229 triệu đồng | `2.2đ` (`4d`) | `8.4đ` (`T1, 50d`) | **Hợp cầu Đề** |
| **`60`** | [VietNamNet 15:05] TPHCM, Đồng Nai nóng kỷ lục sau hơn 40 năm, Nam Bộ đối mặt xâm nhập mặn 60km | `0.5đ` (`1d`) | `7.7đ` (`T6, 41d`) | **Hợp cầu Đề** |
| **`40`** | [VietNamNet 15:05] TPHCM, Đồng Nai nóng kỷ lục sau hơn 40 năm, Nam Bộ đối mặt xâm nhập mặn 60km | `3.5đ` (`3d`) | `6.1đ` (`T4, 238d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `70` | [Dân Trí 15:31] Doanh số xe máy toàn cầu năm 2026 vượt hơn 70 triệu chiếc | `2.7đ` (`3d`) | `7.4đ` (`163d`) |
| `72` | [VnExpress Thể thao 09:47] Mẹ Ronaldo nhận xe sang trong sinh nhật tuổi 72 | `0.0đ` (`0d`) | `6.3đ` (`52d`) |
| `64` | [Tuổi Trẻ 14:56] Thường trực Thành ủy Hà Nội yêu cầu xử lý 364 bãi giữ xe không phép, giải tỏa nhanh chợ cóc | `0.8đ` (`1d`) | `5.5đ` (`242d`) |
| `13` | [VietNamNet 11:07] Cận cảnh nơi ở mới của 13 con hổ sau khi rời khu nuôi nhốt chật hẹp | `3.1đ` (`6d`) | `2.0đ` (`131d`) |
| `25` | [Dân Trí 15:03] Nghệ An khởi công dự án 1.325 tỷ đồng ngày đầu năm | `1.5đ` (`1d`) | `2.0đ` (`46d`) |
| `18` | [Dân Trí 15:25] Vào siêu thị Nguyễn Kim trộm camera, người đàn ông trốn truy nã suốt 18 năm | `0.0đ` (`0d`) | `1.0đ` (`79d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`30`** ([VietNamNet 10:51] 5 người bị khởi tố trong vụ án hóa đơn hơn 30 tỷ đồng): **Bẫy Gan: Đề đại gan 316d**
- **`12`** ([VnExpress Thời sự 06:00] TP HCM dự kiến khởi công đồng loạt 12 dự án đầu năm): **Bẫy Gan: Lô gan 26d**
