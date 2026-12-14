# Interactive widgets brief

Claude Academy lesson pages embed interactive widgets: quizzes inside a lesson ("Question 1 of 5"),
guess-then-reveal cards ("Lock in my guess"), multi-step request explorers ("Pick one to see the answer",
"Next request"), scenario walk-throughs ("See the literal result →"), toggles that show a corrected
version, tabs, accordions, sliders, drag-to-place exercises. Our extracts captured only each widget's
INITIAL state. Capture every state's text and put it in the lesson files.

Paths: A = tools/academy
REPO lessons = ./Claude_Academy/<course>/NN-<slug>.md
Page URL of a lesson: `meta.url` in A/raw/<course>/NN-<slug>.json. Initial-state text: A/raw/<course>/NN-<slug>.md.

Browser: use the agent-browser CLI (load the `agent-browser` skill first). Use your own session name
(given in your task) — headless is fine, no sign-in. Pages are public. Never submit anything that
records progress or sends data; only click UI controls that reveal content (Next, Reveal, Lock in,
See result, toggles, tabs, choices). Course QUIZ / certificate / final-assessment pages are out of
scope — skip them.

For each lesson page in your courses:
1. Open it, wait for load, and find every interactive element inside `<main><article>` (not navigation,
   not the video player). `agent-browser snapshot -i -s "main article"` lists them.
2. Walk each widget through ALL its states: every request/question/scenario/step, every choice's
   feedback (pick each option in turn if feedback differs per option; reload the page to reset),
   every reveal/toggle/tab. Read the revealed text with `agent-browser get text <ref>` or eval of
   `document.querySelector('main article').innerText` and diff against the previous state.
3. Write A/raw/<course>/NN-<slug>.widgets.md: ONLY the text that the initial extract does not already
   contain, verbatim, in the order a reader meets it, under `#### <widget name / step label>`
   sub-headings that name the state (e.g. `#### Request 2 of 6`, `#### Option B — feedback`,
   `#### After reveal`). Keep wording exact (copy, don't retype). No commentary.
   If a page has no widget with hidden content, write nothing for it.
4. Insert that content into the lesson file right after the widget's initial-state text (the place the
   reader would see it), as a block that starts with the line
   `*(interactive: all states captured from the page)*` and then the same sub-headings and text.
   Don't change any other text, diagrams, images, or `### My notes`.
5. Run `cd A && python3 -I verify.py <REPO>/Claude_Academy <course>` — every lesson that passed before
   must still pass (verify now requires each .widgets.md's sentences in the lesson, in order).

Do not commit. Do not edit outside your courses' lesson folders and the A/raw/*.widgets.md files.

Report (≤ 30 lines): per lesson, widgets found, states captured, anything you could not open/reveal
(with the reason). Name any widget whose content depends on free-text input (we can't capture those
fully; describe what it asks).
