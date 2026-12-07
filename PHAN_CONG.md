# Phân công công việc · Nhóm DTK · L3 Track5 · Ngày 6

> Tài liệu phân công nội bộ theo [TEAM.md](TEAM.md), [RULES.md](RULES.md), [CHECKPOINTS.md](CHECKPOINTS.md), [RUBRIC.md](RUBRIC.md) và [SUBMISSION.md](SUBMISSION.md). Tuyệt đối không đưa họ tên thật hoặc MSSV lên repo công khai.

## 1. Thành viên nhóm (chỉ dùng tên GitHub)

- **`@NguyenQuangDao`** — Nhóm trưởng
- **`@Nguyenvantung04`** — Thành viên
- **`@BSFactor`** — Thành viên

---

## 2. Luật bắt buộc của bài lab (tuyệt đối không vi phạm)

1. **Ẩn thông tin cá nhân trên repo công khai & AI ([TEAM.md](TEAM.md), [RULES.md](RULES.md)):**
   - Trong [TEAM.md](TEAM.md) và các file đẩy lên fork công khai, **chỉ dùng tên GitHub**, **để trống** cột Họ và tên, MSSV.
   - Không đưa dữ liệu cá nhân thật, mật khẩu, API key vào repo, prompt hoặc trợ lý AI.
2. **Không sửa `du-lieu/` ([RULES.md](RULES.md), [RUBRIC.md](RUBRIC.md)):**
   - Chỉ chỉnh sửa file trong `ngay-06/`, `capstone/` và `TEAM.md`. Mọi chỉnh sửa trong `du-lieu/` bị tính là lỗi che giấu dữ liệu.
3. **Bắt buộc xoay vòng 3 vai sau mỗi chu trình ([TEAM.md](TEAM.md)):**
   - Xoay đều 3 vai: **Người gõ** (sửa CSV/JSON/MD), **Người đọc** (đọc to đặc tả, giữ giờ, đối chiếu slide/luật), **Người chạy** (chạy script, ghi kết quả vào `ngay-06/lab-6.md`).
4. **3 lỗi bị trừ điểm ở mọi bài ([RUBRIC.md](RUBRIC.md)):**
   - **Owner phải là chức danh nghiệp vụ** (VD: *Trưởng vận hành tài xế*, *Giám đốc sản phẩm*). **Cấm** ghi `Data Engineering`, `IT`, `Phòng IT`, `Kỹ thuật`, `Hạ tầng`, `Team Data` (đó là *custodian*, script `kiem_dpia.py` sẽ chặn).
   - **Mỗi mục đích một dòng, một cơ sở pháp lý** — không gộp chung 1 sự đồng ý cho nhiều mục đích.
   - **Không sửa `du-lieu/`**.
5. **Nguyên tắc pháp lý, DPIA & dùng AI ([RULES.md](RULES.md)):**
   - Căn cứ pháp lý phải ghi rõ **văn bản và điều**; chưa chắc thì ghi câu hỏi cho Pháp chế, không đoán.
   - Ghi đúng **rủi ro còn lại**; không hạ điểm cho đẹp khi chưa có biện pháp thật. DPIA được phép kết luận `DUNG` hoặc `CHAP_NHAN_CO_DIEU_KIEN`.
   - **Dùng AI:** chỉ dùng để giải thích điều luật, khái niệm hoặc lỗi script; **không** nhờ AI điền sẵn kết luận, bản đồ mục đích, rủi ro hay DPIA. Nếu có gợi ý pháp lý/rủi ro từ AI, phải ghi nguồn trong `ngay-06/lab-6.md` và đối chiếu lại với slide/văn bản gốc.
6. **Quy định Git & nộp bài ([SUBMISSION.md](SUBMISSION.md)):**
   - Làm chung trên **1 fork** tên `K5-L3-Track5-DAY06-DTK-PrivacyLaw` (hoặc theo quy ước tên nhóm), nhánh `main`. **Không mở Pull Request vào repo đề bài.**
   - Đẩy kèm `ket-qua/dpia-tom-tat.md` do script sinh ra.

---

## 3. Chuẩn bị trước buổi học

| Thành viên | Việc cần làm |
|---|---|
| **`@NguyenQuangDao`** (Nhóm trưởng) | Fork repo, thêm `@Nguyenvantung04` và `@BSFactor` làm collaborator; chạy `python3 check_setup.py` đảm bảo in `Sẵn sàng`; cập nhật [TEAM.md](TEAM.md). |
| **`@Nguyenvantung04`** | Mở sẵn fork **Ngày 3** (catalog, lineage) để dùng cho Chu trình 2 và Capstone. |
| **`@BSFactor`** | Mở sẵn fork **Ngày 5** (RACI, phân loại, ma trận truy cập, lịch lưu giữ, Charter) để soát chéo owner và cập nhật Charter. |

---

## 4. Xoay vòng vai qua 3 Chu trình & Lab 6

| Chặng | Giờ | Đầu ra & Lệnh kiểm tra | Người gõ | Người đọc | Người chạy |
|---|---|---|---|---|---|
| **Chu trình 1** · Cơ sở pháp lý & đồng ý *(15đ)* | 0:10–0:30 | `ngay-06/co-so-phap-ly.csv`, `ngay-06/dong-y.csv`<br>`python3 scripts/kiem_co_so.py`<br>`python3 scripts/kiem_dong_y.py` | `@NguyenQuangDao` | `@Nguyenvantung04` | `@BSFactor` |
| **Chu trình 2** · Yêu cầu của chủ thể *(15đ)* | 0:30–0:50 | `ngay-06/ban-do-muc-dich.csv`<br>`python3 scripts/kiem_yeu_cau.py`<br>`python3 scripts/kiem_yeu_cau.py --chi-tiet Y02` | `@Nguyenvantung04` | `@BSFactor` | `@NguyenQuangDao` |
| **Chu trình 3** · k-ẩn danh *(10đ)* | 0:50–1:10 | `ngay-06/khai-quat.json`<br>`python3 scripts/kiem_an_danh.py` | `@BSFactor` | `@NguyenQuangDao` | `@Nguyenvantung04` |
| **Lab 6** · DPIA FaceCheck & SafeScore *(60đ)* | 1:20–2:10 | `luong-du-lieu.csv`, `muc-dich.csv`, `rui-ro.csv`, `dpia.md`, `lab-6.md`<br>`python3 scripts/kiem_dpia.py` | `@NguyenQuangDao` | `@Nguyenvantung04` | `@BSFactor` |

---

## 5. Phân mảng phụ trách sâu trong Lab 6 (1:20–2:10 · 60 điểm)

Cả nhóm thảo luận chung, nhưng mỗi người chịu trách nhiệm chính nội dung để đảm bảo đủ điểm theo [RUBRIC.md](RUBRIC.md):

### `@NguyenQuangDao` (Nhóm trưởng) — Bước 2, Bước 3, Bước 6 & Chốt nộp
- **Bước 2 (`ngay-06/muc-dich.csv`, 1:28–1:36):** Tách đủ mọi mục đích (gồm cả các mục đích ẩn trong `du-lieu/mo-ta-tinh-nang.md` như nhà cung cấp dùng ảnh cải thiện mô hình, xếp mức ưu tiên cuốc xe, xét thưởng/kỷ luật); không dùng `DONG_Y` khi tài xế không có lựa chọn tự nguyện.
- **Bước 3 (`ngay-06/dpia.md` mục 1, 2, 3, 1:36–1:44):** Điền mô tả tính năng, phân tích dữ liệu nhạy cảm, xử lý các trường máy báo thu thừa (gồm từ `sdk-thu-thap.csv`) và đề xuất phương án ít xâm phạm hơn cho quét mặt & GPS.
- **Bước 6 (`ngay-06/dpia.md` mục 6, 2:04–2:10):** Chốt kết luận (`CHAP_NHAN`, `CHAP_NHAN_CO_DIEU_KIEN` hoặc `DUNG`) khớp rủi ro còn lại, ghi điều kiện cụ thể và người ký (chức danh nghiệp vụ).
- **Chốt mốc Lab 6:** Chạy `python3 -m labkit` ra `Sẵn sàng nộp`, commit & push lên `main` (kèm `ket-qua/dpia-tom-tat.md`).

### `@Nguyenvantung04` — Bước 1, Chuyển ra nước ngoài & Nửa đầu Bước 4–5
- **Bước 1 (`ngay-06/luong-du-lieu.csv`, 1:20–1:28):** Đối chiếu `du-lieu/mo-ta-tinh-nang.md`, `du-lieu/sdk-thu-thap.csv`, `du-lieu/danh-muc-truong.csv`; lập ≥ 6 mũi tên, bắt đủ **2 chặng ra nước ngoài** (API FaceCheck ở Singapore, sao lưu đám mây vùng Singapore) và đánh dấu **SDK bên thứ ba chưa rõ nơi lưu**.
- **Mục 4 (`ngay-06/dpia.md`):** Trình bày các chặng ra nước ngoài và hồ sơ cần lập (Mẫu số 09, kèm Mẫu 01a/01b theo NĐ 356/2025 Điều 18; gửi A05 trong 60 ngày theo Luật 91 Điều 20).
- **Bước 4–5 (`ngay-06/rui-ro.csv`, 1:44–2:04):** Phụ trách nhóm rủi ro `LO_LOT`, `CHUYEN_NUOC_NGOAI`, `LUU_QUA_HAN`, biện pháp giảm thiểu và điểm sau biện pháp.

### `@BSFactor` — Kiểm tra tự động, Quyền tài xế & Nửa sau Bước 4–5
- **Chạy kiểm tra liên tục:** Chạy `python3 scripts/kiem_dpia.py` sau mỗi bước, thông báo ngay lỗi `✗` và cảnh báo `!` để nhóm sửa kịp checkpoint.
- **Mục 5 (`ngay-06/dpia.md`):** Quyền của tài xế (biết trước, khiếu nại, thời hạn lưu, rút đồng ý/phản đối theo NĐ 356 Điều 5) và **kế hoạch xử lý lộ dữ liệu nhạy cảm** (bắt buộc nêu mốc **`72 giờ`** báo tài xế, Mẫu 08, lưu hồ sơ ≥ 5 năm theo NĐ 356 Điều 28–29).
- **Bước 4–5 (`ngay-06/rui-ro.csv`, 1:44–2:04):** Phụ trách nhóm rủi ro `QUYET_DINH_TU_DONG`, `THU_THUA`, `SAI_MUC_DICH`/`KHONG_MINH_BACH`; rà toàn bộ cột `owner` đảm bảo 100% là chức danh nghiệp vụ.
- **Ghi kết quả (`ngay-06/lab-6.md`):** Điền đủ số liệu máy in, câu hỏi gửi Pháp chế, nguồn tham khảo AI (nếu có), không để sót dấu `…`.

---

## 6. Capstone (2:10–2:45 · hạn đẩy trước 23:59 cùng ngày)

Cả nhóm dành **5 phút đầu** chọn **1 tính năng thật của CaseCo** trong catalog của nhóm (không phải FaceCheck hay SafeScore):

| Thành viên | Phần việc Capstone |
|---|---|
| **`@NguyenQuangDao`** | Viết mục **1 (Mô tả), 2 (Luồng dữ liệu), 3 (Mục đích & cơ sở), 6 (Kết luận & người ký)** trong `capstone/dpia-nhap.md`; chạy `python3 -m labkit --capstone` và push trước 23:59. |
| **`@Nguyenvantung04`** | Viết mục **4 (Cần thiết)** và **5 (Rủi ro, biện pháp, owner, điểm sau)** trong `capstone/dpia-nhap.md`; soát chéo owner giữa DPIA với RACI, catalog và phân loại. |
| **`@BSFactor`** | Cập nhật `capstone/van-hanh/charter-v0.md`: chép nội dung Checkpoint 1 (Ngày 2–5) từ fork Ngày 5 và điền đủ 7 ý mục **`## Bảo vệ dữ liệu cá nhân`** (gắn đúng link `ngay-06/ban-do-muc-dich.csv`, `ngay-06/dpia.md`, `ngay-06/khai-quat.json`, không để sót `…` hay `Điền ở Ngày 6`). |

---

## 7. Việc cá nhân (tự làm, không làm thay)

1. **Mục `## INDIVIDUAL` trong [TEAM.md](TEAM.md):** Mỗi bạn tự điền `- Việc đã làm:` và `- Điều học được:` dưới tên GitHub của mình.
2. **Phiếu ra lớp (2:45–3:00):** Tự làm trên giấy (1 câu, 0/1/2 điểm).
3. **Nộp link trên LMS:** Cả 3 bạn đều tự nộp **link fork chung** của nhóm lên LMS.
4. **Bài cá nhân sau buổi (trước Ngày 7):** Tự viết tối đa 400 chữ trả lời 4 câu hỏi trong [docs/handouts/17-phieu-ra-lop-va-bai-ve-nha.md](docs/handouts/17-phieu-ra-lop-va-bai-ve-nha.md) và nộp LMS.

---

## 8. Checklist tự kiểm trước khi đẩy GitHub

- [ ] `TEAM.md` để trống cột Họ và tên, MSSV; đã điền bảng vai và mục `INDIVIDUAL`.
- [ ] Không có thay đổi nào trong thư mục `du-lieu/`.
- [ ] Không còn `owner` là `Data Engineering`, `IT`, `Kỹ thuật`, `Hạ tầng`.
- [ ] Đã chạy `python3 -m labkit` (mốc Lab 6) và `python3 -m labkit --capstone` (mốc Capstone) đều báo `Sẵn sàng nộp`.
- [ ] Đẩy lên nhánh `main` của fork nhóm (kèm `ket-qua/dpia-tom-tat.md`), **không** mở PR về repo đề bài.
