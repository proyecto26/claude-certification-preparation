# Using subagents effectively

> Source: https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively · 10 min

### Video: Using subagents effectively

<!-- visual at 00:00 skipped: title card "Claude Code Subagents" -->

<!-- diagram from video at 00:10 -->
*(on screen at 00:10: VS Code, the Claude Code panel zoomed in)*

```text
> Use the @agent-code-quality-reviewer to review my code

● I'll invoke the code-quality-reviewer agent to review your code changes.

● code-quality-reviewer(Code quality review)
  ⎿  Done (7 tool uses · 24.6k tokens · 1m 55s)

✻ Ideating… (esc to interrupt · 1m 57s · ↓ 948 tokens)
```

Simply put, the difference comes down to whether the intermediate work matters to your main thread.

<!-- diagram from video at 00:16 -->
```mermaid
flowchart LR
  M["(large mascot)"] ~~~ T1["(short trace of grey lines)"]
  S["(small mascot)"] ~~~ T2["(longer trace of grey lines)"]
```

When exploration is separate from execution, subagents shine. When each step depends on what the previous step discovered, well, information gets lost in the handoff process.

<!-- diagram from video at 00:27 (later state: the first pair faded on the left, a second pair on the right; in each, the large mascot with its trace is above the small mascot with its trace. The two unnamed groups only keep that arrangement; no frames or lines on screen) -->
```mermaid
flowchart LR
  subgraph A[" "]
    direction LR
    M0["(large mascot, faded)"] ~~~ T0["(short trace of grey lines, faded)"]
    S0["(small mascot, faded)"] ~~~ T3["(longer trace of grey lines, faded)"]
  end
  subgraph B[" "]
    direction LR
    M["(large mascot)"] ~~~ T1["(long block of grey lines)"]
    S["(small mascot)"] ~~~ T2["(short trace of grey lines)"]
  end
  A ~~~ B
```

<!-- visual at 00:30 skipped: section card "Pattern 1: Research and investigation" -->

Subagents excel at research tasks where you just need an answer, not the journey. Consider investigating how authentication works in an unfamiliar codebase. Well, the main thread might need to know where is the JWT validated, but doesn't need to see every file that was searched.

<!-- diagram from video at 00:49 -->
*(on screen at 00:49: VS Code, app/schemas.py open; the Explore subagent running in the Claude Code panel)*

```text
> Can you use the explorer subagent to find where a JWT is validated?

● Explore(Find JWT validation code)
  ⎿  Read 75 lines
     Read 112 lines
     Read(app\schemas.py)
     +7 more tool uses (ctrl+o to expand)
     ctrl+b to run in background

* Finagling… (esc to interrupt · thought for 1s)
  ⎿  Tip: Use alt+v to paste images from your clipboard
```

A research subagent can read dozens of files, trace through function calls, and explore different code paths. All that exploration stays in the subagent's context. Your main thread receives "JWT validation happens in middleware/auth.js at line 42, called from the Express router and routes/api.js," or something like that.

<!-- diagram from video at 01:03 -->
*(on screen at 01:03: the same panel with the subagent's answer)*

```text
> Can you use the explorer subagent to find where a JWT is validated?

● Explore(Find JWT validation code)
  ⎿  Done (7 tool uses · 20.2k tokens · 28s)

● JWT validation happens in app/auth.py:45-66 in the get_current_user() function
  .

  Key validation steps:

  1. Line 55 - Token decoding with signature verification:
  payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
  2. Lines 56-59 - Extracts and validates the username from the "sub" claim
  3. Lines 60-61 - Catches JWTError for invalid/expired/malformed tokens
  4. Lines 63-66 - Verifies the user exists in the database

  There's also a secondary validation layer in get_current_active_user() at app/
  auth.py:69-74 that checks if the user account is active.
```

<!-- visual at 01:14 skipped: section card "Pattern 2: Tasks needing custom instructions" -->

Code reviews work more effectively when the code is presented as being authored by someone else. If you build a feature over many turns with your main thread, asking the main thread to then review it often doesn't give the best feedback.

<!-- diagram from video at 01:27 -->
*(on screen at 01:27: the Claude Code panel zoomed in, the same conversation asked to review its own code, top cut off)*

```text
d design with:
    - Our Story section explaining why TaskFlow was built
    - Tech Stack section showcasing the technologies (FastAPI, JWT, SQLAlchemy,
Stripe, etc.)
    - Core Values section highlighting simplicity, DX, and reliability
    - Call-to-action section

  Modified:
  - app/main.py:50-54 - Added /about route to serve the about page
  - app/static/index.html:27 - Added #about link to navigation
  - app/static/index.html:331 - Updated footer to link to about page

  You can view the about page at http://localhost:8000/about when the server is
running.

> Ok, can you now review this code you just wrote?

* Ruminating… (esc to interrupt)
  ⎿  Tip: Use git worktrees to run multiple Claude sessions in parallel.
```

Claude was involved in creating it, so it has trouble seeing it with fresh eyes. A reviewer subagent sees the changes in a separate context.

<!-- diagram from video at 01:37 -->
*(on screen at 01:37: VS Code, app/routers/auth.py open, the reviewer subagent running)*

```text
> Use the @agent-code-quality-reviewer to review my code

● I'll invoke the code-quality-reviewer agent to review your code changes.

● code-quality-reviewer(Code quality review)
  ⎿  Read(app\auth.py)
     Read 75 lines
     Waiting…t -d "C:\Users\[user]\fastapi-project\app\static" && echo "Directory
     +9 more tool uses (ctrl+o to expand)
     ctrl+b to run in background

* Enchanting… (esc to interrupt · thought for 2s)
```

It runs git diff, reads the modified files, and applies its specialized review criteria without the history of how the code was written. And this separation also lets you encode project-specific review standards in the subagent system prompt, ensuring consistent review criteria across the team.

<!-- diagram from video at 01:56 -->
*(on screen at 01:56: zoom on the reviewer's system prompt, lines 50–58)*

```markdown
- Missing test coverage or testability concerns

**Decision Framework**
- Prioritize security issues above all else
- Consider project context and established patterns when evaluating adherence
- Be constructive and specific—point to exact line numbers or code snippets when identifying issues
- Distinguish between blocking issues (must fix) and nice-to-have improvements (should fix)
- If context is unclear, ask clarifying questions before proceeding with the review
```

<!-- visual at 01:58 skipped: section card "Pattern 3: Code review" -->

Claude Code's default system prompt emphasizes concise, code-focused responses. And this works great for coding, but not for everything. So run a copywriting subagent with instructions about tone, audience, and style.

<!-- diagram from video at 02:09 -->
*(on screen at 02:09: /agents wizard, the description typed for a copywriting subagent)*

```text
> /agents

 Create new agent
 Describe what this agent should do and when it should be used (be
 comprehensive for best results)

 Help me write better marketing text for the frontend and landing pages of my
 application. Use an upbeat and confident tone. make everything simple to
 understand but don't pretend the user isn't aware of what the items are.

 Enter to submit · Esc to go back
```

This will produce better marketing text than the main thread would. Claude Code's default prompt tends towards concise, technical writing, which really isn't what you want for a landing page or email campaign, unless you want to put your customers to sleep.

<!-- diagram from video at 02:30 -->
*(on screen at 02:30: the panel runs the new subagent)*

```text
> Use the marketing-copy-writer agent to change the copy on my landing page
at /app/static

  marketing-copy-writer(Rewrite landing page copy)
  ⎿  > Review and rewrite the marketing copy for the TaskFlow landing page

✻ Tinkering… (esc to interrupt · thinking)
```

A copywriting subagent can have completely different instructions about voice and structure.

<!-- diagram from video at 02:31 -->
*(on screen at 02:31: the demo landing page before the rewrite, with a note next to a mascot at the bottom)*

```text
// production_ready_api
Build apps that
actually ship.
A battle-tested task management API with authentication,
payments, and everything you need to stop reinventing the
wheel.
[async () => getDocs()]  [explore.features()]

If you're using Windows, this is in C:/Users/<your-user>/.claude
```

<!-- diagram from video at 02:36 -->
*(on screen at 02:36: the landing page after the rewrite)*

```text
// skip_the_boilerplate
Task management
infrastructure
that just works.
Auth, payments, and CRUD operations ready in 3 API calls. Stop
spending weeks on infrastructure. Start building features your
users actually want.
[async () => getDocs()]  [explore.features()]
REST  JWT  Stripe  FastAPI
```

A styling subagent that @mentions your design system files will apply consistent CSS patterns.

<!-- diagram from video at 02:44 -->
*(on screen at 02:44: VS Code, the CSS style guide reviewer's system prompt, lines 31–43, right edge cut off)*

```markdown
## Review Process

### Step 1: Gather Context
- Request the relevant style guide if not provided
- Identify the scope of CSS being reviewed (component, pag…
global styles)
- Understand the intended visual outcome
- The style guide is located in the root of the project under "style-guide.md"

### Step 2: Systematic Analysis
For each CSS file or block, evaluate:
- **Naming**: Do class names follow the established convention?
- **Variables**: Are design tokens used instead of hardcod…
values?
- **Structure**: Is the CSS organized logically?
```

When the subagent runs, those files load into the context automatically, so it knows your color variables, spacing conventions, and component patterns before it even starts writing any CSS.

<!-- diagram from video at 02:48 -->
*(on screen at 02:48: style-guide.md, lines 12–24)*

```markdown
- **Cyan & Orange**: Electric cyan for primary actions, vibrant orange for accents
- **Monospace everywhere**: JetBrains Mono for headings, labels, and code
- **Subtle depth**: Noise textures, grid backgrounds, and glow effects

---

## 2. Design Tokens

### Colors

#### Background Colors
| Token | Value | Usage |
|-------|-------|-------|
```

<!-- diagram from video at 02:53 -->
*(on screen at 02:53: style-guide.md scrolled to the color tokens, lines 36–44, right edge cut off)*

```markdown
| `--fg-tertiary` | `rgba(250, 250, 250, 0.5)` | Muted tex… secondary info |
| `--fg-quaternary` | `rgba(250, 250, 250, 0.3)` | Labels, hints, comments |
| `--fg-muted` | `rgba(250, 250, 250, 0.15)` | Disabled states |

#### Accent Colors
| Token | Value | Usage |
|-------|-------|-------|
| `--accent-primary` | `#06b6d4` | Primary CTAs, links, focus states |
| `--accent-primary-hover` | `#0891b2` | Primary hover states |
```

<!-- visual at 02:55 skipped: section card "When subagents struggle: Expert claims" -->

Subagents that claim expertise rarely help. Prompts like "you are a Python expert" or "you are a Kubernetes specialist" add no value because Claude already has that knowledge.

<!-- diagram from video at 03:03 -->
*(on screen at 03:03: VS Code, python-expert.md, lines 1–5, right edge cut off)*

```markdown
---
name: python-expert
description: Master advanced Python feature… performance, and ensure code quality. Exper… idiomatic Python and comprehensive testing.…
model: claude-sonnet-4-20250514
---
```

<!-- diagram from video at 03:04 -->
*(on screen at 03:04: the same file scrolled to its output section)*

```markdown
- Ensure backward compatibility with previous versions

## Output

- Clean, modular Python code following best practices
- Documentation including docstrings and usage examples
- Full test suite with pytest and coverage reports
- Performance benchmark results for critical code paths
- Refactoring suggestions to improve existing codebase
```

The overhead of launching a subagent, losing visibility into its work, and compressing its findings into a summary only makes sense when the subagent does something that the main thread can't—like applying a custom system prompt or keeping exploratory work isolated.

<!-- diagram from video at 03:09 (a large mascot alone; then one small mascot appears below it, gets a speech bubble and a block of grey lines is written to its right; the unnamed group only keeps the small mascot and the lines side by side under the large mascot) -->
```mermaid
flowchart TB
  M["(large mascot)"]
  subgraph R[" "]
    direction LR
    S["(small mascot with a speech bubble)"] ~~~ L["(block of grey lines)"]
  end
  M ~~~ R
```

<!-- diagram from video at 03:14 (the grey lines fade out and a document icon appears in their place; the speech bubble then disappears and the animation ends with the one small mascot next to the document icon; same arrangement, large mascot above, document to the right of the small mascot) -->
```mermaid
flowchart TB
  M["(large mascot)"]
  subgraph R[" "]
    direction LR
    S["(small mascot with a speech bubble)"] ~~~ D["(document icon)"]
  end
  M ~~~ R
```

<!-- diagram from video at 03:22 -->
*(on screen at 03:22: VS Code, marketing-copy-writer.md, lines 8–20 of its system prompt, and the finished run in the panel)*

```markdown
connects—you understand what users actually care about and speak directly to those needs.

## Your Writing Style

**Tone**: Upbeat and confident. You write like a knowledgeable friend who's genuinely excited about what the product can do. Never salesy or pushy—just clear enthusiasm backed by real value.

**Clarity**: Every word earns its place. You avoid jargon unless it's terminology your audience already knows and expects. Complex features get simple explanations, but you never patronize—your readers are smart, they just want information fast.

**Respect for the reader**: You assume users understand the domain. For a task management API, you don't explain what an API is. For payment processing, you don't explain what payments are. You focus on what makes THIS solution better, not basic education.

## Writing Principles

1. **Lead with benefits, support with features**: "Ship faster with built-in authentication" beats "Includes JWT authentication system"
```

```text
> Use the marketing-copy-writer agent to change the copy on my landing page
at /app/static

● marketing-copy-writer(Rewrite landing page copy)
  ⎿  Done (7 tool uses · 30.2k tokens · 2m 0s)

* Manifesting… (esc to interrupt · 2m 2s · ↓ 853 tokens)
```

<!-- diagram from video at 03:24 -->
*(on screen at 03:24: the panel zoomed in on the Explore run, cut off at the right)*

```text
> Can you use the explorer subagent to find where a JWT is validated?

● Explore(Find JWT validation code)
  ⎿  > Find where JWT tokens are validated in this FastAPI codebase. Look for

· Finagling… (esc to interrupt · thought for 1s)
  ⎿  Tip: Use alt+v to paste images from your clipboard
```

<!-- visual at 03:26 skipped: section card "When subagents struggle: Multi-step pipelines" -->

Sequential subagent pipelines create problems. Consider a three-agent flow: one to reproduce a bug, one to debug it, and one to fix it.

<!-- diagram from video at 03:33 (three plain mascots in a row turn, one after another, into these three) -->
```mermaid
flowchart LR
  A["(mascot with a hat and a magnifying glass)"] ~~~ B["(mascot with a red alert)"] ~~~ C["(mascot holding a tool)"]
```

Pipelines work when tasks are truly independent.

<!-- diagram from video at 03:38 (a short block of grey lines, the output, appears under each of the three mascots) -->
```mermaid
flowchart TB
  A["(mascot with a hat and a magnifying glass)"] ~~~ LA["(grey lines: output)"]
  B["(mascot with a red alert)"] ~~~ LB["(grey lines: output)"]
  C["(mascot holding a tool)"] ~~~ LC["(grey lines: output)"]
```

They fail when each step depends on discoveries from the previous step.

<!-- diagram from video at 03:40 (the lines under the second and third mascot fade out; the block under the first grows long) -->
```mermaid
flowchart TB
  A["(mascot with a hat and a magnifying glass)"] ~~~ LA["(long block of grey lines: output)"]
  B["(mascot with a red alert)"]
  C["(mascot holding a tool)"]
```

<!-- diagram from video at 03:42 (the first block disappears; the second and third mascot turn back into plain mascots and a long block of grey lines appears under the second) -->
```mermaid
flowchart TB
  A["(mascot with a hat and a magnifying glass)"]
  B["(plain mascot)"] ~~~ LB["(long block of grey lines: output)"]
  C["(plain mascot)"]
```

<!-- diagram from video at 03:44 (the second block disappears and a block of grey lines appears under the third mascot as the scene fades out) -->
```mermaid
flowchart TB
  A["(mascot with a hat and a magnifying glass)"]
  B["(plain mascot)"]
  C["(plain mascot)"] ~~~ LC["(grey lines: output)"]
```

<!-- visual at 03:45 skipped: section card "When subagents struggle: Test runners" -->

Test-runner subagents tend to hide information you need. When tests fail, you want the full output to diagnose issues. A subagent that returns "tests failed" forces you to create additional debug scripts to get details that would have been visible in direct output.

<!-- diagram from video at 03:54 -->
*(on screen at 03:54: terminal, a test-runner subagent's result, first line cut off at the right)*

```text
> Can you use the @agent-endpoint-test-runner to test…
and using the .venv in the root directory?

● endpoint-test-runner(Run pytest via venv)
  ⎿  Done (2 tool uses · 17.4k tokens · 38s)

● Test Results:
  - Passed: 28
  - Failed: 101

> why are 101 tests failing
```

Testing has shown that the test-runner pattern performed worst among all configurations.

Across the series, we covered how subagents work as isolated threads that return summaries, how to create them with the /agents command, and how to design them with structured outputs and specific descriptions.

<!-- visual at 04:08 skipped: live product UI already reproduced (recap montage: the /agents wizard prompt and "Generating agent from description..." shown in lesson 2) -->

<!-- diagram from video at 04:11 -->
*(on screen at 04:11: recap montage, the Claude Code panel zoomed in on the code-reviewer run, right edge cut off; the tool line first reads Read(app/main.py))*

```text
Claude Code v2.0.59
Haiku 4.5 · Claude Max
~/fastapi-project

> Use the code-reviewer subagent to review my recent changes.

● I'll use the code-quality-reviewer agent to examine your re…

  code-quality-reviewer(Review recent code changes for quality…
  ⎿  Read(app/routers/tasks.py)
     Read 183 lines
     +5 more tool uses (ctrl+o to expand)

✻ Bootstrapping… (esc to interrupt)
```

<!-- diagram from video at 04:16 -->
*(on screen at 04:16: recap montage, the Claude Code panel zoomed in on a review report, lines wrapped as on screen)*

```text
Status: Requires Changes Before Production

Critical Issues (4)

  1. Missing database error handling - No try/catch with rollback around db.comm
it() calls
  2. No token invalidation after password change - Old JWT tokens remain valid a
fter password changes
  3. No rate limiting on password change - Vulnerable to brute force attacks
  4. Missing error handling for static files - landing_page() will crash if inde
x.html is missing

Major Issues (3)

  - Weak password policy - Only requires 6 characters minimum
  - No email change notification - Account takeover risk
  - Avatar URL not validated - Potential SSRF/XSS risk
```

<!-- diagram from video at 04:18 -->
*(on screen at 04:18: recap montage, /agents typed in the Claude Code panel, then the Agents panel; the list is cut off at the bottom of the frame)*

```text
> /agents

· Perusing… (esc to interrupt)

>
  /agents      Manage agent configurations
```

```text
> /agents

 Agents
 15 agents

 ❯ Create new agent

   User agents (C:\Users\[user]\.claude\agents)
   test-automator · sonnet
   frontend-developer · sonnet
   senior-code-reviewer · sonnet
   python-expert · sonnet
```

<!-- visual at 04:21 skipped: live editor already reproduced (recap montage: item 7 "Obstacles Encountered" being typed, shown in lesson 3; the Decision Framework lines shown at 01:56) -->

Use them for research, reviews, and tasks needing custom system prompts. But avoid them for expert claims, multi-step pipelines, and test runners.

<!-- visual at 04:29 skipped: live editor already reproduced (recap montage: python-expert.md lines 1–5, shown at 03:03) -->

The key question: does the intermediate work matter? If not, then delegate it.

<!-- visual at 04:39 skipped: end card "claude.com/resources/courses" -->

**Summary:** You know how to create subagents and design them well. Now the question is: when do they actually help, and when do they get in the way? The difference comes down to one thing -- whether the intermediate work matters to your main thread.

### When subagents shine

Subagents work best when the exploration is separate from the execution. If each step in a task depends on what the previous step discovered, you want that work in your main thread. But if you just need an answer and don't care about the journey, delegate it.

Subagents excel at tasks where:

- You need a result, not a play-by-play of how it was found
- The exploratory work would clutter your main thread's context
- The task benefits from a fresh perspective or a custom system prompt

### Research tasks

Research is the classic subagent use case. Consider investigating how authentication works in an unfamiliar codebase. Your main thread needs to know *where* the JWT is validated, but it doesn't need to see every file that was searched along the way.

A research subagent can read dozens of files, trace through function calls, and explore different code paths. All that exploration stays in the subagent's context. Your main thread receives a clean summary like:

```
JWT validation happens in middleware/auth.js line 42,
called from the Express router in route/api.js
```



The subagent did the heavy lifting. Your main thread gets exactly what it needs to move forward.

### Code Reviews

Claude reviews code more effectively when the code is presented as being authored by someone else. If you built a feature over many turns with your main thread, asking that same thread to review it often produces weak feedback. Claude was involved in creating it, so it has trouble seeing it with fresh eyes.

A reviewer subagent sees the changes in a separate context. It runs `git diff`, reads the modified files, and applies its specialized review criteria without the history of how the code was written. This separation also lets you encode project-specific review standards in the subagent's system prompt, ensuring consistent review criteria across the team.

### Custom System Prompts

Claude Code's default system prompt emphasizes concise, code-focused responses. That works great for coding, but not for everything.

Here are two cases where a custom system prompt makes the subagent genuinely better than the main thread:

- **Copywriting subagent** -- Give it instructions about tone, audience, and style. Claude Code's default prompt tends toward concise technical writing, which really isn't what you want for a landing page or email campaign. A copywriting subagent can have completely different instructions about voice and structure.
- **Styling subagent** -- Tell it in its system prompt to read your design system files first, so it knows your color variables, spacing conventions, and component patterns before it starts writing any CSS.

### When Subagents Hurt

The overhead of launching a subagent -- hiding its work from the main thread and compressing its findings into a summary -- only makes sense when the subagent does something the main thread can't. There are three common anti-patterns to watch out for.

#### Expert Claims

Subagents that claim expertise rarely help. Prompts like "you are a Python expert" or "you are a Kubernetes specialist" add no value because Claude already has that knowledge. There's nothing a so-called expert subagent can do that your main thread can't do directly.

#### Sequential Pipelines

Sequential subagent pipelines create problems. Consider a three-agent flow: one to reproduce a bug, one to debug it, and one to fix it. Pipelines work when tasks are truly independent. They fail when each step depends on discoveries from the previous step -- and bug fixing almost always does. Information gets lost in the handoff between agents.

#### Test Runners

Test runner subagents tend to hide information you need. When tests fail, you want the full output to diagnose issues. A subagent that returns "tests failed" forces you to create additional debug scripts to get details that would have been visible in direct output. Testing has shown that the test runner pattern performed worst among all configurations.

### The Decision Rule

When you're deciding whether to use a subagent, ask yourself one question: **does the intermediate work matter?**

If the answer is no -- you just need the final result -- delegate it to a subagent. If the answer is yes -- you need to see and react to what's happening along the way -- keep it in your main thread.

Use subagents for:

- Research and exploration
- Code reviews
- Tasks that need a custom system prompt

Avoid subagents for:

- "Expert" personas that don't add real capability
- Multi-step pipelines where each step depends on the last
- Running tests where you need full output for debugging
