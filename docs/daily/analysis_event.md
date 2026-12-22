# PHÂN TÍCH DÒNG SỰ KIỆN & SỐ THAM CHIẾU (`/analysisnewevent` — 16:00 UTC+7)
- **Thời gian quét:** `22/12/2026 09:43 UTC+7` | **Ngày mục tiêu:** **Thứ Ba 22/12/2026 (Đài Quảng Ninh)**
- **Nguồn RSS đã quét:** VnExpress(0), VnExpress Thời sự(5), VnExpress Kinh doanh(7), VnExpress Thể thao(6), Tuổi Trẻ(12), VietNamNet(8), Dân Trí(12)

## 1. Dòng Sự Kiện Nổi Bật Đúng Ngày Hôm Nay
- **[Lịch sử Việt Nam 00:00]** Ngày thành lập Quân đội Nhân dân Việt Nam (22/12/1944) (Kỷ niệm 82 năm) — Số rút ra: `22, 12, 82, 44`
- **[VietNamNet 09:36]** Transerco đưa 57 xe buýt điện vào hoạt động trên 6 tuyến ở Hà Nội — Số rút ra: `57, 19, 12, 13`
- **[VietNamNet 09:35]** Hà Nội: Mercedes mất lái tông vào cửa cuốn, tài xế và 2 phụ nữ bị thương
- **[Dân Trí 09:25]** Công an Hải Phòng tìm bị hại vụ lừa đảo góp tiền đáo hạn thẻ tín dụng
- **[Dân Trí 09:23]** Ngân hàng giảm 2% lãi vay cho công ty làm bền vững, liệu có đến tay SME?
- **[Dân Trí 09:23]** Công ty quản lý và phát triển nhà Hà Nội để nợ khó đòi gần 88 tỷ đồng — Số rút ra: `88, 61, 73`
- **[Dân Trí 09:18]** Từ Hà Nội đến Cà Mau bằng máy bay chỉ hơn 2 giờ — Số rút ra: `12`
- **[Dân Trí 09:17]** Streamer bắt dàn tác nhân AI làm việc đến mức muốn bỏ trốn — Số rút ra: `53`
- **[Dân Trí 09:15]** Lừa cho thuê nhà trên mạng xã hội để chiếm đoạt tiền đặt cọc — Số rút ra: `23, 85`
- **[Dân Trí 09:10]** Từ "Người phán xử", Giám đốc VFC nói về nguyên tắc làm phim giang hồ
- **[VietNamNet 09:09]** Thực nghiệm điều tra vụ người phụ nữ bị sát hại, hiếp dâm
- **[VnExpress Thời sự 09:08]** Người nhà bệnh nhân ngủ ngoài trời trong đêm rét buốt — Số rút ra: `11`

## 2. Kiểm Định Chéo Bộ Số Sự Kiện Qua `xsmb_engine.py`
### Tầng 1 — Hợp Cầu Mạnh (Đủ chuẩn làm tie-breaker cho `/reportallxs`)
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) | Kết luận lọc |
| :---: | :--- | :---: | :---: | :--- |
| **`14`** | [Dân Trí 09:08] Bé gái 14 tháng tuổi người Nga nuốt nhầm viên pin khi ăn bánh mì | `2.0đ` (`1d`) | `12.5đ` (`T5, 44d`) | **Hợp cầu Đề** |
| **`62`** | [Dân Trí 09:05] Bà nội trợ lấy bằng bác sĩ ở tuổi 62, hành nghề tới năm 86 tuổi | `7.5đ` (`1d`) | `8.5đ` (`T8, 327d`) | **Hợp cầu Lô (CẤM Đề đại gan)** |
| **`82`** | Kỷ niệm 82 năm — Ngày thành lập Quân đội Nhân dân Việt Nam (22/12/1944) | `1.5đ` (`5d`) | `10.0đ` (`T0, 258d`) | **Hợp cầu Đề** |
| **`44`** | Năm 1944 — Ngày thành lập Quân đội Nhân dân Việt Nam (22/12/1944) | `1.5đ` (`8d`) | `10.0đ` (`T8, 96d`) | **Hợp cầu Đề** |
| **`12`** | Tháng 12 | `-2.0đ` (`16d`) | `9.5đ` (`T3, 22d`) | **Hợp cầu Đề (CẤM Lô gan)** |
| **`40`** | [VnExpress Kinh doanh 07:08] Việt Nam vươn xa đến đâu sau 40 năm Đổi mới? | `5.5đ` (`3d`) | `7.5đ` (`T4, 228d`) | **Hợp cầu Lô** |

### Tầng 2 — Tham Khảo Phụ
| Số | Nguồn sự kiện | Lô (v2) | Đề (v2) |
| :---: | :--- | :---: | :---: |
| `10` | [Dân Trí 09:06] Chợ đầu mối ở TPHCM có thể được hỗ trợ 10 tỷ đồng nâng cấp khu sơ chế | `3.0đ` (`3d`) | `7.5đ` (`143d`) |
| `60` | [Dân Trí 09:03] Thành phố lạnh nhất thế giới cảnh báo nhiệt độ xuống -60°C | `2.5đ` (`0d`) | `7.0đ` (`31d`) |
| `22` | Ngày 22/12/2026 | `0.0đ` (`0d`) | `6.0đ` (`90d`) |
| `57` | [VietNamNet 09:36] Transerco đưa 57 xe buýt điện vào hoạt động trên 6 tuyến ở Hà Nội | `3.5đ` (`6d`) | `6.0đ` (`51d`) |
| `20` | [VnExpress Thể thao 00:00] 'Man Utd đứng trước hai trận quan trọng nhất trong 20 năm' | `1.5đ` (`6d`) | `6.0đ` (`17d`) |
| `88` | [Dân Trí 09:23] Công ty quản lý và phát triển nhà Hà Nội để nợ khó đòi gần 88 tỷ đồng | `2.5đ` (`1d`) | `5.0đ` (`75d`) |
| `86` | [Dân Trí 09:05] Bà nội trợ lấy bằng bác sĩ ở tuổi 62, hành nghề tới năm 86 tuổi | `3.0đ` (`2d`) | `3.5đ` (`29d`) |

### Tầng 3 — Bẫy Gan / Ngược Cầu (CẤM ép)
- Không có số sự kiện nào dính bẫy gan nặng hôm nay.
