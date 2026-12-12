# Tìm và đánh giá tài liệu tham khảo

## Tìm ở đâu (theo thứ tự ưu tiên)

1. **Giáo trình mở / bài giảng chính thức của trường đại học**: OpenStax, LibreTexts,
   MIT OpenCourseWare, Active Calculus, Open Textbook Library, AIM Open Textbook Initiative,
   bài giảng công khai của các khoa Toán (ĐHQG, ĐH Bách khoa, ĐH Sư phạm…).
2. **Sách giáo khoa kinh điển** (chỉ trích dẫn, không chép): Stewart, Strang, Lay,
   Rudin, Ross, Wackerly, Hogg–McKean–Craig, Sydsæter–Hammond (Toán kinh tế)… —
   dùng để đối chiếu cách trình bày và tìm dạng bài tập.
3. **Giáo trình tiếng Việt** của NXB ĐHQG, NXB Giáo dục, NXB Kinh tế — quan trọng để
   thống nhất thuật ngữ tiếng Việt với những gì sinh viên đã quen.
4. **Ngân hàng bài tập có lời giải**: Paul's Online Math Notes, đề thi cũ công khai,
   problem sets của các khóa OCW.

Truy vấn mẫu (tách riêng từng chủ đề, mỗi chủ đề một truy vấn):
`"<chủ đề> lecture notes pdf"`, `"<chủ đề> open textbook"`, `"<chủ đề> exercises with solutions"`,
`"giáo trình <tên môn> pdf"`, `"bài giảng <chủ đề> đại học"`, `site:ocw.mit.edu <chủ đề>`.

## Thang đánh giá (mỗi tiêu chí 1–5)

| Tiêu chí | 5 điểm khi… |
|---|---|
| **Uy tín** | Tác giả/đơn vị rõ ràng, NXB học thuật hoặc trường đại học, có phản biện/biên tập |
| **Phù hợp đề cương** | Phủ phần lớn các mục và CLO; cùng cấp độ (không quá sơ cấp/không quá chuyên sâu) |
| **Phù hợp người học** | Đúng trình độ sinh viên mục tiêu; ví dụ gần lĩnh vực (vd. kinh tế, tài chính) |
| **Chất lượng bài tập** | Nhiều bài, phân mức, có đáp án/lời giải |
| **Khả dụng** | Truy cập mở hoặc có trong thư viện; giấy phép cho phép tham chiếu; ấn bản còn hiện hành |

Chọn **3–8 tài liệu**, tổng điểm ≥ 18/25, và phải có ít nhất: 1 tài liệu chính khớp đề cương,
1 nguồn bài tập có đáp án, 1 tài liệu tiếng Việt (nếu lecture note bằng tiếng Việt).
Loại bỏ: blog không rõ tác giả, tài liệu chép lại không nguồn, slide rời rạc không ngữ cảnh,
nội dung AI sinh không kiểm chứng.

## Bảng trình tác giả (trước khi soạn)

| # | Tài liệu (tác giả, tên, năm, link) | Uy tín | Đề cương | Người học | Bài tập | Khả dụng | Tổng | Dùng cho mục |
|---|---|---|---|---|---|---|---|---|

## Đưa vào lecture note

- Mỗi tài liệu chọn → một mục trong `references.bib`, **bắt buộc có trường `note`**
  tóm tắt vai trò (vd. `note = {Nguồn bài tập chính cho Chương 2–3; có lời giải.}`).
  Có `url` nếu là tài liệu mở.
- Trích dẫn tại chỗ trong bảng "Bản đồ nội dung" (cột Nguồn) và ở cuối mỗi mục khi dùng
  định lý/ví dụ lấy ý từ tài liệu: `\citet[Mục~3.2]{stewart2020}`.
- Tôn trọng bản quyền: viết lại bằng lời của mình; bài tập lấy ý tưởng thì thay số liệu
  và ghi "theo ý \cite{...}". Không chép nguyên đoạn văn hay nguyên lời giải.
- Kiểm chứng lại mọi kết quả lấy từ nguồn — sách cũng có lỗi in.
