# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `28/12/2026 17:37 UTC+7` | **Ngày mục tiêu:** **Thứ Hai 28/12/2026 (Đài Hà Nội)**
- **Nguồn RSS đã quét:** VnExpress(12), VnExpress Thời sự(12), VnExpress Kinh doanh(12), VnExpress Thể thao(12), Tuổi Trẻ(12), VietNamNet(12), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[VietNamNet 17:36]** 3 viện thuộc Bộ Y tế để vắc xin hết hạn nhưng chưa tiêu huỷ, số liệu tồn kho chênh lệch
- **[VietNamNet 17:28]** Clip hơn 100 người vây bắt nghi phạm đâm tài xế ô tô ở Lào Cai — Số rút ra: `21`
- **[Dân Trí 17:11]** Bà Nguyễn Thị Kiều Anh được bổ nhiệm làm Tổng giám đốc Sacombank — Số rút ra: `28, 12`
- **[Dân Trí 17:07]** Thủ tướng Chính phủ Lê Minh Hưng tiếp lãnh đạo 2 tập đoàn lớn của Trung Quốc
- **[Dân Trí 17:06]** Bầu Đức muốn mua thêm 50 triệu cổ phiếu HAG — Số rút ra: `50, 10, 20`
- **[Dân Trí 17:04]** Đề nghị Bộ Y tế tổng kiểm kê số lượng vaccine tiêm chủng mở rộng hết hạn
- **[Dân Trí 17:01]** Piaggio Việt Nam lắp ráp dòng xe Sprint và Primavera bản chạy điện
- **[Tuổi Trẻ 16:59]** Tiếp tục hoãn phiên phúc thẩm xét xử vợ chồng cựu lãnh đạo Viện Pháp y tâm thần Trung ương
- **[Tuổi Trẻ 16:57]** Google tăng cường bảo vệ Gemini trước nguy cơ AI phá vỡ mã hóa
- **[Dân Trí 16:56]** Iran nói chỉ đàm phán trực tiếp khi Mỹ đáp ứng các điều kiện
- **[Tuổi Trẻ 16:55]** Bệnh viện Ung bướu TP.HCM cảnh báo 'bẫy tâm lý từ hiệu ứng giả dược' ở bệnh nhân tự ý dùng y học cổ truyền
- **[Tuổi Trẻ 16:49]** Trường đại học Hoa Sen ra mắt viện mới, công bố 30 suất học bổng trị giá 8.000 USD/suất — Số rút ra: `30`

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`90`** | [VietNamNet 15:43] Lộ diện nút giao Olympic 4 tầng trên trục không gian Quốc lộ 1A rộng 90m | `4.5đ` (`0d`) | `11.5đ` (`T9, 69d`) | **Hợp cầu cả Lô & Đề** |
| **`50`** | [Dân Trí 17:06] Bầu Đức muốn mua thêm 50 triệu cổ phiếu HAG | `4.0đ` (`1d`) | `9.5đ` (`T5, 213d`) | **Hợp cầu Đề** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `40` | [VnExpress Kinh doanh 15:38] 140 khách bị rút tiền sau sự cố an ninh mạng, Maybank nói sẽ hoàn tiền | `0.0đ` (`9d`) | `9.0đ` (`234d`) |
| `09` | [VnExpress Thời sự 10:03] Mưu sinh trên phố trong đêm rét 9 độ C | `2.0đ` (`9d`) | `9.0đ` (`68d`) |
| `20` | [Dân Trí 16:44] iPhone 20 Pro lộ diện với thiết kế màn hình cong | `1.5đ` (`0d`) | `8.0đ` (`23d`) |
| `05` | [VnExpress Thời sự 09:39] Miền Bắc rét sâu, nhiều nơi xuống dưới 5 độ C | `3.5đ` (`7d`) | `8.0đ` (`202d`) |
| `18` | [VnExpress Thời sự 16:09] Lâm Đồng bắn pháo hoa 18 điểm mừng Tết Đinh Mùi | `1.5đ` (`3d`) | `7.5đ` (`75d`) |
| `17` | [VnExpress Thời sự 12:33] Diện mạo 17 km Vành đai 3 TP HCM ngày đầu khai thác | `1.5đ` (`9d`) | `7.5đ` (`56d`) |
| `70` | [Tuổi Trẻ 16:32] 70 cổ phiếu giảm sàn trong ngày đầu HoSE phân bảng, VN-Index giảm hơn 16 điểm | `0.5đ` (`1d`) | `4.5đ` (`159d`) |
| `16` | [Tuổi Trẻ 16:32] 70 cổ phiếu giảm sàn trong ngày đầu HoSE phân bảng, VN-Index giảm hơn 16 điểm | `3.0đ` (`0d`) | `1.0đ` (`2d`) |
| `10` | [Dân Trí 16:23] Người đàn ông đi đám giỗ mua 10 tờ vé số, tặng 8 người cùng trúng đặc biệt | `1.5đ` (`3d`) | `2.5đ` (`149d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- **`28`** (Ngày 28/12/2026): **Bẫy Gan: Lô gan 14d**
- **`12`** (Tháng 12): **Bẫy Gan: Lô gan 22d**
- **`30`** ([Tuổi Trẻ 16:49] Trường đại học Hoa Sen ra mắt viện mới, công bố 30 suất học bổng trị giá 8.000 USD/suất): **Bẫy Gan: Lô gan 15d, Đề đại gan 312d**
