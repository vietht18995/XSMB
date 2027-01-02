# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `02/01/2027 17:12 UTC+7` | **Ngày mục tiêu:** **Thứ Bảy 02/01/2027 (Đài Nam Định)**
- **Nguồn RSS đã quét:** VnExpress(0), VnExpress Thời sự(11), VnExpress Kinh doanh(6), VnExpress Thể thao(9), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[VnExpress Thời sự 17:00]** Người kể chuyện dưới đáy biển bằng ảnh — Số rút ra: `10`
- **[Dân Trí 16:46]** Loạt chỉ đạo mới của Chính phủ: Kéo dài ưu đãi thuế xăng dầu
- **[Dân Trí 16:44]** Hang Sơn Đoòng có đường vào mới, khách 2 lần vượt khối nhũ khổng lồ
- **[Dân Trí 16:42]** Phản ứng của cộng đồng quốc tế sau khi Mỹ - Israel nối lại tập kích Iran
- **[Dân Trí 16:37]** Chàng trai viết đơn ra trận năm 17 tuổi “đi vẻ vang, về vinh quang” — Số rút ra: `17, 54`
- **[Dân Trí 16:30]** Chỉ đạo mới về điều chỉnh thời gian thực hiện dự án sân bay Long Thành
- **[Dân Trí 16:27]** Người phụ nữ được tỷ phú Elon Musk nắm tay, dự tiệc của Tổng thống Mỹ
- **[VietNamNet 16:26]** Công an điều tra vụ 2 người tử vong trong hầm nước thải ở TPHCM
- **[Dân Trí 16:23]** Bí mật về chiếc dép của nam sinh được tiết lộ và chuyện cảm động phía sau
- **[Dân Trí 16:16]** Khởi tố 5 người xô xát, đánh nhau tại quán bia
- **[Dân Trí 16:07]** "Mẹ của mọi loại bom": Vũ khí phi hạt nhân mạnh nhất Mỹ ném xuống Iran
- **[Dân Trí 16:02]** Thuế mới có hiệu lực, giá bia và nước ngọt chịu áp lực tăng trước Tết Nguyên đán — Số rút ra: `70`

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`14`** | [Tuổi Trẻ 14:25] Tìm thấy hộp cơm khắc chữ 'Quốc Hùng, Bàn, B14-18' tại nơi khai quật hài cốt liệt sĩ ở Đà Nẵng | `3.1đ` (`6d`) | `10.0đ` (`T5, 55d`) | **Hợp cầu Đề** |
| **`20`** | [VnExpress Thời sự 09:00] Hoàng mai 120 tuổi khoe sắc sớm | `0.4đ` (`0d`) | `8.1đ` (`T2, 28d`) | **Hợp cầu Đề** |
| **`19`** | [Tuổi Trẻ 14:21] Hơn 1,19 triệu thí sinh thi sát hạch lái xe tại TP.HCM năm 2026, tỉ lệ đạt 62% | `2.2đ` (`3d`) | `7.6đ` (`T0, 170d`) | **Hợp cầu Đề** |
| **`38`** | [VietNamNet 05:02] TPHCM dự kiến khởi công 12 dự án vốn hơn 38.600 tỷ đồng đầu năm mới 2027 | `5.0đ` (`7d`) | `2.5đ` (`T1, 76d`) | **Hợp cầu Lô** |
| **`17`** | [Dân Trí 16:37] Chàng trai viết đơn ra trận năm 17 tuổi “đi vẻ vang, về vinh quang” | `0.0đ` (`0d`) | `7.2đ` (`T8, 61d`) | **Hợp cầu Đề** |
| **`02`** | Ngày 02/01/2027 | `1.1đ` (`2d`) | `7.1đ` (`T2, 37d`) | **Hợp cầu Đề** |
| **`01`** | Tháng 01 | `0.0đ` (`1d`) | `6.7đ` (`T1, 64d`) | **Hợp cầu Đề** |
| **`60`** | [VietNamNet 15:37] Bán trọn cây 160 vé số ở Tây Ninh, khách trúng 39,2 tỷ đồng | `3.7đ` (`2d`) | `5.4đ` (`T6, 42d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `39` | [VietNamNet 15:37] Bán trọn cây 160 vé số ở Tây Ninh, khách trúng 39,2 tỷ đồng | `1.5đ` (`1d`) | `6.5đ` (`31d`) |
| `12` | [VietNamNet 05:02] TPHCM dự kiến khởi công 12 dự án vốn hơn 38.600 tỷ đồng đầu năm mới 2027 | `0.0đ` (`0d`) | `6.0đ` (`33d`) |
| `18` | [Tuổi Trẻ 14:25] Tìm thấy hộp cơm khắc chữ 'Quốc Hùng, Bàn, B14-18' tại nơi khai quật hài cốt liệt sĩ ở Đà Nẵng | `0.0đ` (`1d`) | `3.7đ` (`80d`) |
| `16` | [VietNamNet 15:12] Tàu cá chở 16 người bốc cháy trên biển | `2.2đ` (`3d`) | `-0.2đ` (`7d`) |
| `25` | [VnExpress Thể thao 15:16] Cuộc cải cách lớn nhất của FIFA về chuyển nhượng trong 25 năm | `1.1đ` (`2d`) | `2.6đ` (`47d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`62`** ([Tuổi Trẻ 14:21] Hơn 1,19 triệu thí sinh thi sát hạch lái xe tại TP.HCM năm 2026, tỉ lệ đạt 62%): **Bẫy Gan: Đề đại gan 338d**
- **`05`** ([VnExpress Thời sự 09:51] Miền Bắc rét sâu, Mẫu Sơn xuống 4,5 độ C): **Bẫy Gan: Lô gan 12d**
- **`27`** ([VnExpress Kinh doanh 00:12] Elon Musk có thêm gần 227 tỷ USD năm 2026): **Bẫy Gan: Đề đại gan 349d**
