# Configuration and multi-file skills

> Source: https://academy.claude.com/courses/introduction-to-agent-skills/configuration-and-multi-file-skills · 10 min

**By the end, you'll be able to:**

- Configure advanced skill metadata fields including allowed-tools and model
- Write effective skill descriptions that reliably trigger on the right requests
- Use allowed-tools to pre-approve the tools a skill needs without limiting Claude to them
- Organize complex skills using progressive disclosure and multi-file structures

### Configuration and multi-file skills

### Video: Configuration and multi-file skills

<!-- visual at 00:00 skipped: title card "Claude Code Skills" -->

Correction: The video says allowed-tools restricts which tools Claude can use. It doesn't. The words in brackets, at 0:40, 1:20, and 3:35, correct what the video says.

A basic skill works with just a name and description, but here are some other advanced tips that can make your skills really effective in Claude Code.

<!-- visual at 00:10 skipped: section card "Additional metadata fields" -->

The agentskills.io open standard has many available fields.

<!-- diagram from video at 00:13 -->
*(on screen at 00:13: a page from the agentskills.io spec headed "With optional fields:", the YAML example above the table, then the first rows of the field table)*

```yaml
---
name: pdf-processing
description: Extract text and tables from PDF files, fill forms, merge documents.
license: Apache-2.0
metadata:
  author: example-org
  version: "1.0"
---
```

| Field | Required | Constraints |
|---|---|---|
| name | Yes | Max 64 characters. Lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen. |
| description | Yes | Max 1024 characters. Non-empty. Describes what the skill does and when to use it. |
| license | No | License name or reference to a bundled license file. |
| compatibility | No | Max 500 characters. Indicates environment requirements (intended product, system packages, network access, etc.). |

We already went over the name, which identifies your skill, uses lowercase letters, numbers, and hyphens only, a maximum of 64 characters and should match your directory name, a description, which is also required, which tells Claude when to use the skill.

<!-- diagram from video at 00:19 -->
*(on screen at 00:19: .claude/skills/pr-review/SKILL.md in the editor, first lines)*

```
---
name: pr-review
description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes.
---

When reviewing code in this FastAPI project, check for:
```

This is a maximum of 1,024 characters and is the most important field. Claude uses this for matching, but we can also add other optional fields. One of them is the allowed tools field, [which pre-approves tools so Claude can use them without asking during the turn that invokes the skill].

<!-- diagram from video at 00:40 -->
*(on screen at 00:40: codebase-onboarding SKILL.md in the editor, lines 1–8)*

```
---
name: codebase-onboarding
description: Helps new developers understand thi[...] (cut off) ... the system works.
allowed-tools: Read, Grep, Glob, Bash
model: sonnet
---

# Codebase Guide
```

The model field, which specifies which Claude model to use for the skill.

Try to be explicit with your instructions. For example, if someone told me my job was to help with docs, I wouldn't know what to do.

<!-- diagram from video at 00:53 -->
*(on screen at 00:53: doc-helper SKILL.md in a zoomed editor view, lines 1–7; the description value is typed out and is complete by 00:56)*

```
---
name: doc-helper
description: Helps with docs
---

When writing a PR description:
```

<!-- on-screen at 00:59 -->
*(on screen at 00:59: the Claude Code terminal)*

```text
❯ claude

  Claude Code v2.1.20
  Opus 4.5 · Claude Max
  ~/fastapi-project

❯ Is the docs right?

✻ Bloviating… (esc to interrupt · thought for 3s)

❯
  ? for shortcuts                              ○ IDE disconnected
```

So we have to assume Claude would think the same way.

<!-- on-screen at 01:00 -->
*(on screen at 01:00: Claude answers below the prompt)*

```text
❯ Is the docs right?

● Let me check the auth.py file to verify the line numbers mentioned in
  CLAUDE.md.

● Reading 1 file… (ctrl+o to expand)

· Bloviating… (esc to interrupt · thinking)
```

 A good description answers two questions. What does this skill do? And when should Claude use it?

<!-- diagram from video at 01:05 -->
*(on screen at 01:05: the full doc-helper SKILL.md in the editor; the body line is now a different sentence)*

```
---
name: doc-helper
description: Helps with docs
---

Scan the documentation to see if it's up to date.
```

<!-- diagram from video at 01:08 -->
*(on screen at 01:08: the description line being retyped, the cursor after "PDF's"; the file is unsaved)*

```
---
name: doc-helper
description: Extracts text and tables from PDF files, fills forms and merges documents provided. Use when working with PDF files or when the user mentions PDF's
---

Scan the documentation to see if it's up to date.
```

<!-- diagram from video at 01:10, 01:11 -->
*(on screen at 01:10: the same SKILL.md with the description rewritten)*

```
---
name: doc-helper
description: Extracts text and tables from PDF files, fills forms and merges documents provided. Use when working with PDF files or when the user mentions PDF's, forms or document extractions.
---

Scan the documentation to see if it's up to date.
```

Now, if this job description was given to me, I'd feel a little bit more confident that I could get the job done. If your skill isn't triggering, add more keywords that match how you phrase requests.
<!-- visual at 01:18 skipped: section card "Restricting tools with allowed-tools" -->

[Some skills use the same few tools every run, and you don't want to approve each call. The allowed-tools field pre-approves them. Claude can still use other tools, and those follow your normal permission settings. To take a tool away, use a different field, disallowed-tools. If you omit allowed-tools,] Claude uses its normal permission model.

<!-- diagram from video at 01:32 -->
*(on screen at 01:32–01:36: the allowed-tools line of the codebase-onboarding SKILL.md being edited: `Bash` and the `model` line are gone)*

```
---
name: codebase-onboarding
description: Helps new developers understand this codebase. Use whe[...] (cut off) ... the system works.
allowed-tools: Read, Grep, Glob,
---

# Codebase Guide

## Quick Start

This is a Next.js 14 app with a FastAPI backend.
```

<!-- visual at 01:47 skipped: section card "Keeping Skills efficient with progressive disclosure" -->

Skills share Claude's context window with your conversation. When Claude wants to use a skill, it will decide to load the contents of that skill into context.

<!-- diagram from video at 01:55 -->
*(on screen at 01:55: "SKILL.md"; with document icon, short blue bar above a longer purple bar, mascot)*

<!-- diagram from video at 01:56 -->
*(on screen at 01:56: "SKILL.md"; with document icon, mascot)*

However, sometimes you'll need some references, examples, or some utility scripts that are required by the skill.

<!-- visual at 02:00 skipped: speaker shot -->

<!-- diagram from video at 02:05 -->
*(on screen at 02:05: a different file, `SKILL copy.md`, with no word wrap, lines 1–17)*

```
---
name: codebase-onboarding
description: Helps new developers understand this codebase. Use when someone asks about project st[...] (cut off)
allowed-tools: Read, Grep, Glob, Bash
model: sonnet
---

# Codebase Guide
## Quick Start


This is a Next.js 14 app with a FastAPI backend.

- Frontend: /app (React components, pages)
- Backend: /api (Python endpoints)
- Database: Postgres, managed through Prisma
- Auth: NextAuth with GitHub provider
```

<!-- diagram from video at 02:07 -->
*(on screen at 02:07–02:10: the same `SKILL copy.md` scrolls quickly down a long file; the sticky headings at the top of the editor read "# Codebase Guide" / "## Conventions", then "# Architecture Guide" / "## System Overview" (line 32/34), "## Process Model" / "### Preload Script (`preload.js`)", "## Data Flow" / "### Sending a Message", "## Styling Architecture" / "### Glassmorphism Stack", then "# Quick Reference" / "## Key Constants" (line 168/183), "## Common Modifications" / "### Change global shortcut", then "# API Reference" / "## IPC API" / "### Methods" (line 250), "## React Component APIs" / "### Input Component", "## CSS Classes" / "### Animation Classes", then "# FastAPIProject Desktop Chat App - Claude Code Plan" / "## Implementation Steps" / "### Step 2: Electron Main Process (main.js)" (line 551))*

*(on screen at 02:07: the architecture diagram under "## System Overview", drawn in box-drawing characters in the file, lines 39–64; line 36 above it, wrapped and cut off at the right edge, reads "FastAPIProject Desktop is a desktop chat application built with Electron and React. It provides a" / "FastAPIProject AI agent.")*

<!-- diagram from video at 02:07 -->
```mermaid
flowchart TD
    subgraph EMP["Electron Main Process"]
        WM["Window<br/>Management"]
        IPC["IPC Main<br/>Handlers"]
        GS["Global Shortcuts<br/>(Ctrl+Shift+O)"]
        P["preload<br/>(bridge)"]
        subgraph RP["Renderer Process (React)"]
            APP["App<br/>(state)"]
            CHAT["Chat<br/>Messages"]
            CP["CollapsedPill<br/>(minimized view)"]
        end
    end
    CLI["FastAPIProject CLI<br/>(child_process)"]
    WM --- RP
    IPC --- P
    P --- RP
    EMP --> CLI
```

<!-- diagram from video at 02:08 -->
*(on screen at 02:08: the "## Keyboard Shortcuts" table, lines 195–202 of the same file)*

```
## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+Shift+O` (Win) | Toggle window visibility |
| `Cmd+Shift+O` (Mac) | Toggle window visibility |
| `Enter` | Send message |
| `Shift+Enter` | New line in input |
```

But cramming it all into one 2000 line text file means you take up a lot of space in the context window. And let's be real here, it's just not a lot of fun to maintain that. This is where progressive disclosure comes in.

<!-- diagram from video at 02:15 -->
*(on screen at 02:15: explorer tree)*

```
agents
skills
  codebase-onb...
  commit-message
  pr-review
  settings.local.json
.venv
app
  routers
    __init__.py
```

<!-- on-screen at 02:16 -->
*(on screen at 02:16: the "codebase-onb..." folder is expanded in the Explorer)*

```text
  agents
  skills
    codebase-onb...
      assets
      references
      scripts
      SKILL.md        U
    commit-message
    pr-review
  settings.local.json
```

Put your essential instructions in SKILL.md and detailed reference material in separate files that Claude reads only when needed.

<!-- on-screen at 02:18 -->
*(on screen at 02:18: SKILL.md is clicked and opens in the editor; its lines are cut off at the screen edge)*

```text
1  ---
2  name: cod
3  descripti
   explorati
   wants an
4  allowed-t
5  ---
```

The open standard also suggests having a scripts folder for executable code, references for additional documentation, and assets for images, templates, or other data files that would be relevant for that skill.

<!-- diagram from video at 02:30 -->
*(on screen at 02:30: VS Code, zoomed in on the Explorer; the pointer is on "scripts" and a tooltip covers part of the tree; folder name, tooltip and the open file's lines are cut off as shown)*

```text
  agents
  skills
    codebase-onb...
      assets
      references
      scripts
      SKILL.md
    commit-m
    pr-review
  settings.local.json
```

```text
~/fastapi-project/.claude/skills/codebase-
items
```

```text
1  ---
2  name: cod
3  descripti
4  allowed-t
5  ---
```

<!-- on-screen at 02:32 -->
*(on screen at 02:32: "references" is expanded)*

```text
    codebase-onb...
      assets
      references
        architecture...   U
        deep-dive-g...    U
        example-fas...    U
      scripts
      SKILL.md            U
```

<!-- on-screen at 02:33 -->
*(on screen at 02:33: "assets" is expanded too)*

```text
    codebase-onb...
      assets
        onboarding-...    U
      references
        architecture...   U
        deep-dive-g...    U
        example-fas...    U
      scripts
      SKILL.md            U
```

Then, in SKILL.md, link to the supporting files. Here, Claude reads architecture.md only when someone asks about system design.

<!-- diagram from video at 02:40, 02:51 -->
*(on screen at 02:40: the progressive disclosure section of the same SKILL.md)*

```
# Codebase Onboarding
## Progressive Disclosure Levels
### Level 2: Architecture Overview
**Only load when user requests more detail.** See [architecture-guide.md](references/architecture-guide.md).

Cover:
- Directory structure and purpose of each folder
- Architectural pattern (MVC, REST API, microservices, etc.)
- Data flow from request to response

### Level 3: Deep Dives
**Only load when user requests a specific topic.** See [deep-dive-guide.md](references/deep-dive-guide.md).
```

If they're asking where to add a component, let's say, it just never loads. It's like having a table of contents in the context window rather than fitting the whole entire document in there.

<!-- on-screen at 02:55 -->
*(on screen at 02:55: the SKILL.md scrolls down; editor zoomed in; sticky headings "# Codebase Onboarding" / "## Progressive Disclosure Levels" / "### Level 2: Architecture Overview")*

````text
35 - Data flow from request to response
36
37 ### Level 3: Deep Dives
38
39 **Only load when user requests a specific topic.** See [deep-dive-guide.md](references/
   deep-dive-guide.md).
40
41 Topics: Authentication, Database, API structure, External integrations, Testing, Error
   handling
42
43 ## Output Format
44
45 ```markdown
````

<!-- on-screen at 02:58 -->
*(on screen at 02:58: scrolled further; the third sticky heading is now "### Level 3: Deep Dives")*

````text
   handling
42
43 ## Output Format
44
45 ```markdown
46 ## What This Project Does
47 [1-2 sentences]
48
49 ## Tech Stack
50 [Language, framework, key dependencies]
51
52 ## Entry Point
53 [Main file and how to run it]
````

Keep SKILL.md under 500 lines. If you're exceeding that, then maybe consider, should this be split up into different content?

<!-- visual at 03:06 skipped: section card "Bundling utility scripts" -->

Scripts in your skill directory can run without loading their contents into context.

<!-- diagram from video at 03:12 -->
*(on screen at 03:12: Claude Code prompt)*

```
Take me through the codebase onboarding
```

<!-- on-screen at 03:14 -->
*(on screen at 03:14: a permission dialog in the "Codebase Onboarding" terminal)*

```text
❯ Take me through the codebase onboarding

● Skill(codebase-onboarding)
  ⎿  Initializing…

Use skill "codebase-onboarding"?
Claude may use instructions, code, or files from this Skill.

  Helps new developers understand this codebase. Use when someone asks about
  project structure, where to find things, how the system works, or needs
  orientation to the FastAPI task management API.

Do you want to proceed?
❯ 1. Yes
  2. Yes, and don't ask again for codebase-onboarding in
     C:\Users\[user]\fastapi-project
  3. No

Esc to cancel · Tab to amend
```

The script executes and only the output consumes tokens.

<!-- on-screen at 03:16 -->
*(on screen at 03:16: for a moment the skill is loaded)*

```text
❯ Take me through the codebase onboarding

● Skill(codebase-onboarding)
  ⎿  Successfully loaded skill · 4 tools allowed

✻ Deciphering…

❯
  esc to interrupt                              Checking for updates
```

<!-- on-screen at 03:17 -->
*(on screen at 03:17: Claude's onboarding answer, scrolled to the end, while "Run the setup" is typed at the prompt)*

```text
Routers are registered in main.py with prefixes like /auth, /users, /tasks

Adding Features

1. New endpoint: Create router in app/routers/, register in main.py
2. New database table: Add model to models.py, add schemas to schemas.py
3. New field on existing model: Update model + schemas, tables auto-migrate

Useful Scripts

The skill includes helper scripts you can run:

# Check your dev environment
python .claude/skills/codebase-onboarding/scripts/check-setup.py

# List all API endpoints
python .claude/skills/codebase-onboarding/scripts/list-endpoints.py

---
Would you like me to:
- Run the setup check script to verify your environment?
- Show you a specific part of the codebase in detail?
- Explain how a particular feature (auth, tasks, payments) works?

❯ Run the setup
```

Tell Claude to run the script, not read it.

<!-- on-screen at 03:19 -->
*(on screen at 03:19: the request is sent)*

```text
❯ Run the setup check script

✻ Cascading…
  ⎿  Tip: Run /install-github-app to tag @claude right from your Github issues and
     PRs

❯
  esc to interrupt
```

This is very useful for environment validation, data transformations that need to be consistent, operations that are more reliable as tested code than generated code.

Skills support metadata fields.

<!-- on-screen at 03:28 -->
*(on screen at 03:28: the Explorer with "codebase-onb..." already expanded and selected; the same tree as at 02:16)*

```text
  agents
  skills
    codebase-onb...
      assets
      references
      scripts
      SKILL.md        U
    commit-message
    pr-review
  settings.local.json
```

Name and description, which are required.

<!-- on-screen at 03:31 -->
*(on screen at 03:31: the codebase-onboarding SKILL.md, breadcrumb ".claude > skills > code-onboarding > SKILL.md > # Codebase Guide > ## Quick Sta…" (cut off), lines 1–8 with the description cut at the right edge)*

```text
1  ---
2  name: codebase-onboarding
3  description: Helps new developers understand thi
   the system works.
4  allowed-tools: Read, Grep, Glob, Bash
5  model: sonnet
6  ---
7
8  # Codebase Guide
```
 [Allowed tools pre-approves tools.] And model specifies which Claude model to use. Descriptions need specific actions and trigger phrases to match for reliability. For larger skills, use progressive disclosure.

<!-- on-screen at 03:46 -->
*(on screen at 03:46: the Explorer again, "references" hovered and SKILL.md selected; the editor shows the same cut-off lines as at 02:18)*

```text
1  ---
2  name: cod
3  descripti
   explorati
   wants an
4  allowed-t
5  ---
```

Keep your SKILL.md file under 500 lines and link to the supporting files that load only when needed. Scripts can execute without loading their contents, keeping context efficient.

<!-- visual at 03:58 skipped: end card "claude.com/resources/courses" -->

**Summary:** This video covers the advanced techniques that make skills more powerful: the key metadata fields, how to write descriptions that trigger reliably, pre-approving the tools a skill needs, and organizing larger skills across multiple files using progressive disclosure. You'll learn how to keep your skills efficient while still supporting complex use cases.

### Key takeaways

- **Every frontmatter field is optional in Claude Code** , and only `description` is recommended. `allowed-tools` and `model` are two of the most useful additions
- A good description **answers two questions** : What does the skill do? When should Claude use it?
- **`allowed-tools`** pre-approves the listed tools while the skill is active, so Claude can use them without asking, and it doesn't limit Claude to those tools
- **Progressive disclosure** : keep SKILL.md under 500 lines and link to supporting files (references, scripts, assets) that Claude reads only when needed
- **Scripts execute without loading their contents into context** — only the output consumes tokens, keeping context efficient

A basic skill works with just a name and description, but there are several advanced techniques that can make your skills much more effective in Claude Code. Let's walk through the key fields, best practices for descriptions, tool permissions, and how to structure larger skills.

### Skill Metadata Fields

The agent skills open standard defines the core fields in the SKILL.md frontmatter, and Claude Code adds many of its own, such as `model`. In Claude Code, all fields are optional, and only `description` is recommended. These four are a good place to start (the [frontmatter reference](https://code.claude.com/docs/en/skills#frontmatter-reference) lists the rest):

- **name** (optional) — Identifies your skill. Defaults to the directory name. If you upload the skill to Claude.ai or the Claude API, it's required and limited to lowercase letters, numbers, and hyphens, up to 64 characters.
- **description** (recommended) — Tells Claude when to use the skill. If you upload the skill to Claude.ai or the Claude API, it's required and capped at 1,024 characters. This is the most important field because Claude uses it for matching.
- **allowed-tools** (optional) — Pre-approves the listed tools, so Claude can use them without asking permission while the skill is active.
- **model** (optional) — Sets the Claude model for one turn, when you start a message with `/skill-name`. When Claude runs the skill on its own, the session keeps its model. Even when you type the name, the session can keep its model. That can happen in plan mode, in auto mode, or when your organization or settings restrict models.

### Writing Effective Descriptions

Be explicit with your instructions. If someone told you "your job is to help with docs," you wouldn't know what to do — and Claude thinks the same way.

A good description answers two questions:

1. What does the skill do?
2. When should Claude use it?

If your skill isn't triggering when you expect it to, try adding more keywords that match how you actually phrase your requests. The description is what Claude uses to decide whether a skill is relevant, so the language matters.

### Pre-approving tools with allowed-tools

Sometimes a skill relies on the same handful of tools every time it runs, and you don't want to approve each call by hand. The `allowed-tools` field pre-approves the tools you list, so Claude can use them without a permission prompt for the rest of the turn that invoked the skill. The grant clears when you send your next message.

![The codebase-onboarding SKILL.md in an editor with the allowed-tools line highlighted, shown in the code block below.](images/621465b21ab0.png)

In this example, the `allowed-tools` field is set to `Read, Grep, Glob, Bash`. When this skill is active, Claude can use those four tools without asking permission. It doesn't lose access to anything else: if the skill's instructions lead Claude to edit or write a file, that goes through your normal permission settings like any other tool call. One caution: listing `Bash` on its own pre-approves shell commands in general, so reserve that for skills you trust, or narrow it to a pattern such as `Bash(git status *)`.

```yaml
---
name: codebase-onboarding
description: Helps new developers understand how the system works.
allowed-tools: Read, Grep, Glob, Bash
model: sonnet
---
```

If you omit `allowed-tools` entirely, nothing is pre-approved and Claude uses its normal permission model for every tool. To go the other way and take tools away while a skill is active, use a separate Claude Code frontmatter field, `disallowed-tools`, which removes the tools you list from the set Claude can use.

### Progressive Disclosure

Skills share Claude's context window with your conversation. When Claude activates a skill, it loads the contents of that SKILL.md into context. But sometimes you need references, examples, or utility scripts that the skill depends on.

Cramming everything into one 2,000-line file has two problems: it takes up a lot of context window space, and it's not fun to maintain.

Progressive disclosure solves this. Keep essential instructions in SKILL.md and put detailed reference material in separate files that Claude reads only when needed.

The open standard suggests organizing your skill directory with:

- **scripts/** — Executable code
- **references/** — Additional documentation
- **assets/** — Images, templates, or other data files

Then in SKILL.md, link to the supporting files with clear instructions about when to load them:

![SKILL.md Level 2 and Level 3 sections link to architecture-guide.md and deep-dive-guide.md, to load only when requested.](images/eb7c2e2da1af.png)

In this example, Claude reads `architecture-guide.md` only when someone asks about system design. If they're asking where to add a component, it never loads that file. It's like having a table of contents in the context window rather than the entire document.

A good rule of thumb: **keep SKILL.md under 500 lines** . If you're exceeding that, consider whether the content should be split into separate reference files.

### Using Scripts Efficiently

Scripts in your skill directory can run without loading their contents into context. The script executes and only the output consumes tokens. The key instruction to include in your SKILL.md is to tell Claude to *run* the script, not *read* it.

This is particularly useful for:

- Environment validation
- Data transformations that need to be consistent
- Operations that are more reliable as tested code than generated code

### Lesson reflection

- Think about a skill you'd like to build that involves multiple files. How would you structure the SKILL.md versus supporting reference files?
- For a skill your team shares, which tools would you pre-approve with `allowed-tools`, and which would you rather Claude keep asking about?
