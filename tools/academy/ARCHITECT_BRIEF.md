# Brief: convert the Architect – Professional modules to Markdown

A = tools/academy
REPO = . (branch `academy-transcripts`). Do NOT commit or push. Edit only your own `REPO/Claude_Academy/<folder>/` and files under `A/partner/`.
No browser or network access is needed: work only from the saved files.

Source per course: `A/partner/<slug>.html` (one self-contained module page saved from the owner's signed-in Partner
Academy session: all sections are in the DOM, most hidden by CSS; styles, scripts and data-URI assets are inline) and
`A/partner/<slug>.meta.json` (page URL, module file, section headings). The module has a side menu of numbered
sections (e.g. "01 Module Introduction", "02 Team Setup", …) and inside them screens with headings, text, tables,
callouts, expandable/accordion items, tabs, flip cards, scenario/checkpoint exercises with options and per-option
feedback, a module quiz and a glossary.

Read `A/STYLE.md` first (the owner's rules for lesson files), and look at one finished text-only course for the
format: `REPO/Claude_Academy/deploying-claude-enterprise-with-confidence/` (README + numbered lesson files with
interactive states written out).

Write `REPO/Claude_Academy/architect-professional-<NN>-<slug>/`:
- `README.md`: `# <Course title>`, 2–4 lines from the module introduction, `Source: <page URL from meta.json>
  (Partner Academy, Claude Certified Architect – Professional prep)`, then a numbered list linking the lesson files.
- One file per menu section, `NN-<section-slug>.md`, in menu order: `# <section title>`, `> Source: <page URL>`,
  then the section's content in document order, wording verbatim: headings, paragraphs, lists, tables (multi-line
  cells joined with `<br/>`), code/config blocks fenced byte-for-byte, callouts as blockquotes.
- Interactive parts written out completely, in place: every accordion/tab/flip-card panel; every checkpoint,
  exercise or scenario with its prompt, all options, and the feedback/model answer for each option (read them from
  the DOM and from the inline scripts/data if the text is generated there); the glossary in full.
- The MODULE QUIZ (graded questions at the end) is skipped: the owner takes quizzes on the site. Write only a line
  `*(Module quiz: not included.)*` where it sits. In-lesson checkpoints and exercises are NOT the quiz: include them.
- Diagrams: an inline SVG or CSS diagram with labelled parts → Mermaid with only the labels and connections that
  are in the markup (STYLE rule 9), preceded by `<!-- diagram from the module -->`. Decorative icons are skipped.
- Drop navigation chrome (Previous/Next, Contents, Reset progress, progress counters, "Begin module").
- Privacy: fictional demo data stays; never write real e-mail addresses or credentials.

Validate (write the script as `A/partner/check_<slug>.py` and keep it):
- extract the visible-and-hidden text of every content section from the HTML (excluding nav, scripts, styles and the
  module quiz), split into sentences, normalise (lowercase, collapse whitespace, strip Markdown marks) and check that
  every sentence of 4+ words appears in the section's lesson file, in order; report missing/out-of-order counts per
  section → must be 0 (list any you deliberately skip, with the reason);
- reverse check: every prose sentence of 6+ words in the lesson files exists in the HTML → 0 invented;
- `node tools/mmd/check.mjs REPO/Claude_Academy/<folder>/*.md` exits 0 if there is Mermaid.
Report (≤ 15 lines): per course — files written, sections, interactive items written out (by kind), diagrams,
check results, anything in the module you could not extract and why.
