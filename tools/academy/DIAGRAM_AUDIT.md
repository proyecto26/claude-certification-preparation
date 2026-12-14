# Diagram audit brief

Goal: every Mermaid diagram in the lesson files must be a faithful rendering of a diagram/flow that the
video actually shows on screen, and every informative on-screen diagram must be present. You are checking
against the FRAMES (images), not against the transcript.

Paths: scratchpad A = tools/academy
REPO lessons = ./Claude_Academy/<course>/NN-*.md

Sources per video id (the id is in raw/<course>/NN-*.json → videos[].id):
- A/frames/<id>/visuals.md — timestamped notes of on-screen content, `diagrams: yes/no`, draft Mermaid.
  The drafts can be WRONG (a reviewer found invented edges in one) — the frames are the truth.
- A/frames/<id>/f_<seconds>.jpg — individual frames (scene changes + every 15 s). Use the Read tool on the
  jpg to look at it. A/frames/<id>/sheet_NN.jpg are labeled contact sheets for a quick overview.

For each lesson file in your courses:
1. For every ```mermaid block: find the frame(s) at the timestamp in the `<!-- diagram from video at mm:ss -->`
   comment (mm:ss → seconds; open the nearest f_*.jpg files, and neighbours if the diagram animates in).
   Check node labels (exact on-screen wording/case), edges (only connections drawn on screen; no arrow if the
   screen shows no line; direction as drawn; dashed vs solid if visible), grouping, and node count.
   Fix anything that differs. If a diagram has no on-screen basis, remove it. Keep the timestamp comment.
2. From visuals.md, list diagrams/flows/tables marked informative (labeled structure: flows, cycles,
   comparisons, lifecycles, tiles with labels). If one is missing from the lesson, add it as Mermaid (or a
   Markdown table for a tabular slide) right after the transcript paragraph that talks about it, with the
   timestamp comment. Purely decorative graphics (logos, a lone icon, title cards, unlabeled shapes) are
   skipped — but a single labeled concept card (e.g. a "SKILL.md" file graphic with labeled parts) counts as
   informative if it has more than one label.
3. Mermaid must be valid: quote labels with special chars (`A["label (x)"]`), use `<br/>` for line breaks,
   no parentheses/brackets unquoted. One diagram per block.

Rules:
- Edit ONLY Mermaid blocks, timestamp comments, and added diagram/table blocks. Never change transcript or
  lesson text, code, images, headings, or `### My notes`.
- After editing a course run: `cd A && python3 -I verify.py REPO <course>` — must stay at its previous
  pass count (lessons that passed must still pass).
- Validate Mermaid syntax: `cd A && npx -y @mermaid-js/mermaid-cli@11 -i <file.mmd> -o /tmp/x.svg` is too
  heavy; instead write each block to a temp .mmd and run `npx -y @mermaid-js/parser-cli` if available, else
  carefully self-check syntax.
- Do not commit. Do not edit outside your courses' folders.

Report (≤ 40 lines): per course, diagrams checked / fixed / removed / added, with one line per change
(file:line — what was wrong — frame used). Note any you were unsure about.
