# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `29/12/2026 17:01 UTC+7` | **Ngày mục tiêu:** **Thứ Ba 29/12/2026 (Đài Quảng Ninh)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(12), VnExpress Kinh doanh(12), VnExpress Thể thao(12), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Tuổi Trẻ 16:50]** Trồng cà phê, đừng thấy giá xuống mà giảm phân bón, bớt chăm cây
- **[Tuổi Trẻ 16:43]** Cục CSGT mở bình luận bằng clip, hình ảnh để tiếp nhận phản ánh giao thông trên Facebook
- **[Tuổi Trẻ 16:43]** Vượt Thái Lan về GDP theo sức mua: Phép thử năng lực nội sinh của Việt Nam
- **[VietNamNet 16:40]** &apos;Tế Điên Nam Định&apos; bị tuyên phạt 4 năm tù
- **[Tuổi Trẻ 16:37]** 'Tế điên Nam Định' bị phạt 4 năm tù vì livestream xuyên tạc về trại giam
- **[Tuổi Trẻ 16:36]** Đề xuất đặc biệt dành cho con em người dân bị thu hồi đất ở vùng Cái Sắn, Cần Thơ
- **[Tuổi Trẻ 16:32]** Giám đốc công ty an ninh mạng Nga bị cáo buộc giúp Ukraine thu thập tin tình báo
- **[Tuổi Trẻ 16:30]** Bệnh viện Hoàn Mỹ Cửu Long: Tiếp nhận cấp cứu tận nơi 24/7 — Số rút ra: `16, 20`
- **[Tuổi Trẻ 16:30]** Công đoàn Hà Nội thành lập gần 4.000 công đoàn cơ sở, đạt gần 1.000% chỉ tiêu — Số rút ra: `88, 00`
- **[Tuổi Trẻ 16:20]** Công an Đồng Nai khởi tố người chồng hành hạ vợ
- **[Tuổi Trẻ 16:19]** Tân Nhựt khánh thành 3 tuyến đường, vượt tiến độ 2 tháng — Số rút ra: `29, 12, 75`
- **[Tuổi Trẻ 16:18]** Deva Cassel: Mỹ nhân đẹp nhất thế giới năm 2026

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`29`** | Ngày 29/12/2026 | `0.5đ` (`1d`) | `8.9đ` (`T1, 47d`) | **Hợp cầu Đề** |
| **`10`** | [VnExpress 13:13] 10 màn phá đám của động vật trong thể thao năm 2026 | `4.7đ` (`4d`) | `8.2đ` (`T1, 150d`) | **Hợp cầu cả Lô & Đề** |
| **`17`** | [VnExpress Thể thao 10:59] Alcaraz lỡ cơ hội kiếm 6 triệu USD khi đứt mạch 17 trận thắng | `1.8đ` (`10d`) | `6.9đ` (`T8, 57d`) | **Hợp cầu Đề** |
| **`70`** | [Dân Trí 15:11] Hơn 70% người Việt trưởng thành đã có chữ ký số hoặc chữ ký điện tử | `4.4đ` (`0d`) | `6.1đ` (`T7, 160d`) | **Hợp cầu Lô** |
| **`50`** | [VnExpress Thời sự 07:36] 50 cầu Hy Vọng được xây mới năm 2026 | `1.1đ` (`2d`) | `6.2đ` (`T5, 214d`) | **Hợp cầu Đề** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `39` | [VnExpress Thể thao 16:04] Messi ở tuổi 39 vẫn vượt Mbappe, Haaland và Yamal | `2.4đ` (`1d`) | `5.9đ` (`27d`) |
| `20` | [VnExpress Kinh doanh 14:46] 'Ông lớn' ngành cao su thu bình quân mỗi ngày hơn 120 tỷ đồng | `0.0đ` (`1d`) | `5.8đ` (`24d`) |
| `18` | [VnExpress Thời sự 05:00] 18 tuyến metro TP HCM sẽ đi qua những đâu? | `1.1đ` (`4d`) | `3.0đ` (`76d`) |
| `48` | [VietNamNet 14:59] Cuộc hội ngộ đặc biệt sau 48 năm của 4 người lính từng chung chiến trường | `1.1đ` (`3d`) | `2.9đ` (`250d`) |
| `11` | [VietNamNet 14:01] Danh tính đối tượng nhiều lần xâm hại thiếu nữ sinh năm 2011 ở Phú Thọ | `1.5đ` (`0d`) | `2.1đ` (`16d`) |
| `22` | [Dân Trí 15:14] Kiểm toán Nhà nước chuyển cơ quan điều tra 22 vụ việc có dấu hiệu hình sự | `1.2đ` (`0d`) | `-2.0đ` (`5d`) |
| `08` | [VnExpress Kinh doanh 00:03] Giá đồng leo thang, nhập khẩu lần đầu vượt 6,8 tỷ USD | `0.5đ` (`1d`) | `1.7đ` (`15d`) |
| `25` | [VnExpress Thể thao 07:14] 25 năm thăng trầm của sân Mỹ Đình | `0.0đ` (`1d`) | `-0.3đ` (`43d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`12`** (Tháng 12): **Bẫy Gan: Lô gan 23d**
- **`30`** ([Dân Trí 15:38] Tình bạn hơn 30 năm của thiên tài Trung Quốc và Elon Musk): **Bẫy Gan: Lô gan 16d, Đề đại gan 313d**
- **`07`** ([VnExpress Kinh doanh 05:52] Người Mỹ chi 7 tỷ USD mua đồ chơi 'hộp mù'): **Bẫy Gan: Đề đại gan 466d**
