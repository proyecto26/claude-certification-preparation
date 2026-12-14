# Brief: write Claude Academy lesson files

A = tools/academy
REPO = .  (git branch `academy-transcripts`; do NOT commit, push, or
edit anything in REPO except your own `Claude_Academy/<course>/` folders)

Read `A/STYLE.md` first — it is the contract. Also skim REPO `_Certified_General_Core/AI_FLUENCY.md` (lines
1-120) and REPO `extra_materials/DATA_ANALYSIS.md` to see the owner's voice and Mermaid usage.

## Sources (per lesson `A/raw/<course>/NN-<slug>.json` / `.md`)
- `.md` = rendered page in order (lesson text + `> Video:` blocks with Summary/Transcript). Use it as the
  skeleton. Skip `00-_course` (use it only for the course README), quiz and certificate pages.
- **Spoken transcript override:** if `A/transcripts/<youtube-id>.txt` exists, that file (Whisper, already
  term-corrected) is the video's real transcript and REPLACES the short page "Transcript" excerpt. An
  empty file means the video is silent (music only).
- `A/frames/<youtube-id>/visuals.md` = what's on screen: diagrams (with Mermaid drafts using only on-screen
  labels), slide text, and for silent videos a step-by-step description. Contact sheets are in the same
  folder if you need to double-check something.

## What to write
- `REPO/Claude_Academy/<course>/NN-<slug>.md` for every lesson (same NN-slug as raw), per STYLE.md.
- `REPO/Claude_Academy/<course>/README.md`: `# <Course title>`, 2-4 lines on what it covers (from the course
  landing text), `Source: https://academy.claude.com/courses/<course>`, numbered lesson index linking each
  file. No quiz/certificate entries.
- Video sections: `### Video: <title>` then the transcript (verbatim sentences; only the leading/trailing
  intro/outro lines may be dropped — STYLE.md rule 3/4). Then, if the page had an official Summary,
  `**Summary:** <verbatim>`. Silent video: the frame-based description, marked as in STYLE.md rule 10.
- Diagrams: when `visuals.md` says `diagrams: yes`, include the Mermaid for diagrams that carry real
  information (flows, loops, layers, comparisons, frameworks) right after the transcript sentence they go
  with, with `<!-- diagram from video at mm:ss -->`. Skip decorative ones (title cards, mascot art, unlabeled
  icons). Never add nodes/edges not in visuals.md. On-screen tables/slide lists that add info not said aloud
  may be added as a short list/table marked `*(on screen at mm:ss)*`.
- Update notes ("This video was published in …, and parts … have changed since:") → `> **Update:**` blockquote,
  verbatim, kept with their bullet list.

## Validate (must pass before you report)
    cd A && python3 -I verify.py REPO/Claude_Academy <course> [<course> ...] --show-drops
Every lesson must be `ok` (or `warn` only if you deliberately skipped a decorative diagram — say which).
Review the `dropped:` lines: only greetings/self-intros/"in this video"/sign-offs may be dropped.

## Report (≤ 30 lines)
Per course: lessons written, verify result line, number of Mermaid diagrams added, any dropped sentences
that are not pure intro/outro, anything you could not resolve.
