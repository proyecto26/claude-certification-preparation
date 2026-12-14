# How to write a lesson file (owner's process)

Exemplars in the repo: `_Certified_General_Core/AI_FLUENCY.md` (transcripts turned into notes) and
`extra_materials/DATA_ANALYSIS.md` (Mermaid diagram for a flow shown in the video).

## Layout
`Claude_Academy/<course-slug>/README.md` — course title, what it covers, source URL, lesson index (links).
`Claude_Academy/<course-slug>/NN-<lesson-slug>.md` — one file per lesson, same NN/slug as `raw/`.
Skip certificate/badge pages. Quiz pages are interactive and extract empty: list them in the README as
"not captured" instead of creating a file.

## Lesson file
1. `# <Lesson title>`, then `> Source: <academy URL> · <duration>`.
2. Content in the **same order as the page**: lesson text, and each video's transcript where the video sits.
3. **Only real course material.** Drop speaker self-introductions ("Hi, my name is…", "I'm X from…"),
   greetings, "welcome to…", "in this video/lesson we'll…", "let's get started", sign-offs and
   "see you in the next lesson" — only at the start/end of a video. Keep everything else.
4. **Transcript sentences stay verbatim.** You may: insert `###`/`####` headings between sentences,
   split a paragraph, and turn consecutive sentences into list items (the sentence text after the list
   marker stays identical). Do not paraphrase, merge, reorder, shorten, or "fix" wording. Mark the start
   of each video with `### Video: <title>`.
5. If a video's official Summary exists, put it after the transcript as `**Summary:** …` (verbatim).
6. Lesson text that isn't a transcript is kept verbatim too (same rules: headings/lists ok, wording not).
   Code, prompts, tables: byte-for-byte identical, fenced blocks keep their language.
7. Update notes ("This video was published in…, and parts … have changed since: …") are kept verbatim as a
   blockquote starting `> **Update:**`.
8. Key takeaways stay as `### Key takeaways`. Drop "What's next" teasers and "Previous/Next lesson" nav.
9. Mermaid: add a diagram only when the video frames show a diagram/flow (see `frames/` notes); add it
   right after the transcript sentence that talks about it, with a `<!-- diagram from video at mm:ss -->`
   comment. Never invent nodes or edges that aren't on screen.
10. Silent demo videos (no narration): write `### Video: <title>` and a short factual description of what
    the frames show, marked `*(silent demo, described from video frames)*`.
