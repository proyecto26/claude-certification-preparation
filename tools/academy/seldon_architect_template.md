# Review request: Architect – Professional module "{slug}" → `Claude_Academy/{folder}/`

Judge whether the generated Markdown files are a complete, faithful, correctly ordered record of one Partner Academy
module. The owner's requirement: the real course material in module order — every section's text, tables and
code verbatim; every interactive element written out in place (accordion/tab/flip-card panels, checkpoints and
exercises with all options, the correct answers and the feedback/model answers, calculators, glossary); diagrams as
Mermaid with only the labels and connections in the module markup; nothing invented; navigation chrome dropped.
The graded MODULE QUIZ, if the module has one, is deliberately not included (one line says so). In-lesson
checkpoints and exercises are not the quiz and must be present.

## Claims to verify (do not take them on trust)
1. One file per menu section of the module, in menu order; the README indexes them with working relative links.
2. Every sentence of every content section of the source page is in that section's file, in order; tables keep
   their rows and cells; code blocks are byte-identical.
3. Interactive elements: all panels/options/feedback/model answers present, attached to the right item; answer
   keys are the ones the module's script marks correct.
4. Mermaid diagrams match the module's SVG/CSS diagram (labels, connections, direction).
5. Nothing in the files is absent from the source page except editor notes written as `*( … )*`.
6. The automated check output below is consistent with what you see.

## Evidence locations (scratchpad = {A})
- Source page (saved from the owner's signed-in session; one self-contained HTML with all sections in the DOM,
  most hidden by CSS; exercise logic and feedback strings are in inline scripts): `{A}/partner/{slug}.html`,
  metadata `{A}/partner/{slug}.meta.json`
- Strict checker (all modules): `{A}/partner/check_arch.py <slug> <folder>` with helpers `arch_exercises.py`, `arch_calc.py`; its planted-error self-test: `{A}/partner/mutate_arch.py` · Style contract: `{A}/STYLE.md`
- By design (do not report): next-module teasers, the completion (CERT) screen and curriculum cards are dropped; the graded module quiz is not included.
- Output: `Claude_Academy/{folder}/` in this repo.

## Automated check output
```
{check_output}
```

Spot-check at least 3 sections in depth (the one with the most interactive exercises, one with a table or code,
one with a diagram if any) by reading the source HTML directly, and report concrete discrepancies with file:line
references. Also say whether the checker itself has gaps that would let a real omission pass.
