---
name: book-to-knowledge
description: Trích xuất kiến thức quan trọng từ một quyển sách (PDF, EPUB, DOCX, Markdown) thành mạng ghi chú nguyên tử trong Obsidian — mỗi khái niệm/định nghĩa/định lý/công thức/luận điểm là một note ngắn bằng tiếng Việt kèm thuật ngữ gốc, liên kết [[wikilink]] với nhau, có trích nguồn chương–trang, note tổng quan (MOC) theo chương và bản đồ Canvas. Dùng skill này bất cứ khi nào người dùng muốn "đưa sách vào Obsidian", tóm tắt sách thành ghi chú, làm Zettelkasten / second brain / knowledge graph từ giáo trình, trích khái niệm từ sách, "book to knowledge", "book notes", hay đưa một file sách kèm câu kiểu "rút kiến thức chính ra vault giúp tôi" — kể cả khi họ không nhắc chữ Obsidian mà chỉ nói ghi chú liên kết hoặc atomic notes. Không dùng cho tóm tắt một lần đọc rồi bỏ, slide, lecture note hay đề thi.
---

# Book → Knowledge (Obsidian)

Biến một quyển sách thành một mạng kiến thức trong Obsidian: mỗi note chỉ chứa **một** điểm kiến thức đơn giản, đặt tên rõ ràng, và nối với các note khác bằng wikilink. Thứ có giá trị là mạng liên kết, nên phần lớn công sức nằm ở việc chọn đúng khái niệm, đặt tên nhất quán và nối chúng có ý nghĩa — không phải ở việc tóm tắt cho dài.

Đọc `references/note-templates.md` trước khi viết note đầu tiên (mẫu note, quy ước tên, cú pháp Obsidian). Đọc `references/book-types.md` để biết cần trích gì với từng loại sách (giáo trình Toán/Thống kê, kinh tế–tài chính, phi hư cấu).

## Quy trình

### 0. Chốt đầu vào

Cần biết (hỏi gộp một lần nếu thiếu, còn lại dùng mặc định):

- **File sách** và **phạm vi**: cả quyển hay vài chương.
- **Vault Obsidian**: đường dẫn thư mục vault trên máy người dùng. Nếu đang chạy trong môi trường cloud có liên kết với máy (công cụ `mcp__remote-devices__*`), xin quyền vào thư mục vault; nếu không có cách ghi vào máy thì xuất file `.zip` để người dùng tự giải nén vào vault.
- **Độ dày**: mặc định khoảng 8–20 note cho mỗi chương sách giáo trình, 4–10 cho mỗi chương sách phổ thông. Sách dày chừng nào thì vẫn ưu tiên ít mà chất hơn nhiều mà vụn.

Mặc định về ngôn ngữ: **tên note và nội dung bằng tiếng Việt**, thuật ngữ gốc (thường là tiếng Anh) đặt trong `aliases` và thuộc tính `thuat_ngu_goc` để tìm kiếm được bằng cả hai ngôn ngữ.

### 1. Trích văn bản kèm số trang

```bash
python scripts/extract_book.py <file-sách> --out <workdir>/extract   # <workdir>: một thư mục làm việc riêng cho quyển sách
```

Script tạo `pages.jsonl` (mỗi dòng một trang/phần: `{"loc": ..., "text": ...}`), `toc.json` (mục lục nhúng nếu có) và in tóm tắt. Lưu ý:

- Nếu script báo nhiều trang gần như không có chữ, đó là PDF scan — cần OCR trước (ví dụ `ocrmypdf`), báo người dùng thay vì đoán nội dung.
- **Số trang in trên sách thường lệch với số trang PDF** (do bìa, lời nói đầu). Script đoán độ lệch từ số trang ở đầu/chân trang (`page offset guess`); mở hai ba trang trong `pages.jsonl` để xác nhận, rồi ghi vào `page_offset` của registry. Sách có phần phụ lục đánh số riêng thì kiểm thêm ở đó. Trích nguồn dùng **số trang in** (để người đọc tra sách giấy), còn liên kết mở PDF dùng **số trang PDF**.
- EPUB/DOCX không có trang; `loc` là số thứ tự phần. Khi đó trích nguồn theo chương/mục.

### 2. Lập danh mục khái niệm (registry) — trước khi viết bất kỳ note nào

Đọc qua từng chương và lập `<workdir>/registry.json`: danh sách mọi điểm kiến thức sẽ thành note. Làm bước này trước vì tên note chính là địa chỉ liên kết: nếu chương 2 gọi là "Phương sai" còn chương 5 gọi "Variance", mạng sẽ đứt. Chốt tên một lần rồi mọi note sau dùng đúng tên đó.

```json
{
  "book": {"title": "...", "authors": ["..."], "year": 2020, "slug": "ten-sach-ngan",
           "file": "ten-file.pdf", "page_offset": 12},
  "concepts": [
    {"name": "Phương sai", "original": "Variance", "aliases": ["Var(X)"],
     "type": "dinh-nghia", "chapter": 3, "pages": "45-47", "pdf_page": 57,
     "prereq": ["Kỳ vọng"], "related": ["Độ lệch chuẩn"], "existing": false}
  ]
}
```

Khi lập registry:

- **Một note = một ý** có thể giải thích trong khoảng một phút. Định lý và định nghĩa của cùng một khái niệm thường là hai note khác nhau; một ví dụ minh họa thì không đáng thành note riêng.
- **Gộp trùng**: cùng một khái niệm xuất hiện ở nhiều chương → một mục, nhiều trang.
- **Kiểm tra vault hiện có**: liệt kê tên các note `.md` đã có trong vault. Khái niệm đã tồn tại (kể cả từ sách khác) thì đánh dấu `"existing": true` và dùng đúng tên file cũ để liên kết, không tạo note trùng tên. Đây là cách các quyển sách nối vào nhau trong cùng một vault.
- `prereq` và `related` chỉ được nhắc tới tên có trong registry hoặc trong vault — đây là xương sống của mạng liên kết.

Nếu người dùng đang theo dõi, gửi họ bảng tóm tắt registry (số note mỗi chương, vài tên tiêu biểu) và hỏi có cần thêm/bớt không trước khi viết — sửa ở đây rẻ hơn nhiều so với sửa 150 note. Nếu họ đã nói cứ làm, hoặc không có ai để hỏi, đi tiếp.

### 3. Viết note

Viết mọi file vào một thư mục nháp `<workdir>/vault-out/` có **cấu trúc giống hệt vault** (xem bước 6: `Kiến thức/`, `Sách/<Tên sách>/`), chưa ghi thẳng vào vault. Nhờ vậy có thể kiểm tra cả lô, và đường dẫn trong Canvas đúng ngay khi chép sang.

Theo mẫu trong `references/note-templates.md`. Những điểm quyết định chất lượng:

- **Viết lại bằng lời của mình**, ngắn gọn; chỉ trích nguyên văn khi câu chữ gốc thật sự quan trọng (một định nghĩa chuẩn, một câu then chốt), và giữ ngắn. Note dùng để hiểu và nối, không phải để chép lại sách.
- **Liên kết nằm trong câu chữ**, không chỉ ở cuối note: "Phương sai đo độ phân tán quanh [[Kỳ vọng]]…". Liên kết trong ngữ cảnh cho biết *vì sao* hai ý nối với nhau.
- Phần `## Liên kết` phân loại quan hệ: *Cần biết trước*, *Dẫn tới*, *So sánh/Phân biệt với*. Mỗi note nên có ít nhất 2 liên kết ra; note không nối gì là dấu hiệu chọn sai độ hạt.
- **Công thức** viết theo MathJax của Obsidian: `$...$` và `$$...$$`. Không dùng `\(...\)`, không dùng macro riêng của sách (thay bằng lệnh chuẩn), và giải thích từng ký hiệu. Dấu đô-la tiền tệ phải viết `\$`.
- **Trích nguồn** luôn có chương và trang in. Nếu file sách được chép vào vault (thư mục `Tệp đính kèm/` hoặc tương tự), thêm liên kết mở đúng trang: `[[ten-file.pdf#page=57|mở tr. 45]]`.

#### Hình minh họa (khi sách có hình và người dùng muốn giữ)

- Chỉ chép hình vào vault khi giấy phép cho phép (sách mở GFDL/CC, tài liệu của chính người dùng…); ghi bản quyền một lần trong note sách.
- Tách hình: ảnh raster bằng `pdfimages` hoặc PyMuPDF; hình vector (TikZ, PreTeXt…) thì gom các nét vẽ của trang (`page.get_drawings()`) thành cụm rồi render đúng vùng cụm đó, kèm các nhãn chữ ngắn nằm trong hình. Loại các khung chỉ toàn chữ (Recipe, Định nghĩa…) và ảnh chụp người thật. Soát bằng một ảnh ghép (contact sheet) trước khi dùng.
- Lưu ở `Sách/<Tên sách>/Hình/`, tên `<slug>-p<trang in>-<thứ tự>.png`; mỗi note tối đa khoảng 3 hình, ưu tiên hình ở trang giới thiệu khái niệm.
- **Mỗi hình bắt buộc có chú thích dịch từ sách**: lấy chú thích gốc (dòng chú thích dưới hình, hoặc các nhãn/câu ngay quanh hình nói hình thể hiện gì), dịch sang tiếng Việt, ký hiệu toán viết bằng `$...$`, rồi ghi số trang in. Sách không có chú thích thì viết một câu nói hình cho thấy điều gì. Không dùng chú thích chung chung kiểu "Hình từ sách".

```markdown
## Hình minh họa
![[ila-p239-1.png|420]]
*$v$ là vectơ riêng của $A$ ($Av$ cùng phương với $v$), còn $w$ không phải vectơ riêng.* — Hình từ sách, tr. 239.
```

Với sách dày, có thể viết song song theo chương (nhiều agent cùng lúc) vì tên đã được chốt trong registry; mỗi agent nhận registry đầy đủ và chỉ viết note của chương mình.

### 4. Viết note tổng quan

- **MOC mỗi chương** (`MOC - Chương 03 - <tên chương>.md`): vài câu nêu mạch chính của chương, rồi danh sách note theo thứ tự học hợp lý (từ nền tảng đến nâng cao), nhóm theo tiểu mục.
- **Note sách** (`<Tên sách>.md`): thông tin sách, ý tưởng lớn của cả quyển trong 5–10 dòng, danh sách MOC chương.
- **Bảng tra cứu** (tùy chọn, cần Obsidian có Bases): chép `assets/sach.base`, thay `SLUG` bằng slug của sách — mở ra là bảng mọi note của quyển, lọc theo loại/chương.
- **Bản đồ Canvas** cho chương (tùy chọn nhưng nên làm với giáo trình): sau khi viết xong note,
  ```bash
  python scripts/make_canvas.py <workdir>/vault-out --tag sach/<slug> --chapter 3 \
      --out "<workdir>/vault-out/Sách/<Tên sách>/Bản đồ - Chương 03.canvas"
  ```
  Script xếp note theo tầng tiên quyết (đọc dòng `- Cần biết trước:` của mỗi note; note nền tảng ở trên) và vẽ mũi tên theo liên kết, tô màu theo `loai`. Bỏ `--chapter` để có bản đồ cả quyển (chỉ nên làm khi sách dưới khoảng 60 note, nhiều hơn sẽ rối).

### 5. Kiểm tra trước khi ghi vào vault

```bash
python scripts/check_notes.py <workdir>/vault-out --vault <thư-mục-vault>
# nếu vault không nằm trong máy đang chạy script: liệt kê tên file trong vault ra names.txt
python scripts/check_notes.py <workdir>/vault-out --names-file names.txt
```

Script kiểm: frontmatter YAML hợp lệ và đủ thuộc tính; wikilink nào không trỏ tới note có thật (trong lô mới hoặc trong vault); note mồ côi (không ai trỏ tới); tên file chứa ký tự cấm; trùng tên với note sẵn có trong vault; số dấu `$` lẻ; wikilink trong YAML không có ngoặc kép. Sửa hết lỗi (ERROR) trước khi ghi. Với liên kết hỏng: hoặc tạo note cho khái niệm đó (nếu nó đáng là một note), hoặc bỏ dấu `[[ ]]` — đừng để lại liên kết trỏ vào hư không vì Obsidian sẽ hiện chúng như note rỗng trong graph.

Đọc lại ngẫu nhiên vài note với con mắt người học: đọc riêng note đó có hiểu không? Công thức đúng như trong sách không? Trang trích có đúng không (mở `pages.jsonl` đối chiếu)? Mỗi hình nhúng có dòng chú thích dịch từ sách, khớp với nội dung hình không?

### 6. Ghi vào vault

Cấu trúc mặc định (điều chỉnh nếu vault của người dùng đã có quy ước riêng — xem cây thư mục hiện có trước):

```
<Vault>/
├── Kiến thức/              ← note nguyên tử, dùng chung cho mọi quyển sách
└── Sách/<Tên sách>/
    ├── <Tên sách>.md       ← note sách
    ├── MOC - Chương 01 - ….md
    ├── Bản đồ - Chương 01.canvas
    └── <slug>.base
```

Note nguyên tử nằm chung một thư mục `Kiến thức/` vì một khái niệm như "Phương sai" thuộc về kiến thức của người dùng, không thuộc riêng quyển sách nào. Với khái niệm đã có sẵn (`existing: true`): **không ghi đè** note cũ; chỉ nối thêm cuối note đó một mục nguồn mới, ví dụ:

```markdown
## Nguồn khác
- [[<Tên sách mới>]], Ch. 4, tr. 88 — cách trình bày theo hướng …
```

Chỉ nối thêm, không sửa chữ người dùng đã viết. Liệt kê những note cũ đã được nối thêm trong báo cáo cuối.

Không bao giờ xóa hay đổi tên file có sẵn trong vault. Chép `vault-out/` sang vault bằng cách chỉ tạo file mới; nếu một đường dẫn đích đã tồn tại thì dừng lại ở file đó và báo, không ghi đè (check_notes.py đã bắt trường hợp này, nhưng vault có thể thay đổi trong lúc làm).

Nếu người dùng muốn liên kết mở đúng trang PDF, chép file sách vào thư mục đính kèm của vault (xem cài đặt "Default location for new attachments" hoặc thư mục ảnh/tệp người dùng đang dùng); nếu họ không muốn đưa file sách vào vault, bỏ các liên kết `[[…pdf#page=…]]` và chỉ giữ trích nguồn chương–trang.

### 7. Báo cáo

Ngắn gọn: số note mới theo loại và chương, số note cũ được nối thêm nguồn, đường dẫn note sách để mở trước, và những chỗ cần người dùng xem lại (đoạn PDF lỗi chữ, công thức không chắc, khái niệm đã bỏ qua vì quá vụn).