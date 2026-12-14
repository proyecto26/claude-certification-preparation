# Review request: Claude Academy course "{course}" → `Claude_Academy/{course}/`

Judge whether the generated lesson files are a complete, faithful, correctly ordered record of the course.
The owner's requirement: for each lesson, the real course material in page order — lesson text plus the
full spoken transcript of every video where the video sits, Mermaid diagrams when the video shows a
diagram/flow, update notes kept, intros/greetings/sign-offs dropped, nothing invented.

## Claims to verify (do not take them on trust)
1. Every lesson page of the course (except quiz/certificate) has a file `Claude_Academy/{course}/NN-<slug>.md`
   and the README indexes all of them with working relative links.
2. Lesson text: every sentence of the page text is present, in order; code/config blocks byte-identical.
3. Videos: every video has a `### Video:` section with the spoken transcript. Source of truth is
   `transcripts/<id>.txt` when it exists (Whisper; term fixes logged in `corrections.tsv`), else the
   official page transcript in `raw/{course}/*.json`. Only leading/trailing intro/outro lines dropped.
4. Diagrams: each Mermaid block matches the on-screen visual (same labels, same edges/directions;
   nothing invented) and sits right after the sentence it illustrates. EVERY visual documented in
   `frames/<id>/visuals.md` is represented (Mermaid, table, or on-screen code block) or has an explicit
   `<!-- visual at mm:ss skipped: reason -->` comment where it occurs; skips are only for title/section/end
   cards, logos, speaker shots and live product UI whose text is already in visuals.md. The frames
   (`frames/<id>/f_*.jpg`, or `yt/video/<id>.mp4` with ffmpeg) are the ground truth; where visuals.md was
   corrected from a full-resolution frame it says so.
4b. Interactive widgets: every hidden state of the page's widgets (reveals, steps, per-option feedback,
   tabs, toggles) is in the lesson, in page order, from `raw/<course>/<lesson>.widgets.md` (captured
   by clicking through the live page; free-text-dependent results are noted as such).
4c. Films (self-playing HTML animations on the page, no video file): the page's own transcript is used like a
   video transcript; each scene's on-screen text that the transcript does not say is in the lesson from
   `raw/<course>/<lesson>.widgets.md` (captured live from the page), and film diagrams are Mermaid with only
   on-screen labels. The live page (https://academy.claude.com/...) is the ground truth if you can open it.
5. Update notes ("This video was published in …") are kept verbatim as `> **Update:**`.
6. {owner_claim}
7. Automated check output (below) is consistent with what you see.

By design (do not report): credential-shaped demo values shown in videos stay masked as `[redacted]` with an
editor note, by an explicit reviewed decision (`{A}/seldon/demo_token.verdict.json`): only the Deepgram test
placeholder `dg_test_1234abcd` is reproduced; the `sk_live_…` demo key and the four anti-example values in
claude-code-in-action lessons 02 and 05 remain masked. Closing "Next: …" teaser lines are dropped.
By design (do not report): lesson text follows the official page/transcript wording; where the owner's
older notes differ from it only in punctuation or capitalization, the unit counts as preserved. The
owner's exact wording is copied under "### My notes" only when words or meaningful symbols differ.

## Evidence locations (scratchpad = {A})
- Pages: `{A}/raw/{course}/` (.json + .md) · Transcripts: `{A}/transcripts/` · On-screen: `{A}/frames/<id>/visuals.md`
  (contact sheets `sheet_NN.jpg` beside it) · Style contract: `{A}/STYLE.md` · Checkers: `{A}/verify.py`, `{A}/owner_check.py`
- Output: `Claude_Academy/{course}/` in this repo.

## Automated check output
```
{verify_output}
```

Spot-check at least 3 lessons in depth (one with the most video content, one with code, one with a diagram)
and report concrete discrepancies with file:line references.
