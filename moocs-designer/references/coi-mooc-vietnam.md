# Community of Inquiry (CoI) Framework — MOOC / Vietnamese University Track

Use this reference when the MOOC is cohort-based or discussion-driven, and/or when it follows the Vietnamese university institutional template — per the framework-selection logic in the main SKILL.md. This track replaces Gagné's Nine Events as the organizing spine — don't mix the two structures in one deliverable.

## Why CoI instead of Gagné here

Gagné is micro-focused: it structures how one learner's brain processes and retains a single chunk of content. CoI is macro-focused: it structures the social and collaborative ecosystem around content — social presence (feeling connected), cognitive presence (constructing meaning), and teaching presence (design and facilitation).

**Use this CoI/MOOC track when:**
- The course is cohort-based or hybrid (learners move through material together on a schedule, cMOOC-style)
- The topic is complex/open-ended — debate, strategy, ethics, contextual application — rather than a single procedural skill
- Peer review, discussion forums, or scaled peer feedback are central to the design
- The user says this is for a Vietnamese university / MOOC deliverable, or references this template

**Stay on the Gagné track instead when:**
- The course is self-paced/async with no real-time peer or instructor interaction (xMOOC-style)
- The topic is technical/procedural (software workflow, compliance, hard skill, foundational concept)
- The deliverable is a short micro-learning module or video script

If it's ambiguous which track fits, ask the SME the two diagnostic questions in SKILL.md ("Ask the SME, don't guess") rather than picking silently — the two produce structurally different deliverables.

## The three presences (design lens, not literal document sections)

Every activity in the sequence should visibly serve at least one of these. Use them as a design check, not necessarily as headers in the final document (the example template folds them into activity design rather than labeling them explicitly):

- **Cognitive presence** — activities where learners construct and confirm meaning: knowledge checks, analysis of a sample case, applying the framework to a real situation.
- **Social presence** — activities where learners feel part of a group: discussion posts, responding to a peer, seeing aggregated class results.
- **Teaching presence** — the designer's/instructor's hand: framing questions, instructor feedback on discussion posts, structuring the sequence so it builds logically.

When drafting, check that all three appear somewhere in the sequence — a common failure mode is an all-cognitive design with no peer interaction (or the reverse: all discussion, no content-check).

## Required inputs (CoI/MOOC track)

Same three core inputs as the Gagné track (objective(s), assessment plan, key activities), and the **five-question cap in SKILL.md applies here too** — these track-specific items are assumed, not asked:

- **Total self-study time** — don't assume a figure for the header. Size the activity sequence to land around **60 minutes**, then set `Thời lượng đề xuất` to the actual summed total of the `Thời gian` column.
- **LMS/platform** — infer if possible; otherwise fill the "Công cụ LMS và ghi chú" column with generic component types (Page, Quiz, Thảo luận, Assignment + Peer Review) and note that they're placeholders.
- **Output language** — if the request came in Vietnamese, or asks for the institutional template or a "bản thiết kế MOOC," produce the document in Vietnamese. Otherwise produce it in English. Don't ask; state which you chose in one line and offer to switch.

State these assumptions in the same compact line as the Gagné track's, then draft.

## Document structure to produce

Mirror this structure and these Vietnamese section labels exactly when producing a Vietnamese-language deliverable (translate labels only if the user has asked for an English deliverable):

### Header block
```
BẢN THIẾT KẾ MOOC

Tên chủ đề: [topic name]
Thời lượng đề xuất: [N] phút tự học (không kể thảo luận mở rộng)
```

**Do not put the theoretical framework in the header.** Community of Inquiry is the reasoning behind the design, not a field in the deliverable — it shapes which activities are chosen and how they're sequenced, and it stays out of the document.

**`Thời lượng đề xuất` is derived, never assumed.** It must equal the exact sum of the `Thời gian` column in `CHUỖI HOẠT ĐỘNG HỌC TẬP`. Design the sequence first, sum the column, then write that number into the header. If the two ever disagree, the header is wrong — recompute it rather than adjusting an activity to fit.

### CHUẨN ĐẦU RA (Learning Outcomes table)
Columns: **CĐR** (LO id, e.g. "LO 1") | **Mô tả** (description — one observable, measurable statement per LO) | **Cấp độ** (Bloom's level, Vietnamese + English, e.g. "Hiểu (Understand)", "Đánh giá (Evaluate)", "Sáng tạo (Create)")

Write 2–4 LOs per module, ideally spanning a range of Bloom's levels rather than clustering all at one level — the example progresses Understand → Evaluate → Create across its three LOs, which is a good default shape (recognize/distinguish → judge/apply → produce).

### HOẠT ĐỘNG ĐÁNH GIÁ (Assessment Activities table)
Columns: **Minh chứng đánh giá** (the artifact being assessed — e.g. an 8-question quiz, a submitted design using a template, a peer review) | **Phương pháp đánh giá** (the method — taking the quiz, submitting + peer-reviewing) | **CĐR** (which LO(s) this assessment maps to)

Every LO must map to at least one row here — flag it if one doesn't (same backward-design discipline as the Gagné track).

### CHUỖI HOẠT ĐỘNG HỌC TẬP (Learning Activity Sequence table)
Columns: **STT** (step number) | **Bước** (phase — see below) | **Thời gian** (minutes) | **Hoạt động học** (learning activity — what the learner does) | **Nội dung học** (content — what it's about/contains) | **Công cụ LMS và ghi chú** (LMS tool + implementation notes — e.g. "Quiz, chấm tự động, làm nhiều lần - lấy điểm cao nhất") | **Đánh giá** (assessment — which LO this row serves, or "Không đánh giá" if it's practice/ungraded)

**Phase labels (Bước) — use exactly these three, in this order across the sequence:**
- **Đầu vào (Input)** — hook, activate prior knowledge, present new content (parallels Gagné Events 1–4)
- **Luyện tập (Practice)** — low-stakes practice, discussion, peer feedback, applying the content (parallels Gagné Events 5–7)
- **Đầu ra (Output)** — the formal graded assessment moment(s) (parallels Gagné Event 8)

A typical module has 2–3 Input rows, 3–4 Practice rows (mixing individual and discussion-based activities), and 1–2 Output rows. Don't front-load all assessment into one giant final row — the example spreads a quiz check into the Input phase and the discussion + design submission into Practice/Output.

**Every row needs a concrete LMS tool and implementation note**, not just an activity label — e.g. not "Quiz" alone, but "Quiz, chấm tự động, làm nhiều lần - lấy điểm cao nhất, hiện phản hồi đúng/sai + giải thích ngay sau mỗi câu" (auto-graded, retakeable for best score, immediate right/wrong feedback with explanation). This level of specificity is what makes the plan buildable, not just conceptual.

**At least one Practice row must be discussion-based with peer response required** (post + respond to a classmate), to serve social presence — don't let the sequence be entirely solo/quiz-based even when the topic could technically be delivered that way.

## Output format

Same as the Gagné track: the Markdown-vs-.docx question is asked **in the first batch of questions**, not at the end — by drafting time the answer is already known.

**Provenance marking applies here too** — see "Marking what Claude proposed vs what the SME supplied" in SKILL.md. On this track the marking is per-cell: activity descriptions, LMS/notes entries, and any LO or assessment row Claude drafted get the blue treatment (or italic + `[proposed]` in Markdown); rows the SME supplied stay black. Place the legend line directly beneath the header block, above `CHUẨN ĐẦU RA`, in grey italic rather than blue. Write the legend in the same language as the document — in Vietnamese: *Chữ màu xanh là phần do người thiết kế đề xuất, cần được xác nhận; chữ màu đen là nội dung do bạn cung cấp.*

### Verified docx settings for this template

These match the institutional template and are known to render correctly — use them rather than docx-js defaults:

- **Page**: A4 landscape (`width: 16838, height: 11906`), margins `567` DXA (1 cm) on all four sides. Portrait cannot fit the seven-column activity table legibly.
- **Font**: Arial throughout, 10pt body (`size: 20` in half-points). Renders Vietnamese diacritics cleanly.
- **Content width**: 15704 DXA. Column widths must sum to exactly this, set via `columnWidths` on the table *and* `width` on every cell in `WidthType.DXA`. A working split for the seven-column sequence table: `[600, 1100, 1000, 2800, 4500, 3800, 1904]`.
- **Header rows**: bold with `ShadingType.CLEAR` fill `E8E8E8` — never `SOLID`, which renders black.

If Word (.docx) is requested for this CoI/MOOC track specifically, use the `docx` skill, and additionally reference `assets/moocs_vietnam_template.docx` in this skill's folder as the exact formatting reference (table borders, heading styles, font) — replicate its visual structure, not just the text content, since this is meant to match an existing institutional template.

## Common pitfalls to catch (CoI/MOOC track)

- All activities are individual/solo — no discussion or peer-review row present (missing social presence).
- All activities are discussion-based — no knowledge check or content-processing row present (missing cognitive presence).
- An LO in CHUẨN ĐẦU RA has no corresponding row in HOẠT ĐỘNG ĐÁNH GIÁ.
- The LMS/notes column is vague ("Quiz", "Thảo luận") instead of specifying grading behavior, attempt limits, or feedback timing.
- `Thời lượng đề xuất` in the header doesn't match the sum of the `Thời gian` column — recompute the header.
- The theoretical framework (Community of Inquiry) appears as a line in the header or as section labels — it belongs in the reasoning, not the deliverable.
- Phase labels are used inconsistently, or an Output-phase row isn't actually the graded assessment (it's just more practice mislabeled).
