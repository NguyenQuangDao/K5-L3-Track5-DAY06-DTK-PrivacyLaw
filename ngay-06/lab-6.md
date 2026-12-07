# Lab 6 · Ghi kết quả · Nhóm DTK

## Chu trình 1 · Cơ sở pháp lý

- `python3 scripts/kiem_co_so.py`: đủ 8 dòng, giá trị hợp lệ. `python3 scripts/kiem_dong_y.py`: đủ 4 màn hình, giá trị nhất quán. Máy chỉ kiểm tra hình thức, không chấm đúng căn cứ pháp lý.
- Việc nhóm tranh luận lâu nhất và kết luận sau khi chữa: chưa có biên bản để xác nhận. Đề xuất nhóm rà H7: dữ liệu thực sự không thể xác định cá nhân cần phân biệt với dữ liệu cá nhân dùng theo thỏa thuận; không mặc nhiên cho rằng gộp theo quận đã loại mọi khả năng nhận diện lại.
- Cặp đối chiếu đề xuất: H1 và H5 đều liên quan dữ liệu chuyến đi. Ghép xe, tính cước theo thỏa thuận không tự cho phép chuyển lịch sử chuyến sang định giá bảo hiểm. Cần kiểm tra thêm giới hạn chuyển giao và cấm mua bán; kết quả có sẵn nằm trong `co-so-phap-ly.csv`, chưa có xác nhận đã chữa trên lớp.
- Theo `dong-y.csv`, B là màn hình duy nhất có đủ năm điều kiện; C hỏng tính tự nguyện vì "Để sau" làm tài xế mất trạng thái nhận chuyến. Đây là kết quả đọc bảng hiện có, không phải suy ra tính hợp lệ chỉ vì script thoát mã 0.

## Chu trình 2 · Yêu cầu của chủ thể

`python3 scripts/kiem_yeu_cau.py --chi-tiet Y02` chạy thành công trên bản đồ 10 dòng: 9 hệ thống ban đầu và `file_excel_doi_tac`. Máy không còn báo bản sao lineage nằm ngoài bản đồ. Mốc xét trễ mặc định của bài là **08/12/2026**, không phải ngày chạy thực tế; các ngày trong bảng đều thuộc năm 2026.

| Yêu cầu                   | Hạn phản hồi | Hạn thực hiện máy tính | Tình trạng máy in                            | Nhận xét rà soát, chờ nhóm xác nhận                                               |
| ------------------------- | ------------ | ---------------------- | -------------------------------------------- | --------------------------------------------------------------------------------- |
| Y02 (xóa)                 | 09/11        | 05/12, 30 ngày         | phản hồi trễ 3 ngày                          | Phản hồi 12/11 muộn; hoàn thành 04/12 trước hạn thực hiện, hai hạn phải xét riêng |
| Y05 (phản đối huấn luyện) | 01/12        | 12/12, 15 ngày         | phản hồi trễ 1 ngày; CHƯA XONG · còn 4 ngày  | Ngày phản hồi 02/12 muộn; phạm vi hiện chỉ gồm tập huấn luyện nội bộ              |
| Y06 (rút đồng ý tiếp thị) | 07/12        | 23/12, 20 ngày         | CHƯA PHẢN HỒI · TRỄ; CHƯA XONG · còn 15 ngày | Có bên ngoài cùng xử lý; tình trạng trễ phản hồi là tại mốc xét 08/12             |
| Y08 (xóa)                 | 02/12        | 30/12, 30 ngày         | CHƯA XONG · còn 22 ngày                      | Phản hồi 01/12 trong hạn; chưa hoàn thành nhưng chưa trễ hạn thực hiện            |

- Bản sao ban đầu thiếu là `file_excel_doi_tac`, xuất từ `kho_phan_tich` sang đối tác bảo hiểm; bản đồ mới đã thêm dòng này với cơ sở `KHONG_CO`. Không còn cảnh báo thiếu bản sao chỉ chứng minh bản đồ đã bao phủ nút lineage đã biết, không chứng minh đối tác đã ngừng xử lý hoặc xóa dữ liệu.
- Y02 phải xử lý tại 9 nơi: `app_dat_xe`, `cong_cu_sms`, `crm_cskh`, `danh_sach_quang_cao`, `file_excel_doi_tac`, `ghi_am_tong_dai`, `kho_phan_tich`, `sao_luu`, `tap_huan_luyen_goi_y`.
- Máy giữ lại `he_thong_ke_toan` theo căn cứ nhóm đã ghi: Nghị định 174/2016/NĐ-CP Điều 13, chứng từ kế toán tối thiểu 10 năm. Cần xác nhận phạm vi loại chứng từ áp dụng, chỉ giữ phần thuộc nghĩa vụ, ngừng dùng cho mục đích khác và có bằng chứng xử lý các bản sao. Đây là căn cứ đầu vào của nhóm, không phải kết luận pháp lý do script kiểm chứng.
- `kiem_yeu_cau.py` tính hạn phản hồi bằng ngày làm việc, bỏ cuối tuần và ngày trong `ngay-nghi.csv`; hạn thực hiện tính theo ngày lịch. Hạn dài hơn tùy việc bên ngoài tham gia thực hiện, không chỉ tùy dữ liệu có ở nước ngoài hay không.

## Chu trình 3 · k-ẩn danh

- Quy tắc bảng 12 dòng: tuổi theo khoảng 10 năm, giữ quận, giữ giới tính; không bỏ nhóm nhỏ, không bỏ dòng. Cấu hình giữ mục tiêu k≥3, l≥1 của bài cơ bản.
- `python3 scripts/kiem_an_danh.py` in: **12 dòng, 4 nhóm, k=3, l=1, bỏ 0 dòng (0,0%), ĐẠT**. Đầu ra `ket-qua/cong-bo-12.csv` do script sinh và thuộc danh sách Git bỏ qua.
- Nhóm `30–39 / Quận 3 / Nữ` có 3 dòng cùng điểm đến Bệnh viện Ung bướu, nên l=1. Kẻ biết ba thuộc tính có thể suy ra điểm đến dù không xác định được dòng riêng. Điểm đến bệnh viện không chứng minh bệnh án, nhưng vẫn có thể tạo suy luận nhạy cảm gây hại. k=3 không tự bảo vệ trước suy luận thuộc tính hoặc liên kết nguồn ngoài.
- Mở rộng tập 300: chưa thực hiện trong lần làm này. Không ghi kết quả k=5, l=2 hay tỷ lệ bỏ khi chưa chạy và xác minh.

## Lab 6 · DPIA

- `python3 scripts/kiem_dpia.py`: **0 lỗi hình thức**, **3 dòng cảnh báo `!`** đúng bản chất pháp lý (`P3`, `P4`, `P5` có `co_so = KHONG_CO` nên không được thực hiện và đã đưa vào kết luận dừng). Tệp `ket-qua/dpia-tom-tat.md` đã được script sinh lại kèm sơ đồ luồng Mermaid.
- Bảng luồng có **8 mũi tên**. Máy đếm **4 mũi tên** gắn `NUOC_NGOAI`: `app_tai_xe → api_facecheck`, `kho_tai_xe → api_facecheck`, `kho_tai_xe → dam_may_sao_luu`, `app_tai_xe → sdk_phan_tich`. Hai mũi tên đầu cùng tới FaceCheck tại Singapore, không phải hai nhà cung cấp. SDK đang được gắn `NUOC_NGOAI` do chưa rõ nơi lưu để áp mức kiểm soát cao nhất; cần xác minh nơi lưu và tắt ngay trước khi triển khai.
- Dữ liệu nhạy cảm máy in: `anh_cccd`, `anh_khuon_mat`, `danh_sach_ung_dung`, `toa_do_gps`, `vector_khuon_mat` (5 trường sinh trắc học, giấy tờ tùy thân, vị trí định vị và hành vi ứng dụng theo NĐ 356/2025 Điều 4).
- Bảng mục đích `ngay-06/muc-dich.csv` đã tách đủ **6 mục đích (`P1`–`P6`)**, gồm các mục đích phát sinh/ẩn ngoài thỏa thuận ban đầu (`P3` xếp mức ưu tiên cuốc tự động, `P4` xét thưởng/kỷ luật, `P5` FaceCheck lưu 90 ngày và dùng ảnh cải thiện mô hình đều gán `KHONG_CO`); không dựa vào `DONG_Y` khi tài xế không có lựa chọn tự nguyện.
- Máy tính **3 trường thu thừa (tối thiểu hóa)**: `danh_ba_dien_thoai`, `danh_sach_ung_dung` (SDK bên thứ ba bật mặc định, không mục đích nào cần) và `vector_khuon_mat` (không cần lưu lặp mỗi ca tại kho CaseCo khi chỉ cần `ket_qua_khop`). Các phương án ít xâm phạm hơn cho quét mặt mỗi ca, gửi lặp `anh_cccd` và GPS/gia tốc 50 Hz ngoài chuyến đã trả lời đủ trong `ngay-06/dpia.md` mục 3.
- Rủi ro trước/sau máy in: R1 **6/3**, R2 **9/9**, R3 **9/9**, R4 **9/9**, R5 **6/6**, R6 **9/2**, R7 **6/2**. Rủi ro còn lại cao nhất **9**; kết luận trong `ngay-06/dpia.md` mục 6 là **`DUNG`**, kèm 5 điều kiện tiên quyết và người ký đề xuất là Giám đốc Vận hành phối hợp DPO. R2–R5 giữ nguyên điểm vì biện pháp mới là đề xuất chưa kiểm thử; điểm sau của R1 (3) và R6–R7 (2) là mức dự kiến sau khi ký hợp đồng/triển khai đầy đủ biện pháp, chưa đạt ở thời điểm hiện tại.
- BSFactor đã viết mục 5 quyền tài xế, gồm thông báo trước, khiếu nại và xem lại bởi con người, thời hạn lưu đề xuất, rút đồng ý/phản đối, chuyển yêu cầu tới FaceCheck, thông báo vi phạm 72 giờ, Mẫu 08 và lưu hồ sơ ít nhất 5 năm từ khi khắc phục xong. Đã có đủ bốn loại rủi ro được giao: `QUYET_DINH_TU_DONG`, `THU_THUA`, `SAI_MUC_DICH`, `KHONG_MINH_BACH`.
- Rà owner: **7/7 dòng** có chức danh nghiệp vụ, không dùng IT hoặc Data Engineering làm owner. Đối chiếu bảng phân loại Ngày 5: ảnh khuôn mặt thuộc `Trưởng phòng Quản lý tài xế`, còn bảng hiện tại dùng `Trưởng bộ phận Quản lý tài xế`; cần thống nhất tên chức danh hoặc xác nhận ủy quyền, chưa tự coi hai tên là cùng một người chịu trách nhiệm. `Giám đốc Vận hành` có trong danh mục Ngày 5; `Giám đốc Sản phẩm` của R3 là chức danh đề xuất cho tính năng mới, chưa có trong bảng phân loại Ngày 5, cần bổ sung ánh xạ RACI.
- Charter đã kế thừa bốn mục Checkpoint 1 Ngày 2–5 và đủ bảy ý Ngày 6, liên kết tới bản đồ, DPIA và cấu hình khái quát; phân vai hội đồng chỉ giữ chức danh; mục trạng thái DPIA đã đồng bộ theo kết luận `DUNG`.
- Kiểm tra tích hợp: `python3 -m labkit` báo **`Sẵn sàng nộp.`** (0 lỗi hình thức cho toàn bộ Lab 6); `python3 -m labkit --capstone` báo **`Sẵn sàng nộp cả phần capstone.`** sau khi hoàn thiện bản nháp DPIA capstone.
- Ghi chú sử dụng AI: sử dụng để tra cứu và lên plan, phân chia công việc của từng thành viên trong team

### Câu hỏi đề xuất gửi Pháp chế

Các câu sau **chưa được gửi**, cần nhóm duyệt trước khi chuyển:

1. Từng mục đích chống mượn tài khoản, chấm điểm, xếp chuyến, thưởng/kỷ luật có đáp ứng Điều 19 khoản 1 điểm d không, khi đồng ý của tài xế không tự nguyện? Phạm vi nào phải dừng hoặc thiết kế lại?
2. FaceCheck có được tái dùng ảnh hoặc vector để huấn luyện không? Cần bằng chứng gì để khẳng định ảnh đã khử nhận dạng không thể nhận diện lại?
3. TTL ảnh 24 giờ, GPS app 30 ngày và điểm tuần 90 ngày có phù hợp nghĩa vụ vận tải, giải quyết tranh chấp và quan hệ hợp tác cụ thể không? Cần tách GPS app, GSHT, ảnh camera và chứng từ thế nào?
4. Với hai chặng Singapore và SDK chưa rõ nơi lưu, hồ sơ, biểu mẫu, ngoại lệ và thủ tục hiện hành nào áp dụng? Tư cách tài xế có làm phát sinh ngoại lệ đối với dữ liệu người lao động trên cloud không, và vì sao?
5. Với yêu cầu cung cấp có bên thứ ba tham gia, cần áp hạn nào khi đối chiếu cách diễn đạt Điều 5 khoản 3–4 với quy tắc đơn giản hóa trong script? Quy trình backup phải làm gì để bảo đảm xóa và ngăn tái xuất hiện sau phục hồi?
