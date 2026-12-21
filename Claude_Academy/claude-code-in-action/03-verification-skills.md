# Verification skills

> Source: https://academy.claude.com/courses/claude-code-in-action/verification-skills · 5 min

### Video: Verification skills

<!-- visual at 00:00 skipped: title card "Creating a skill that verifies your work" with the mascot -->

As your project continues to grow and grow, you want to automate the work that's constantly repeated. You already know that skills are great for this, but here are some tips on how you can use skills to help you verify your work.

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: Claude Code terminal in auto mode, zoomed in; lines cut off at the right edge end in "…"; "Running 1 shell command…" and "Proofing…" are spelled that way on screen; the faded code lines above are left out)*

```text
● Now let me verify the change is safe to commit using the project's verification gates.

● Skill(svg-verify)
  └ Successfully loaded skill

  Ran 1 shell command

● Gates 1 and 2 pass. Gate 3 (build sync) fails. Note the initial git status already showed…
  modified before my change, so let me determine whether this failure is pre-existing or cau…
  edit.

  Running 1 shell command…

✻ Proofing… (37s · ↓ 1.0k tokens · thought for 3s)

❯
⏵⏵ auto mode on (shift+tab to cycle) · esc to interrupt · ← for agents
```

So this example is the skill that's worth building first.

<!-- visual at 00:14 skipped: section title card "The verification skill, in practice" -->

Ask Claw to refactor something, and when it finishes, the description matches, task that edited code, and the skill fires.

<!-- diagram from video at 00:17 -->
*(on screen at 00:17: Claude Code terminal, window title "claude — ~/project"; the prompt has just been sent)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/lcut

❯ In src/timeline/time.ts, formatDuration and formatClock duplicate the same hours/minutes/seconds breakdown. Extract a shared helper so both use
  it. Output must stay identical and keep the diff minimal. Verify the refactor before you call it done.

● Reading 1 file…
  └ src/timeline/time.ts

✶ Hashing… (3s · ↑ 65 tokens · thinking with high effort)

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

<!-- diagram from video at 00:21 -->
```mermaid
flowchart TD
    A["Description matches"]
    A --> X[" "]
    style X fill:none,stroke:none
```
*(diagram: built up step by step; at 00:21 the chain ends in a down arrow with nothing below it yet)*

<!-- diagram from video at 00:23 -->
```mermaid
flowchart TD
    A["Description matches"]
    B["Skill fires"]
    A --> B
    B --> X[" "]
    style X fill:none,stroke:none
```
*(diagram: built up step by step; at 00:23 the chain ends in a down arrow with nothing below it yet)*

It runs a suite, reads a diff, checks that no test has weakened to pass, and reports pass or fail with the evidence attached.

<!-- diagram from video at 00:24 -->
```mermaid
flowchart TD
    A["Description matches"]
    B["Skill fires"]
    C["Runs the test suite"]
    A --> B
    B --> C
    C --> X[" "]
    style X fill:none,stroke:none
```
*(diagram: built up step by step; at 00:24 the chain ends in a down arrow with nothing below it yet)*

<!-- diagram from video at 00:27 -->
```mermaid
flowchart TD
    A["Description matches"]
    B["Skill fires"]
    C["Runs the test suite"]
    D["Reads the diff"]
    E["Checks for weakened tests"]
    A --> B
    B --> C
    C --> D
    D --> E
    E --> X[" "]
    style X fill:none,stroke:none
```
*(diagram: built up step by step; at 00:27 the chain ends in a down arrow with nothing below it yet)*

<!-- diagram from video at 00:29, 00:31 -->
```mermaid
flowchart TD
    A["Description matches"] --> B["Skill fires"]
    B --> C["Runs the test suite"]
    C --> D["Reads the diff"]
    D --> E["Checks for weakened tests"]
    E --> F["Reports pass or fail"]
```

*(on screen at 00:31: the terminal on the left of the finished chain; lines cut off at the right edge end in "…")*

```text
      126
      127  /** Timecode-ish display for the ruler: "12:05" or "1:02:05". */
      128  export function formatClock(t: Ticks): string {
      125 -  const totalS = Math.floor(t / TICK_RATE);
      126 -  const h = Math.floor(totalS / 3600);
      127 -  const m = Math.floor((totalS % 3600) / 60);
      128 -  const s = totalS % 60;
      129 +  const { h, m, s } = hms(Math.floor(t / TICK_RATE));
      130    return h > 0
      131      ? `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0…
      132      : `${m}:${String(s).padStart(2, "0")}`;

● Now let me verify the refactor.

● Skill(verify-refactor)
  └ Successfully loaded skill

  Ran 2 shell commands

● Diff is minimal, no test assertions touched, all 74 tests pass.

  Skill: verify-refactor
  Verification: PASS
  - Tests: 74 passed (2 files) via `npx vitest run src/timeline`
  - Diff reviewed: yes
  - Tests weakened: no

  Extracted hms(totalS) in src/timeline/time.ts and had both formatDuration and…
  vs floor) at the seconds boundary so output is unchanged.

✻ Cogitated for 24s
```

Checking the work no longer depends on you remembering to ask for it.

<!-- diagram from video at 00:35 -->
*(on screen at 00:35: a `pr-review` skill file in the editor, zoomed in, with its line numbers; lines cut off at the right edge end in "…")*

```text
1   ---
2   name: pr-review
3   description: Reviews a pull request for quality, accessibility, performan…
    reviewing React components, CSS/styles, HTML structure, or any frontend c…
4   ---
5
6   When reviewing frontend code:
7
8   1. Identify the frontend files to review (look for `.tsx`, `.jsx`, `.ts`,…
    in the changes or specified scope)
9
10  2. Analyze each file for the following categories:
11
```

The same shape carries any procedure your team repeats, a release checklist, or a migration recipe. If you've typed the same multi-step instruction twice, well, that's a skill.

Now, a skill folder can hold more than just a skill.md file. Drop a reference.md beside it for detailed material and link it from that skill.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: VS Code with the Explorer tree and `reference.md` open; lines cut off at the right edge end in "…"; "SVG-..." and "svg-veri..." are shortened that way on screen)*

```text
EXPLORER
SVG-...
  .claude
    skills / svg-veri...
      check.sh        U
      reference.md    U
      SKILL.md        U
    worktrees
  .claude-plugin
  .github
  dist
  docs
  node_modules
  plugins
  src
  test
  tools

gradients.jsx | reference.md U
.claude > skills > svg-verify > reference.md > # svg-verify — reference
1   # svg-verify — reference
2
3   Detailed material for the `svg-verify` skill. `SKILL.md` stays…
4   read this only when you need the depth behind a gate.
5
6   ## The definition of "done"
7
8   A change is shippable only when all four gates in `check.sh` p…
9   reading the diff is never sufficient — the checks are run and…
10
11  ## Gate 1 — ES3 / ExtendScript compliance
12
13  Everything under `src/` is bundled by `build.js` and runs insi…
14  engine, which is ES3-era and **shared across all scripts in th…
15
16  - `const` / `let`, arrow functions, `class`, template literals…
17    params, spread/rest, `for...of`, getters/setters, trailing c…
18  - `for...in` anywhere — prototype pollution risk in the shared…
```

Claude reads it only when it needs the depth. Claude executes scripts in the folder rather than loading them, so a skill can carry its own tooling.

<!-- diagram from video at 00:55 -->
*(on screen at 00:55: the terminal from 00:05, expanded and zoomed in; lines cut off at the right edge end in "…")*

```text
● Now let me verify the change is safe to commit using the project's verificat…

● Skill(svg-verify)
  └ Successfully loaded skill

● Bash(bash .claude/skills/svg-verify/check.sh)

● Gates 1 and 2 pass. Gate 3 (build sync) fails. Note the initial git status a…
  modified before my change, so let me determine whether this failure is pre-e…
  edit.

● Bash(git stash list; echo "---- dist diff after build (does my comment show?…
  --stat; echo "---- checking if dist contains parseDashArray JSDoc ----"; gre…
  duplicated" "dist/svg-splitter-lib.jsx" "dist/SVG Splitter.jsx" 2>/dev/null
```

So keep your skill.md file itself lean and push the heavy material into those side files.

<!-- diagram from video at 00:59, 01:00 -->
*(on screen at 00:59: `.claude/skills/svg-verify/SKILL.md` in VS Code (the Explorer shows `check.sh`, `reference.md`, `SKILL.md` beside it), with its line numbers; the first three lines are the wrapped end of the description; lines cut off at the right edge end in "…")*

```text
gradients.jsx | SKILL.md U
.claude > skills > svg-verify > SKILL.md > # Verify SVG Splitter
    review that flags any weakened test. Use after editing anythin…
    whenever asked if changes are done/safe to commit/ready to shi…
    not report code work as done without running this.
4   ---
5
6   # Verify SVG Splitter
7
8   "Done" for this repo is not "the code looks right" — it is **t…
9   observed. Never report work as complete from reading the diff…
10
11  ## Run the check (do not re-derive the steps)
12
13  Execute the bundled script from the repo root and read its out…
14
15  ```
16  bash .claude/skills/svg-verify/check.sh
17  ```
18
```

*(on screen at 01:00: the same file scrolled down)*

```text
8   "Done" for this repo is not "the code looks right" — it is **t…
9   observed. Never report work as complete from reading the diff…
10
11  ## Run the check (do not re-derive the steps)
12
13  Execute the bundled script from the repo root and read its out…
14
15  ```
16  bash .claude/skills/svg-verify/check.sh
17  ```
18
19  It runs, in order, printing a PASS/FAIL per gate and a final v…
20  failure):
21
22  1. **ES3 / ExtendScript gate** — `eslint src`.
23  2. **Unit suite** — `npm test`.
24  3. **Build sync** — a fresh `node build.js` must not change `d…
25  4. **Diff review** — shows what changed and flags any assertio…
```

<!-- diagram from video at 01:05 -->
*(on screen at 01:05: the same file scrolled further and zoomed in, lines 30–43; lines cut off at the right edge end in "…")*

```text
30  - State each gate's result explicitly (pass…
31    evidence — not "looks correct".
32  - If the script exits non-zero, **stop and…
33  - If gate 4 flags a changed test, justify t…
34
35  For the full definition of "done", the ES3…
36  see @reference.md. Read it only when you ne…
37
38  ## Which surface owns which rule
39
40  - **Always-on conventions** (naming, where…
41  - **This procedure** (a repeatable check ti…
42  - **A rule Claude must not be able to skip*…
43    because a skill is an instruction Claude…
```

<!-- visual at 01:06 skipped: section title card "Which tool for which rule" -->

So a quick way to keep the three instruction surfaces straight, conventions that apply all the time go into your CLAUDE.md file, and procedures or reference materials tied to a kind of task go into a skill.

<!-- diagram from video at 01:14 -->
```mermaid
flowchart TD
    A["CLAUDE.md for conventions"]
```

<!-- diagram from video at 01:16 -->
```mermaid
flowchart TD
    A["CLAUDE.md for conventions"]
    B["Skills for procedures tied to task"]
    A ~~~ B
```

A rule claude must not be able to skip belongs in a hook because CLAUDE.md and skills are both instructions that claude follows rather than code that runs.

<!-- diagram from video at 01:22 -->
```mermaid
flowchart TD
    A["CLAUDE.md for conventions"]
    B["Skills for procedures tied to task"]
    C["Hooks for rules that can't be skipped."]
    A ~~~ B ~~~ C
```

A skill is a folder with a skill.md, a name, a description that triggers it, and the procedure itself.

<!-- diagram from video at 01:33 -->
*(on screen at 01:33: `SKILL.md` again, zoomed in on its top; lines cut off at the right edge end in "…"; the half-hidden first line is left out)*

```text
SKILL.md U
.claude > skills > svg-verify > SKILL.md > ...
description: Verify SVG Splitter changes are actually shippable by running…
gates — the ES3/ExtendScript eslint check, the unit suite, and dist/ build…
editing anything under src/ or build.js, whenever asked if changes are don…
ready to ship, or before opening a PR. Do not report code work as done wit…
---

# Verify SVG Splitter

"Done" for this repo is not "the code looks right" — it is **three gates g…
observed. Never report work as complete from reading the diff alone.

## Run the check (do not re-derive the steps)

Execute the bundled script from the repo root and read its output:
```

Only descriptions load until a skill is needed, so package every procedure you repeat. Start with verification and check it into the claude skills, and your team inherits the same move.

<!-- visual at 01:47 skipped: end card "claude.com/courses" -->

### Why a verification skill is the one to build first

Think about how you normally check Claude's work. You ask it to refactor something, it finishes, and then you have to remember to double-check it. Maybe you ask it to run the tests. Maybe you read the diff yourself. The problem is that the checking depends on you remembering to ask for it. Skip that step once and bad code slips through.

A verification skill removes that dependency. Here's the shape of it. You ask Claude to refactor something. When it finishes, the change matches the skill's description, so the skill fires on its own. From there it:

- Runs the test suite.
- Reads the diff.
- Checks that no test was weakened just to make things pass.
- Reports pass or fail, with the evidence attached.

The whole flow runs without you asking. The description on the skill is what triggers it, and once triggered it walks the same steps every time.

Notice the last check in that chain. It's not enough to run the tests and see green. A test can be quietly loosened so it passes no matter what. So the skill reads the diff and confirms tests weren't weakened. "Done" isn't "the code looks right" from reading the diff alone. Done is the gates being run and observed, with the results stated explicitly.

This same shape carries any procedure your team repeats. A release checklist. A migration recipe. A pre-PR check. The rule of thumb: if you've typed the same multi-step instruction twice, that's a skill.

### A skill folder can hold more than instructions

A skill isn't just a single `SKILL.md` file. The folder around it can carry other things, and this is what makes skills useful for verification.

- Drop a `reference.md` next to `SKILL.md` for detailed material, then link to it from `SKILL.md`. Claude reads it only when it needs that depth. Your main file stays short.
- Put scripts in the folder too. Claude executes them rather than loading their contents into context. That means a skill can carry its own tooling, like a `check.sh` that runs all the gates.

The takeaway: keep `SKILL.md` itself lean. Push the heavy material (the long explanations and the executable scripts) into side files. The lean file describes what to do. The side files hold the depth and the tools.

### Which instruction surface owns which rule

By now you've got three places to put instructions, and it's easy to mix them up. Here's a quick way to keep them straight.

Conventions that apply all the time, things like naming rules or where files go, belong in your `CLAUDE.md` file. Procedures and reference material tied to a particular kind of task belong in a skill.

There's a third case. A rule that Claude must not be able to skip belongs in a hook, not in either of the above. That's because `CLAUDE.md` and skills are both instructions that Claude follows, while a hook is code that actually runs. If skipping the rule isn't acceptable, don't leave it up to instruction-following.

### The recap

A skill is a folder with a `SKILL.md` inside it: a name, a description that triggers it, and the procedure itself. Only the descriptions load into context until a skill is needed, so there's little cost to packaging every procedure you repeat.

Start with verification. Build the skill, check it into your project's `.claude/skills`, and now the whole team inherits the same move. Everyone's work gets checked the same way, automatically, without anyone having to remember to ask.
