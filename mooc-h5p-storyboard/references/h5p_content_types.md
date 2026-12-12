# Column E — "(3) In video interaction: Tương tác của người học (Nếu có)"

Column E is a build spec, not prose. It follows the team's `MẪU CÂU HỎI TƯƠNG TÁC H5P`
document, whose scaffolds are labelled *"Mẫu cần ghi vào storyboard"* — the shapes below are
that document, transcribed. The authoring tool parses these labels literally, so **reproduce
the label text and line order character for character**, including the numbering on
`Câu hỏi N:` and `Nhóm N:`.

Leave the cell blank for a passive narration-only slide. For a slide needing only a
navigation instruction, write a plain sentence with no `Loại:` line — e.g.
`Người học nhấn "Next" để sang Video tiếp theo`.

## Rules that apply to every type

- The first line is always `Loại:` followed by one of the five type names below. There are
  **only** these five — never suggest an H5P type outside this list, even one H5P itself
  supports (Mark the Words, Free Text, Interactive Summary). The tool cannot build them.
- **Delete unused lines entirely.** Never leave a label with an empty value.
- Repeat a label to add more of that field — another `Đáp án:`, or the next numbered
  `Câu hỏi 3:` / `Nhóm 3:` with its own lines beneath it.
- **The video pauses by default** for every type. The one exception is `Ghi chú` with
  `Dừng video: Không`.

## 1. Trắc nghiệm — multiple choice

One or several correct answers; the tool infers which from **how many `Đáp án đúng:` lines**
you write. Use for a knowledge check with fixed right/wrong options.

```
Loại: Trắc nghiệm
Câu hỏi:
Đáp án đúng:
Đáp án đúng:
Đáp án:
Đáp án:
Phản hồi đúng:
Phản hồi sai:
Gợi ý:
```

The last three lines (`Phản hồi đúng:`, `Phản hồi sai:`, `Gợi ý:`) are **optional** — delete
the whole line when there's nothing to say. Write feedback only when the script or deck
supplies it, or when a wrong answer has a specific slide/timestamp worth pointing back to.

## 2. Chuỗi câu hỏi — question set

Several short questions shown back to back; good for a quick review. Each `Câu hỏi N:` line
starts a new question and the `Đáp án` lines beneath it belong to that question.

```
Loại: Chuỗi câu hỏi
Câu hỏi 1:
Đáp án đúng:
Đáp án:
Đáp án:
Câu hỏi 2:
Đáp án đúng:
Đáp án:
Đáp án:
```

**Each question must have exactly ONE `Đáp án đúng:` line.** Two correct answers in one
question means it belongs in `Trắc nghiệm` instead. Learners see the options in random
order, so don't shuffle them by hand or write "tất cả các đáp án trên".

## 3. Kéo thả — drag and drop

Cards dragged into groups; use for matching or categorising. Each `Nhóm N:` line opens a new
group and the `Thẻ:` lines beneath it are that group's cards. A card can be text or an image.

```
Loại: Kéo thả
Hướng dẫn: (ví dụ: kéo xx vào đúng nhóm)
Nhóm 1:
Thẻ:
Thẻ:
Nhóm 2:
Thẻ:
Thẻ:
```

Don't specify positions — the tool lays them out. Keep it to **2–4 groups and about 8 cards
maximum**; beyond that the screen gets crowded. If a proposed interaction would exceed that,
split it into two or narrow the categories.

Each `Thẻ:` line says whether the card is text or an image, and proposes the content:

- Text card → write the actual sample text, taken from the slide it comes from
  (`Thẻ: Ti thể`).
- Image card → name the image wanted (`Thẻ: hình ảnh ti thể`). Never invent a file path or
  Drive link — describing the image is what the SME needs in order to supply it.

## 4. Điền khuyết — fill in the blank

The learner types the missing word. **The word to be filled is wrapped in asterisks** —
the asterisks are sentence structure, marking which text the learner supplies:
`Quá trình hô hấp tế bào diễn ra ở *ti thể*.`

```
Loại: Điền khuyết
Hướng dẫn: Điền từ còn thiếu vào chỗ trống.
Câu:
Câu:
```

One `Câu:` line is one sentence. **Write the full sentence and propose the word inside the
asterisks** — don't hand over a blank `Câu:` line for the SME to complete. Take the sentence
and the target word from the slide or narration for that beat, choosing a term the slide
actually teaches rather than an incidental word. Since it's your proposal, the cell goes in
italic blue like any other suggestion.

## 5. Ghi chú — note

Shows a block of text; not graded. Use when a beat needs something read or written down
rather than tested.

```
Loại: Ghi chú
Nội dung:
Dừng video: (Có/Không)
```

`Dừng video: Không` makes the note appear as a button while the video keeps playing — the
right choice for an aside that shouldn't interrupt. `Có` pauses the video, as every other
type does by default.

## Picking a type from the script

- Knowledge check with fixed answers → **Trắc nghiệm** (use it whenever more than one answer
  is correct); several quick single-answer questions in a row → **Chuỗi câu hỏi**.
- Recall of a term inside a sentence → **Điền khuyết**.
- Matching or categorising → **Kéo thả**.
- Something to read or note down, no grading → **Ghi chú**.
- Narration-only beat → leave blank.
- If the script explicitly names an interaction, use that, whatever this guidance suggests.

## Companion columns

An interaction sits on the same row as the slide it follows, and fires immediately after that
slide ends. So the other columns on that row still describe the slide itself:

- **Column C** names the actual slide, exactly as on any other row. Never write
  `Slide câu hỏi tương tác` — no dedicated question slide exists when the storyboard is
  written; the teacher adds one afterwards.
- **Column D** carries that slide's ordinary narration. Don't announce the interaction and
  don't write a spoken lead-in into it.
- **Column F** gets `Dừng video và hiển thị câu hỏi` — except where `Dừng video: Không`
  applies to a `Ghi chú`, in which case say so in F instead.
