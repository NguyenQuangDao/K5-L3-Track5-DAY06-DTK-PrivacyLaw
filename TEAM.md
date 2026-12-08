# TEAM · Track 5 · Day 06

- **Tên nhóm:** DTK
- **Lớp:** L3 Track5
- **Nhóm đọc chéo DPIA của chúng tôi:**

## Thành viên

Trên fork công khai, dùng tên GitHub và để trống họ tên, MSSV. Ghi phần việc ở Lab 6 và capstone Ngày 6 vào cột Phân công.

| STT | Tên GitHub      | Họ và tên | MSSV | Phân công                                                                                                                        |
| --: | --------------- | --------- | ---- | -------------------------------------------------------------------------------------------------------------------------------- |
|   1 | NguyenQuangDao  | Nguyễn Quang Đạo | 2A202603614 | Nhóm trưởng · Chu trình 1 (gõ), Lab 6 (mục đích, cần thiết, kết luận DPIA), Capstone (DPIA nháp mục 1–3, 6 & kiểm nộp)           |
|   2 | Nguyenvantung04 | Nguyễn Văn Tùng | 2A202603471 | Chu trình 2 (gõ), Lab 6 (luồng dữ liệu, chuyển nước ngoài, rủi ro lộ/lưu/chuyển), Capstone (DPIA nháp mục 4–5 & soát chéo owner) |
|   3 | BSFactor        | Nguyễn Nam Khánh | 2A202603871 | Chu trình 3 (gõ), Lab 6 (chạy script, quyền tài xế & 72h, rủi ro tự động/thu thừa, lab-6.md), Capstone (Charter mục Ngày 6)      |

## Vai trong ba chu trình và Lab 6

Vai đổi sau mỗi chu trình: **Người gõ** (sửa file CSV, JSON, Markdown), **Người đọc** (đọc to đặc tả và yêu cầu, giữ giờ, đối chiếu luật trên slide), **Người chạy** (chạy script, ghi kết quả vào `ngay-06/lab-6.md`).

| Phần                              | Người gõ         | Người đọc        | Người chạy       |
| --------------------------------- | ---------------- | ---------------- | ---------------- |
| Chu trình 1 · cơ sở pháp lý       | @NguyenQuangDao  | @Nguyenvantung04 | @BSFactor        |
| Chu trình 2 · yêu cầu của chủ thể | @Nguyenvantung04 | @BSFactor        | @NguyenQuangDao  |
| Chu trình 3 · k-ẩn danh           | @BSFactor        | @NguyenQuangDao  | @Nguyenvantung04 |
| Lab 6                             | @NguyenQuangDao  | @Nguyenvantung04 | @BSFactor        |

## INDIVIDUAL

Mỗi bạn sao chép mục dưới đây và ghi một việc cụ thể mình đã làm cùng một điều mình học được.

### @NguyenQuangDao

- Việc đã làm: Nhóm trưởng điều phối và chuẩn bị repo nhóm DTK; thực hiện Chu trình 1 (Người gõ `ngay-06/co-so-phap-ly.csv` và `ngay-06/dong-y.csv`), Chu trình 2 (Người chạy `kiem_yeu_cau.py` và cập nhật bảng kết quả/Y02 trong `ngay-06/lab-6.md`), Chu trình 3 (Người đọc đối chiếu yêu cầu k-ẩn danh), Lab 6 (tách 6 mục đích trong `ngay-06/muc-dich.csv`, hoàn thiện mục 1, 2, 3 và 6 trong `ngay-06/dpia.md`, chạy `kiem_dpia.py` và `python3 -m labkit`), và Capstone (viết mục 1, 2, 3, 6 cho tính năng gợi ý điểm đến trong `capstone/dpia-nhap.md`).
- Điều học được: Không được dùng sự đồng ý (`DONG_Y`) khi chủ thể không có lựa chọn tự nguyện thực sự (ví dụ tài xế mất quyền nhận chuyến nếu từ chối); phải tách từng mục đích riêng kể cả mục đích ẩn trong điều khoản nhà cung cấp để phát hiện dữ liệu thu thừa (như danh bạ, danh sách ứng dụng từ SDK mặc định và `vector_khuon_mat`); và sẵn sàng kết luận `DUNG` trong DPIA khi rủi ro còn lại vẫn ở mức 9/9 và chưa có bằng chứng kiểm thử biện pháp.

### @Nguyenvantung04

- Việc đã làm: Thực hiện Chu trình 1 (Người đọc đối chiếu căn cứ Luật 91/2025 & NĐ 356/2025), Chu trình 2 (Người gõ `ngay-06/ban-do-muc-dich.csv` cho 9 hệ thống + bản sao `file_excel_doi_tac`), Chu trình 3 (Người chạy `kiem_an_danh.py`), và Lab 6 (lập `ngay-06/luong-du-lieu.csv`, mục 4 chuyển ra nước ngoài trong `ngay-06/dpia.md`, và nhóm rủi ro `LO_LOT`, `CHUYEN_NUOC_NGOAI`, `LUU_QUA_HAN` trong `ngay-06/rui-ro.csv`).
- Điều học được: Phân biệt rõ bên xử lý/bên thứ ba khi dữ liệu đi ra nước ngoài (phải lập hồ sơ Mẫu số 09 gửi A05 trong 60 ngày), tầm quan trọng của việc kiểm tra SDK bên thứ ba bật mặc định để phát hiện dữ liệu thu thừa, và luôn gắn Owner là chức danh nghiệp vụ thay vì Data Engineering/IT.

### @BSFactor

- Việc đã làm: Chạy kiểm tra cơ sở pháp lý và đồng ý ở Chu trình 1; rà bản đồ mục đích, lineage và kết quả yêu cầu chủ thể ở Chu trình 2; sửa `ngay-06/khai-quat.json` để bảng 12 dòng đạt k=3, l=1, không bỏ dòng. Trong Lab 6, viết mục 5 quyền tài xế và xử lý sự cố trong `ngay-06/dpia.md`, bổ sung R2–R5 về quyết định tự động, thu thừa, sai mục đích và thiếu minh bạch, rà owner nghiệp vụ, chạy script và ghi kết quả vào `ngay-06/lab-6.md`. Với Capstone, kế thừa Charter Ngày 5 và hoàn thiện bảy ý bảo vệ dữ liệu cá nhân; phân vai chỉ dùng chức danh.
- Điều học được: Đạt k=3 vẫn có thể lộ thuộc tính khi l=1, như nhóm có cùng điểm đến bệnh viện. Script chạy thành công chỉ xác nhận các điều kiện nó kiểm tra, không chứng minh căn cứ pháp lý đúng hoặc biện pháp đã triển khai; cần giữ nguyên điểm rủi ro khi chưa có bằng chứng giảm thiểu. Khi xử lý yêu cầu chủ thể, phải theo cả bản sao trong lineage và phân biệt hạn phản hồi với hạn thực hiện.
