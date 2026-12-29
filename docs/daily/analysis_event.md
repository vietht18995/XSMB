# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `29/12/2026 13:51 UTC+7` | **Ngày mục tiêu:** **Thứ Ba 29/12/2026 (Đài Quảng Ninh)**
- **Nguồn RSS đã quét:** VnExpress(0), VnExpress Thời sự(9), VnExpress Kinh doanh(10), VnExpress Thể thao(10), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Dân Trí 13:28]** “Không thể để đảng viên vi phạm người dân biết nhưng chi bộ không biết”
- **[Dân Trí 13:24]** Nga phát thông điệp mạnh mẽ với NATO về mối đe dọa ở Bắc Cực
- **[Dân Trí 13:20]** Đề xuất giá thuê nhà ở xã hội không quá 25-30% thu nhập hộ gia đình — Số rút ra: `25, 30`
- **[Dân Trí 13:18]** Real Madrid chúc mừng danh hiệu cao quý của Cristiano Ronaldo — Số rút ra: `28, 12`
- **[Dân Trí 13:08]** Đề xuất tên gọi Tổng Thanh tra Nhà nước, thanh tra viên có quyền khám xét
- **[Dân Trí 13:05]** Tổng giám đốc Triệu Nụ Cười chuyển hơn 11 tỷ đồng để chờ nguồn tiền "vu vơ" — Số rút ra: `11`
- **[Dân Trí 12:56]** Từ nốt sẩn nhỏ không đau, người đàn ông phát hiện ung thư dương vật — Số rút ra: `50`
- **[Dân Trí 12:55]** Trung Quốc mở rộng mô hình du lịch biển không cần lên bờ — Số rút ra: `20`
- **[Dân Trí 12:53]** Hàng nghìn đèn lồng thắp sáng bầu trời Hy Lạp trước thềm năm mới
- **[Dân Trí 12:51]** Bộ trưởng Nguyễn Tiến Hải dự lễ an táng hài cốt liệt sĩ tại Quảng Ngãi — Số rút ra: `36`
- **[Tuổi Trẻ 12:50]** Hấp dẫn cuộc bầu chọn VĐV tiêu biểu toàn quốc năm 2026 — Số rút ra: `29, 12`
- **[Dân Trí 12:50]** Siết quản lý giá thuốc, ngăn tăng giá bất hợp lý dịp Tết

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`50`** | [VnExpress Thời sự 07:36] 50 cầu Hy Vọng được xây mới năm 2026 | `1.5đ` (`2d`) | `11.0đ` (`T5, 214d`) | **Hợp cầu Đề** |
| **`08`** | [VnExpress Kinh doanh 00:03] Giá đồng leo thang, nhập khẩu lần đầu vượt 6,8 tỷ USD | `1.5đ` (`1d`) | `10.0đ` (`T8, 15d`) | **Hợp cầu Đề** |
| **`29`** | Ngày 29/12/2026 | `1.5đ` (`1d`) | `9.5đ` (`T1, 47d`) | **Hợp cầu Đề** |
| **`72`** | [Tuổi Trẻ 12:27] Nghệ sĩ Thanh Hiền ở tuổi 72: 'Tuổi tác tăng, tinh thần không giảm' | `4.5đ` (`11d`) | `4.5đ` (`T9, 49d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `17` | [VnExpress Thể thao 10:59] Alcaraz lỡ cơ hội kiếm 6 triệu USD khi đứt mạch 17 trận thắng | `3.5đ` (`10d`) | `8.0đ` (`57d`) |
| `20` | [VnExpress Thể thao 08:19] Carlsen mất chức vô địch cờ nhanh thế giới vào kỳ thủ 20 tuổi | `0.5đ` (`1d`) | `8.0đ` (`24d`) |
| `18` | [VnExpress Thời sự 05:00] 18 tuyến metro TP HCM sẽ đi qua những đâu? | `1.5đ` (`4d`) | `7.5đ` (`76d`) |
| `25` | [Dân Trí 13:20] Đề xuất giá thuê nhà ở xã hội không quá 25-30% thu nhập hộ gia đình | `0.5đ` (`1d`) | `6.5đ` (`43d`) |
| `11` | [Dân Trí 13:05] Tổng giám đốc Triệu Nụ Cười chuyển hơn 11 tỷ đồng để chờ nguồn tiền "vu vơ" | `4.0đ` (`0d`) | `6.0đ` (`16d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`12`** (Tháng 12): **Bẫy Gan: Lô gan 23d**
- **`30`** ([Dân Trí 13:20] Đề xuất giá thuê nhà ở xã hội không quá 25-30% thu nhập hộ gia đình): **Bẫy Gan: Lô gan 16d, Đề đại gan 313d**
- **`07`** ([VnExpress Kinh doanh 05:52] Người Mỹ chi 7 tỷ USD mua đồ chơi 'hộp mù'): **Bẫy Gan: Đề đại gan 466d**
