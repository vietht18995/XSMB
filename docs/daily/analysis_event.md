# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `25/12/2026 23:19 UTC+7` | **Ngày mục tiêu:** **Thứ Sáu 25/12/2026 (Đài Hải Phòng)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(12), VnExpress Kinh doanh(12), VnExpress Thể thao(12), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Lịch sử Việt Nam 00:00]** Lễ Giáng sinh (25/12) — Số rút ra: `25, 12`
- **[Tuổi Trẻ 22:55]** Bắt nhân viên một ngân hàng ở An Giang nghi lừa đảo chiếm đoạt hơn 13 tỉ đồng — Số rút ra: `13, 42`
- **[Dân Trí 22:51]** Ban hành chính sách đặc thù tháo gỡ khó khăn về tạm hoãn xuất cảnh, xử lý mã số thuế tồn đọng — Số rút ra: `51, 25, 12`
- **[Tuổi Trẻ 22:38]** Tổng Bí thư, Chủ tịch nước Tô Lâm chủ trì phiên họp Ban Chỉ đạo Trung ương về đối ngoại và hội nhập quốc tế
- **[Tuổi Trẻ 22:26]** HLV Polking: 'Đình Bắc là người xứng đáng giành Quả bóng vàng nhất'
- **[VietNamNet 22:25]** &apos;Nữ quái&apos; sinh năm 2000 cầm đầu đường dây thu lợi bất chính hơn 2.000 tỷ đồng — Số rút ra: `00, 54, 10`
- **[VietNamNet 22:24]** Chuyển Bộ Công an hồ sơ vụ dự án khu du lịch lấn 18,7 ha đất biển — Số rút ra: `18`
- **[VietNamNet 22:23]** Vụ phim &apos;Bạn và bè&apos;: Sau diễn viên Hứa Minh Đạt, bắt thêm 6 đối tượng
- **[VietNamNet 22:22]** Lời khai của nam thanh niên sinh năm 2004 cướp tiệm vàng — Số rút ra: `04`
- **[Dân Trí 22:19]** Bắt giữ đối tượng trộm hơn 80 triệu đồng tiền mừng cưới ở Hưng Yên — Số rút ra: `80`
- **[Dân Trí 22:17]** Khởi tố kẻ giật túi xách của 2 cô gái ở TPHCM
- **[VnExpress Thể thao 22:15]** CAHN lỡ cơ hội vô địch lượt đi V-League vì hiệu số

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`75`** | [VnExpress Thời sự 21:05] Thưởng Tết ở Hải Phòng từ 475.000 đến 143 triệu đồng | `2.5đ` (`1d`) | `11.5đ` (`T2, 57d`) | **Hợp cầu Đề** |
| **`10`** | [VnExpress Kinh doanh 20:32] Thuế VAT với nhiều hàng hóa, dịch vụ trở lại mức 10% từ đầu 2027 | `3.5đ` (`0d`) | `10.5đ` (`T1, 146d`) | **Hợp cầu Đề** |
| **`04`** | [VietNamNet 22:22] Lời khai của nam thanh niên sinh năm 2004 cướp tiệm vàng | `2.5đ` (`2d`) | `9.5đ` (`T4, 22d`) | **Hợp cầu Đề** |
| **`51`** | [Dân Trí 21:00] Dự án ở Khánh Hòa cấp 1.851 sổ đỏ không đúng, chuyển hồ sơ tới Bộ Công an | `0.0đ` (`0d`) | `9.5đ` (`T6, 14d`) | **Hợp cầu Đề** |
| **`33`** | [VnExpress Thời sự 16:37] Số người rút BHXH một lần ở TP HCM giảm gần 33% | `4.5đ` (`1d`) | `8.0đ` (`T6, 125d`) | **Hợp cầu Lô** |
| **`23`** | [VnExpress Thời sự 22:05] Hà Nội miễn phí xe buýt, tàu điện 23 ngày năm 2027 | `5.0đ` (`2d`) | `5.5đ` (`T5, 17d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `03` | [VnExpress Kinh doanh 16:32] Bộ Tài chính: Chưa nâng ngưỡng doanh thu miễn thuế hộ kinh doanh lên 3 tỷ đồng | `0.0đ` (`0d`) | `8.5đ` (`6d`) |
| `13` | [Tuổi Trẻ 22:55] Bắt nhân viên một ngân hàng ở An Giang nghi lừa đảo chiếm đoạt hơn 13 tỉ đồng | `2.0đ` (`1d`) | `7.5đ` (`124d`) |
| `25` | Ngày 25/12/2026 | `1.5đ` (`0d`) | `7.0đ` (`39d`) |
| `43` | [VnExpress Thời sự 21:05] Thưởng Tết ở Hải Phòng từ 475.000 đến 143 triệu đồng | `2.5đ` (`4d`) | `7.0đ` (`127d`) |
| `29` | [VietNamNet 21:16] Thanh tra Chính phủ chỉ ra dấu hiệu sai phạm trong phân bổ 129 tỷ đồng ở Phú Thọ | `2.5đ` (`3d`) | `6.5đ` (`43d`) |
| `00` | [VietNamNet 22:25] &apos;Nữ quái&apos; sinh năm 2000 cầm đầu đường dây thu lợi bất chính hơn 2.000 tỷ đồng | `4.0đ` (`6d`) | `4.5đ` (`149d`) |
| `61` | [VnExpress Kinh doanh 19:00] Petrovietnam ước thu hơn 1,61 triệu tỷ đồng năm 2026 | `1.5đ` (`1d`) | `6.0đ` (`82d`) |
| `18` | [VietNamNet 22:24] Chuyển Bộ Công an hồ sơ vụ dự án khu du lịch lấn 18,7 ha đất biển | `0.0đ` (`0d`) | `5.5đ` (`72d`) |
| `69` | [VietNamNet 16:00] Nữ CEO Nhật Nam phải bồi thường 3.269 tỷ đồng, tiếp tục làm rõ về ca sĩ Khánh Phương | `3.0đ` (`7d`) | `4.5đ` (`24d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`12`** (Tháng 12): **Bẫy Gan: Lô gan 19d**
- **`80`** ([Dân Trí 22:19] Bắt giữ đối tượng trộm hơn 80 triệu đồng tiền mừng cưới ở Hưng Yên): **Bẫy Gan: Lô gan 14d**
- **`26`** ([Dân Trí 20:56] Hà Nội tạm cấm nhiều tuyến đường trong tối 26/12): **Bẫy Gan: Lô gan 12d**
