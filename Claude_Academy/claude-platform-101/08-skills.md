# Skills

> Source: https://academy.claude.com/courses/claude-platform-101/skills · 6 min

### Video: Skills

<!-- visual at 00:00 skipped: title card "Skills" -->

Skills are folders of instructions, scripts, and resources that Claude loads dynamically to improve performance on specialized tasks. And incorporating these skills in your agent loop is easy.

<!-- visual at 00:13 skipped: section card "What is a skill?" -->

A skill is a package set of instructions, a skill.md file, optionally with helper files, that you upload once and then attach to any messages.create call.

<!-- diagram from video at 00:21 -->
*(on screen at 00:21)* `src/lesson-08-skills.ts` (partial view):

```ts
- 14:02 commit: add fact-check route
- 15:30 blocker: waiting on legal review of MSA
`.trim();

const message = await client.beta.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 2048,
  betas: ["code-execution-2025-08-25", "skills-2025-10-02"],
  container: { skills: [{ type: "custom", skill_id: SKILL_ID, version: "latest" }] },
  tools: [{ type: "code_execution_20250825", name: "code_execution" }],
  messages: [
    {
      role: "user",
      content: `Generate today's status report for project "Riverside Pavilion" using these activity logs:\n\n${activity}`,
    },
  ],
```

You're teaching Claude how you do something, your status report format, your review checklist, your release notes.

Claude reads the skill, follows the procedure, and produces output in your shape.

#### Skills vs. tools

<!-- visual at 00:34 skipped: section card "Tools vs Skills" -->

But it's worth knowing a skill versus a tool.

<!-- diagram from video at 00:38 -->
*(on screen at 00:38: "Tools", "Skills")*

Tools connect Claude to data and actions.

<!-- diagram from video at 00:41, 00:45 -->
```mermaid
flowchart LR
  subgraph T["Tools"]
    direction TB
    T1["Connect to Data"]
    T2["Take actions"]
    T3["Run code"]
    T4["What Claude can do"]
  end
  S["Skills"]
```

Look up this code section, send this email, Claude calls it, and something else runs.

Skills teach Claude a procedure, generate the daily status report following this template.

<!-- diagram from video at 00:48, 00:57 -->
```mermaid
flowchart LR
  subgraph T["Tools"]
    direction TB
    T1["Connect to Data"]
    T2["Take actions"]
    T3["Run code"]
    T4["What Claude can do"]
  end
  subgraph S["Skills"]
    direction TB
    S1["Teach a procedure"]
    S2["Just instructions"]
    S3["No code runs"]
    S4["How you want it done"]
  end
```

It's a playbook Claude reads and follows, which sometimes means running bundled scripts itself. Tools are about what Claude can do, while skills are about how you want it done.

And take into consideration that skills also don't load all into context on startup.

<!-- diagram from video at 00:58 -->
*(on screen at 00:58: "SKILL.md"; with document icon, coloured top-line bar that slides out of the document at ≈01:05)*

It only does the name and description, so that when your agent decides when to use the skill, it will then load it into context.

<!-- diagram from video at 01:05 -->
*(on screen at 01:05)* The colored top line slides out to the right of the document, leaving the document body.

#### Creating a skill

<!-- visual at 01:10 skipped: section card "Creating a skill" -->

Skills are uploaded once to your workspace, then referenced by ID.

<!-- diagram from video at 01:13 -->
*(on screen at 01:13: Claude Console, `https://platform.claude.com/workspaces/default/skills`, the "Skills" page; the two custom skills' IDs are left out; the "..." / "…" at the end of the descriptions is on screen)*

```text
Skills                                                                    [ + Add skill ]
Skills are repeatable and customizable instructions that Claude API can follow. Only skills from the Default workspace are shown. To see other workspace's skills, select a workspace.

Weekly Status
Generate a concise daily status report from raw activity logs, grouping items into Done, In Progress, and Blockers.
(skill ID) • Custom • 5/1/2026, 12:07 PM

Daily Status
Generate a concise daily status report from raw activity logs, grouping items into Done, In Progress, and Blockers.
(skill ID) • Custom • 5/1/2026, 12:02 PM

xlsx
**Excel Spreadsheet Handler**: Comprehensive Microsoft Excel (.xlsx) document creation, editing, and analysis with support for formulas, formatting, data analysis, and visualization - MANDATORY TRIGGERS:...
xlsx • Anthropic • 2/3/2026, 10:09 AM

pptx
Use this skill any time a .pptx file is involved in any way — as input, output, or both. This includes: creating slide decks, pitch decks, or presentations; reading, parsing, or extracting text from any .pptx file (even if the...
pptx • Anthropic • 3/4/2026, 3:23 PM

pdf
**PDF Processing**: Comprehensive PDF manipulation toolkit for extracting text and tables, creating new PDFs, merging/splitting documents, and handling forms. - MANDATORY TRIGGERS: PDF, .pdf, form, extract,...
pdf • Anthropic • 2/3/2026, 10:09 AM
```

You can either upload this directly on the Plod platform, or you can do it programmatically. Like I did here.

Now, I want a status report generator. The rules for what makes a good status report, sections, tone, how to summarize, blockers, live in a skill I packaged ahead of time.

<!-- diagram from video at 01:28 -->
*(on screen at 01:28–01:58)* `src/lesson-08-skills.ts`:

```ts
const activity = `
- 09:12 commit: refactor proposal sidebar
- 10:45 meeting: kickoff with Riverside Pavilion stakeholders
- 14:02 commit: add fact-check route
- 15:30 blocker: waiting on legal review of MSA
`.trim();

const message = await client.beta.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 2048,
  betas: ["code-execution-2025-08-25", "skills-2025-10-02"],
  container: { skills: [{ type: "custom", skill_id: SKILL_ID, version: "latest" }] },
  tools: [{ type: "code_execution_20250825", name: "code_execution" }],
  messages: [
    {
      role: "user",
      content: `Generate today's status report for project "Riverside Pavilion" using these activity logs:\n\n${activity}`,
    },
  ],
});

for (const block of message.content) {
  if (block.type === "text") console.log(block.text);
}
```

The activity log itself is just a string that I'm passing in. A few things worth pointing out is that we're calling the client.beta.messages.create, not the standard one, and passing the skills into the betas header.

As of this video, skills are still a beta feature. Container.skills is where the skill attaches. A list, so you can layer multiple skills onto one call. And I've also turned on code execution here.

Skills often pair well with code execution because the skill procedures can do real work, like in your terminal.

<!-- diagram from video at 02:00 -->
*(on screen at 02:00)* A SKILL.md body (partly blurred; legible lines):

```markdown
When writing a PR description:

1. Run `git diff main...HEAD` to see all changes on this branch
2. Write a description following this format:

## What
One sentence explaining what this PR does.

## Why
Brief context on why this change is needed.

## Changes
- Bullet points of specific changes made
- Group related changes together
- Mention any files deleted or renamed
```

So, let's run it. The output is a status report formatted exactly the way the skill is set to format it. Sections, tone, blocker handlings, all coming from the skill.md file that you uploaded.

The user prompt is one line.

<!-- diagram from video at 02:15 -->
*(on screen at 02:15)* Terminal (the Summary line wraps on screen):

```text
❯ npx tsx src/lesson-08-skills.ts
Let me start by reading the skill file before doing anything else.
Now I have all the instructions I need. Let me generate the report!
Here is today's status report:

---

## Riverside Pavilion — Daily Status · May 01, 2026

### ✅ Done
- Refactored proposal sidebar (09:12)
- Kickoff meeting held with Riverside Pavilion stakeholders (10:45)
- Added fact-check route (14:02)

### 🚧 Blockers
- Waiting on legal review of MSA (15:30)

---

**Summary:** Two commits landed and the stakeholder kickoff was completed. The only outstanding impediment is the pending legal review of the MSA — no active in-progress work is blocked beyond that dependency.
```

The procedure lives in the skill.

And so, in a production app, this is how a team would standardize output across an entire feature. So, with this daily status report endpoint, every PM gets the same structure, the same tone, the same sections, in the same order, without anyone copy-pasting a template into a prompt.

<!-- diagram from video at 02:30 -->
*(on screen at 02:30: browser tab "Meridian Engineering Ops", `http://localhost:3001/proposals/daily-status`, "Daily reports" selected in the sidebar; a generated status report shown as raw Markdown; the "In Progress" line runs past the right edge of the frame and the page continues below)*

```text
> View activity log
[ Regenerate ]  [ ✓ Send to client ]

Status report draft
## Greenline Transit · Northgate Intermodal

**Date:** July 18, 2025

---

### ✅ Done
- (08:55) Revised stair core layout for parking deck — commit landed
- (09:30) Owner check-in complete — parking ratio 0.4/seat confirmed acceptable
- (09:30) Owner concern logged: slag cement spec requires long-term strength assurance
- (11:12) AREMA E-90 Cooper rating added to load combination spreadsheet — commit landed
- (15:05) Lateral analysis updated for 135 mph wind load (Risk Cat III) — commit landed

---

### 🔄 In Progress
- (16:20) Re-running grade beam reactions to determine if PT slab thickness on parking deck must increase

---

### 🚧 Blockers
- (13:40) Phase II ESA still pending from Avoca Environmental — chase email sent; no response yet
```

<!-- diagram from video at 02:32 -->
*(on screen at 02:32: Claude Console sidebar, zoomed in, with "Skills" being clicked; the Workbench prompt behind it is cut off)*

```text
Default
Build
  Workbench
  Files
  Skills
  Batches
Managed Agents
Analytics
Claude Code
```

#### Recap

Skills Package Your Procedures Upload once with the client.beta.skills.create endpoint, attach with container.skills on any messages.create call, and then use them when the how matters as much as the what.

<!-- diagram from video at 02:36 -->
*(on screen at 02:36: first a terminal, window title "npx tsx src/create-lesson-08-skill.ts", zoomed in so the command is cut off at the right edge; it prints the new skill's ID)*

```text
❯ npx tsx src/create-lesson-08-ski
skill_01BceEKKvHxUnkEccNcPSnAs
```

*(on screen: then a VS Code project tree with `.claude/skills/pr-review/SKILL.md` open; the folder name "commit-messa..." is truncated on screen and the SKILL.md lines are cut off at the right edge)*

```text
.claude
  agents
  skills
    commit-messa...
    pr-review
      SKILL.md   U
.venv
app
  routers
    __init__.py
    auth.py
    payments.py
    tasks.py
    transactions.py
    users.py
  __init__.py
  auth.py
  database.py
  main.py
```

```markdown
---
name: pr-review
description: Reviews pull requests for code q
code changes.
---

When reviewing code in this FastAPI project,

## Code Quality
1. **Readability and clear naming** - Variabl
descriptive names
2. **Consistent patterns** - Follow the exist
```

<!-- diagram from video at 02:39 -->
*(on screen at 02:39: `src/create-lesson-08-skill.ts`, lines 4–32, zoomed in; `skillContent` is folded and line 28 is cut off at the right edge after `{ ty`)*

```ts
const skillContent = `---…
`;

const client = new Anthropic();

const skill = await client.beta.skills.create({
  display_title: "Daily Status",
  files: [new File([skillContent], "daily-status/SKILL.md", { ty
  betas: ["skills-2025-10-02"],
});

console.log(skill.id);
```

<!-- visual at 02:52 skipped: end card "claude.com/courses" -->

### Lesson notes

### Skills vs. tools

It's worth being clear on the difference, because the two solve different problems:

- **Tools** connect Claude to data and actions. "Look up this code section," "send this email" — Claude calls the tool, and something else runs.
- **Skills** teach Claude a procedure. "Generate the daily status report following this template" — it's a playbook Claude reads and follows, which sometimes means running bundled scripts itself.

A simple way to remember it: tools are about **what** Claude can do, while Skills are about **how** you want it done.

![Side-by-side comparison. Tools are what Claude can do: they connect to data, take actions, and run code. Skills are how you want it done: they teach a procedure, give Claude instructions, and can include scripts that Claude runs.](images/9920e549358c.png)

One more thing worth knowing: Skills don't load fully into context on startup. Only the name and description load at first. When your agent decides a Skill is relevant, it then loads the full Skill into context. That keeps your context lean even when many Skills are available.

### Uploading a Skill

Skills are uploaded once to your workspace, then referenced by ID. You can upload directly on the Claude Platform, or do it programmatically.

To follow along, create a folder named `status-report-skill` beside your `.env.local` file. Save this text in that folder as `SKILL.md`:

```markdown
---
name: status-report-skill
description: Turns an activity log into a daily status report. Use it when asked for a status report.
---

Reply with three sections: Done, Blockers, and a two-sentence Summary. List each log entry with its time. Keep the tone short and factual.
```

Then upload the folder with this script:

```python
import anthropic
from anthropic.lib import files_from_dir
from dotenv import load_dotenv

load_dotenv(".env.local")  # loads ANTHROPIC_API_KEY
client = anthropic.Anthropic()

skill = client.skills.create(
    display_name="Status Report Generator",
    files=files_from_dir("status-report-skill"),  # folder containing SKILL.md
)

print(skill.id)  # reference this ID in future requests
```

For this example, I want a **status report generator** . All the rules for what makes a good status report — sections, tone, how to summarize, how to handle blockers — live in a Skill packaged ahead of time. The activity log itself is just a string passed in at request time.

### Attaching a Skill to a request

Skills attach to a request through the container configuration — a `skills` array inside the container, where each entry names a `skill_id` and `version`. Here's the full call for the status report generator. Add it to the same script, below the upload:

```python
activity_log = """09:12 Refactored proposal sidebar
10:45 Kickoff meeting with Riverside Pavilion stakeholders
14:02 Added fact-check route
15:30 Waiting on legal review of MSA"""

response = client.messages.create(
    model="claude-opus-5",
    max_tokens=4096,
    container={
        "skills": [
            {
                "type": "custom",
                "skill_id": skill.id,
                "version": "latest",
            }
        ]
    },
    tools=[
        {
            "type": "code_execution_20250825",
            "name": "code_execution",
        }
    ],
    messages=[
        {
            "role": "user",
            "content": f"Generate the daily status report from this activity log:\n\n{activity_log}",
        }
    ],
)

for block in response.content:
    if block.type == "text":
        print(block.text)

print(f"Stop reason: {response.stop_reason}")
```

A few things worth pointing out:

- We're calling the standard `client.messages.create`, with no beta header. Skills are generally available on the Claude API, so the `skills-2025-10-02` **beta header** is no longer required; requests that still send it continue to work unchanged.
- `container.skills` is where the Skill attaches. It's a **list** , so you can layer multiple Skills onto one call.
- **Code execution** is turned on here too. It's required: on the API, Skills run inside the code execution tool's container, which is what lets Skill procedures do real work — like running scripts in a terminal.

### Running it

Save the script as `status_report.py` beside your `.env.local` file. Run `python status_report.py` in the virtual environment from "The agent loop explained."

The output is a status report formatted exactly the way the Skill says to format it. Sections, tone, blocker handling — all of it comes from the `SKILL.md` file you uploaded. The user prompt is one line; the procedure lives in the Skill.

![Terminal output of the generated daily status report, with Done and Blockers sections and a summary formatted by the Skill](images/5c1e886ab005.png)

You need to upload the Skill only once. So after the first run, remove the `skill = client.skills.create(...)` block and the `print(skill.id)` line. Then replace `skill.id` in the request with the printed ID, in quotes.

In a production app, this is how a team standardizes output across an entire feature. With this daily status report endpoint, every PM gets the same structure, the same tone, the same sections, in the same order — without anyone copy-pasting a template into a prompt.

![A project management app with a Daily reports page, where each project's activity log has a one-click Generate report button backed by the Skill](images/4478cdfddef8.png)

### Recap

- **Skills package your procedures.** A `SKILL.md` file (plus any scripts and resources) teaches Claude how you want something done.
- **Tools vs. Skills:** tools are about what Claude can do; Skills are about how you want it done.
- **Skills load progressively.** Only the name and description load at startup; the full Skill loads into context when the agent decides to use it.
- **Upload once** with `client.skills.create`, then **attach** with `container.skills` on any `messages.create` call — a list, so you can layer multiple Skills.
- **Turn on code execution** in every request that attaches a Skill, because Skills run inside that tool's container.
- Reach for a Skill when the **how** matters as much as the **what** .
