# Claude Academy capture and verification tools

Scripts, briefs and templates used to build and check `Claude_Academy/`.
Run everything from the repository root; paths are relative to it.

## What is here

- `verify.py`: course checker. `python3 -I tools/academy/verify.py Claude_Academy [course…]`
- `scrape_fresh.py`, `extract_v2.js`, `fresh_diff.py`: capture the public lesson pages and diff against an earlier capture.
- `transcribe.sh`, `frames.sh`, `frames.py`: Whisper transcripts and video frames.
- `images.py`, `gen_paths.py`, `css_strip.py`, `fix_terms.py`: helpers.
- `owner_check.py`, `mutate_test.py`: owner-notes check and planted-error self-test.
- `run_seldon.sh`, `run_sel.sh`, `run_seldon_arch.sh`: Codex review runners (need the seldon skill in `$HOME/.claude/skills/seldon`).
- `partner/`: converters and strict checkers for the five Architect modules.
- `*_BRIEF.md`, `STYLE.md`, `PLAN.md`, `DIAGRAM_AUDIT.md`, `seldon_*_template.md`: instructions given to writers and reviewers.
- `prof/`: course and path URL lists. `yt/need.json`: video ids. `mmd/`: Mermaid parser check (`npm install` first).

## What is NOT here, and must be rebuilt before the checkers run

The captured sources are not in this branch:

- `raw/<course>/NN-slug.{json,md}`, `urls.txt`: rebuild with `scrape_fresh.py`.
- `transcripts/<video-id>.txt`: rebuild with `transcribe.sh`.
- `frames/<video-id>/visuals.md` and frame images: rebuild with `frames.sh`, then describe the frames.
- `partner/<slug>.html`, `.course.json`, `.meta.json`: capture again from the Partner Academy (needs a partner login).
- `diagrams_approved.json`: regenerate after the sources exist. The script that generated it (`approve_diagrams.py`) was lost and has to be rewritten.

## Known state

- `scrape.py`, `extract.js`, `run_seldon.sh`, `frames.*`, `transcribe.sh`, `fix_terms.py`, `STYLE.md`, `PLAN.md`,
  `WRITER_BRIEF.md`, `WIDGET_BRIEF.md` and `DIAGRAM_AUDIT.md` were recovered from an early version; later
  changes to them were lost. `verify.py` imports `scrape.py`, so check that import first.
- Absolute machine paths were replaced with repo-relative ones and the scripts have not been re-run since.
