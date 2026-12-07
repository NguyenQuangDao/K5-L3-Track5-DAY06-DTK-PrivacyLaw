# DPIA · FaceCheck và SafeScore · Nhóm …

> Mẫu cho Lab 6. Thay mọi "…" bằng nội dung thật. Các bảng chi tiết nằm trong `luong-du-lieu.csv`, `muc-dich.csv`, `rui-ro.csv`;
> ở đây chỉ viết phần máy không tính được. Chạy `python3 scripts/kiem_dpia.py` để soát.
>
> Thứ tự các mục bám nội dung báo cáo đánh giá tác động (Mẫu số 10; Nghị định 356/2025, Điều 19 khoản 3):
> thông tin các bên → mô tả mục đích, loại dữ liệu, hoạt động xử lý, sơ đồ luồng → đánh giá tuân thủ → rủi ro, hậu quả
> → biện pháp giảm thiểu → kết luận. Hồ sơ thật gửi cơ quan chuyên trách trong 60 ngày kể từ khi bắt đầu xử lý (Luật 91, Điều 21), kèm Mẫu 02a/02b, hợp đồng xử lý dữ liệu và
> các chính sách liên quan; lab chỉ làm phần báo cáo.

## 1 · Mô tả

- Tính năng làm gì, cho ai, từ khi nào: …
- Bên kiểm soát dữ liệu: … · Bên xử lý (nhà cung cấp): …
- Số tài xế bị ảnh hưởng (ước lượng): …

## 2 · Mục đích, loại dữ liệu và luồng

- Bảng mục đích ở `muc-dich.csv`, luồng ở `luong-du-lieu.csv`, sơ đồ máy sinh ở `ket-qua/dpia-tom-tat.md`.
- Dữ liệu cá nhân nhạy cảm trong luồng (chép dòng máy in) và vì sao mỗi loại là nhạy cảm: …

## 3 · Cần thiết và cân xứng

- Quét mặt mỗi ca có cần không, hay mỗi tuần, hay chỉ khi có dấu hiệu bất thường? Vì sao: …
- Có cần gửi `anh_cccd` sang nhà cung cấp không, hay chỉ lần đầu: …
- GPS mỗi giây kể cả lúc không chở khách có cần không: …
- Những trường máy báo "thu thừa", nhóm xử lý thế nào: …
- Điều khoản "nhà cung cấp dùng ảnh để cải thiện mô hình": chấp nhận, đàm phán lại hay từ chối: …

## 4 · Chuyển ra nước ngoài

- Các chặng ra nước ngoài nhóm tìm được: (1) App tài xế và kho tài xế gửi `anh_khuon_mat`, `anh_cccd` sang API của **FaceCheck Pte. Ltd.** đặt tại **Singapore**; (2) Kho tài xế sao lưu hằng đêm sang dịch vụ đám mây vùng **Singapore** gồm `anh_khuon_mat`, `vector_khuon_mat`, `anh_cccd`, `toa_do_gps`; (3) Ngoài ra, **SDK phân tích bên thứ ba** đang bật mặc định thu `danh_ba_dien_thoai` và `danh_sach_ung_dung` nhưng chưa rõ vị trí máy chủ lưu trữ (tạm xếp vào diện có rủi ro chuyển ra nước ngoài cần kiểm tra và tắt ngay).
- Hồ sơ cần lập, gửi ai, hạn bao lâu: Phải lập **Hồ sơ đánh giá tác động chuyển dữ liệu cá nhân ra nước ngoài** theo **Mẫu số 09** (kèm **Mẫu 01a/01b** theo **Nghị định 356/2025/NĐ-CP, Điều 18**), gửi cơ quan chuyên trách bảo vệ dữ liệu cá nhân thuộc Bộ Công an (**Cục A05**) trong thời hạn **60 ngày** kể từ ngày đầu tiên chuyển dữ liệu ra nước ngoài (**Luật 91/2025/QH15, Điều 20**).

## 5 · Quyền của tài xế

Các quy trình và thời hạn lưu dưới đây là đề xuất cho thiết kế mới, chưa phải biện pháp đã triển khai. Trưởng bộ phận Quản lý tài xế chịu trách nhiệm quyền tài xế; nhân sự bảo vệ dữ liệu cá nhân điều phối và theo dõi hạn.

- Trước khi bật tính năng, thông báo trong app phải nêu CaseCo là bên kiểm soát; dữ liệu ảnh, ảnh căn cước, vector, GPS và cảm biến được thu với tần suất nào; từng mục đích và căn cứ riêng; cách điểm ảnh hưởng xếp chuyến, thưởng, kỷ luật và khóa tài khoản; giới hạn và khả năng sai của mô hình. Nêu FaceCheck Pte. Ltd., API và bản sao lưu tại Singapore, các nhà thầu phụ, thời hạn lưu từng loại, quyền và kênh liên hệ. SDK chưa rõ nơi lưu phải được làm rõ trước khi bật. Không coi nút đồng ý bắt buộc để nhận chuyến là lựa chọn tự nguyện. Cung cấp phương án xác minh thay thế và tách mục đích tùy chọn khỏi dịch vụ cốt lõi.
- Khiếu nại qua mục "Quyền dữ liệu và khiếu nại điểm" trong app hoặc tổng đài hỗ trợ tài xế, có mã theo dõi và đường tiếp nhận ngoài app cho người bị khóa. Trưởng bộ phận Quản lý tài xế phân công người xem lại ảnh, điều kiện chụp, dữ liệu cảm biến, phiên bản mô hình và lý do quyết định. Đề xuất xác nhận tiếp nhận trong 1 ngày làm việc, người có thẩm quyền rà soát ban đầu trong 2 ngày làm việc; đây là SLA nội bộ, không thay thời hạn pháp luật. Không chỉ chạy lại cùng mô hình để bác khiếu nại. Cho xác minh thủ công và tạm dừng hậu quả bất lợi chưa được kiểm chứng; quyết định cuối phải có người chịu trách nhiệm và thông báo lý do, cách yêu cầu sửa dữ liệu.
- Đề xuất lưu ảnh quét và bản ảnh căn cước dùng cho từng lần đối chiếu tối đa 24 giờ kể từ khi hoàn tất đối chiếu. Trường hợp có khiếu nại, tách riêng chứng cứ cần thiết theo lệnh giữ có phạm vi, người duyệt và ngày rà lại. Đàm phán FaceCheck giảm mức 90 ngày hiện tại xuống cùng hạn 24 giờ, cấm dùng lại để huấn luyện. Không gửi lại ảnh căn cước mỗi ca nếu có phương án xác thực ít dữ liệu hơn. Vector tham chiếu chỉ giữ khi còn cần xác thực tài khoản hoạt động, rà nhu cầu hằng tháng và đề xuất xóa trong 30 ngày từ khi kết thúc hợp tác; vector trả về mỗi ca không cần cho mục đích đã duyệt thì xóa cùng ảnh. GPS và cảm biến thô chỉ thu trong chuyến, đề xuất TTL 30 ngày từ thời điểm thu; điểm tuần và lý do quyết định đề xuất giữ 90 ngày từ lúc tính để giải quyết khiếu nại. Đây là thời hạn nội bộ cần Owner và Pháp chế duyệt, không phải sàn luật. Tách GPS app khỏi dữ liệu thiết bị giám sát hành trình và ảnh camera có thể chịu nghĩa vụ khác. Các TTL này cần được phê duyệt như thay đổi lịch đề xuất Ngày 5, không suy ra từ cách tính cuối năm của bài Ngày 5. Hết hạn thì xóa ở kho chính, FaceCheck, nhà thầu phụ và bản sao; đặt hạn hết vòng đời backup, chặn khôi phục dữ liệu đã có lệnh xóa và tái áp lệnh xóa sau phục hồi. Custodian thực thi, Owner ký và giữ bằng chứng xóa. Không xem mã hóa hoặc vector hóa là ẩn danh.
- Rút đồng ý, hạn chế hoặc phản đối qua cùng mục trong app hoặc tổng đài, xác minh bằng tài khoản đã đăng nhập hoặc kênh đã đăng ký, tránh yêu cầu thêm ảnh căn cước nếu không cần. Theo Nghị định 356/2025/NĐ-CP Điều 5 khoản 2, phản hồi trong 02 ngày làm việc; thực hiện trong 15 ngày, hoặc 20 ngày khi cần bên xử lý, bên thứ ba cùng ngừng xử lý. Chỉ gia hạn một lần tối đa 15 ngày khi có lý do cần thiết, hợp lý và thông báo cho tài xế. Không tự gia hạn mặc định. Ngoại lệ Điều 19 Luật 91/2025/QH15 phải được xác định cho đúng mục đích và giải thích, không dùng để tiếp tục mọi xử lý. CaseCo gửi lệnh có mã yêu cầu tới FaceCheck và các bên nhận liên quan, yêu cầu xác nhận ngừng xử lý, xóa khi có căn cứ và xử lý các bản sao, rồi kiểm tra trước khi đóng yêu cầu. Xem hoặc chỉnh sửa dữ liệu có hạn phản hồi 02 ngày làm việc, thực hiện 10 ngày, trường hợp cần bên ngoài chỉnh sửa là 15 ngày theo khoản 3. Xóa có hạn 20 ngày, hoặc 30 ngày khi bên ngoài cùng thực hiện theo khoản 4; phần phải giữ theo luật cần tách riêng và giải thích. Các mốc thực hiện là ngày lịch kể từ ngày nhận yêu cầu đúng thủ tục, phân biệt với ngày làm việc để phản hồi.
- Khi lộ ảnh sinh trắc, vector hoặc GPS: kích hoạt đội xử lý sự cố, ghi mốc phát hiện, khoanh vùng quyền truy cập và giữ log chứng cứ. Nhân sự bảo vệ dữ liệu cá nhân phối hợp Trưởng bộ phận Quản lý tài xế thông báo tài xế bị ảnh hưởng trong không quá **72 giờ** từ phát hiện theo Nghị định 356 Điều 29 khoản 1. Thông báo nêu thời điểm và cách phát hiện, loại dữ liệu bị ảnh hưởng, mức độ và rủi ro, biện pháp đã/đang/sẽ làm, hướng dẫn phòng ngừa và đầu mối liên hệ. Nếu không thể liên hệ đủ do kỹ thuật hoặc khẩn cấp, thông báo trên app hoặc website chính thức rồi liên hệ trực tiếp ngay khi có thể theo khoản 3. Báo cơ quan chuyên trách bảo vệ dữ liệu cá nhân thuộc Bộ Công an, đầu mối A05, hoặc qua Cổng thông tin quốc gia bằng **Mẫu số 08**, với các nội dung tại Điều 28. Với vi phạm có thể xâm phạm quyền lợi thuộc Luật 91 Điều 23 khoản 1, hạn báo cơ quan là chậm nhất 72 giờ kể từ phát hiện; đồng thời lập biên bản xác nhận và phối hợp xử lý theo khoản 2. Lưu hồ sơ vi phạm ít nhất **5 năm kể từ ngày khắc phục xong sự cố** theo Nghị định 356 Điều 29 khoản 1 điểm c. Hợp đồng phải buộc FaceCheck và nhà thầu phụ báo CaseCo ngay khi phát hiện, đề xuất SLA tối đa 4 giờ, cung cấp phạm vi dữ liệu, mốc phát hiện, biện pháp khống chế và cập nhật liên tục. SLA 4 giờ là điều kiện hợp đồng đề xuất; nghĩa vụ báo kịp thời của bên xử lý theo Luật 91 Điều 23 khoản 1 không cho phép chờ điều tra xong mới báo.

Nguồn đối chiếu: [Nghị định 356/2025/NĐ-CP, Điều 5, 28–29](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/01/356-nd.signed.pdf), [bản tra cứu toàn văn](https://thuvienphapluat.vn/van-ban/Quyen-dan-su/Nghi-dinh-356-2025-ND-CP-huong-dan-Luat-Bao-ve-du-lieu-ca-nhan-687428.aspx) và [Luật 91/2025/QH15, Điều 23](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/7/91qh.signed.pdf). Các đề xuất lưu giữ, SLA và rà soát thủ công phải được nhóm phê duyệt và kiểm chứng trước khi hạ điểm rủi ro.

## 6 · Kết luận

**Kết luận:** …

<!-- Một trong: CHAP_NHAN · CHAP_NHAN_CO_DIEU_KIEN · DUNG -->

- Điều kiện kèm theo (nếu có): …
- Rủi ro còn lại cao nhất và vì sao chấp nhận được hoặc không: …
- Người ký (owner nghiệp vụ): … · Nhân sự bảo vệ dữ liệu: … · Ngày: …
