# Lab 6 · Ghi kết quả · Nhóm DTK
## Chu trình 1 · Cơ sở pháp lý

- `python3 scripts/kiem_co_so.py`: đủ 8 dòng, giá trị hợp lệ. `python3 scripts/kiem_dong_y.py`: đủ 4 màn hình, giá trị nhất quán. Máy chỉ kiểm tra hình thức, không chấm đúng căn cứ pháp lý.
- Việc nhóm tranh luận lâu nhất và kết luận sau khi chữa: chưa có biên bản để xác nhận. Đề xuất nhóm rà H7: dữ liệu thực sự không thể xác định cá nhân cần phân biệt với dữ liệu cá nhân dùng theo thỏa thuận; không mặc nhiên cho rằng gộp theo quận đã loại mọi khả năng nhận diện lại.
- Cặp đối chiếu đề xuất: H1 và H5 đều liên quan dữ liệu chuyến đi. Ghép xe, tính cước theo thỏa thuận không tự cho phép chuyển lịch sử chuyến sang định giá bảo hiểm. Cần kiểm tra thêm giới hạn chuyển giao và cấm mua bán; kết quả có sẵn nằm trong `co-so-phap-ly.csv`, chưa có xác nhận đã chữa trên lớp.
- Theo `dong-y.csv`, B là màn hình duy nhất có đủ năm điều kiện; C hỏng tính tự nguyện vì "Để sau" làm tài xế mất trạng thái nhận chuyến. Đây là kết quả đọc bảng hiện có, không phải suy ra tính hợp lệ chỉ vì script thoát mã 0.

## Chu trình 2 · Yêu cầu của chủ thể

`python3 scripts/kiem_yeu_cau.py` và `python3 scripts/kiem_yeu_cau.py --chi-tiet Y02` chạy hợp lệ sau khi bổ sung đủ 10 mục trong `ngay-06/ban-do-muc-dich.csv` (9 hệ thống gốc và bản sao `file_excel_doi_tac` từ `du-lieu/lineage.csv`). Mốc xét trễ mặc định của script là **08/12/2026** (ngày làm việc bỏ thứ Bảy, Chủ nhật và ngày trong `du-lieu/ngay-nghi.csv`).

| Yêu cầu | Hạn thực hiện máy tính | Tình trạng máy in | Nhóm có đồng ý không |
|---|---|---|---|
| Y02 (xóa) | 05/12 (30 ngày, hạn phản hồi 09/11) | phản hồi trễ 3 ngày (9 hệ thống xóa; giữ `he_thong_ke_toan`) | Đồng ý. Hoàn thành xóa ngày 04/12 là đúng hạn 30 ngày (có bên xử lý/bên thứ ba cùng thực hiện theo NĐ 356 Điều 5 khoản 4), nhưng phản hồi ngày 12/11 đã trễ 3 ngày so với hạn 2 ngày làm việc (09/11). |
| Y05 (phản đối dùng để huấn luyện) | 12/12 (15 ngày, hạn phản hồi 01/12) | phản hồi trễ 1 ngày; CHƯA XONG · còn 4 ngày (1 hệ thống: `tap_huan_luyen_goi_y`) | Đồng ý. Phản hồi 02/12 trễ 1 ngày; chỉ nội bộ CaseCo xử lý nên hạn 15 ngày (NĐ 356 Điều 5 khoản 2), cần hoàn tất trước 12/12 và xác minh bản sao liên quan. |
| Y06 (rút đồng ý tiếp thị) | 23/12 (20 ngày, hạn phản hồi 07/12) | CHƯA PHẢN HỒI · TRỄ; CHƯA XONG · còn 15 ngày (2 hệ thống: `cong_cu_sms`, `danh_sach_quang_cao`) | Đồng ý. Nhận 03/12, hạn phản hồi 07/12 nhưng đến 08/12 chưa phản hồi nên đã trễ; do có bên xử lý SMS và nền tảng quảng cáo nước ngoài nên hạn thực hiện là 20 ngày theo NĐ 356 Điều 5 khoản 2. |
| Y08 (xóa) | 30/12 (30 ngày, hạn phản hồi 02/12) | CHƯA XONG · còn 22 ngày (9 hệ thống xóa; giữ `he_thong_ke_toan`) | Đồng ý. Đã phản hồi đúng hạn 01/12; còn 22 ngày để xóa trên cả 9 hệ thống (gồm bản sao và bên ngoài) và cô lập chứng từ kế toán phải giữ theo luật. |

- Kết quả `python3 scripts/kiem_yeu_cau.py --chi-tiet Y02`:
  - **Phải xử lý (9 hệ thống):** `app_dat_xe, cong_cu_sms, crm_cskh, danh_sach_quang_cao, file_excel_doi_tac, ghi_am_tong_dai, kho_phan_tich, sao_luu, tap_huan_luyen_goi_y`.
  - **Giữ vì luật (ngừng dùng cho mục đích khác):** `he_thong_ke_toan` (căn cứ Nghị định 174/2016/NĐ-CP Điều 13 về lưu trữ chứng từ kế toán tối thiểu 10 năm; chỉ giữ đúng chứng từ thuộc nghĩa vụ kế toán, tách khỏi mục đích tiếp thị hoặc huấn luyện, không giữ toàn bộ hồ sơ khách hàng).
  - **Bản sao bản đồ chưa có:** **không** (đã bắt được `file_excel_doi_tac` nhận từ `kho_phan_tich` theo `du-lieu/lineage.csv`; cần xác minh người xuất, bên bảo hiểm đang giữ và yêu cầu xóa/thu hồi).

## Chu trình 3 · k-ẩn danh

- Quy tắc bảng 12 dòng: tuổi theo khoảng 10 năm, giữ quận, giữ giới tính; không bỏ nhóm nhỏ, không bỏ dòng. Cấu hình giữ mục tiêu k≥3, l≥1 của bài cơ bản.
- `python3 scripts/kiem_an_danh.py` in: **12 dòng, 4 nhóm, k=3, l=1, bỏ 0 dòng (0,0%), ĐẠT**. Đầu ra `ket-qua/cong-bo-12.csv` do script sinh và thuộc danh sách Git bỏ qua.
- Nhóm `30–39 / Quận 3 / Nữ` có 3 dòng cùng điểm đến Bệnh viện Ung bướu, nên l=1. Kẻ biết ba thuộc tính có thể suy ra điểm đến dù không xác định được dòng riêng. Điểm đến bệnh viện không chứng minh bệnh án, nhưng vẫn có thể tạo suy luận nhạy cảm gây hại. k=3 không tự bảo vệ trước suy luận thuộc tính hoặc liên kết nguồn ngoài.
- Mở rộng tập 300: chưa thực hiện trong lần làm này. Không ghi kết quả k=5, l=2 hay tỷ lệ bỏ khi chưa chạy và xác minh.

## Lab 6 · DPIA

- `python3 scripts/kiem_dpia.py`: **0 lỗi hình thức**, **3 cảnh báo `!`** đúng bản chất pháp lý (mục đích `P3`, `P4`, `P5` có `co_so = KHONG_CO` nên không được thực hiện và đã đưa vào kết luận dừng). Máy đã sinh lại `ket-qua/dpia-tom-tat.md` kèm sơ đồ luồng Mermaid.
- Số chặng ra nước ngoài máy tìm được: **4 chặng** (tương ứng 2 cụm máy chủ Singapore trong đặc tả và 1 SDK chưa rõ nơi lưu): (1) `app_tai_xe → api_facecheck` (`anh_khuon_mat`), (2) `kho_tai_xe → api_facecheck` (`anh_cccd`), (3) `kho_tai_xe → dam_may_sao_luu` (`anh_khuon_mat, vector_khuon_mat, anh_cccd, toa_do_gps`), (4) `app_tai_xe → sdk_phan_tich` (`danh_sach_ung_dung`, chưa rõ vị trí máy chủ nên tạm xếp `NUOC_NGOAI` để kiểm soát).
- Dữ liệu nhạy cảm trong luồng máy in: **`anh_cccd, anh_khuon_mat, danh_sach_ung_dung, toa_do_gps, vector_khuon_mat`** (5 trường sinh trắc học, giấy tờ tùy thân, vị trí định vị và hành vi ứng dụng theo NĐ 356/2025 Điều 4).
- Số trường thu thừa máy tính: **3 trường**, gồm `danh_ba_dien_thoai`, `danh_sach_ung_dung` (SDK bên thứ ba bật mặc định, không mục đích nào cần) và `vector_khuon_mat` (không cần lưu lặp mỗi ca tại kho CaseCo khi chỉ cần `ket_qua_khop`). Các trường thu quá mức về tần suất/phạm vi (`anh_cccd` gửi mỗi ca, `toa_do_gps`/`gia_toc` 50 Hz ngoài chuyến) cũng được phân tích phương án thay thế trong `ngay-06/dpia.md` mục 3.
- Rủi ro trước/sau máy in: R1 **6/3**, R2 **9/9**, R3 **9/9**, R4 **9/9**, R5 **6/6**, R6 **9/2**, R7 **6/2**. Rủi ro còn lại cao nhất **9**; kết luận trong `ngay-06/dpia.md` là **`DUNG`**. R2–R5 giữ nguyên điểm vì biện pháp mới là đề xuất chưa kiểm thử; điểm sau của R1 (3) và R6–R7 (2) vẫn cần bằng chứng hợp đồng (cam kết xóa 24 giờ thay vì 90 ngày), hồ sơ Mẫu 09 nộp A05 và kiểm chứng kỹ thuật trước khi công nhận giảm rủi ro thực tế.
- Charter đã kế thừa bốn mục Checkpoint 1 từ bản Ngày 5 phiên bản `ee53a06`, giữ rõ nguồn và viết đủ bảy ý bảo vệ dữ liệu; chưa coi lịch lưu giữ đề xuất của Ngày 5 là sàn luật đã xác nhận.
- Kiểm tra tích hợp: `python3 -m labkit` báo **Sẵn sàng nộp** (0 lỗi hình thức cho toàn bộ Lab 6). `python3 -m labkit --capstone` xác nhận mục Bảo vệ dữ liệu cá nhân trong Charter đã điền, riêng `capstone/dpia-nhap.md` đã hoàn thiện phần của `@NguyenQuangDao` (mục 1, 2, 3, 6) và đang chờ `@Nguyenvantung04` hoàn thiện mục 4–5.
- Ghi chú sử dụng AI: Phần hoàn thiện còn lại của `@NguyenQuangDao` (nháp bảng `muc-dich.csv`, mục 1–3 và 6 trong `dpia.md`, mục 1–3 và 6 trong `capstone/dpia-nhap.md`, cập nhật bảng kết quả script trong `lab-6.md`) được hỗ trợ thực hiện bằng AI theo yêu cầu của mentor, đã chạy script kiểm chứng và đối chiếu căn cứ theo Luật 91/2025/QH15, Nghị định 356/2025/NĐ-CP và Nghị định 330/2026/NĐ-CP; mọi nhận định pháp lý và điều kiện triển khai vẫn phải được nhóm và Pháp chế thẩm định trước khi áp dụng thực tế.

### Câu hỏi đề xuất gửi Pháp chế

Các câu sau **chưa được gửi**, cần nhóm duyệt trước khi chuyển:

1. Từng mục đích chống mượn tài khoản, chấm điểm, xếp chuyến, thưởng/kỷ luật có đáp ứng Điều 19 khoản 1 điểm d không, khi đồng ý của tài xế không tự nguyện? Phạm vi nào phải dừng hoặc thiết kế lại?
2. FaceCheck có được tái dùng ảnh hoặc vector để huấn luyện không? Cần bằng chứng gì để khẳng định ảnh đã khử nhận dạng không thể nhận diện lại?
3. TTL ảnh 24 giờ, GPS app 30 ngày và điểm tuần 90 ngày có phù hợp nghĩa vụ vận tải, giải quyết tranh chấp và quan hệ hợp tác cụ thể không? Cần tách GPS app, GSHT, ảnh camera và chứng từ thế nào?
4. Với hai chặng Singapore và SDK chưa rõ nơi lưu, hồ sơ, biểu mẫu, ngoại lệ và thủ tục hiện hành nào áp dụng? Tư cách tài xế có làm phát sinh ngoại lệ đối với dữ liệu người lao động trên cloud không, và vì sao?
5. Với yêu cầu cung cấp có bên thứ ba tham gia, cần áp hạn nào khi đối chiếu cách diễn đạt Điều 5 khoản 3–4 với quy tắc đơn giản hóa trong script? Quy trình backup phải làm gì để bảo đảm xóa và ngăn tái xuất hiện sau phục hồi?