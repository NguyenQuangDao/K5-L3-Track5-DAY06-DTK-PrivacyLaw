# Lab 6 · Ghi kết quả · Nhóm D
## Chu trình 1 · Cơ sở pháp lý

- `python3 scripts/kiem_co_so.py`: đủ 8 dòng, giá trị hợp lệ. `python3 scripts/kiem_dong_y.py`: đủ 4 màn hình, giá trị nhất quán. Máy chỉ kiểm tra hình thức, không chấm đúng căn cứ pháp lý.
- Việc nhóm tranh luận lâu nhất và kết luận sau khi chữa: chưa có biên bản để xác nhận. Đề xuất nhóm rà H7: dữ liệu thực sự không thể xác định cá nhân cần phân biệt với dữ liệu cá nhân dùng theo thỏa thuận; không mặc nhiên cho rằng gộp theo quận đã loại mọi khả năng nhận diện lại.
- Cặp đối chiếu đề xuất: H1 và H5 đều liên quan dữ liệu chuyến đi. Ghép xe, tính cước theo thỏa thuận không tự cho phép chuyển lịch sử chuyến sang định giá bảo hiểm. Cần kiểm tra thêm giới hạn chuyển giao và cấm mua bán; kết quả có sẵn nằm trong `co-so-phap-ly.csv`, chưa có xác nhận đã chữa trên lớp.
- Theo `dong-y.csv`, B là màn hình duy nhất có đủ năm điều kiện; C hỏng tính tự nguyện vì "Để sau" làm tài xế mất trạng thái nhận chuyến. Đây là kết quả đọc bảng hiện có, không phải suy ra tính hợp lệ chỉ vì script thoát mã 0.

## Chu trình 2 · Yêu cầu của chủ thể

`python3 scripts/kiem_yeu_cau.py --chi-tiet Y02` dừng với **9 lỗi** do cả 9 hệ thống trong bản đồ chưa được ghi mục đích. Máy chưa in hạn thực hiện và tình trạng cho bất kỳ yêu cầu nào.

| Yêu cầu | Hạn thực hiện máy tính | Tình trạng máy in | Nhóm có đồng ý không |
|---|---|---|---|
| Y02 (xóa) | Chưa tính vì bản đồ chưa hợp lệ | Chưa in bảng yêu cầu | Chờ người phụ trách hoàn thiện bản đồ rồi kiểm lại |
| Y05 (phản đối dùng để huấn luyện) | Chưa tính vì bản đồ chưa hợp lệ | Chưa in bảng yêu cầu | Chờ xác định đúng các bên cần cùng ngừng xử lý |
| Y06 (rút đồng ý tiếp thị) | Chưa tính vì bản đồ chưa hợp lệ | Chưa in bảng yêu cầu | Chờ kết quả máy và đối chiếu Điều 5 |
| Y08 (xóa) | Chưa tính vì bản đồ chưa hợp lệ | Chưa in bảng yêu cầu | Chờ kết quả máy và căn cứ phần phải giữ |

- Đọc trực tiếp `du-lieu/lineage.csv` thấy bản sao `file_excel_doi_tac` nhận từ `kho_phan_tich`, chưa có trong bản đồ ban đầu. Cần xác minh người xuất, bên giữ và nơi lưu; đây là nhận xét từ tệp nguồn, chưa phải cảnh báo do script in ở lần chạy hiện tại.
- Y02 và phần giữ lại: hệ thống kế toán có thể phải giữ đúng chứng từ thuộc nghĩa vụ kế toán, nhưng phải xác nhận loại chứng từ, thời hạn và ghi văn bản/điều vào `can_cu_giu`. Không tự quyết giữ toàn bộ hồ sơ khách hàng chỉ vì một phần là chứng từ; tách phần giữ khỏi mục đích tiếp thị hoặc huấn luyện. Danh sách cuối chờ người phụ trách bản đồ xác nhận.
- Lệnh tái kiểm: `python3 scripts/kiem_yeu_cau.py` và `python3 scripts/kiem_yeu_cau.py --chi-tiet Y02`. Script mặc định xét trễ tại 08/12/2026, không phải ngày chạy thực tế; cần ghi rõ mốc xét này hoặc truyền `--ngay`.

## Chu trình 3 · k-ẩn danh

- Quy tắc bảng 12 dòng: tuổi theo khoảng 10 năm, giữ quận, giữ giới tính; không bỏ nhóm nhỏ, không bỏ dòng. Cấu hình giữ mục tiêu k≥3, l≥1 của bài cơ bản.
- `python3 scripts/kiem_an_danh.py` in: **12 dòng, 4 nhóm, k=3, l=1, bỏ 0 dòng (0,0%), ĐẠT**. Đầu ra `ket-qua/cong-bo-12.csv` do script sinh và thuộc danh sách Git bỏ qua.
- Nhóm `30–39 / Quận 3 / Nữ` có 3 dòng cùng điểm đến Bệnh viện Ung bướu, nên l=1. Kẻ biết ba thuộc tính có thể suy ra điểm đến dù không xác định được dòng riêng. Điểm đến bệnh viện không chứng minh bệnh án, nhưng vẫn có thể tạo suy luận nhạy cảm gây hại. k=3 không tự bảo vệ trước suy luận thuộc tính hoặc liên kết nguồn ngoài.
- Mở rộng tập 300: chưa thực hiện trong lần làm này. Không ghi kết quả k=5, l=2 hay tỷ lệ bỏ khi chưa chạy và xác minh.

## Lab 6 · DPIA

- `python3 scripts/kiem_dpia.py` sau khi thêm R2–R5: **7 lỗi, 0 dòng cảnh báo `!`**. Luồng hiện chỉ có 1 mũi tên mẫu; mục đích P1 chưa có cơ sở, trường cần và căn cứ; `dpia.md` ngoài mục 5 còn 19 ô mẫu và chưa có kết luận hợp lệ.
- Số chặng ra nước ngoài máy tìm được: **0**. Đây là kết quả trên bảng luồng chưa hoàn thiện, không chứng minh không có chuyển dữ liệu. Đặc tả nêu FaceCheck Singapore và sao lưu Singapore; SDK chưa rõ nơi lưu. Cần hoàn thiện luồng trước khi đối chiếu lại.
- Dữ liệu nhạy cảm trong luồng máy in: **không có**, vì luồng mẫu chỉ chứa `thoi_diem_quet`; không phải kết luận tính năng không xử lý dữ liệu nhạy cảm.
- Số trường thu thừa máy tính: **7**, gồm `anh_khuon_mat`, `danh_ba_dien_thoai`, `danh_sach_ung_dung`, `gia_toc`, `thoi_diem_quet`, `toa_do_gps`, `toc_do`. Do `truong_can` đang trống, đây là chênh lệch kỹ thuật tạm thời giữa luồng/SDK và bảng mục đích, phải rà lại khi bảng mục đích hoàn thiện.
- Rủi ro trước/sau máy in: R1 **6/3**, R2 **9/9**, R3 **9/9**, R4 **9/9**, R5 **6/6**. Rủi ro còn lại cao nhất **9**; kết luận trong `dpia.md` máy in **—**, tức chưa có. R2–R5 giữ nguyên điểm vì mới có đề xuất, chưa có bằng chứng thực thi. R1 là dòng kế thừa của người phụ trách lộ lọt, cần xác nhận hợp đồng và bằng chứng xóa trước khi công nhận điểm 3; điều khoản 90 ngày hiện tại chưa phải cam kết 24 giờ.W
- Charter đã kế thừa bốn mục Checkpoint 1 từ bản Ngày 5 phiên bản `ee53a06`, giữ rõ nguồn và viết đủ bảy ý bảo vệ dữ liệu; chưa coi lịch lưu giữ đề xuất của Ngày 5 là sàn luật đã xác nhận.
- Kiểm tra tích hợp: `python3 -m labkit` còn **2 nhóm lỗi hình thức** là bản đồ và DPIA. `python3 -m labkit --capstone` còn **3 nhóm lỗi**, thêm bản nháp DPIA capstone còn 23 ô mẫu. Cả hai lệnh xác nhận cấu hình k-ẩn danh đạt và nhật ký đã điền; lệnh capstone xác nhận mục bảo vệ dữ liệu trong Charter đã điền. Chưa lệnh nào báo sẵn sàng nộp.

### Câu hỏi đề xuất gửi Pháp chế

Các câu sau **chưa được gửi**, cần nhóm duyệt trước khi chuyển:

1. Từng mục đích chống mượn tài khoản, chấm điểm, xếp chuyến, thưởng/kỷ luật có đáp ứng Điều 19 khoản 1 điểm d không, khi đồng ý của tài xế không tự nguyện? Phạm vi nào phải dừng hoặc thiết kế lại?
2. FaceCheck có được tái dùng ảnh hoặc vector để huấn luyện không? Cần bằng chứng gì để khẳng định ảnh đã khử nhận dạng không thể nhận diện lại?
3. TTL ảnh 24 giờ, GPS app 30 ngày và điểm tuần 90 ngày có phù hợp nghĩa vụ vận tải, giải quyết tranh chấp và quan hệ hợp tác cụ thể không? Cần tách GPS app, GSHT, ảnh camera và chứng từ thế nào?
4. Với hai chặng Singapore và SDK chưa rõ nơi lưu, hồ sơ, biểu mẫu, ngoại lệ và thủ tục hiện hành nào áp dụng? Tư cách tài xế có làm phát sinh ngoại lệ đối với dữ liệu người lao động trên cloud không, và vì sao?
5. Với yêu cầu cung cấp có bên thứ ba tham gia, cần áp hạn nào khi đối chiếu cách diễn đạt Điều 5 khoản 3–4 với quy tắc đơn giản hóa trong script? Quy trình backup phải làm gì để bảo đảm xóa và ngăn tái xuất hiện sau phục hồi?