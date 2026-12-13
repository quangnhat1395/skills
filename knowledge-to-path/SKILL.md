---
name: knowledge-to-path
description: Biến kho ghi chú kiến thức trong Obsidian (đặc biệt là note do skill book-to-knowledge tạo) thành một lộ trình tự luyện kiểu Duolingo cho sinh viên — bản đồ bài học theo thứ tự tiên quyết, mỗi bài đi từ thẻ lý thuyết (kèm hình có chú thích dịch từ sách) → ví dụ giải từng bước → bài tập tự chấm (trắc nghiệm, đúng/sai, ghép cặp tô màu, sắp xếp bước, bài tính số sinh ngẫu nhiên), có XP, chuỗi ngày, tim, ôn lỗi sai và kiểm tra vượt cấp — xuất MỘT file HTML tự chứa chạy offline để chia sẻ, kèm bản artifact. Dùng khi người dùng muốn làm lộ trình học, bài luyện tập tương tác, "app ôn tập kiểu Duolingo", "knowledge to path", game hóa kiến thức từ vault/note/MOC cho sinh viên tự luyện — kể cả khi chỉ nói "làm bài luyện cho chương 5 từ note trong vault". Không dùng để chấm điểm/quản lý lớp (không có backend), đề thi giấy, slide hay lecture note.
---

# Knowledge → Path (lộ trình tự luyện kiểu Duolingo)

Đầu vào là các note nguyên tử trong vault Obsidian; đầu ra là **một file HTML duy nhất** (KaTeX, hình, dữ liệu đều nhúng sẵn — mở bằng trình duyệt, chạy offline, gửi qua email/LMS/Zalo được) cộng một bản artifact để xem/chia sẻ link. Sinh viên chỉ **tự luyện**: tiến độ lưu trong localStorage của trình duyệt, không đăng nhập, không gửi điểm về đâu cả. Nút "Chuyển tiến độ" cho phép xuất/nhập một mã để mang tiến độ sang máy khác.

Engine (assets/) đã làm sẵn mọi thứ giao diện: bản đồ unit/bài khóa dần, XP và mục tiêu ngày, chuỗi ngày học, 3 tim mỗi bài, câu sai quay lại cuối bài và vào kho ôn, kiểm tra vượt cấp từng unit, sáng/tối, điện thoại/máy tính. **Việc của Claude là nội dung**: chọn và sắp bài, viết thẻ, ví dụ, câu hỏi và bộ sinh bài tính toán. Chất lượng nằm ở đó, đừng sửa engine trừ khi người dùng yêu cầu tính năng mới.

Đọc `references/course-schema.md` trước khi viết course.json đầu tiên; mở `references/example-course-linear-algebra-ch5.json` và `references/example-generators-linear-algebra.js` làm mẫu.

## Quy trình

### 0. Chốt đầu vào
Hỏi gộp một lần nếu thiếu, còn lại dùng mặc định:
- **Vault** và **phạm vi**: tag sách (ví dụ `sach/ila`) + chương, hoặc một MOC, hoặc danh sách note.
- **Người học**: mặc định sinh viên năm nhất–hai, giao diện và nội dung tiếng Việt.
- **Nơi lưu**: mặc định `<Vault>/Lộ trình/Lộ trình Chương NN - <tên chương>.html`.

Nếu vault nằm trên máy người dùng (công cụ `mcp__remote-devices__*`), đọc note qua device_bash hoặc stage về; chỉ **tạo file mới** trong vault, không sửa/xóa note.

**Nguồn không phải vault** (người dùng đưa thẳng PDF slide/giáo trình, tài liệu ôn tập và nói không cần tạo note Obsidian): bỏ bước 1, đọc thẳng tài liệu, chia unit theo mục của slide; hình lấy bằng cách render trang PDF (`pdftoppm -r 300`) rồi cắt vùng hình, nén palette (Pillow `quantize`) cho file nhẹ; đặt `meta.figLabel` (ví dụ `"Hình từ bài giảng"`) và `src` là `"slide N"`. Chỉ giao file HTML + artifact, không ghi vào vault.

### 1. Đọc note
```bash
python scripts/read_vault.py "<Vault>/Kiến thức" --tag sach/<slug> --chapters 5 --out notes.json
```
Mỗi note → ý chính, tiên quyết, dễ nhầm, các bước, ví dụ, hình + chú thích, trang. Kết quả đã sắp theo chương rồi theo thứ tự tiên quyết. Nếu note không theo định dạng book-to-knowledge, đọc trực tiếp và tự trích các phần tương ứng. Đọc thêm MOC của chương để nắm mạch.

### 2. Lập kế hoạch lộ trình
- **Unit** ≈ một mục lớn của chương (4–7 unit/chương); **bài** gom 1–4 note liên quan, học trong 3–5 phút; thường 12–18 bài/chương.
- Thứ tự bài tôn trọng "Cần biết trước": không bài nào dùng khái niệm chưa học. Note quá vụn thì gộp; note quá nặng (định lý lớn + phương pháp) thì tách hai bài.
- Mỗi bài: 1–3 thẻ, 1 ví dụ, 5–8 câu. Xác định trước những dạng tính toán nào cần bộ sinh (mỗi dạng một bộ sinh, dùng lại được ở nhiều bài).

Nếu người dùng đang theo dõi, gửi bảng kế hoạch (unit → bài → note nguồn → dạng bài tập) và hỏi có cần chỉnh không trước khi soạn. Nếu họ đã bảo cứ làm, đi tiếp.

### 3. Soạn course.json
Theo bảng "Quy tắc soạn từ note" trong course-schema.md. Những điểm quyết định chất lượng:
- **Thẻ ngắn, một ý, có công thức then chốt**; diễn đạt lại cho người mới, không chép nguyên note.
- **Công thức chỉ chứa ký hiệu**: không viết chữ có dấu (tiếng Việt) trong `$…$`/`$$…$$`, kể cả trong `\text{…}` — phông KaTeX không có các ký tự này, trình duyệt sẽ báo cảnh báo và chữ hiển thị sai phông. Viết `Mọi $M$ là $P$`, không viết `$\text{Mọi } M \text{ là } P$`; công thức cần chú giải bằng chữ thì đặt tên ký hiệu rồi giải nghĩa ngoài công thức (`$H(x)$: “$x$ là người”`).
- **Hình từ sách đưa vào thẻ kèm chú thích dịch** (`cap`) — lấy từ dòng chú thích dưới ảnh trong note; ảnh nào chưa có chú thích thì xem ảnh và viết chú thích theo sách (dịch), không để ảnh trơn.
- **Câu hỏi đánh vào hiểu lầm thật** (callout dễ nhầm), phương án nhiễu là lỗi sinh viên hay mắc, không phải phương án vô lý.
- Mỗi câu có giải thích `e` nói *vì sao*, không chỉ nhắc lại đáp án.
- Số liệu trong câu tĩnh phải tự kiểm bằng code (numpy/sympy) trước khi ghi.
- Ví dụ ngoài sách ghi "(ngoài sách)"; trích trang theo số trang in của sách.

### 4. Viết bộ sinh bài (generators.js)
Theo hợp đồng trong course-schema.md: đáp án do code tính, dựng đề ngược từ đáp án để số đẹp, chỉ ô nhập số. Môn không có tính toán thì bỏ qua bước này.

### 5. Ghép HTML
```bash
python scripts/build_path.py --course course.json --gen generators.js \
    --images "<Vault>/Sách/<Tên sách>/Hình" --captions captions.json --out "<out>.html"
```
Script nhúng KaTeX (tự `npm install katex` vào cache nếu chưa có; không có mạng/npm thì thêm `--cdn`), nhúng ảnh base64 chỉ những ảnh được dùng, cảnh báo ảnh thiếu chú thích. `--captions` tùy chọn (JSON tên-ảnh → chú thích) — `cap` trong thẻ được ưu tiên.

### 6. Kiểm tra
```bash
python scripts/check_path.py --course course.json --html "<out>.html" --shots shots/ --runs 300
```
Kiểm tĩnh (đáp án hợp lệ, ghép cặp không trùng ô, có giải thích…), chạy mỗi bộ sinh 300 lần (lỗi, `check(_ans)`), tự làm hết mọi bài tìm lỗi JavaScript/kẹt nút/cảnh báo KaTeX (kể cả chữ có dấu trong công thức), chụp màn hình. Sửa hết ERROR. Rồi **xem ảnh chụp** (công thức có vỡ không, hình có đúng chỗ không) và tự làm thử một bài như sinh viên. Với lộ trình lớn, giao một agent độc lập làm hết các bài và báo câu sai đáp án/khó hiểu.

### 7. Giao
- Ghi file HTML vào vault (`Lộ trình/`) — chỉ tạo file mới; bản cũ đã có thì ghi tên mới hoặc hỏi trước khi ghi đè.
- Publish artifact từ đúng file đó (liệt kê type trước theo hướng dẫn artifact; lộ trình này là trang tự dựng nên publish file HTML). Artifact mặc định riêng tư — người dùng tự bật chia sẻ trên claude.ai nếu muốn gửi link.
- Báo cáo ngắn: số unit/bài/câu/bộ sinh, đường dẫn file trong vault, cách chia sẻ (gửi file .html hoặc link artifact), và chỗ cần thầy/cô xem lại (câu tự đặt ngoài sách, hình thiếu chú thích).

## Sửa lộ trình đã có
Giữ course.json và generators.js cạnh file HTML (ví dụ trong thư mục làm việc, hoặc hỏi người dùng có muốn lưu vào vault dưới `Lộ trình/_nguon/`). Sửa nội dung → build lại → check → ghi đè bản của chính mình. Thêm/bớt bài thì tăng hậu tố `meta.key` để tiến độ cũ của sinh viên không lệch.
