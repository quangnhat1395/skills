---
name: mooc-h5p-storyboard
description: Turns a PowerPoint deck into a complete, production-ready H5P interactive-video storyboard as a formatted .xlsx — writing the Vietnamese narration script and designing the H5P interactions directly into the sheet, one row per slide. Follows the user's bilingual (Vietnamese/English) lite storyboard template — Scene/Slide #, Objective, Visual, Script/Narration, In-video Interaction, Post-production Notes — grouped under "USER SEE / USER HEAR / USER INTERACT" bands. Use this skill whenever the user uploads or references a .pptx deck and asks for a "storyboard", "kịch bản storyboard", "MOOC storyboard", "H5P", "video kịch bản", "elearning storyboard", or "interactive video script", or wants a deck turned into a narrated, interactive video plan. No separate script document is needed — this skill writes the narration. Always use this skill instead of building an ad hoc table; the exact template formatting matters.
---

# MOOC H5P Storyboard

Turns a PPTX deck into a formatted, production-ready storyboard spreadsheet — one row per
slide — matching the user's reference template exactly (black headers, blue "USER SEE" /
green "USER HEAR" / orange "USER INTERACT" bands over columns C, D and E).

**This skill writes the narration script itself.** There is no separate script document to
map in; the deck is the only required input, and column D is drafted from slide content.

## Input

A `.pptx` deck. Nothing else is required.

**Ask before drafting the deck** — these change every row, and getting them wrong means
rewriting everything:

- **Narration language — Vietnamese or English?** Default to Vietnamese unless the user says
  otherwise, but ask rather than assume; a deck's own language doesn't settle it, since a
  Vietnamese deck may be narrated in English for an international cohort or vice versa.
  Note that this sets the language of the *narration and interaction content only* — the
  `Loại:` / `Câu hỏi:` / `Nhóm:` field labels in column E stay Vietnamese in every case,
  because the authoring tool parses those exact strings.
- **Audience and register** (university students? sellers? internal staff?) — skip if the
  deck makes it obvious.
- **Target narration length or video duration**, if the project has one.

On a long deck, draft 3–4 representative slides first, confirm tone and length with the
user, then complete the rest — rather than writing 40 slides in the wrong voice.

## Workflow

1. **Read the skills you need first.**
   - View `/mnt/skills/public/pptx/SKILL.md` for the deck read approach. Read the deck
     **both ways**: per-slide text (titles, bullets, speaker notes) *and* a visual thumbnail
     grid, since charts, diagrams and screenshots carry content the text doesn't and the
     narration has to point at what's actually on screen. **Mine the speaker notes** — on
     academic decks they frequently hold the concrete examples, country cases and figures
     the slides leave out, and they are often written in a different language from the
     slides. Absorb and rewrite them into the chosen narration language; never paste a note
     through verbatim.
   - View the `vietnamese-elearning-audio-script` skill if it's available (typically
     `/mnt/skills/user/vietnamese-elearning-audio-script/SKILL.md`) and apply its narration
     guidance — it is the fuller treatment of the same writing task. The condensed rules
     below are what this skill needs to stand alone.
   - View `/mnt/skills/public/xlsx/SKILL.md` for openpyxl conventions before writing output.

2. **One storyboard row per PPTX slide**, in slide order — do not split or merge slides,
   even when several consecutive slides share one narration beat.

3. **Copy the template, don't build from scratch.** Run
   `python3 scripts/build_template.py <out> <n_slides>` with the real slide count so the
   sheet has exactly the rows needed and no trailing blanks, then fill it in. This preserves
   the exact header structure and colors.

4. **Fill each row:**
   - **A — Scene/Slides #**: the slide number from the PPTX (not the filename, not a
     re-count).
   - **B — Objective: Mục tiêu (nếu có)**: the instructional purpose of that slide, as a
     short Vietnamese phrase (`Giới thiệu mục tiêu`, `Nội dung chính`, `Kiểm tra kiến thức`).
     The header says *nếu có* — leave it blank rather than padding every row with a
     restatement of the slide title.
   - **C — (1) Visual: Hình ảnh hiển thị**: what is on screen during that slide, named as the
     deck does (`Slide 4 - Quy trình đăng ký`). Describe what the slide actually shows —
     don't invent graphics that aren't in the deck. A row carrying an interaction still
     describes its own slide here: the interaction fires *after* the slide, and the
     dedicated slide for it is something the teacher adds later, so it does not exist at
     storyboard time and must not be described as if it did.
   - **D — (2) Script/Narration: Tiếng thu âm**: the narration you write for that slide (see
     "Writing the narration" below). **Never announce the interaction here** — no "các bạn
     đến với câu hỏi sau". The narration covers the slide's own content and ends there; the
     interaction that follows is specified in column E and needs no spoken hand-off.
   - **E — (3) In video interaction**: read `references/h5p_content_types.md` before filling
     this column and follow it exactly. Column E is parsed literally by the authoring tool,
     so the labels and their order are fixed (including the numbering on `Câu hỏi N:` and
     `Nhóm N:`), only five interaction types exist, and unused lines must be deleted rather
     than left blank. Fill in real proposed content after each label — actual questions,
     answers, cards and sentences drawn from that slide — rather than handing over an empty
     scaffold. Leave the cell blank for passive narration-only slides.
   - **F — GHI CHÚ DÀNH CHO HẬU KỲ**: navigation and editing notes for post-production
     (`Điều hướng: Tự động chuyển sang slide tiếp theo`). Any row with an interaction in
     column E normally gets `Dừng video và hiển thị câu hỏi`.

5. **Color-code grounded vs. invented content — this is required, not optional.** Now that
   the narration is generated, the useful distinction is no longer "copied vs. written" but
   how much the deck actually supports:
   - Normal black `Arial` — content the deck grounds: slide numbers, visuals described from
     the slide, narration that expands on real slide content, interactions built from facts
     stated on the slide.
   - Italic blue (`1155CC`, matches `SUGGESTED_FONT` in `scripts/build_template.py`) —
     content you supplied that the deck doesn't contain: inferred objectives, invented
     examples or figures, quiz answers not stated anywhere on the slide, and narration for a
     near-empty slide (a bare title or section divider) where you wrote the substance.
   - Add one small note in a cell below the table: "Chữ nghiêng màu xanh = đề xuất của AI,
     vui lòng kiểm tra lại" (italic blue = AI suggestion, please review).
   - The point is that an SME can scan the blue and see exactly where the deck was thin and
     you filled the gap. If a whole column comes out blue, say so in your reply — that's a
     signal the deck needs content, not a formatting quirk.

6. **No example rows in the deliverable.** The sheet contains the two header rows, real
   content rows, and the note from step 5 — nothing else.

7. **Save and verify.** Set row heights to accommodate wrapped text (column E scaffolds run
   long — roughly 15pt per line) and keep the frozen header at `A3`. Re-open the saved file
   with `openpyxl.load_workbook` to confirm no cells silently failed to write, and check the
   last row is the last slide.

8. **Deliver.** Save to `/mnt/user-data/outputs/`, then use `present_files`. Flag briefly how
   many rows are grounded vs. how many needed invention, and name any slide too thin to
   narrate properly. Don't re-list every row in prose.

## Writing the narration (column D)

Condensed from the `vietnamese-elearning-audio-script` skill; read that skill for the full
treatment.

**Structure each content slide as Tell → Show → Do.** *Tell*: state what the learner will
understand. *Show*: walk through the visual — explain the path through it, don't read the
bullets aloud. *Do*: name a concrete action or takeaway. A pure title or divider slide may be
one line of "Tell" only; skipping "Do" on an actionable slide is the common failure.

**Manage cognitive load.** Cut filler and hype ("siêu dễ", "tuyệt vời") — every word should
earn its place. Chunk multi-step processes with sequence markers (`Đầu tiên… Sau đó… Cuối
cùng…`) rather than one breathless paragraph. Connect *why* a step matters to the learner's
real outcome, not just what it is.

**Tone**: formal, professional, standard neutral Vietnamese. Keep English technical and
platform terms as-is rather than force-translating them.

**Length**: infer from slide density unless the user gave a target — dense process slides
need chunked narration, dividers need very little. Remember this is a spreadsheet cell, not a
script document: keep each cell to what a presenter would actually say on that slide.

**Reference what's on screen** (`như biểu đồ bên trái cho thấy…`, `ở bước này trên màn hình
của bạn…`) — this is why reading the deck visually, not just its text, matters.

**A slide carrying an interaction gets ordinary narration.** Write it as though no question
followed: cover the slide's content, land the point, stop. The interaction runs after the
slide ends, so a spoken hand-off into it would be recorded audio the learner hears before a
question the video hasn't reached yet.

## Designing the interactions

Place interactions where the content structure creates a natural checkpoint, not on a slide
ratio. The reliable triggers are: the end of a self-contained concept or dimension, the point
where a module turns from explaining to applying, and the boundary before a new section
begins. A deck that presents three parallel dimensions in a row earns a check after each one;
a deck that spends fifteen slides building a single argument may earn only one, at the end.

Two failure modes, in both directions. Spacing interactions evenly through the deck ignores
where the learning actually happens. But so does deciding in advance that a module gets "two
or three" — a tightly-structured module can legitimately carry a check on most of its slides.
Let the concept boundaries decide the count.

Build each one from what the slide teaches — a quiz answer that isn't stated anywhere in the
deck or its speaker notes is a guess, and must go in italic blue. Match the type to the
content, not to variety for its own sake; see the "Picking a type from the script" section of
`references/h5p_content_types.md`.

## Edge cases

- **A slide too thin to narrate** (title-only, decorative, or an image with no context):
  write minimal narration, mark it blue, and name the slide in your reply rather than
  inventing a paragraph of content the SME never intended.
- **Speaker notes already contain narration**: use them as the basis for column D and treat
  that row as grounded (black) — the SME has effectively written it.
- **Script asks for an interaction outside the five types**: the tool builds only Trắc
  nghiệm, Chuỗi câu hỏi, Kéo thả, Điền khuyết and Ghi chú. Map to the closest of the five,
  mark it as a suggestion, and say so — don't write a `Loại:` the tool can't parse.
- **A knowledge check with two correct answers**: use Trắc nghiệm, not Chuỗi câu hỏi — a
  question in a Chuỗi may have only one `Đáp án đúng:` line.
- **Multiple speakers per slide**: still one row per slide — combine into column D with line
  breaks, don't create extra rows.
- **Re-running on an updated deck**: edit the existing output file's cells for the slides
  that changed rather than regenerating the whole sheet, so the SME's manual edits survive.
