# Skills

Bộ skill dùng với Claude (claude.ai / Claude Code) để soạn học liệu đại học: ghi chú Obsidian từ sách, lộ trình tự luyện, lecture note và slide LaTeX, thiết kế MOOC, kịch bản e-learning.

Tác giả: Trương Quang Nhật — Khoa Toán Kinh tế, Trường Đại học Kinh tế – Luật (UEL), ĐHQG-HCM.

| Skill | Dùng để |
|---|---|
| [`book-to-knowledge`](book-to-knowledge/) | Trích xuất kiến thức quan trọng từ một quyển sách (PDF, EPUB, DOCX, Markdown) thành mạng ghi chú nguyên tử trong Obsidian |
| [`knowledge-to-path`](knowledge-to-path/) | Biến kho ghi chú kiến thức trong Obsidian (đặc biệt là note do skill book-to-knowledge tạo) thành một lộ trình tự luyện kiểu Duolingo cho sinh viên |
| [`math-lecture-notes`](math-lecture-notes/) | Soạn lecture note (bài giảng/tài liệu học tập) môn Toán bậc đại học bằng LaTeX |
| [`mooc-h5p-storyboard`](mooc-h5p-storyboard/) | Turns a PowerPoint deck into a complete, production-ready H5P interactive-video storyboard as a formatted .xlsx |
| [`moocs-designer`](moocs-designer/) | Acts as an instructional designer partnering with a subject-matter expert to turn a learning objective, assessment plan, and activity ideas into a complete MOOC module design, grounded in learning science. |
| [`notebook-to-beamer`](notebook-to-beamer/) | Chuyển notebook Jupyter (.ipynb) thành slide bài giảng LaTeX Beamer theo mẫu UEL |
| [`pptx-instructional-design-review`](pptx-instructional-design-review/) | Act as an instructional design and multimedia-learning expert to review a PowerPoint deck (.pptx/.pptm/.ppt) against Mayer's 12 Principles of Multimedia Learning and the Gestalt Principles of Visual Design, and produce a… |
| [`vietnamese-elearning-audio-script`](vietnamese-elearning-audio-script/) | Writes Vietnamese-language audio narration scripts for PowerPoint (.pptx) e-learning decks, acting as an instructional designer applying Cognitive Load Theory and the Tell-Show-Do framework. |

## Cài đặt

Mỗi thư mục là một skill, có `SKILL.md` ở gốc.

- **claude.ai**: nén thư mục skill thành `.zip` (hoặc `.skill`) rồi tải lên ở phần Skills trong cài đặt.
- **Claude Code**: chép thư mục vào `~/.claude/skills/` (dùng cho mọi dự án) hoặc `.claude/skills/` trong dự án.

## Ghi chú

- `knowledge-to-path/references/example-course-linear-algebra-ch5.json` tóm lược nội dung từ *Interactive Linear Algebra* (Dan Margalit, Joseph Rabinoff, Georgia Tech — giấy phép GNU FDL).
- `math-lecture-notes/assets/template/annotate-equations.sty` giữ nguyên giấy phép gốc (xem `LICENSE-annotate-equations`).
