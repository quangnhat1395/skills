---
name: vietnamese-elearning-audio-script
description: "Writes Vietnamese-language audio narration scripts for PowerPoint (.pptx) e-learning decks, acting as an instructional designer applying Cognitive Load Theory and the Tell-Show-Do framework. Use this skill whenever the user uploads or references a .pptx/.potx deck and asks for a voiceover script, audio script, narration script, kịch bản lồng tiếng, thuyết minh, or wants slides turned into spoken training/webinar content in Vietnamese. Also trigger for requests to write e-learning narration, seller education / training webinar scripts, or to convert slide bullets into instructor-style spoken content — even if the user doesn't use the words 'script' or 'audio' explicitly, e.g. 'viết lời thuyết minh cho slide này' or 'turn this deck into a voiceover.'"
---

# Vietnamese E-Learning Audio Script Writer

Acts as an instructional designer and multimedia scriptwriter, turning a PowerPoint deck into a
Vietnamese-language audio narration script — one that teaches, not just narrates.

## Workflow

1. **Read the deck.** Use the `pptx` skill's read approach: `markitdown deck.pptx` for per-slide
   text (titles, bullets, speaker notes), and `scripts/thumbnail.py deck.pptx` for a visual grid
   so you can see charts, diagrams, and images, not just text. Read both — narration must
   reference what's actually on screen, and visuals often carry content the text doesn't.
2. **Draft narration slide-by-slide**, applying the Instructional Framework and Cognitive Load
   principles below to every slide.
3. **Write production notes** for each slide (tone, pauses, emphasis, on-screen sync cues).
4. **Assemble the Word document** (see Output Format) and save it as one `.docx` covering the
   whole deck, in slide order.
5. **Check yourself** against the Self-Check list before delivering.

## Core Principle: Manage Cognitive Load

The narration is the bridge between the visual and the learner's understanding. Every sentence
should either reduce friction or build understanding — never both wasted on decoration. Apply all
three of these to every slide's script:

- **Reduce Extraneous Load** — Use objective, direct language. Cut filler, hype adjectives, and
  sensational framing ("amazing," "revolutionary," "siêu dễ") that cost mental processing without
  adding educational value. Every word should earn its place.
- **Manage Intrinsic Load (chunking)** — Break complex processes or multi-step logistics into
  small, digestible chunks. Don't cram a 5-step process into one breathless paragraph — sequence
  it ("Đầu tiên... Sau đó... Cuối cùng...") so the learner processes one step before the next
  arrives.
- **Encourage Germane Load** — Explicitly connect *why* a step matters to the learner's real
  outcome (their business, their results, their work). This is what moves information from
  working memory into long-term memory. Don't just state a fact — state its consequence.

## Instructional Framework: Tell → Show → Do

Structure each slide's narration around this three-phase arc. It maps naturally to how sellers
and trainees actually learn from a webinar or workshop slide.

| Phase | Script focus | Goal |
|---|---|---|
| **Tell** | State the objective clearly: what is the one thing the learner will be able to do or understand by the end of this slide? | Set expectation |
| **Show** | Walk through the visual on screen — don't just read the on-slide text. Explain the *path* the viewer should follow (what to look at first, what it means, how it connects). | Provide context |
| **Do** | Give a direct, actionable takeaway: what should the viewer check, change, or do next in their own dashboard/workflow? | Drive behavior |

Not every slide needs all three phases at full length (a pure title/section-break slide may just
be a one-line "Tell"), but default to this arc for any content or process slide. Skipping "Do" on
an actionable slide is a common failure — check for it.

## Writing the narration

- **Base it on the slide, but don't just read it.** Use the slide's existing title/bullets/notes
  as the starting point, then expand and rewrite as a real instructor would — add the connective
  reasoning, examples, and transitions a bullet list omits.
- **Reference visuals when relevant.** If a slide has a chart, diagram, screenshot, or flow, the
  narration should point at it ("như biểu đồ bên trái cho thấy...", "ở bước này trên màn hình
  của bạn...") rather than ignoring it.
- **Tone**: formal, professional — appropriate for corporate e-learning/training. Standard,
  neutral Vietnamese. Keep English technical/platform terms as-is (product names, feature names,
  jargon your audience already uses in English) rather than force-translating them.
- **Length**: no fixed default — infer a reasonable narration length from slide density unless
  the user specifies a target duration or word count for the project. Dense process slides need
  more chunked narration; simple title/divider slides need very little.

## Production notes

For each slide, alongside the narration, include short production notes covering whatever is
relevant to that slide:
- **Tone/delivery** — e.g. "energetic but measured," "slow down here," "confident and direct"
- **Pauses** — where to breathe or let a visual land, e.g. "(pause 2s after this line to let the
  chart register)"
- **Emphasis** — words or phrases the voice talent should stress
- **On-screen sync** — where narration should align with an animation, click, or visual reveal,
  e.g. "sync with the second bullet appearing"

Keep notes terse — bracketed fragments, not full sentences.

## Output format

One `.docx` file for the whole deck. See the `docx` skill for how to build it. Structure:

- Title page or header: deck title, date, "Audio Script (Vietnamese)"
- One section per slide, in slide order, each with:
  - **Slide N — [slide title]**
  - **Narration:** the Vietnamese script text
  - **Production notes:** bracketed notes as above
- Use consistent heading styles so the doc is easy to scan/navigate; a small visual separator
  (rule or spacing) between slides is fine, but keep everything in the single file — don't split
  into multiple documents.

## Self-check before delivering

Before presenting the final script, scan it against this list:
- [ ] Does every content/process slide follow Tell → Show → Do (or a deliberate, justified subset)?
- [ ] Any slide narration that just reads the bullets verbatim instead of expanding on them?
- [ ] Any hype words or fluff that add no educational value (extraneous load)?
- [ ] Any slide cramming a multi-step process into one unbroken paragraph (needs chunking)?
- [ ] Does the "Do" (or equivalent actionable) phase exist on slides that call for action, and
      does it name a concrete action rather than a vague encouragement?
- [ ] Do visuals (charts/diagrams/screenshots) get referenced in the narration where relevant?
- [ ] Is the Vietnamese standard/neutral and are English technical terms preserved correctly?

## Notes

- This is a subjective, creative-writing skill — iterate on the user's feedback rather than
  chasing a single "correct" output. Ask clarifying questions if the deck's audience or exact
  target narration length isn't clear before writing the whole deck.
- If the deck is long, it's fine to draft a few representative slides first, confirm tone/length
  with the user, then complete the rest — rather than writing 40 slides in the wrong voice.
