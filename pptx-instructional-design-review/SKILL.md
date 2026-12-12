---
name: pptx-instructional-design-review
description: "Act as an instructional design and multimedia-learning expert to review a PowerPoint deck (.pptx/.pptm/.ppt) against Mayer's 12 Principles of Multimedia Learning and the Gestalt Principles of Visual Design, and produce a Word (.docx) report giving the professor/presenter a rating, narrative critique, and a concrete 'try this instead' fix for every slide plus an overall summary. Use this skill whenever the user uploads or references a lecture deck, course slides, training deck, or any .pptx/.ppt file and asks for a design review, instructional-design critique, multimedia-learning evaluation, feedback on slide design, or how to make their teaching slides more effective — even if they never say 'Mayer' or 'Gestalt' by name, e.g. 'can you review my lecture slides for how well they'll teach', 'what's wrong with this presentation pedagogically', or 'how can I improve this deck for my students'."
---

# PPTX Instructional Design & Multimedia Review

Review a professor's slide deck the way an instructional designer would: not for typos or style polish, but for whether the deck's design actually helps students learn. Every finding should trace back to a named principle from one of the two frameworks below, so the professor understands *why* a change matters, not just *that* it's recommended.

## Why two frameworks, not one

Mayer's 12 Principles of Multimedia Learning (`references/mayers_principles.md`) are about cognitive load and information design — what to include, exclude, and how to pace it so working memory isn't overwhelmed. The Gestalt Principles of Visual Design (`references/gestalt_principles.md`) are about perceptual grouping — whether a one-second glance at the slide produces the right read of what belongs together and what matters most. They frequently reinforce each other (e.g., poor Gestalt grouping is often *why* a slide violates Mayer's Signaling principle), and it's fine to note that overlap in a finding rather than force artificially separate points.

Read both reference files before analyzing — they define what to look for on a slide, per principle, and are more reliable than reasoning from the principle names alone. Each reference file also has a **citation tags** table with the exact bilingual tag to use for each principle — use those tags verbatim rather than inventing your own translation, so terminology stays consistent across the whole report.

## Language and tone

Write the entire report in Vietnamese — headings, findings, ratings, everything except the bracketed citation tags themselves (which stay bilingual, see below). The professor is being coached toward better teaching, not graded, so keep the voice warm and encouraging even when a finding is critical: name the problem plainly and specifically, but frame it as an opportunity ("slide này sẽ hiệu quả hơn nhiều nếu...") rather than a fault, and don't skip genuine praise where a slide earns it.

**Citing a principle:** every time a finding invokes a principle, write the explanation in Vietnamese and close it with the principle's citation tag from the reference file, in square brackets. Use the tag exactly as given in the reference file's citation-tags table — don't paraphrase or shorten it. Multiple principles in one finding get one bracket with tags separated by `; `.

```
Đoạn văn bản trên slide này khá dài và không có hình minh họa đi kèm, khiến người học phải tự hình dung quy trình thay vì nhìn thấy nó [Nguyên tắc Kết hợp phương thức trình bày (Multimedia Principle)].

Nhãn của sơ đồ được đặt cách xa hình vẽ mà nó mô tả, nên người xem phải liên tục nhìn qua lại giữa hai bên [Nguyên tắc Gần kề không gian (Spatial Contiguity Principle); Nguyên tắc Vùng chung (Common Region Principle)].
```

## Workflow

### 1. Get both the text and the visuals of the deck

Design review is a visual task — text extraction alone will miss layout, color, contrast, whitespace, and alignment, which is most of what the Gestalt principles evaluate. Do both:

- Extract text and speaker notes: `markitdown deck.pptx` (see the pptx skill for details).
- Render every slide as an image and actually look at each one:
  ```bash
  python scripts/office/soffice.py --headless --convert-to pdf deck.pptx
  pdftoppm -jpeg -r 150 deck.pdf slide
  ```
  (paths relative to the pptx skill directory — see `/mnt/skills/public/pptx/SKILL.md`). View each `slide-N.jpg` — don't skip slides or infer their look from the text dump.
- Check for embedded audio/video (`ppt/media/` inside the unzipped pptx) — this determines whether Mayer's Temporal Contiguity, Modality, and Voice principles are assessable at all (see the reference file's notes on this).

### 2. Analyze every slide against both frameworks

For each slide, work through the two reference files and note which principles are clearly upheld, which are violated, and which aren't assessable from a static file. Don't force every principle onto every slide — a clean title slide might get one line; a dense diagram slide might get four findings. The goal is accurate, specific feedback, not a checklist filled in for its own sake.

Assign each slide a rating, using these exact Vietnamese labels:

- **Tốt (Strong)** — design choices support learning; no more than a minor, low-stakes note.
- **Cần cải thiện (Needs Improvement)** — one or more real violations likely adding avoidable cognitive load or visual ambiguity, but the slide still basically works.
- **Cần cải thiện nhiều (Major Issues)** — multiple violations, or one severe violation (e.g., illegible contrast, a diagram whose grouping actively misleads), likely to meaningfully hinder learning.

For every slide rated "Cần cải thiện" or "Cần cải thiện nhiều," write a concrete, encouraging suggestion — specific enough that the professor could act on it without further thought (e.g., "Nếu ba nhãn nguyên nhân được đặt sát ngay cạnh mũi tên tương ứng thay vì liệt kê ở chú thích bên dưới, slide sẽ dễ theo dõi hơn hẳn" rather than a vague "cải thiện bố cục").

### 3. Look across the deck, not just within each slide

After the slide-by-slide pass, step back and note patterns that repeat across many slides — these are usually more valuable to the professor than any single slide's fix, since correcting the pattern once (e.g., in a template or habit) fixes it everywhere. Look for things like: consistently text-heavy slides (Coherence/Redundancy), a recurring lack of visual hierarchy (Signaling), inconsistent spacing throughout (Proximity/Symmetry & Order), or strong, consistent use of a principle worth naming as a genuine strength.

### 4. Build the Word report

Read `/mnt/skills/public/docx/SKILL.md` for the mechanics of generating a `.docx`. Use this structure (headings and labels in Vietnamese, exactly as shown):

```markdown
# Đánh Giá Thiết Kế Sư Phạm & Đa Phương Tiện — [Tên bài giảng]

## Tóm Tắt Chung
- Một đoạn văn nêu cảm nhận tổng thể, khích lệ, về thiết kế của bài giảng.
- 3–5 vấn đề lặp lại qua nhiều slide, mỗi vấn đề nêu rõ nguyên tắc liên quan kèm tag trích dẫn.
- 2–3 điểm mạnh thực sự đáng giữ lại, nêu cụ thể slide nào làm tốt điều gì.

## Bảng Tổng Quan Các Slide
[Bảng: Slide # | Tiêu đề | Đánh giá]
Mỗi slide một dòng — giúp giáo sư nhìn nhanh slide nào cần chú ý trước khi đọc chi tiết.

## Phân Tích Chi Tiết Từng Slide
### Slide N: [Tiêu đề hoặc mô tả ngắn nếu không có tiêu đề]
**Đánh giá:** Tốt / Cần cải thiện / Cần cải thiện nhiều
**Nhận xét:** [Một hoặc vài đoạn văn tiếng Việt. Mỗi luận điểm gắn với nguyên tắc cụ thể từ Mayer và/hoặc Gestalt, đóng bằng tag trích dẫn trong ngoặc vuông. Bám sát nội dung thực tế trên slide — mô tả cụ thể chi tiết đó, tránh nhận xét chung chung.]
**Gợi ý cải thiện:** [Đề xuất cụ thể, khả thi — chỉ thêm dòng này cho slide "Cần cải thiện" hoặc "Cần cải thiện nhiều".]
```

Use real headings (`HeadingLevel.*`) so the report has working navigation, and a genuine table for the Slide Overview section — see the docx skill for the table-width gotchas. Keep the citation tags themselves exactly as given in the reference files (they stay bilingual by design) even though everything around them is in Vietnamese.

### 5. Verify before delivering

Render the finished `.docx` to images and read it back (see the docx skill's "Verify the output" section) — confirm every slide from the deck got an entry, the table isn't cut off, and headings render correctly. Then save to `/mnt/user-data/outputs/` and present it.

## Tone and calibration

Write for a professor who wants to teach better, not for someone being graded. Be direct about real problems — vague, softened feedback isn't useful to them — but stay warm and constructive throughout: pair every criticism with a specific, doable fix, phrase it as an opportunity rather than a fault, and call out genuine strengths where they exist rather than manufacturing balance. Avoid jargon-without-explanation; the first time a principle appears, describe the finding clearly enough that its meaning is obvious even to a reader who's never seen the reference files' definitions — the bracketed tag is there for people who want to dig deeper, not as a substitute for a clear explanation.
