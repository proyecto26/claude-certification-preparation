# Brief: write the new Claude Academy course folders (Professional-path material)

A = tools/academy
REPO = . (branch `academy-transcripts`). Do NOT commit/push. Edit only
`REPO/Claude_Academy/<your course>/`, `A/raw/<your course>/*.widgets.md`, `A/frames/<your video ids>/visuals.md`,
and `A/widgets_none.<your course>.json`. Other agents work on other courses at the same time.

Read first, in this order (they are the contract; this brief only adds what is new):
1. `A/STYLE.md` (lesson file rules), 2. `A/WRITER_BRIEF.md`, 3. `A/WIDGET_BRIEF.md`,
4. `A/DIAGRAM_AUDIT.md` (incl. "Round 2 — coverage rule"), 5. `A/r3ts/DENSE_BRIEF.md` (markers, placement, tools),
6. one finished example: `REPO/Claude_Academy/claude-platform-101/05-what-is-tool-use.md` (+ its raw json and
   `A/frames/<id>/visuals.md`) and a widget example `REPO/Claude_Academy/ai-capabilities-and-limitations/05-try-it-out.md`
   with `A/raw/ai-capabilities-and-limitations/05-try-it-out.widgets.md`.
Owner policy: only real course material — drop greetings, self-introductions, "in this video we'll…", "let's get
started", sign-offs (start/end of a video only). Skip quiz/badge/complete pages. Everything else verbatim and in page order.

## Sources already prepared
- Page extracts: `A/raw/<course>/NN-<slug>.{json,md}` (00-_course = course landing page → README).
- YouTube videos (480p): `A/yt/video/<id>.mp4`; frames + contact sheets: `A/frames/<id>/f_*.jpg`, `sheet_*.jpg`.
- Spoken transcript: the page transcript in the json, unless `A/transcripts/<id>.txt` exists (it then replaces it;
  an EMPTY file = silent video → describe it from frames, STYLE rule 10).
- Videos already audited by earlier work (reuse, don't redo): `jKErNxuxPXg` (subagents 01, same video as
  claude-code-101/09) and `IypXvHej9eY` (cowork 09, same video as claude-101). Their visuals.md exists; reuse the
  representation already in the earlier lesson for the same timestamps.
- For new videos there is no visuals.md yet: you write `A/frames/<id>/visuals.md` (format: copy an existing one,
  e.g. `A/frames/GqHhQGou3sE` has none yet — see `A/frames/0kILa02vKuI/visuals.md`). Audit densely from the start
  (DENSE_BRIEF tools: `r3ts/events.py`, `r3ts/sheet.sh`, `r3ts/subs.py`; 1080p via yt-dlp if text is unreadable).
  Every on-screen diagram/slide/readable instructional screen is documented with its time and represented in the
  lesson under its marker, right after the sentence that introduces it.

## New page types
- **Film** (`> Video: **Film: …**` in the raw md, no YouTube id): a self-playing HTML animation with an official
  transcript on the page. Treat the transcript like a video transcript (`### Video: <short title from the page
  heading above it>`, transcript verbatim, `**Summary:**` if present). Capture the film's on-screen content by
  opening the page with agent-browser (your own `--session` name), letting it play / stepping its scene controls,
  and taking screenshots of each scene (`agent-browser screenshot`, then Read the png). Write the on-screen text
  of each scene that is NOT already in the transcript, verbatim, to `A/raw/<course>/NN-<slug>.widgets.md` under
  `#### Scene N` headings, and put it in the lesson right after the film's transcript paragraph it accompanies,
  in a block starting `*(interactive: all states captured from the page)*` (WIDGET_BRIEF step 4). Diagrams in a
  film (flows, boards, checklists) → Mermaid with only on-screen labels, marked `<!-- diagram from film scene N -->`.
- **Explorer / Simulation / Try it** widgets: capture ALL states per WIDGET_BRIEF (`.widgets.md` + lesson block).
  Free-text-input widgets: capture the prompt/instructions and any sample outputs the page offers; say so in your report.
- Pages with no hidden widget states: add an entry to `A/widgets_none.<course>.json`
  (`{"<course>/<NN-slug>": "checked live on <date>: no hidden widget states; …"}`), one JSON object per course file.

## Privacy
Fictional demo data stays. Redact real-looking e-mail addresses, credentials/keys, GitHub handles (`[handle]`) and
home paths (`/Users/[user]`). Never write secrets.

## Validate before reporting (all must pass for your course)
    cd A && python3 -I verify.py REPO/Claude_Academy <course> --show-drops
Ignore only: "not in the approved set", "approved … differ/missing/changed/moved", "editor notes differ",
"visual markers differ", "fenced blocks differ", "Update/callout lines differ", "changed since the frame audit",
"interactive content moved or changed count". Everything else (missing/out-of-order sentences, unsourced text,
documented visual with no marker, provenance, widget evidence, README order, H1/Source/duration) must be fixed.
Review the `dropped:` lines: only greetings/self-intros/"in this video"/sign-offs may be dropped.
    node tools/mmd/check.mjs REPO/Claude_Academy/<course>/*.md   → exit 0

## Report (≤ 25 lines)
Per course: lessons written, verify line, diagrams/on-screen blocks added, widgets/films captured (states),
anything not capturable and why, any dropped sentence that is not pure intro/outro.
