# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `23/12/2026 23:22 UTC+7` | **Ngày mục tiêu:** **Thứ Tư 23/12/2026 (Đài Bắc Ninh)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(12), VnExpress Kinh doanh(12), VnExpress Thể thao(12), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[VietNamNet 22:34]** Làm giả sổ đỏ, lừa đảo hơn 13 tỷ đồng ở Hà Nội — Số rút ra: `13, 25`
- **[Tuổi Trẻ 22:29]** Trung tâm TP.HCM về đêm: Tiệc ánh sáng những ngày cuối năm
- **[Dân Trí 22:26]** Giới hạn của AI đang trở thành giới hạn về năng lượng
- **[Dân Trí 22:20]** Làm giả sổ đỏ, 2 người đàn ông lừa đảo hơn 13 tỷ đồng — Số rút ra: `13, 03`
- **[Dân Trí 22:16]** Kiến nghị tự động đóng mã số thuế với doanh nghiệp ngừng hoạt động
- **[VnExpress Kinh doanh 22:15]** Việt Nam hướng tới kim ngạch xuất nhập khẩu 1.450 tỷ USD năm 2027 — Số rút ra: `50, 15`
- **[Tuổi Trẻ 22:06]** Việt Nam - Nhật Bản tổ chức Đối thoại Ngoại giao và Quốc phòng cấp Thứ trưởng lần thứ hai
- **[Dân Trí 22:06]** Tối 23/12, giá vàng giảm nhanh khi thước đo lạm phát Fed vẫn neo cao — Số rút ra: `23, 12, 80, 11`
- **[Tuổi Trẻ 21:56]** Đỗ Cẩm Ly mang trang phục pháo hoa đến Miss Cosmo 2026, Ngọc Châu kỳ vọng top 2
- **[Tuổi Trẻ 21:51]** Người trồng đào Nhật Tân tất bật tuốt lá đón Tết, lo nhất chuyện nắng mưa
- **[VietNamNet 21:51]** Thanh tra Chính phủ phát hiện sai phạm trong quản lý đất, thoái vốn tại LILAMA
- **[Tuổi Trẻ 21:50]** Tòa trả hồ sơ để điều tra bổ sung vụ gây rối tại bệnh viện Anh Minh

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`41`** | [VnExpress 13:52] Thu hồi 41 loại mỹ phẩm do một công ty ở Hà Nội sản xuất | `10.5đ` (`4d`) | `10.0đ` (`T5, 7d`) | **Hợp cầu cả Lô & Đề** |
| **`18`** | [VnExpress Kinh doanh 14:47] 176.000 tỷ đồng đã giải ngân cho 18 dự án lớn | `4.0đ` (`4d`) | `12.5đ` (`T9, 70d`) | **Hợp cầu Đề** |
| **`12`** | Tháng 12 | `-2.0đ` (`17d`) | `10.0đ` (`T3, 23d`) | **Hợp cầu Đề (CẤM Lô gan)** |
| **`13`** | [VietNamNet 22:34] Làm giả sổ đỏ, lừa đảo hơn 13 tỷ đồng ở Hà Nội | `3.5đ` (`10d`) | `9.5đ` (`T4, 122d`) | **Hợp cầu Đề** |
| **`09`** | [VietNamNet 19:15] Tòa trả hồ sơ, yêu cầu làm rõ hành vi của Hoa hậu Quý bà thành đạt 2009 | `5.0đ` (`4d`) | `9.0đ` (`T9, 63d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `11` | [VietNamNet 19:52] Triệt phá băng trộm chó, phát hiện ổ ma túy Etomidate, khởi tố 11 bị can | `3.0đ` (`1d`) | `8.5đ` (`10d`) |
| `20` | [Dân Trí 21:23] Khởi tố đối tượng sản xuất hơn 220kg pháo nổ trái phép | `3.0đ` (`7d`) | `8.0đ` (`18d`) |
| `23` | Ngày 23/12/2026 | `1.0đ` (`0d`) | `7.5đ` (`15d`) |
| `60` | [VietNamNet 18:44] Cựu TGĐ VTM khai chuyện lựa chọn nhà thầu Trung Quốc với giá 160 triệu USD | `2.0đ` (`1d`) | `7.5đ` (`32d`) |
| `02` | [VietNamNet 18:10] Người phụ nữ chiếm đoạt gần 2 tỷ đồng với chiêu hứa làm sổ đỏ trong 135 ngày | `3.0đ` (`2d`) | `7.5đ` (`27d`) |
| `10` | [Tuổi Trẻ 21:01] Tùng Nguyễn 10 năm đắm đuối phố, hoa | `1.5đ` (`4d`) | `7.0đ` (`144d`) |
| `32` | [VietNamNet 21:24] Không khí lạnh mạnh sắp tràn về, 32 tỉnh thành cần sẵn sàng ứng phó | `2.5đ` (`0d`) | `6.5đ` (`59d`) |
| `76` | [VnExpress Kinh doanh 14:47] 176.000 tỷ đồng đã giải ngân cho 18 dự án lớn | `3.5đ` (`3d`) | `5.5đ` (`242d`) |
| `50` | [VnExpress Kinh doanh 22:15] Việt Nam hướng tới kim ngạch xuất nhập khẩu 1.450 tỷ USD năm 2027 | `3.0đ` (`6d`) | `4.5đ` (`208d`) |
| `35` | [VietNamNet 18:10] Người phụ nữ chiếm đoạt gần 2 tỷ đồng với chiêu hứa làm sổ đỏ trong 135 ngày | `3.0đ` (`1d`) | `4.5đ` (`1d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`30`** ([VnExpress 14:00] 30 năm Masan xây hệ sinh thái từ tiêu dùng đến mạng lưới bán lẻ): **Bẫy Gan: Đề đại gan 307d**
- **`27`** ([VnExpress Thời sự 10:19] Mỗi nhà một ngọn nến tri ân tối 27/7): **Bẫy Gan: Đề đại gan 339d**
