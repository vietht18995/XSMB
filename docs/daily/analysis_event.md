# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `23/12/2026 17:30 UTC+7` | **Ngày mục tiêu:** **Thứ Tư 23/12/2026 (Đài Bắc Ninh)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(12), VnExpress Kinh doanh(9), VnExpress Thể thao(12), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Dân Trí 17:21]** Chính phủ bổ sung đơn vị tham gia giám định ADN liệt sĩ, thêm nhiều chế độ
- **[Dân Trí 17:18]** Bộ đội Đà Nẵng vận khí công dùng yết hầu đẩy xe 7 chỗ
- **[Dân Trí 17:15]** Bịa chuyện con bị bắt cóc ở cổng trường, bố bị phạt 15 triệu đồng — Số rút ra: `15`
- **[Dân Trí 17:02]** Vé tàu Tết chiều Hà Nội - Sài Gòn giảm giá tới 80% — Số rút ra: `80, 94`
- **[Dân Trí 17:02]** Đài Loan: Xôn xao "cây thông Noel" từ 3.000 viên sỏi mật của bệnh nhân
- **[Dân Trí 17:01]** Sơ bộ phương án tái định cư dự án Công viên Safari Ba Vì
- **[Dân Trí 17:00]** MobiFone hợp tác VTVCab cung cấp gói internet tốc độ cao, truyền hình đa dạng
- **[Dân Trí 16:59]** TPHCM đón "mưa vàng" giải nhiệt sau nhiều ngày oi nắng — Số rút ra: `23, 12`
- **[Tuổi Trẻ 16:54]** Ngành thép Ukraine tê liệt, quê nhà Tổng thống Zelensky có nguy cơ mất 50.000 việc làm — Số rút ra: `50`
- **[Dân Trí 16:52]** Cao tốc Cao Bồ - Mai Sơn cho phép xe chạy tối đa 100km/h — Số rút ra: `29`
- **[Dân Trí 16:51]** Hàng Tết đầy ắp các siêu thị, chợ ở TPHCM, chờ khách mua — Số rút ra: `30, 15`
- **[Tuổi Trẻ 16:48]** Cuối năm sốt xuất huyết phía Nam vẫn phức tạp, chủng DENV-3 tái xuất sau 7 năm — Số rút ra: `35, 60`

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`18`** | [VnExpress Kinh doanh 14:47] 176.000 tỷ đồng đã giải ngân cho 18 dự án lớn | `4.0đ` (`4d`) | `12.5đ` (`T9, 70d`) | **Hợp cầu Đề** |
| **`12`** | Tháng 12 | `-2.0đ` (`17d`) | `10.0đ` (`T3, 23d`) | **Hợp cầu Đề (CẤM Lô gan)** |
| **`17`** | [VnExpress Thể thao 00:00] Bóng đá Italy và nghịch lý sau tuổi 17 | `1.5đ` (`4d`) | `10.0đ` (`T8, 51d`) | **Hợp cầu Đề** |
| **`13`** | [VnExpress Thể thao 12:00] Việt Nam tổ chức giải golf có quỹ thưởng 13 tỷ đồng | `3.5đ` (`10d`) | `9.5đ` (`T4, 122d`) | **Hợp cầu Đề** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `20` | [VnExpress 14:12] Châu Nhuận Phát ăn nửa bát cơm sáng để 'sống thọ 120 tuổi' | `3.0đ` (`7d`) | `8.0đ` (`18d`) |
| `23` | Ngày 23/12/2026 | `1.0đ` (`0d`) | `7.5đ` (`15d`) |
| `08` | [Dân Trí 16:46] 400 lao động bị nợ lương 5,8 tỷ đồng, giám đốc không thể liên hệ | `3.0đ` (`1d`) | `7.5đ` (`9d`) |
| `15` | [Dân Trí 17:15] Bịa chuyện con bị bắt cóc ở cổng trường, bố bị phạt 15 triệu đồng | `1.5đ` (`2d`) | `7.0đ` (`34d`) |
| `10` | [Tuổi Trẻ 16:45] Hạ tầng chiến lược TP.HCM chào 2027 - Bài 2: Đường nối xa lộ Hà Nội - vành đai 3 TP.HCM rút ngắn 9km, tiết kiệm 310 tỉ đồng/năm | `1.5đ` (`4d`) | `7.0đ` (`144d`) |
| `56` | [VietNamNet 14:55] Hai người phụ nữ 56 tuổi chở thùng bột đi lừa khắp tỉnh bằng thủ đoạn quen thuộc | `2.0đ` (`0d`) | `5.5đ` (`67d`) |
| `76` | [VnExpress Kinh doanh 14:47] 176.000 tỷ đồng đã giải ngân cho 18 dự án lớn | `3.5đ` (`3d`) | `5.5đ` (`242d`) |
| `25` | [VietNamNet 15:00] Khởi tố nam thanh niên 25 tuổi quan hệ với bé gái lớp 8 | `3.5đ` (`4d`) | `5.0đ` (`37d`) |
| `50` | [Tuổi Trẻ 16:54] Ngành thép Ukraine tê liệt, quê nhà Tổng thống Zelensky có nguy cơ mất 50.000 việc làm | `3.0đ` (`6d`) | `4.5đ` (`208d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`80`** ([Dân Trí 17:02] Vé tàu Tết chiều Hà Nội - Sài Gòn giảm giá tới 80%): **Bẫy Gan: Lô gan 12d**
- **`27`** ([VnExpress Thời sự 10:19] Mỗi nhà một ngọn nến tri ân tối 27/7): **Bẫy Gan: Đề đại gan 339d**
- **`30`** ([VnExpress Kinh doanh 09:00] 30 năm từ mở rộng đến hỗ trợ chuỗi cung ứng của Masan): **Bẫy Gan: Đề đại gan 307d**
