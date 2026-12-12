# Mã nguồn lecture note

Biên dịch (cần TeX Live/MiKTeX có XeLaTeX và latexmk):

    latexmk -xelatex main.tex

hoặc thủ công: `xelatex main` → `bibtex main` → `xelatex main` → `xelatex main`.

Cấu trúc:
- `main.tex` — thông tin tài liệu (tên học phần, tác giả, phiên bản) và danh sách chương
- `lecturenote.sty` — định dạng, màu, các hộp Định nghĩa/Định lý/Ví dụ/Bài tập
- `annotate-equations.sty` — chú giải công thức (MIT License, ST John)
- `chapters/` — mỗi chương một file; `frontmatter/` — lời nói đầu, bản đồ nội dung
- `references.bib` — tài liệu tham khảo; `figures/` — hình

Thêm bài tự luyện: `\baitap[mức 1-3]{bt:<chương>-<tên>}` và đáp án tương ứng
`\dapan{bt:<chương>-<tên>}{...}` trong `dapanchuong` cuối chương.
