# Capstone · Bản nháp DPIA · Nhóm DTK

> 35 phút trong lớp, hoàn thiện trước Ngày 7. Chọn **một** tính năng thật của CaseCo trong catalog của nhóm (không phải FaceCheck,
> SafeScore). Gợi ý: chia sẻ lịch sử chuyến với đối tác bảo hiểm; ghi âm cuộc gọi tổng đài; gợi ý điểm đến; tệp đối tượng quảng cáo.
> Dùng đúng sáu bước của Lab 6. Thay mọi "…" rồi chạy `python3 -m labkit --capstone`.

## 1 · Mô tả

- Tính năng: **Gợi ý điểm đến tự động cho hành khách trên ứng dụng đặt xe CaseCo** (sử dụng lịch sử chuyến đi và dữ liệu vị trí từ `app_dat_xe` đồng bộ qua `kho_phan_tich` để trích ảnh chụp hằng quý sang `tap_huan_luyen_goi_y`, huấn luyện mô hình đề xuất điểm đến khi hành khách mở app đặt xe) · Bên kiểm soát: **Công ty CaseCo** (Owner nghiệp vụ: **Trưởng khối Vận hành**, phối hợp **Steward dữ liệu chuyến đi**) · Bên xử lý, bên thứ ba: **Nhà cung cấp dịch vụ đám mây sao lưu vùng Singapore** (bên xử lý vận hành `sao_luu` của cơ sở dữ liệu nguồn `app_dat_xe`); bản thân `tap_huan_luyen_goi_y` chạy nội bộ tại Việt Nam và không chia sẻ sang bên thứ ba (cần kiểm soát chặn xuất ngang từ `kho_phan_tich` như sự cố `file_excel_doi_tac`).

## 2 · Luồng dữ liệu

| Từ | Tới | Trường | Việt Nam hay nước ngoài | Bên nhận |
|---|---|---|---|---|
| `app_dat_xe` | `kho_phan_tich` | `khach_id; lich_su_chuyen; vi_tri; phan_khuc` | Việt Nam (ETL mỗi đêm) | CaseCo (nội bộ) |
| `kho_phan_tich` | `tap_huan_luyen_goi_y` | `khach_id; lich_su_chuyen; vi_tri` | Việt Nam (ảnh chụp mỗi quý) | CaseCo (nội bộ) |
| `tap_huan_luyen_goi_y` | `app_dat_xe` | `khach_id; lich_su_chuyen` (đầu ra điểm đến gợi ý trên app) | Việt Nam | CaseCo (nội bộ) |
| `app_dat_xe` | `sao_luu` | `ho_ten; so_dien_thoai; email; lich_su_chuyen; vi_tri` | Nước ngoài (đám mây vùng Singapore, hằng tuần) | Bên xử lý (nhà cung cấp đám mây) |

## 3 · Mục đích và cơ sở pháp lý

| Mục đích | Cơ sở (Điều 9 hay Điều 19) | Trường cần |
|---|---|---|
| Cá nhân hóa gợi ý điểm đến cho hành khách khi mở ứng dụng đặt xe | `DONG_Y` · Luật 91/2025/QH15 Điều 9 (đồng ý riêng, tự nguyện, chưa bật sẵn; từ chối vẫn đặt xe bình thường) | `khach_id; lich_su_chuyen` (chỉ trong phạm vi khách đã bật cho phép) |
| Huấn luyện và cải thiện mô hình học máy gợi ý điểm đến hằng quý | `DONG_Y` · Luật 91/2025/QH15 Điều 9 và Điều 10 (tách riêng với đặt xe; bảo đảm quyền phản đối/rút đồng ý theo NĐ 356 Điều 5 như yêu cầu Y05) | `lich_su_chuyen; vi_tri` (khử định danh trực tiếp và tổng hợp ở mức khu vực thay vì tọa độ chính xác) |
| Sao lưu dự phòng dữ liệu nguồn vận hành bảo đảm an toàn hệ thống | `THOA_THUAN` · Luật 91/2025/QH15 Điều 19 khoản 1 điểm d và Điều 3 (an toàn dữ liệu); chặng Singapore cần hồ sơ Mẫu số 09 gửi A05 theo Luật 91 Điều 20 và NĐ 356 Điều 18 | `ho_ten; so_dien_thoai; lich_su_chuyen; vi_tri` (áp dụng lịch lưu giữ và lệnh xóa đồng bộ) |

## 4 · Cần thiết

- Trường thu thập mà không mục đích nào cần: …
- Cách ít xâm phạm hơn đã cân nhắc: …

## 5 · Rủi ro cho người có dữ liệu

| Rủi ro | Khả năng (1–3) | Mức hại (1–3) | Biện pháp | Owner | Điểm sau |
|---|---|---|---|---|---|
| … | … | … | … | … | … |

## 6 · Kết luận

- Kết luận (chấp nhận, chấp nhận có điều kiện, dừng): **Chấp nhận có điều kiện (`CHAP_NHAN_CO_DIEU_KIEN`)** *(bản nháp đề xuất từ mục 1–3; sẽ chốt chính thức sau khi `@Nguyenvantung04` hoàn tất đánh giá cần thiết và bảng rủi ro/điểm sau tại mục 4–5)*. Chỉ cho phép vận hành khi đáp ứng đủ 5 điều kiện: (1) tách đồng ý riêng, không bật sẵn cho gợi ý điểm đến và cho huấn luyện mô hình, không làm giảm quyền đặt xe khi khách từ chối; (2) đồng bộ lệnh phản đối/rút đồng ý và lệnh xóa (như Y05, Y02) vào mọi ảnh chụp hằng quý của `tap_huan_luyen_goi_y` trong hạn 15–20 ngày theo NĐ 356 Điều 5; (3) bỏ định danh trực tiếp, khái quát hóa tọa độ và lọc bỏ điểm đến nhạy cảm (bệnh viện, cơ sở tôn giáo) trước khi đưa vào huấn luyện; (4) chặn xuất dữ liệu không kiểm soát từ `kho_phan_tich` (như `file_excel_doi_tac`) và hoàn tất hồ sơ Mẫu số 09 gửi A05 cho chặng `sao_luu` vùng Singapore; (5) thiết lập thời hạn lưu và lịch xóa tự động cho từng ảnh chụp huấn luyện.
- Soát chéo: owner trong DPIA trùng owner trong RACI, catalog, phân loại? **Trùng khớp theo Charter v0 (chờ `@Nguyenvantung04` xác nhận lại cùng bảng rủi ro mục 5):** Owner nghiệp vụ cho dữ liệu chuyến đi và tính năng đặt xe là **Trưởng khối Vận hành** (khớp RACI trong `capstone/van-hanh/charter-v0.md`), phối hợp **Steward dữ liệu chuyến đi** và **DPO**; **Trưởng Data Engineering** giữ đúng vai trò **Custodian** kỹ thuật, không gán làm Owner; trường `vi_tri` và `lich_su_chuyen` thuộc lớp `HAN_CHE` (dữ liệu cá nhân nhạy cảm theo NĐ 356 Điều 4) khớp mục Phân loại trong Charter.
- Người ký: **Trưởng khối Vận hành** (Owner nghiệp vụ) · **Nhân sự bảo vệ dữ liệu cá nhân (DPO)** · **Chủ tịch Hội đồng dữ liệu** (khi mở rộng dùng chung nhiều khối) · Ngày: 07/12/2026 (bản nháp).
