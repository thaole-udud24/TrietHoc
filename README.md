# Ôn thi Triết học Mác – Lênin
Web tĩnh (HTML/CSS/JS), không cần máy chủ hay thư viện ngoài. Mở `index.html` là chạy.

## Chạy trên máy
Giải nén rồi mở `index.html`, hoặc chạy `python3 -m http.server` trong thư mục đó và vào http://localhost:8000.

## Đưa lên Netlify
- Kéo thả: https://app.netlify.com/drop, thả file zip. Không cần lệnh build.
- Qua GitHub: đẩy các file trong zip lên repo, trên Netlify chọn Import from Git. `netlify.toml` đã khai báo sẵn (publish ".").

## Cấu trúc
`index.html`, `style.css`, `app.js`, `data.js`, `netlify.toml`, `source/` (dữ liệu nguồn), `BAO-CAO-KIEM-DINH.md`.

## Nội dung
- 6 mục: Tổng quan, Lý thuyết, Ôn chương, Chuyên đề, Đề thi, Thống kê.
- 708 câu: 3 đề × 60 (không trùng nhau); ôn chương (mọi câu ngoài 3 đề) Ch.1: 165, Ch.2: 200, Ch.3: 163; trong đó 204 câu cũng được gom thành 4 chuyên đề (52 / 51 / 50 / 51), tiến độ dùng chung.
- Lý thuyết theo 3 chương, có phần "Theo chủ đề" (17 chủ đề, soạn trong `source/topics.md`).
- Luyện tập: xem đáp án ngay, lưu chỗ đang làm, làm lại câu sai, đánh dấu câu cần nhớ.
- Đề thi: 60 phút, đánh dấu xem lại, chỉ hiện đáp án sau khi nộp.
- Tiến độ lưu bằng LocalStorage trên từng trình duyệt.

## Sửa dữ liệu (thư mục source/)
`q.json` là nguồn dữ liệu chung cho luyện tập và đề thi. Câu đã kiểm định sinh từ `audit_data.py`, `basis.txt`; câu bổ sung (mã W) nằm trong `new1.txt`–`new3.txt` và được `add.py` nối vào; câu chuyên đề (mã G) ở `g1.txt`–`g4.txt`. Từ khóa và chỗ dễ nhầm ở `core.py`, sơ đồ Chương 3 ở `ch3.md`. Sau khi sửa, chạy `python3 site.py` (cần pandoc và file tài liệu gốc, chỉnh đường dẫn trong `site.py`).

## Lưu ý
Giáo trình dùng để đối chiếu là Triết học Mác – Lênin, tái bản lần thứ ba (chương trình 14 chương). 326 câu đã qua kiểm định; 382 câu bổ sung (W và G) được soạn theo giáo trình nhưng kiểm tra nhẹ hơn; xem `BAO-CAO-KIEM-DINH.md`. Phần bài học và tóm tắt lấy từ tài liệu của bạn, chưa đối chiếu từng dòng.
