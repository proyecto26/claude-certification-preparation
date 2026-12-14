# Brief: bring lessons in line with the re-captured pages (round 13)

A = tools/academy
REPO = . (lessons: REPO/Claude_Academy/<course>/NN-*.md). Copy these paths literally
Do NOT commit. Never edit REPO/_Certified_General_Core/*, REPO/extra_materials/*.

What happened: the Academy pages were re-captured today with a fixed extractor. `A/raw/<course>/NN-*.{json,md}` is
now the NEW capture; the previous one is in `A/raw_pre_r13/<course>/`. Differences are of two kinds:
(1) Anthropic changed the page (reworded sentences, new sentences, new links, new "Correction:" notes inside video
transcripts with bracketed corrections); (2) the old extractor missed text (bullet lists inside a video's Summary,
image captions, multi-line table cells now joined with `<br/>`).
`diff A/raw_pre_r13/<course>/NN-x.md A/raw/<course>/NN-x.md` shows exactly what changed for a lesson.

Your job, per assigned lesson: make the lesson match the NEW capture, following A/STYLE.md (read it first):
- New/changed page sentences and links → written verbatim at their page position; sentences the page no longer has → removed.
- Video Summary: the full new summary (paragraphs AND bullets, verbatim, in order) after the transcript as `**Summary:** …`.
- A transcript that now starts with a page "Correction: …" note: keep the note verbatim as a `> **Update:**` blockquote
  at the top of the video section (as other lessons do — see REPO/Claude_Academy/introduction-to-subagents/02-creating-a-subagent.md),
  and keep the bracketed `[…]` corrections inline in the transcript exactly as the page has them.
  If `A/transcripts/<video id>.txt` exists for that video, that file is the transcript source instead (then only add the note).
- Image captions (italic line after an image on the page) → italic line right after the image.
- Courses with owner notes (ai-fluency-framework-foundations, claude-101, ai-fluency-for-nonprofits): the lesson text follows
  the page. If you remove or reword a sentence that came from the owner's notes, keep the owner's exact wording under
  `### My notes` with the prefix `*(reworded: the course words this differently now)*` — never edit existing My-notes content.
  Owner check must stay at 0 missing:
  `python3 -I owner_check.py REPO/_Certified_General_Core/AI_FLUENCY.md REPO/Claude_Academy/ai-fluency-framework-foundations`
  `python3 -I owner_check.py REPO/_Certified_General_Core/CLAUDE_101.md REPO/Claude_Academy/claude-101`
- Do not touch diagrams, on-screen blocks, markers or widget blocks except to keep them next to the same sentence.

Validate (run from A): `python3 -I verify.py REPO/Claude_Academy <course> --show-drops`
Only these may remain: "approved … differ/missing/changed/moved", "not in the approved set", "editor notes differ",
"visual markers differ", "fenced blocks differ", "Update/callout lines differ", "changed since the frame audit",
"interactive content moved or changed count". Everything else must be fixed (missing / out-of-order / unsourced
sentences, page link target missing, objectives, H1, Source/duration).
`node tools/mmd/check.mjs <files>` → exit 0.
Report (≤ 12 lines): per lesson what changed; anything you could not resolve.
