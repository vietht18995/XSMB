# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `02/01/2027 17:28 UTC+7` | **Ngày mục tiêu:** **Thứ Bảy 02/01/2027 (Đài Nam Định)**
- **Nguồn RSS đã quét:** VnExpress(0), VnExpress Thời sự(11), VnExpress Kinh doanh(6), VnExpress Thể thao(9), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Tuổi Trẻ 17:12]** Kép cải lương Trọng Nhân lại tiếp tục hát Lương Sơn Bá trong Gánh hát về khuya
- **[Tuổi Trẻ 17:09]** Viện kiểm sát nhân dân tối cao nói gì về đề xuất xét xử trực tuyến cả những vụ án hàng trăm bị cáo?
- **[Tuổi Trẻ 17:08]** Mỹ và Israel không kích Iran: Nhiều đường bay ở Trung Đông tê liệt
- **[Tuổi Trẻ 17:02]** Họa sĩ Nguyễn Văn Thiệu và những thanh nhã còn lại
- **[VnExpress Thời sự 17:00]** Người kể chuyện dưới đáy biển bằng ảnh — Số rút ra: `10`
- **[Tuổi Trẻ 16:50]** Thanh niên TP.HCM xóa quảng cáo trái phép, làm đẹp phố phường chào năm mới
- **[Tuổi Trẻ 16:49]** Bắt tạm giam bị can khai thác cát trái phép trên sông Thu Bồn — Số rút ra: `32`
- **[Dân Trí 16:46]** Loạt chỉ đạo mới của Chính phủ: Kéo dài ưu đãi thuế xăng dầu
- **[Dân Trí 16:44]** Hang Sơn Đoòng có đường vào mới, khách 2 lần vượt khối nhũ khổng lồ
- **[Dân Trí 16:42]** Phản ứng của cộng đồng quốc tế sau khi Mỹ - Israel nối lại tập kích Iran
- **[Dân Trí 16:37]** Chàng trai viết đơn ra trận năm 17 tuổi “đi vẻ vang, về vinh quang” — Số rút ra: `17, 54`
- **[Dân Trí 16:30]** Chỉ đạo mới về điều chỉnh thời gian thực hiện dự án sân bay Long Thành

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`20`** | [VnExpress Thời sự 09:00] Hoàng mai 120 tuổi khoe sắc sớm | `0.4đ` (`0d`) | `12.3đ` (`T2, 28d`) | **Hợp cầu Đề** |
| **`84`** | [Tuổi Trẻ 16:16] Hà Nội đính chính kết quả xét thăng hạng giáo viên: 84 người đỗ thành trượt, 74 người trượt thành đỗ | `-3.5đ` (`12d`) | `11.5đ` (`T2, 199d`) | **Hợp cầu Đề (CẤM Lô gan)** |
| **`02`** | Ngày 02/01/2027 | `1.1đ` (`2d`) | `11.3đ` (`T2, 37d`) | **Hợp cầu Đề** |
| **`17`** | [Dân Trí 16:37] Chàng trai viết đơn ra trận năm 17 tuổi “đi vẻ vang, về vinh quang” | `0.0đ` (`0d`) | `11.3đ` (`T8, 61d`) | **Hợp cầu Đề** |
| **`12`** | [VietNamNet 05:02] TPHCM dự kiến khởi công 12 dự án vốn hơn 38.600 tỷ đồng đầu năm mới 2027 | `0.0đ` (`0d`) | `10.2đ` (`T3, 33d`) | **Hợp cầu Đề** |
| **`39`** | [VietNamNet 15:37] Bán trọn cây 160 vé số ở Tây Ninh, khách trúng 39,2 tỷ đồng | `1.5đ` (`1d`) | `9.5đ` (`T2, 31d`) | **Hợp cầu Đề** |
| **`60`** | [VietNamNet 15:37] Bán trọn cây 160 vé số ở Tây Ninh, khách trúng 39,2 tỷ đồng | `3.7đ` (`2d`) | `8.3đ` (`T6, 42d`) | **Hợp cầu Lô** |
| **`38`** | [VietNamNet 05:02] TPHCM dự kiến khởi công 12 dự án vốn hơn 38.600 tỷ đồng đầu năm mới 2027 | `5.0đ` (`7d`) | `5.0đ` (`T1, 76d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `04` | [Tuổi Trẻ 16:14] Những cách đón năm 2027 kỳ lạ: Lao xuống biển lạnh 4 độ C, tiễn mặt trời đi, ‘đốt cháy lâu đài’ | `3.0đ` (`2d`) | `9.1đ` (`30d`) |
| `01` | Tháng 01 | `0.0đ` (`1d`) | `8.4đ` (`64d`) |
| `25` | [VnExpress Thể thao 15:16] Cuộc cải cách lớn nhất của FIFA về chuyển nhượng trong 25 năm | `1.1đ` (`2d`) | `4.4đ` (`47d`) |
| `16` | [VietNamNet 15:12] Tàu cá chở 16 người bốc cháy trên biển | `2.2đ` (`3d`) | `2.4đ` (`7d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`74`** ([Tuổi Trẻ 16:16] Hà Nội đính chính kết quả xét thăng hạng giáo viên: 84 người đỗ thành trượt, 74 người trượt thành đỗ): **Bẫy Gan: Đề đại gan 336d**
- **`05`** ([VnExpress Thời sự 09:51] Miền Bắc rét sâu, Mẫu Sơn xuống 4,5 độ C): **Bẫy Gan: Lô gan 12d**
- **`27`** ([VnExpress Kinh doanh 00:12] Elon Musk có thêm gần 227 tỷ USD năm 2026): **Bẫy Gan: Đề đại gan 349d**
