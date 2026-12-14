# Plan: refresh Claude Academy course notes with full video transcripts

Repo: `.` (GitHub `proyecto26/claude-certification-preparation`),
working branch `academy-transcripts` (created from `origin/reorg/certification-tracks`; the owner's
uncommitted transcript edits to `AI_FLUENCY.md` were re-applied to `_Certified_General_Core/AI_FLUENCY.md`,
backup in `git stash@{0}`).

## Goal (owner's words, paraphrased)
1. The owner saved Skilljar courses as Markdown months ago (`_Certified_General_Core/AI_FLUENCY.md`,
   `_Certified_General_Core/CLAUDE_101.md`, `extra_materials/DATA_ANALYSIS.md`). Skilljar moved to
   Claude Academy (academy.claude.com). Check whether courses/lessons changed and update the notes.
2. The owner's process: instead of linking a YouTube video, put the video's transcript into the lesson
   notes, in the order it appears in the lesson, lightly structured with headings/lists, and add a
   Mermaid diagram when the video shows a diagram/flow (see `extra_materials/DATA_ANALYSIS.md`).
3. Then do the same for the rest of the "Claude Forward Deployed Engineer" path
   (https://anthropic-partners.skilljar.com/path/claude-fde).
4. New layout requested by the owner: one folder per course, one Markdown file per lesson.

## What has been done (data collection — verify this)
- Skilljar now redirects to academy.claude.com; lessons are public (no sign-in needed; the owner
  asked to continue without signing in).
- Lesson URLs and order come from the public sitemap (`urls.txt`).
- `extract.js` (run in a real browser via agent-browser) converts each lesson's `<article>` to Markdown
  and, for each video, captures title, YouTube ID, the "Summary" tab and the official "Transcript" tab.
  Two video components exist: Summary/Transcript segmented control (most courses) and
  `[data-living-video]` with the transcript inline (Claude 101).
- `scrape.py` stores `raw/<course>/NN-<lesson>.{json,md}`.
- Inventory (`inventory.md`): 9 public courses, 116 pages, 76 videos, 76/76 with official transcript
  and YouTube ID. Quiz pages extract empty (interactive). Intro to MCP is now text-only (0 videos).
- Lessons carry "This video was published in <date>, and parts of Claude have changed since: …" notes,
  which are the "what changed" signal for the update review.

## Not available
- 3 FDE courses are Partner-Academy only and not public: Claude Platform & Model Foundations,
  Delivery Methodology, Driving enterprise adoption of Claude. Needs the owner's partner login.
- Quiz questions (interactive, not in page text).

## Next steps
1. Create `Claude_Academy/<course-slug>/` with `README.md` (course overview, lesson index, source URL)
   and `NN-<lesson-slug>.md` per lesson, following `STYLE.md` (transcript kept complete and in order,
   official Summary, Key takeaways, update notes as `> **Update:**` blockquotes, code/prompts verbatim).
2. Claude 101 and AI Fluency (owner-reviewed): split the owner's existing notes into the lesson files as
   the base (keep the owner's wording), then fill gaps from the raw transcripts, add the 8 missing AI
   Fluency lessons and the new Claude 101 lesson "Claude desktop app: chat, Cowork, Code", and apply the
   update notes. Replace the flat files with a pointer to the new folders; fix READMEs that reference them.
3. Seven new FDE courses: write lesson files from raw extracts (one subagent per course, in parallel).
4. Mermaid: for videos whose transcript or lesson describes a flow/loop/architecture, download the video
   at low resolution with yt-dlp, take scene-change frames with ffmpeg, look at them, and draw the
   diagram in Mermaid only if one is actually shown. Whisper (local large-v3-turbo) is a fallback only
   for a video without an official transcript (currently none).
5. Verification: script that checks every raw video transcript appears in the matching lesson file
   (token-overlap coverage ≥ 95%, order preserved), no YouTube-only links remain, every lesson has a file,
   and Mermaid blocks parse.
6. Commit on `academy-transcripts`; do not push or open a PR until the owner says so.
