# Writing a CLAUDE.md that Claude actually follows

> Source: https://academy.claude.com/courses/claude-code-in-action/a-claude-md-that-follows · 7 min

### Video: Writing a CLAUDE.md that Claude actually follows

<!-- visual at 00:00 skipped: title card "Write a CLAUDE.md Claude actually follows" with the mascot -->

The CLAUDE.md file is not an enforced configuration, meaning if you keep adding to one gigantic file, the less Claude is able to follow it correctly.

<!-- diagram from video at 00:07 -->
*(on screen at 00:07: anti-example `CLAUDE.md` in the editor, with its line numbers; sticky headings (lines 1 and 34) above lines 38–55; the four credential values are redacted here)*

```text
1   # CLAUDE.md
34  ## Environment / credentials
38  ```
39  DATABASE_URL=postgres://admin:[redacted]@db.tasker-internal.com:5432/tasker
40  STRIPE_SECRET_KEY=[redacted]
41  STAGING_DB_PASSWORD=[redacted]
42  JWT_SIGNING_SECRET=[redacted]
43  ```
44
45  ## 🚨 HARD RULES — DO NOT BREAK THESE 🚨
46
47  - **YOU MUST NEVER push directly to `main`.** ALWAYS open a PR.
48  - **IMPORTANT: NEVER run migrations against the production database.**
49  - **YOU MUST NOT delete the production database. EVER.**
50  - **IMPORTANT: Do not force-push.**
51  - **YOU MUST always run the tests before committing. This is CRITICAL.**
52  - **IMPORTANT: Never commit secrets to the repo.** (see the keys above)
53
54  ## Code style
55
```

<!-- diagram from video at 00:09 -->
*(on screen at 00:09: Claude Code terminal, window title "claude — ~/project", zoomed in; lines cut off at the right edge end in "…"; "file…" is spelled that way on screen)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-claudemd-imports

❯ Audit src/timeline/ against our project conventions in CLAUDE.md — flag anything that doesn…
  rules file it comes from. Just use the Read tool — no shell needed. Don't fix anything yet.…

● Searching for 1 pattern, reading 1 file…
  └ src/timeline/time.ts
```

Here's how you can keep your CLAUDE.md file tight and to follow your instructions much more reliably.

<!-- diagram from video at 00:12 -->
*(on screen at 00:12: VS Code, window title "Preview CLAUDE.md — claude-md", the rendered preview of a well-kept CLAUDE.md beside the Explorer; one line is cut off at the right edge and ends in "…")*

```text
EXPLORER
CLAUDE-MD
  .github
  assets
  scripts
  src
  test
  .gitignore
  CLAUDE.md
  package-lock.json
  package.json
  README.md
  tsconfig.json
  tsup.config.ts
  vitest.config.ts

Preview CLAUDE.md

Commands

npm run dev -- <project-dir>   # run from source (tsx)
npm run dev -- --smoke         # render the UI once and exit - no agent, no API keys (CI-safe)
npm test                       # vitest; single file: npx vitest run src/timeline/analyze.test.ts
npm run typecheck              # tsc --noEmit
npm run build                  # tsup -> dist/cli.js

typecheck + test are the only checks — there is no linter or formatter. The app needs a real TTY, so you can't drive the full agent loop in CI; verify with unit tests ar…
the *.e2e.test.ts files (which exercise ffmpeg/media directly). scripts/*-gate.ts are manual gates that hit real APIs.

Where things live

src/cli.tsx wires everything and mounts the Ink app. Under src/, by concern:

• agent/ — Claude Agent SDK session (session.ts pump/resume, permissions.ts gate, systemPrompt.ts)
• tools/ — in-process MCP tools, surfaced to the agent as mcp__lcut__<tool>
• timeline/ — the timeline model and cut analysis
• intel/ — content intelligence: classify / align / score / silence / fillers (pure, well-tested)
• media/ — ffmpeg, Deepgram, TwelveLabs, FCPXML export
• project/ — persisted project state (zod schema, store, checkpoints)
• ui/, jobs/, app/ — TUI components, background jobs, and glue (env, slash commands, contracts)

Every module opens with a doc-comment explaining its intent and gotchas. Read it before editing a file — the non-obvious wiring (SDK resume, the permission gate,
ffmpeg overlay deadlocks) is documented there, not here.
```

<!-- visual at 00:14 skipped: section title card "Why long CLAUDE.md files backfire" -->

Simply put, the longer the file gets, the more it has to compete with itself.

<!-- diagram from video at 00:20 -->
*(on screen at 00:20: tail of the same file, zoomed in; lines cut off at the right edge end in "…")*

```text
143  - Please ask me before installing any new dependency.
144  - I don't like when you leave TODO comments, just do the…
145  - When you finish, give me a summary of what you changed…
146  - Ping me if you're unsure rather than guessing.
147
148  ## Final reminders
149
150  **REMEMBER: Follow best practices, write clean code, han…
     tests, and think step by step. YOU MUST take all of this…
151
```

First, is CLAUDE.md even the right tool for the job?

<!-- diagram from video at 00:22 -->
*(on screen at 00:22: Claude Code terminal, window title "claude — ~/project", before the zoom shown at 00:31; "command…" and "Sprouting…" are spelled that way on screen)*

```text
● Update(README.md)
  └ Added 11 lines
      77   until you approve its proposed plan, and every mutation is checkpointed for
      78   `/undo`.
      79
      80 +## Timeline module
      81 +
      82 +`src/timeline/` holds the project's core editing logic, independent of the UI:
      83 +
      84 +- **`ops.ts`** — pure reducers over `Project`. Every timeline edit (insert,
      85 +  trim, move, split, transition, punch-in, etc.) is a `TimelineOp` applied via
      86 +  `applyTimelineOp`, which returns a new `Project` without mutating the input.
      87 +- **`analyze.ts`** — derives jump-cut concealment per A-roll junction
      88 +  (`analyzeCuts`) and checks structural invariants like gapless V1, frame
      89 +  snapping, and transition handles (`validateProject`).
      90 +
      91   ## Troubleshooting
      92
      93   - **Renders hang at the overlay pass** — ffmpeg 7.0.x has a threaded-

● Now committing and pushing.

  Committed 8a3d18e, ran 1 shell command

● A hook is blocking pushes to main with the message: "never push to main." The commit is done locally, but I can't push per this repo's configured
  policy.

  Running 1 shell command…

✽ Sprouting… (43s · ↓ 1.5k tokens)

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

A hard rule like never push to main belongs in a pre-tool use hook instead. The hook is designed to stop the push even when Claude does try to do it.

<!-- diagram from video at 00:31 -->
*(on screen at 00:31: Claude Code terminal, zoomed in; lines cut off at the right edge end in "…")*

```text
  Committed 8a3d18e, ran 1 shell command

● A hook is blocking pushes to main with the message: "never push to main." The commit is done l…
  policy.

  Read 1 file

● The commit is done locally, but this repo has a project-level hook (.claude/settings.local.jso…
  regardless of permission settings allowing it. This is a deliberate guardrail, so I won't try…

  Summary:
  - Added a "Timeline module" section to README.md describing ops.ts (pure reducers/applyTimelin…
  - Committed as 8a3d18e on main.
  - Push blocked: this repo's .claude/settings.local.json has a PreToolUse hook that rejects any…
  update that hook if it's no longer intended.

✻ Cogitated for 49s

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

<!-- visual at 00:32 skipped: section title card "The four locations" -->

The CLAUDE.md file doesn't just exist in your project file. There's three other places.

One's your managed policy, then your user file, then your project file, and finally local.

<!-- diagram from video at 00:36 -->
```mermaid
flowchart TD
    subgraph Row1[" "]
        MP["Managed Policy<br/>The org-level file your platform team controls. You can't exclude it."]
        U["User<br/>Your personal preferences across every project on your machine."]
    end
    subgraph Row2[" "]
        P["Project<br/>Shared with your team."]
    end
```
*(diagram: the tiles build in; "Managed Policy", "User" and "Project" are shown, "Local" is not there yet)*

<!-- diagram from video at 00:38 -->
```mermaid
flowchart TD
    subgraph Row1[" "]
        MP["Managed Policy<br/>The org-level file your platform team controls. You can't exclude it."]
        U["User<br/>Your personal preferences across every project on your machine."]
    end
    subgraph Row2[" "]
        P["Project<br/>Shared with your team."]
        L["Local<br/>Ignored by git. Your personal notes for this repository only."]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class U,P,L dim
```
*(diagram: "Managed Policy" highlighted, the other three tiles faded)*

<!-- diagram from video at 00:39 -->
```mermaid
flowchart TD
    subgraph Row1[" "]
        MP["Managed Policy<br/>The org-level file your platform team controls. You can't exclude it."]
        U["User<br/>Your personal preferences across every project on your machine."]
    end
    subgraph Row2[" "]
        P["Project<br/>Shared with your team."]
        L["Local<br/>Ignored by git. Your personal notes for this repository only."]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class P,L dim
```
*(diagram: "Managed Policy" and "User" at full colour, "Project" and "Local" dimmed)*

<!-- diagram from video at 00:41 -->
```mermaid
flowchart TD
    subgraph Row1[" "]
        MP["Managed Policy<br/>The org-level file your platform team controls. You can't exclude it."]
        U["User<br/>Your personal preferences across every project on your machine."]
    end
    subgraph Row2[" "]
        P["Project<br/>Shared with your team."]
        L["Local<br/>Ignored by git. Your personal notes for this repository only."]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class MP,U,L dim
```
*(diagram: "Project" highlighted, the other three tiles faded)*

<!-- diagram from video at 00:42 -->
```mermaid
flowchart TD
    subgraph Row1[" "]
        MP["Managed Policy<br/>The org-level file your platform team controls. You can't exclude it."]
        U["User<br/>Your personal preferences across every project on your machine."]
    end
    subgraph Row2[" "]
        P["Project<br/>Shared with your team."]
        L["Local<br/>Ignored by git. Your personal notes for this repository only."]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class MP,U,P dim
```
*(diagram: "Local" highlighted, the other three tiles faded)*

<!-- diagram from video at 00:44, 00:46 -->
```mermaid
flowchart TD
    subgraph Row1[" "]
        MP["Managed Policy<br/>The org-level file your platform team controls. You can't exclude it."]
        U["User<br/>Your personal preferences across every project on your machine."]
    end
    subgraph Row2[" "]
        P["Project<br/>Shared with your team."]
        L["Local<br/>Ignored by git. Your personal notes for this repository only."]
    end
```

Claude loads every memory file together. Nothing gets dropped and org policy is always in play. Local is for what's just yours in this project.

Say you're refactoring off the sprint and want Claude to hold your architectural decisions in mind. Well, that goes in local, not the shared project file. To make your CLAUDE.md files easier to maintain, use the path to file syntax to split up your instructions. Just know what they buy you though.

<!-- diagram from video at 00:58 -->
*(on screen at 00:58: "Imports organize; rules scope")*

Claude expands imported files in line at launch right alongside the file that references them.

<!-- diagram from video at 01:01 -->
*(on screen at 01:01)* split CLAUDE.md using imports (Explorer shows `.claude/conventions/{code-style.md, testing.md, workflow.md}`, `.claude/hooks`, `.claude/rules`, `settings.json`):

```
# Project conventions

Acme API — a TypeScript/Express service backing the Acme dashboard.
See @README.md for the overview and @package.json for npm scripts.

## Conventions

Split into topic files for readability — all still load at launch.

- @.claude/conventions/code-style.md
- @.claude/conventions/testing.md
- @.claude/conventions/workflow.md

## Rules

- Source lives in `src/`, tests in `src/**/*.test.ts` next to what they cover.
- Use the `@/` path alias for internal imports, never deep relative paths (`../../..`).
- Never read `process.env` outside `src/config/env.ts`; import the typed `config` object instead.
```

<!-- diagram from video at 01:07 -->
*(on screen at 01:07: VS Code with the Explorer tree and `.claude/conventions/code-style.md` open)*

```text
EXPLORER
CLAUDEMDFILE
  .claude
    conventions
      code-style.md
      testing.md
      workflow.md
    hooks
    rules
    settings.json
  CLAUDE.md
  package.json
  README.md

.claude > conventions > code-style.md > # Code style
1   # Code style
2
3   - Use named exports, not default exports.
4   - Prefer `const` over `let`; never use `var`.
5   - TypeScript `strict` is on — do not add `any` or `@ts-ignore` to silence errors; fix the type.
6   - Name files in `kebab-case.ts`; name types and classes in `PascalCase`.
7   - Use `async`/`await`, not raw `.then()` chains.
8   - Format with Prettier and lint with ESLint — run `npm run lint` before pushing. Do not hand-format.
9   - Keep functions small and single-purpose; extract a helper before a function passes ~40 lines.
10
```

Imports help you organize a large CLAUDE.md file, but everything still loads up front and they don't reduce context.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: the same window with `.claude/conventions/testing.md` open)*

```text
.claude > conventions > testing.md > # Testing
1   # Testing
2
3   - Test runner is Vitest. Co-locate tests as `src/**/*.test.ts` beside the code they cover.
4   - Every new API handler ships with at least one happy-path and one error-path test.
5   - Test behavior through the public interface, not private internals.
6   - Use `supertest` against the Express app for handler-level integration tests.
7   - Mock external services (Stripe, S3, email) at the module boundary — never hit the network in tests.
8   - Keep tests deterministic: no real timers, no `Math.random()` without a seed, no reliance on test order.
9   - Run the full suite with `npm test`; it must pass before committing.
10
```

<!-- visual at 01:17 skipped: section title card "Make the surviving lines land" -->

So we can make our CLAUDE.md file much shorter.

<!-- diagram from video at 01:19 -->
*(on screen at 01:19: the anti-example file again, scrolling down, lines 128–144)*

```text
128
129  ## Testing
130
131  - Write tests for everything.
132  - Aim for high coverage.
133  - Tests should be meaningful, not just for coverage numbers.
134  - Use vitest.
135  - Mock external services.
136  - Don't test implementation details.
137  - Make sure tests pass before you commit (SEE HARD RULES ABOVE).
138
139  ## A few personal preferences (mine)
140
141  - I prefer you explain what you're going to do before doing it.
142  - I like small, incremental commits.
143  - Please ask me before installing any new dependency.
144  - I don't like when you leave TODO comments, just do the thing.
```

Whether Claude obeys it comes down to phrasing and most rules fail because they're pretty vague.

First, be specific and checkable. Don't put things like follow best practices.

<!-- diagram from video at 01:31 -->
*(on screen at 01:31: tail of the same anti-example file again, less zoomed; lines cut off at the right edge end in "…")*

```text
145  - When you finish, give me a summary of what you changed.
146  - Ping me if you're unsure rather than guessing.
147
148  ## Final reminders
149
150  **REMEMBER: Follow best practices, write clean code, handle errors, don't push to main…
     tests, and think step by step. YOU MUST take all of this seriously. This is VERY IMPOR…
151
```

Do you even know what that means? Well, don't expect Claude to magically.

Put new API routes in source API handlers. One per file. Well, that's explicit. So put that instead.

Name the replacement.

<!-- diagram from video at 01:50 -->
*(on screen at 01:50: the vague "## Conventions" list in the same file, lines 66–80)*

```text
66
67  ## Conventions
68
69  - Don't use default exports.
70  - Don't use `any`.
71  - Don't use classes for React components.
72  - Don't put business logic in components.
73  - Don't use `==`, use `===`.
74  - Handle errors properly and don't swallow exceptions.
75  - Write meaningful commit messages.
76  - Keep functions small.
77  - Follow the single responsibility principle.
78  - Make sure the code is DRY.
79
80  ## Data fetching
```

Don't use default exports. Leaves the alternative open. Use name exports, not default exports.

Closes that potential misinterpretation. And then realize that emphasis is a budget.

<!-- diagram from video at 01:53 -->
*(on screen at 01:53: the anti-example file, window title "CLAUDE.md (bad example).md — lcut", scrolling from its top; sticky headings (lines 1 and 3) above lines 10–27)*

```text
1   # CLAUDE.md
3   ## 👋 Read this first
10
11  ## Getting started / setup
12
13  To run the project locally:
14
15  1. Clone the repo
16  2. Run `npm install` at the root
17  3. Copy `.env.example` to `.env`
18  4. Run `npm run db:migrate` to set up the database
19  5. Run `npm run dev` to start both the web and api servers
20  6. Run `npm test` to run the tests
21  7. Run `npm run build` to build for production
22  8. Run `npm run lint` to lint
23  9. Run `npm run typecheck` to typecheck
24
25  The npm scripts are:
26  - `npm run dev` — starts everything in watch mode
27  - `npm run build` — builds web + api
```

Important and you must raises a rule priority, but only relative to everything quieter around it.

<!-- diagram from video at 01:57 -->
*(on screen at 01:57: the scroll stops on the hard rules, the lines shown at 00:07; the four credential values are redacted here)*

```text
1   # CLAUDE.md
34  ## Environment / credentials
38  ```
39  DATABASE_URL=postgres://admin:[redacted]@db.tasker-internal.com:5432/tasker
40  STRIPE_SECRET_KEY=[redacted]
41  STAGING_DB_PASSWORD=[redacted]
42  JWT_SIGNING_SECRET=[redacted]
43  ```
44
45  ## 🚨 HARD RULES — DO NOT BREAK THESE 🚨
46
47  - **YOU MUST NEVER push directly to `main`.** ALWAYS open a PR.
48  - **IMPORTANT: NEVER run migrations against the production database.**
49  - **YOU MUST NOT delete the production database. EVER.**
50  - **IMPORTANT: Do not force-push.**
51  - **YOU MUST always run the tests before committing. This is CRITICAL.**
52  - **IMPORTANT: Never commit secrets to the repo.** (see the keys above)
53
54  ## Code style
55
```

Spend them on the two or three rules that hurt when broken.

<!-- diagram from video at 02:01 -->
*(on screen at 02:01: the rendered preview of the well-kept CLAUDE.md again, scrolled further down)*

```text
Preview CLAUDE.md

src/cli.tsx wires everything and mounts the Ink app. Under src/, by concern:

• agent/ — Claude Agent SDK session (session.ts pump/resume, permissions.ts gate, systemPrompt.ts)
• tools/ — in-process MCP tools, surfaced to the agent as mcp__lcut__<tool>
• timeline/ — the timeline model and cut analysis
• intel/ — content intelligence: classify / align / score / silence / fillers (pure, well-tested)
• media/ — ffmpeg, Deepgram, TwelveLabs, FCPXML export
• project/ — persisted project state (zod schema, store, checkpoints)
• ui/, jobs/, app/ — TUI components, background jobs, and glue (env, slash commands, contracts)

Every module opens with a doc-comment explaining its intent and gotchas. Read it before editing a file — the non-obvious wiring (SDK resume, the permission gate,
ffmpeg overlay deadlocks) is documented there, not here.

Invariants (enforced in code — don't weaken)

Breaking one of these is a real bug, not a style nit:

• The plan-approval gate. agent/permissions.ts denies mutating tools until the plan is approved, and fails closed — an unrecognized mcp__lcut__ tool is
  denied until you classify it there. Never add mcp__lcut__* to the SDK allowedTools: allow-rules bypass the gate.
• The concealment invariant. Every A-roll→A-roll junction must be concealed (B-roll, punch-in, transition, or acknowledged override) or it exports as a flagged
  jump cut. Derived in timeline/analyze.ts, never stored.
• Tool handlers never throw — a throw kills the whole agent session. Catch and return an error digest instead.

Conventions

• Ticks vs seconds. Timeline state is integer ticks at 120,000/sec (timeline/time.ts); tool I/O, ffmpeg, and FCPXML use seconds/rationals. Convert at that
  boundary and never leak ticks across it. The timeline has two tracks: V1 (gapless A-roll spine) and V2 (overlay B-roll).
• Tests are colocated *.test.ts; media tests are *.e2e.test.ts.
• TypeScript is strict with noUncheckedIndexedAccess — narrow possibly-undefined index access instead of asserting it away.

Secrets

API keys load via app/env.ts from <projectDir>/.env then ~/.env (process.env wins). Keys: ANTHROPIC_API_KEY (or Claude Code auth),
DEEPGRAM_API_KEY, TWELVELABS_API_KEY. Log key names only, never values.
```

The file also stays under revision. When Claude does the wrong thing, well, treat that as a bug report against your CLAUDE.md file. Tell it, add that to the CLAUDE.md file and it'll write that rule for you.

<!-- diagram from video at 02:11 -->
*(on screen at 02:11: the bottom of a Claude Code terminal, zoomed in, while a message is being typed; lines cut off at the right edge end in "…")*

```text
  - src/actions/persons.ts — CRUD for…
  - src/actions/entries.ts — CRUD for…

❯ Ok, put in the CLAUDE.md file to
⏵⏵ accept edits on (shift+tab to cyc…
```

<!-- diagram from video at 02:14 -->
*(on screen at 02:14: another terminal, the audit prompt from 00:09 being typed)*

```text
❯ Audit src/timeline/ against our project conventions in CLAUDE.md — flag a
⏵⏵ accept edits on (shift+tab to cycle)
```

Treat your CLAUDE.md file like production code.

<!-- diagram from video at 02:17 -->
*(on screen at 02:17: the rendered preview once more, from its top; lines cut off at the right edge end in "…")*

```text
Preview CLAUDE.md

lcut is a terminal AI video editor: an Ink/React TUI where a Claude Agent SDK agent transcribes and visually indexes footage, cuts a…
ffmpeg.

Commands

npm run dev -- <project-dir>   # run from source (tsx)
npm run dev -- --smoke         # render the UI once and exit - no agent, no API keys (CI-safe)
npm test                       # vitest; single file: npx vitest run src/timeline/analyze.test.ts
npm run typecheck              # tsc --noEmit
npm run build                  # tsup -> dist/cli.js

typecheck + test are the only checks — there is no linter or formatter. The app needs a real TTY, so you can't drive the full agent l…
the *.e2e.test.ts files (which exercise ffmpeg/media directly). scripts/*-gate.ts are manual gates that hit real APIs.

Where things live

src/cli.tsx wires everything and mounts the Ink app. Under src/, by concern:

• agent/ — Claude Agent SDK session (session.ts pump/resume, permissions.ts gate, systemPrompt.ts)
• tools/ — in-process MCP tools, surfaced to the agent as mcp__lcut__<tool>
• timeline/ — the timeline model and cut analysis
• intel/ — content intelligence: classify / align / score / silence / fillers (pure, well-tested)
• media/ — ffmpeg, Deepgram, TwelveLabs, FCPXML export
```

If you can't justify a line, well, delete it.

<!-- diagram from video at 02:22 -->
*(on screen at 02:22: the terminal from 00:31 at an earlier moment, while the push is being checked; lines cut off at the right edge end in "…"; "Reading 1 file…" and "Sprouting…" are spelled that way on screen)*

```text
      88 +  (`analyzeCuts`) and checks structural invariants like gapless V1, frame
      89 +  snapping, and transition handles (`validateProject`).
      90 +
      91   ## Troubleshooting
      92
      93   - **Renders hang at the overlay pass** — ffmpeg 7.0.x has a threaded-

● Now committing and pushing.

  Committed 8a3d18e, ran 1 shell command

● A hook is blocking pushes to main with the message: "never push to main." The commit is done locally…
  policy.

● Reading 1 file…
  └ $ cat /tmp/demo-hook-push/.claude/settings.json 2>/dev/null; echo "---local---"; cat /tmp/demo-ho…
    2>/dev/null

✽ Sprouting… (45s · ↑ 1.6k tokens)

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Move enforcement to hooks, organize with imports, and scope path specific conventions into your rules so that they load only when they apply.

<!-- diagram from video at 02:26 -->
*(on screen at 02:26: Claude Code terminal, window title "claude — ~/project"; the prompt has just been sent)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-lcut

❯ I'm about to refactor src/timeline/ops.ts. Before I start: what conventions are you already following in this repo, and where does each one come
  from — shared team rules, my CLAUDE.local.md notes, or my global ~/.claude preferences?

✻ Cultivating… (3s · thinking with high effort)
                                              You're now using usage credits · Your session limit resets 11pm (UTC)

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

The leaner the file, the more of it Claude follows.

<!-- diagram from video at 02:34 -->
*(on screen at 02:34: the same terminal with Claude's answer, still streaming when the video fades to the end card)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-lcut

❯ I'm about to refactor src/timeline/ops.ts. Before I start: what conventions are you already following in this repo, and where does each one come
  from — shared team rules, my CLAUDE.local.md notes, or my global ~/.claude preferences?

  Read 1 file

● No existing memory on this project yet, so here's what's currently active from the loaded CLAUDE.md files:

  From /tmp/demo-lcut/CLAUDE.md (shared team rules, checked in):
  - Timeline edits must go through src/timeline/ops.ts — since that's the exact file you're refactoring, this is the one to be most careful about:
  other code presumably depends on that being the single entry point for timeline mutations, so keep the public surface stable (or update call
  sites) as you refactor.
  - Run tests with npx vitest run.

  From /tmp/demo-lcut/.claude/CLAUDE.md (also checked-in, an alternate project location for the same repo's rules):
  - Never ship an unconcealed jump cut. This reads like a content/product rule rather than a code style rule, but if ops.ts has logic related to
  cut concealment/detection, keep it intact.

  From /tmp/demo-lcut/CLAUDE.local.md (your personal notes, gitignored, not shared with the team):
  - Scratch renders live in ~/lcut-scratch — just a local path convention, not something that affects the refactor itself.

  From ~/.claude/CLAUDE.md (your global preferences across all projects):

                                                                                                              Now using usage credits
❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

<!-- visual at 02:39 skipped: end card "claude.com/courses" -->

### First, ask if CLAUDE.md is even the right tool

Before you write a rule, ask whether it belongs in CLAUDE.md at all. Some rules are guidance, and some rules are hard lines that must never be crossed. Those are two different jobs.

Take a rule like "never push to main." If you put that in CLAUDE.md, you're hoping Claude reads it and respects it. Most of the time it will. But "most of the time" isn't good enough for something that dangerous. A hard rule like that belongs in a pre-tool-use hook instead.

The difference matters. A hook is code that runs before Claude takes an action, and it can actually block the action. So even if Claude does try to push to main, the hook stops it. That's real enforcement, not a polite request. Move your hard rules to hooks and let CLAUDE.md handle the softer conventions.

### The four locations

CLAUDE.md isn't just one file sitting in your project. There are four places it can live, and Claude loads all of them together at launch. Nothing gets dropped, and they stack.

Here's what each one is for:

- **Managed policy** — the org-level file your platform team controls. You can't exclude this file on its own. But a session skips it if CLAUDE.md loading is off, as it is with `--bare`. So enforce hard org rules with a deny rule or hook in [managed settings](https://code.claude.com/docs/en/managed-settings) instead.
- **User** — your personal preferences that follow you across every project on your machine, in `~/.claude/CLAUDE.md`.
- **Project** — the `CLAUDE.md` file shared with your team, checked into the repo.
- **Local** — your personal notes for this one repository only, in `CLAUDE.local.md`. Add it to `.gitignore` so it isn't committed.

That last one, local, is easy to overlook but really handy. Say you're refactoring off in your own branch and you want Claude to hold some architectural decisions in mind while you work. That doesn't belong in the shared project file where it'd affect your whole team. It goes in local, where it's just yours for this repo.

### Split up a big file with imports

When your project file starts getting long, you can break it into pieces using the path-to-file import syntax. Instead of one wall of text, you point to other files:

```
@.claude/conventions/code-style.md
@.claude/conventions/testing.md
@.claude/conventions/workflow.md
```

This is great for organizing. But know exactly what it buys you, because it's easy to get the wrong idea. When Claude launches, it loads those imported files along with your CLAUDE.md. So imports help you keep things tidy, but everything still loads up front. They do not reduce the amount of context Claude has to read. Use imports to organize, not to shrink the load.

### Phrasing is what makes rules stick

Once you've decided a rule belongs in CLAUDE.md, whether Claude actually obeys it comes down to how you phrase it. Most rules fail because they're vague. Here's how to fix that.

#### Be specific and checkable

Don't write "follow best practices." Do you even know exactly what that means? If you can't check whether it was followed, neither can Claude. Compare these two:

- Vague: *"Follow best practices for API routes."*
- Specific: *"Put new API routes in `src/api/handlers`, one per file."*

The second one is explicit. You can look at the result and immediately tell if it was done right. That's the bar every rule should clear.

#### Name the replacement, don't just ban something

When you tell Claude not to do something, say what to do instead. Otherwise you've left the door open.

- Leaves it open: *"Don't use default exports."* Okay, but then what?
- Closes it: *"Use named exports, not default exports."*

The second version names the replacement, so there's nothing left to misinterpret.

#### Word it plainly instead of shouting

Words like "IMPORTANT" and "YOU MUST" rarely rescue a rule Claude keeps missing. Current models follow a plainly worded line, and piling on emphasis mostly makes Claude over-apply the rule. If a rule can't bend, make it a hook. If it's getting lost, make the file shorter.

### Keep the file under revision

Your CLAUDE.md file is never finished. Treat it like living code that keeps getting edited.

When Claude does the wrong thing, don't just sigh and fix it by hand. Treat it as a bug report against your CLAUDE.md file. You can even tell Claude directly: "add that to the CLAUDE.md file," and it'll write the rule for you. That way the file gets better every time something goes wrong.

### The bottom line

Treat your CLAUDE.md like production code. If you can't justify a line, delete it. To keep the file lean and followable:

1. Move hard rules to hooks, where they're actually enforced.
2. Organize long files with imports (just remember they don't reduce context).
3. Make every rule specific and checkable, and name the replacement.
4. Word rules plainly instead of adding emphasis.
5. Keep revising the file whenever Claude gets something wrong.

The whole idea is simple. The leaner the file, the more of it Claude follows.
