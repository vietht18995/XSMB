# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `26/12/2026 15:32 UTC+7` | **Ngày mục tiêu:** **Thứ Bảy 26/12/2026 (Đài Nam Định)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(11), VnExpress Kinh doanh(5), VnExpress Thể thao(8), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[VnExpress Kinh doanh 15:11]** Cục Thuế: Kiều bào yên tâm về quê ăn Tết, thăm thân
- **[Tuổi Trẻ 14:59]** Chi 6 triệu vượt biên sang Lào, 'thay tên đổi họ' trốn truy nã suốt 5 năm, nay bị bắt
- **[Dân Trí 14:59]** Cầu thủ gốc Việt đắt giá nhất thế giới bất ngờ trở về Việt Nam đá phủi
- **[Dân Trí 14:56]** Nhìn lại năm 2026: Phú Quốc thăng hạng trên bản đồ du lịch toàn cầu
- **[Dân Trí 14:53]** Nhiều nhà xe giảm giá vé, có tuyến lại tăng 100.000 đồng dịp Tết Dương lịch
- **[Tuổi Trẻ 14:51]** Vĩnh Long: diện tích tôm nuôi bị bệnh chiếm 1,46% — Số rút ra: `46, 10`
- **[Dân Trí 14:50]** Phòng khám đông y hoạt động trái quy định, lừa đảo khách hàng
- **[Dân Trí 14:49]** Thu hồi giấy phép phân phối xăng dầu của một doanh nghiệp
- **[Tuổi Trẻ 14:48]** Góc phố Chợ Lớn nhộn nhịp nàng thơ mặc sườn xám, áo dài đến tiệm nước mát chụp ảnh
- **[VnExpress Thời sự 14:41]** Ôtô 5 chỗ bị tàu hỏa tông văng khi đi vào đường cấm
- **[VnExpress Thể thao 14:40]** Diện mạo của Real sáu tháng dưới thời Mourinho
- **[Dân Trí 14:39]** Đại úy công an mặt lấm lem khi chữa cháy gây sốt mạng xã hội

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`31`** | [VnExpress Thời sự 10:13] Cao tốc Biên Hòa - Vũng Tàu thông xe toàn tuyến trước 31/12 | `8.0đ` (`10d`) | `5.5đ` (`T4, 467d`) | **Hợp cầu Lô (CẤM Đề đại gan)** |
| **`40`** | [VietNamNet 05:21] Những công trình làm nên vóc dáng Việt Nam sau 40 năm Đổi mới | `5.5đ` (`7d`) | `11.0đ` (`T4, 232d`) | **Hợp cầu cả Lô & Đề** |
| **`70`** | [Dân Trí 13:31] Lũ bùn kinh hoàng tại Peru khiến hơn 70 người thiệt mạng | `3.0đ` (`3d`) | `9.5đ` (`T7, 157d`) | **Hợp cầu Đề** |
| **`17`** | [VnExpress Thời sự 00:00] Ôtô đi thế nào khi 17 km Vành đai 3 TP HCM trên cao thông xe? | `5.5đ` (`7d`) | `6.0đ` (`T8, 54d`) | **Hợp cầu Lô** |
| **`19`** | [Tuổi Trẻ 14:16] Viện kiểm sát đề nghị 19 bị cáo vụ VTM bồi thường hơn 473 tỉ đồng | `4.5đ` (`7d`) | `5.5đ` (`T0, 163d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `46` | [Tuổi Trẻ 14:51] Vĩnh Long: diện tích tôm nuôi bị bệnh chiếm 1,46% | `3.5đ` (`3d`) | `9.0đ` (`51d`) |
| `73` | [Tuổi Trẻ 14:16] Viện kiểm sát đề nghị 19 bị cáo vụ VTM bồi thường hơn 473 tỉ đồng | `3.0đ` (`3d`) | `9.0đ` (`89d`) |
| `02` | [Dân Trí 13:30] Khách bất ngờ với khung cảnh băng giá giữa nhiệt độ -2 độ C ở Fansipan | `3.5đ` (`2d`) | `8.5đ` (`30d`) |
| `09` | [VietNamNet 10:56] Hà Nội rét sâu 9 độ, TPHCM se lạnh 22 độ do không khí lạnh khuếch tán | `1.5đ` (`7d`) | `8.0đ` (`66d`) |
| `10` | [VnExpress Thể thao 06:59] 10 bản hợp đồng tệ nhất Ngoại hạng Anh mùa này | `2.0đ` (`1d`) | `7.0đ` (`147d`) |
| `22` | [VietNamNet 10:56] Hà Nội rét sâu 9 độ, TPHCM se lạnh 22 độ do không khí lạnh khuếch tán | `0.0đ` (`0d`) | `6.5đ` (`2d`) |
| `26` | Ngày 26/12/2026 | `0.0đ` (`0d`) | `6.0đ` (`47d`) |
| `55` | [Tuổi Trẻ 14:28] Triều cường tại Vĩnh Long vượt báo động III, nguy cơ ngập sâu đến 55cm | `2.5đ` (`2d`) | `4.5đ` (`189d`) |
| `21` | [VietNamNet 10:20] TPHCM: Va chạm với xe khách trên đường đến trường, nữ sinh viên 21 tuổi tử vong | `1.5đ` (`3d`) | `4.5đ` (`29d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`12`** (Tháng 12): **Bẫy Gan: Lô gan 20d**
- **`07`** ([VietNamNet 12:54] Hải Phòng: Đại gia Chiến ‘lợn’ bị khởi tố vì trốn thuế 8,7 tỷ đồng, được tại ngoại): **Bẫy Gan: Đề đại gan 463d**
