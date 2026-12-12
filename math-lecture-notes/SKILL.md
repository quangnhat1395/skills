---
name: math-lecture-notes
description: Soạn lecture note (bài giảng/tài liệu học tập) môn Toán bậc đại học bằng LaTeX — bám đề cương hoặc cấu trúc đề thi, mỗi mục theo trình tự tóm tắt lý thuyết → ví dụ → bài tập mẫu → bài tập tự luyện có đáp án; tự tìm và đánh giá tài liệu tham khảo trên mạng, đề xuất mục lục trước, có agent rà soát độc lập, xuất PDF kèm zip mã nguồn. Dùng skill này bất cứ khi nào người dùng muốn soạn lecture note, bài giảng dạng văn bản, tài liệu ôn thi, đề cương ôn tập có lời giải, "giáo trình tóm tắt", handout hay sách bài tập cho một học phần Toán/Thống kê/Toán kinh tế/Toán tài chính ở đại học — kể cả khi họ chỉ đưa một giáo trình hoặc slide và nói "soạn tài liệu cho sinh viên ôn". Không dùng cho slide Beamer (đã có skill riêng) hay paper nghiên cứu.
---

# Soạn lecture note Toán đại học

Kết quả cuối cùng là một tài liệu sinh viên có thể tự học để làm được đề thi: lý thuyết
vừa đủ, ví dụ ngay cạnh khái niệm, bài tập mẫu đúng dạng đề, và bài tự luyện có đáp án.
Tác giả (giảng viên) nhận **PDF** để xem ngay và **zip mã nguồn LaTeX** để tự chỉnh sửa.

Tài nguyên trong skill:
- `assets/template/` — dự án LaTeX mẫu (XeLaTeX): `main.tex`, `lecturenote.sty`
  (định dạng + môi trường), `annotate-equations.sty` (chú giải công thức), chương mẫu,
  lời nói đầu, bảng "Bản đồ nội dung", `references.bib`, `latexmkrc`.
- `references/latex-conventions.md` — cú pháp môi trường, nhãn, quy tắc annotate-equations, văn phong.
- `references/source-evaluation.md` — tìm và chấm điểm tài liệu tham khảo.
- `references/reviewer-prompt.md` — prompt cho agent rà soát độc lập và cách xử lý báo cáo.
- `scripts/check_notes.py` — kiểm cấu trúc (đủ 4 phần, bài–đáp án khớp, nhãn, trích dẫn).
- `scripts/build.sh` — kiểm cấu trúc → biên dịch → xuất `<Tên>.pdf` + `<Tên>_source.zip`.

## Quy trình

Lập danh sách công việc (task list) theo 7 bước dưới đây để tác giả theo dõi tiến độ.

### Bước 1 — Thu thập đầu vào

Cần có (hỏi gộp một lần những gì còn thiếu, đừng hỏi từng câu):
1. **Tài liệu gốc**: giáo trình, sách tham khảo hoặc slide của học phần. Đây là khung lý thuyết
   và hệ ký hiệu chuẩn. Nếu người dùng không có, đề nghị họ cho biết tên giáo trình chính; nếu
   vẫn không có thì bước 2 tìm một giáo trình mở phù hợp làm tài liệu chính và nói rõ điều đó.
2. **Đề cương học phần** (CLO, nội dung từng chương) **hoặc cấu trúc đề thi dự kiến**
   (số câu, dạng câu, thang điểm). Có cả hai thì càng tốt.
3. Đối tượng người học (ngành, năm), ngôn ngữ (Việt / Anh / song ngữ), phạm vi
   (cả học phần hay một số chương), tên tác giả, mã học phần.

Đọc kỹ file người dùng đính kèm (dùng skill đọc PDF/PPTX/DOCX khi cần). Rút ra:
danh sách chủ đề theo thứ tự trong giáo trình, hệ ký hiệu chính, CLO, dạng câu hỏi thi.

### Bước 2 — Tìm và đánh giá tài liệu tham khảo

Đọc `references/source-evaluation.md`. Tìm trên mạng theo **từng chủ đề lớn** (tách truy vấn),
cả tài liệu tiếng Anh và tiếng Việt. Chấm điểm 5 tiêu chí, chọn 3–8 tài liệu. Kết quả là bảng
đánh giá, trình cùng mục lục ở bước 3. Mục đích: lấy thêm góc nhìn trình bày, nguồn bài tập
có đáp án, và thuật ngữ tiếng Việt chuẩn — không phải để chép.

### Bước 3 — Đề xuất mục lục và chờ tác giả duyệt

Đây là điểm dừng bắt buộc: soạn cả tài liệu rồi mới phát hiện sai phạm vi thì rất tốn công sửa.
Trình trong tin nhắn (không tạo file):

- **Mục lục đề xuất**: chương → mục; mỗi mục ghi CLO, dạng câu đề thi phục vụ, nguồn
  (chương/mục giáo trình gốc + tài liệu tham khảo), dự kiến số ví dụ / bài tập mẫu / bài tự luyện.
- **Bảng tài liệu tham khảo** đã chấm điểm.
- Các giả định đang dùng (ký hiệu theo giáo trình nào, mức độ chứng minh, độ dài dự kiến).

Hỏi tác giả duyệt hoặc chỉnh. Chỉ sang bước 4 khi đã được xác nhận. Nếu tác giả đã nói trước
"cứ làm luôn" thì vẫn trình mục lục ở đầu tin nhắn nhưng tiếp tục soạn.

### Bước 4 — Soạn nội dung

1. Sao chép `assets/template/` thành thư mục dự án (vd. `LectureNote_<MaHP>/`); điền thông tin ở
   đầu `main.tex`; mỗi chương một file `chapters/chuongNN.tex` và thêm `\include` tương ứng.
2. Đọc `references/latex-conventions.md` rồi soạn **từng chương**: dựng khung `\section` theo
   mục lục đã duyệt trước, sau đó viết nội dung từng mục theo đúng 4 phần.
3. Trong khi soạn, ghi một bảng ký hiệu–thuật ngữ (file `notation.md` trong dự án, không biên dịch)
   để giữ nhất quán giữa các chương.
4. **Kiểm từng đáp số bằng máy** ngay khi viết: với bài tính toán (đạo hàm, tích phân, ma trận,
   xác suất, nghiệm phương trình…) chạy Python/SymPy để xác nhận ví dụ, lời giải mẫu và đáp án.
   Sai đáp án là lỗi gây hại nhất trong tài liệu tự học.
5. Điền bảng "Bản đồ nội dung" (`frontmatter/bandonoidung.tex`) và `references.bib` (có trường `note`).
6. Dùng annotate-equations cho công thức then chốt ở phần lý thuyết theo quy tắc trong
   `latex-conventions.md`; mỗi công thức như vậy phải xem lại trên PDF.

### Bước 5 — Kiểm tra cấu trúc và biên dịch bản nháp

```bash
python3 <skill>/scripts/check_notes.py <dự-án>      # sửa hết LỖI
cd <dự-án> && latexmk -xelatex -r latexmkrc main.tex
```
Xem các trang PDF có hình, bảng, chú giải công thức (chuyển trang sang ảnh bằng `pdftoppm` rồi
xem) để bắt lỗi tràn lề, chú giải đè chữ, khối hộp trống. Bản nháp này **chưa** phải Version 1.

### Bước 6 — Rà soát độc lập trước Version 1.0

Đọc `references/reviewer-prompt.md` và gọi **một agent mới** (Agent tool) với prompt trong đó.
Agent không có ngữ cảnh soạn thảo nên đọc tài liệu như sinh viên — bắt được chỗ khó hiểu,
lộn xộn, ký hiệu không nhất quán mà người soạn không thấy. Trong lúc chờ, có thể tự rà soát
song song phần đáp án. Nhận báo cáo → sửa → chạy lại bước 5. Tối đa 2 vòng rà soát.
Không có Agent tool thì làm theo hướng dẫn thay thế ở cuối `reviewer-prompt.md`.

### Bước 7 — Xuất bản và bàn giao

```bash
bash <skill>/scripts/build.sh <dự-án> <TenFile>     # → <TenFile>.pdf và <TenFile>_source.zip
```
Đặt phiên bản `\PhienBan` là "Phiên bản 1.0". Gửi cả hai file cho người dùng (SendUserFile).
Tin nhắn bàn giao ngắn: số chương/trang/bài tập, các mục "Nên sửa" mà agent rà soát nêu nhưng
chưa sửa (nếu có), và cách biên dịch lại (`latexmk -xelatex main.tex`, cần TeX Live có XeLaTeX).

## Ghi chú kỹ thuật

- Biên dịch bằng **XeLaTeX** (polyglossia tiếng Việt, phông TeX Gyre Termes). Không dùng gói
  `vietnam`/`vntex` với XeLaTeX.
- Mẫu đã xử lý xung đột cleveref–polyglossia (khai báo `\cref@language` và các liên từ
  `\crefpairconjunction`…); đừng xóa đoạn đó.
- Phông mono Latin Modern Mono không có chữ đậm: đừng dùng `\bfseries` trong khung mã.
- Nếu tác giả nêu cấu trúc đề thi của cả học phần: ghi vào bảng đầu "Bản đồ nội dung", và soạn kỹ
  hơn (thêm bài mẫu, câu trắc nghiệm) ở những mục rơi vào phần được thi.
- Sau khi biên dịch: chuyển mọi trang sang ảnh (`pdftoppm -r 60`) và xem lướt theo tờ 6 trang/ảnh để
  bắt chú giải đè chữ, hộp bị tách tiêu đề, bảng tràn lề.
- Lecture note tiếng Anh: đổi `\setdefaultlanguage{english}` trong `lecturenote.sty`, đổi nhãn
  hộp (Định nghĩa → Definition…) và các tiêu đề `\TomTatLyThuyet`… sang tiếng Anh.
- Song ngữ: giữ khung tiếng Việt, thuật ngữ kèm tiếng Anh trong ngoặc ở lần xuất hiện đầu.
- Lecture note dài (> 4 chương): soạn và biên dịch từng chương, gửi bản nháp chương đầu sớm để
  tác giả góp ý giọng văn và mật độ trước khi làm tiếp.
