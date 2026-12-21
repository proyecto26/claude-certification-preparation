# Creating your first skill

> Source: https://academy.claude.com/courses/introduction-to-agent-skills/creating-your-first-skill · 10 min

**By the end, you'll be able to:**

- Create a skill from scratch with proper frontmatter structure
- Test and verify that a skill loads correctly in Claude Code
- Explain how Claude Code matches incoming requests to available skills
- Describe the skill priority hierarchy (Enterprise, Personal, Project) and why plugin skills sit outside it

### Creating your first skill

### Video: Creating your first skill

<!-- visual at 00:00 skipped: title card "Claude Code Skills" -->

So let's create a skill. This skill will teach Claude how we would like it to explain code using visual diagrams and analogies.

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: a Claude Code terminal window over the editor, scrolling while the PR description is written; the lines seen across the scroll:)*

```text
       master
     * sg-221
       remotes/origin/master
     … +7 lines (ctrl+o to expand)

● Bash(git diff master...HEAD)
  ⎿  diff --git a/app/__pycache__/__init__.cpython-314.pyc b/app/__
     pycache__/__init__.cpython-314.pyc
     new file mode 100644
     … +477 lines (ctrl+o to expand)

● Bash(git status)
  ⎿  On branch sg-221
     Your branch is up to date with 'origin/sg-221'.
     … +8 lines (ctrl+o to expand)

● Here's the PR description for your changes on sg-221:

  ---
  What

  Add explicit Pydantic response models and improve API consistency
  across payment, task, and transaction endpoints.

  Why

  The API was returning untyped dictionaries from several endpoints,
  which reduces type safety, makes OpenAPI documentation incomplete,
  and can lead to inconsistent response structures.

  Changes

  New Response Schemas (app/schemas.py):
  - TaskStatsResponse - typed response for task statistics
  - TransactionListResponse - paginated transaction list with
  page/per_page fields
  - MessageResponse - generic message responses
  - RefundResponse - refund confirmation with payment_id
  - WebhookResponse - webhook status responses
  - SimulatePaymentResponse - demo payment simulation response

  Payments Router (app/routers/payments.py):
  - Added response_model declarations to all endpoints that were
  missing them
  - Changed /create-checkout-session to return HTTP_201_CREATED
  - Replaced hardcoded status codes (400, 404) with status.HTTP_*
  constants
```

<!-- diagram from video at 00:14 -->
```mermaid
flowchart TD
  S1["name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes."]
  S2["name: frontend-review<br/>description: Reviews frontend code for accessibility issues and ux blunders."]
  S3["name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps."]
  R["Review my REST API for any issues"]
  S1 ~~~ S2 ~~~ S3 ~~~ R
  classDef faded opacity:0.35
  class S1,S3 faded
```

<!-- diagram from video at 00:16 -->
```mermaid
flowchart TD
  S1["name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes."]
  S2["name: frontend-review<br/>description: Reviews frontend code for accessibility issues and ux blunders."]
  S3["name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps."]
  R["Review my REST API for any issues"]
  S1 ~~~ S2 ~~~ S3 ~~~ R
  classDef faded opacity:0.35
  class S1,S2 faded
```

<!-- diagram from video at 00:18 (only backend-review is left) -->
```mermaid
flowchart TB
  S3["---<br/>name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps.<br/>---"]
  R["Review my REST API for any issues"]
  S3 ~~~ R
```

First, let's create a directory for your skill. We're going to be making a personal skill so it'll live in many projects. So it will go in your home directory. Take into consideration that we're creating a directory with the skill name inside of the skills directory.

Now create the skill.

<!-- visual at 00:35 skipped: live editor UI typing the new SKILL.md; the finished file's full text is reproduced in the 00:49 code block below -->

The name identifies your skill. The description tells Claude when to use it. This is the matching criteria. And then everything after the second dashes is the instructions that Claude follows.

<!-- diagram from video at 00:49 -->
*(on screen at 00:49: `pr-description/SKILL.md` in the editor)*

```
---
name: pr-description
description: Writes pull request descriptions. Use when create a PR, writing a PR, or when the user asks to summarize changes for a pull request.
---

When writing a PR description:

1. Run `git diff main...HEAD` to see all changes on this branch
2. Write a description following this format:

## What
One sentence explaining what this PR does.

## Why
Brief context on why this change is needed

## Changes
- Bullet points of specific changes made
- Group related changes together
- Mention any files deleted or renamed

## Testing
How to verify this works. Include specific commands if relevant.

Keep descriptions concise. Focus on what a reviewer needs to know.
```

The sidebar shows the skills folder containing `commit-message`, `debugging`, `documentation`, and `pr-description/SKILL.md`.

Claude Code loads skills at startup, so restart your session.

<!-- visual at 00:53 skipped: live product UI (terminal) with "What skills a" being typed; the full question is reproduced in the 00:56 block below -->

Then verify it's available.

<!-- on-screen at 00:56 -->
*(on screen at 00:56: the terminal, zoomed in, titled "Available Skills"; the question is sent and Claude is thinking)*

```text
❯ claude

  Claude Code v2.1.20
  Opus 4.5 · Claude Max
  ~/fastapi-project

❯ What skills are available?

✻ Hyperspacing… (esc to interrupt · thinking)

❯
  ? for shortcuts                              ○ IDE disconnected
```

You should see PR description in the list.

<!-- on-screen at 00:59 -->
*(on screen at 00:59: the answer, scrolled to the end)*

```text
  bindings, or modify keybindings

Skill: documentation
Description: Write documentation - READMEs, API docs, code
  documentation

Skill: debugging
Description: Help debug issues, troubleshoot errors, fix bugs

Skill: pr-description
Description: Write pull request descriptions and summarize changes

Skill: commit-message
Description: Write commit messages for staged changes
You can invoke these with a slash command like /commit or /debugging,
 or ask me to use them directly.

❯
  ? for shortcuts                              ○ IDE disconnected
```

<!-- diagram from video at 01:04 -->
*(on screen at 01:04: a terminal window titled "Available Skills" over the editor (auth.py, partly covered); "Write a" is being typed at the prompt)*

```text
● The following skills are available for invocation:
  Skill: /documentation
  Description: Writes documentation - READMEs, API docs, code
    documentation

  Skill: /debugging
  Description: Helps debug issues, troubleshoot errors, fix bugs

  Skill: /pr-description
  Description: Writes pull request descriptions, summarizes changes

  Skill: /commit-message
  Description: Writes commit messages for your changes
  To use a skill, just type the command (e.g., /commit) and I'll
  execute it for you.

❯ Write a
```

Now test it. Make some changes on a branch and say, write a PR description for my changes.

<!-- on-screen at 01:09 -->
*(on screen at 01:09: the terminal window titled "Available Skills" over auth.py; the prompt is sent)*

```text
❯ Write a PR description for my changes

✻ Churning… (esc to interrupt)
  ⎿  Tip: Use /mobile to get Claude on your phone
```

Claude will then show you that it's using the PR description skill.

<!-- on-screen at 01:11 -->
*(on screen at 01:11: the window is now titled "PR Description Writing" and the skill is loaded)*

```text
❯ Write a PR description for my changes

● Skill(pr-description)
  ⎿  Successfully loaded skill

✻ Churning… (esc to interrupt · thinking)
  ⎿  Tip: Use /mobile to get Claude on your phone
```

After that, it'll check your diff and write a description following your template.

<!-- on-screen at 01:15 -->
*(on screen at 01:15: Claude runs git commands)*

```text
    * sg-221
      remotes/origin/master
    … +7 lines (ctrl+o to expand)

● Bash(git diff master...HEAD)
  ⎿  diff --git a/app/__pycache__/__init__.cpython-314.pyc b/app/__
     pycache__/__init__.cpython-314.pyc
     new file mode 100644
     … +477 lines (ctrl+o to expand)

● Bash(git status)
  ⎿  On branch sg-221
     Your branch is up to date with 'origin/sg-221'.
     … +8 lines (ctrl+o to expand)

· Churning… (esc to interrupt · thinking)
  ⎿  Tip: Use /mobile to get Claude on your phone
```

<!-- visual at 01:18 skipped: live product UI (terminal) writing the PR description; the same text is reproduced in the 00:08 block above -->

Same format every single time.

When Claude Code starts, it scans four locations for skills.

<!-- diagram from video at 01:25 -->
*(on screen at 01:25: "managed-settings.json", "~/.claude/skills", "project/.claude/skills")*

<!-- diagram from video at 01:27 -->
*(on screen at 01:27: "managed-settings.json", "~/.claude/skills", "project/.claude/skills", "project/.claude-plugin/plugin.json")*

Enterprise paths, your personal Claude skills, the project's Claude skills, and installed plugins.

<!-- diagram from video at 01:28 -->
*(on screen at 01:28: "managed-settings.json", "~/.claude/skills", "project/.claude/skills", "project/.claude-plugin/plugin.json"; highlighted: "managed-settings.json"; dimmed: "~/.claude/skills", "project/.claude/skills", "project/.claude-plugin/plugin.json")*

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: "managed-settings.json", "~/.claude/skills", "project/.claude/skills", "project/.claude-plugin/plugin.json"; highlighted: "~/.claude/skills"; dimmed: "managed-settings.json", "project/.claude/skills", "project/.claude-plugin/plugin.json")*

<!-- diagram from video at 01:31 -->
*(on screen at 01:31: "managed-settings.json", "~/.claude/skills", "project/.claude/skills", "project/.claude-plugin/plugin.json"; highlighted: "project/.claude/skills"; dimmed: "managed-settings.json", "~/.claude/skills", "project/.claude-plugin/plugin.json")*

<!-- diagram from video at 01:33 -->
*(on screen at 01:33: "managed-settings.json", "~/.claude/skills", "project/.claude/skills", "project/.claude-plugin/plugin.json"; highlighted: "project/.claude-plugin/plugin.json"; dimmed: "managed-settings.json", "~/.claude/skills", "project/.claude/skills")*

It loads only the name and description of each skill, not the full content.

<!-- diagram from video at 01:34 (whole file in black; the bottom fades) -->
```mermaid
flowchart TB
  F["---<br/>name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes.<br/>---"]
  B["When writing a PR description:<br/>1. Run git diff main...HEAD to see all changes on this branch<br/>2. Write a description following this format:<br/>#35;#35; What<br/>One sentence explaining what this PR does."]
  W["#35;#35; Why"]
  F ~~~ B ~~~ W
  classDef faded opacity:0.35
  class W faded
```

<!-- diagram from video at 01:37 -->
```mermaid
flowchart TB
  F["---<br/>name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes.<br/>---"]
```

This is important later. When you send a request, Claude compares it to the descriptions of your skills.

<!-- diagram from video at 01:39 (all three blocks, no request yet) -->
```mermaid
flowchart TD
  S1["name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes."]
  S2["name: frontend-review<br/>description: Reviews frontend code for accessibility issues and ux blunders."]
  S3["name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps."]
  S1 ~~~ S2 ~~~ S3
```

<!-- diagram from video at 01:40 -->
```mermaid
flowchart TD
  S1["name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes."]
  S2["name: frontend-review<br/>description: Reviews frontend code for accessibility issues and ux blunders."]
  S3["name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps."]
  R["Revie"]
  S1 ~~~ S2 ~~~ S3 ~~~ R
```

<!-- diagram from video at 01:42 -->
```mermaid
flowchart TD
  S1["name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes."]
  S2["name: frontend-review<br/>description: Reviews frontend code for accessibility issues and ux blunders."]
  S3["name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps."]
  R["Review my REST API for any issues"]
  S1 ~~~ S2 ~~~ S3 ~~~ R
  classDef faded opacity:0.35
  class S2,S3 faded
```

<!-- diagram from video at 01:43 -->
```mermaid
flowchart TD
  S1["name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes."]
  S2["name: frontend-review<br/>description: Reviews frontend code for accessibility issues and ux blunders."]
  S3["name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps."]
  R["Review my REST API for any issues"]
  S1 ~~~ S2 ~~~ S3 ~~~ R
  classDef faded opacity:0.35
  class S1,S3 faded
```

Explain what this function does matches a skill described as explain code with visual diagrams, because the intent overlaps.

<!-- diagram from video at 01:46 -->
```mermaid
flowchart TD
  S1["name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes."]
  S2["name: frontend-review<br/>description: Reviews frontend code for accessibility issues and ux blunders."]
  S3["name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps."]
  R["Review my REST API for any issues"]
  S1 ~~~ S2 ~~~ S3 ~~~ R
  classDef faded opacity:0.35
  class S1,S2 faded
```

<!-- diagram from video at 01:49 -->
```mermaid
flowchart TB
  S3["---<br/>name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps.<br/>---"]
  R["Review my REST API for any issues"]
  S3 ~~~ R
```

It will then ask you to confirm loading up the skill.

<!-- diagram from video at 01:52 -->
```mermaid
flowchart TB
  S3["---<br/>name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps.<br/>---"]
  Q["Use backend-review Skill?"]
  S3 ~~~ Q
```

This confirmation step keeps you aware of what context Claude is using. After you confirm, Claude reads the complete file and follows its instructions.

<!-- diagram from video at 01:55 -->
```mermaid
flowchart TB
  K["---<br/>name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps.<br/>---<br/>When testing the backend repository. Take these into account:<br/>1. Project is using FastAPI and has multiple different directories with REST API endpoints."]
  L["2. Has a testing directory that goes by 'tests/'"]
  U["3. Needs database migrations on start"]
  K ~~~ L ~~~ U
  classDef faded opacity:0.35
  class L,U faded
```

Now let's say you clone a Git repository and have an overlapping skill name. Well, which one wins? Here's the priority list.

<!-- diagram from video at 02:11 -->
*(on screen at 02:11: "Enterprise", "Personal", "Project", "Plugins")*

The highest is Enterprise, which lives in the managed settings.

<!-- diagram from video at 02:12 -->
*(on screen at 02:12: "Enterprise", "Personal", "Project", "Plugins"; highlighted: "Enterprise"; dimmed: "Personal", "Project", "Plugins")*

<!-- diagram from video at 02:14 -->
*(on screen at 02:14: "Enterprise", "Personal", "Project", "Plugins", "managed-settings.json"; "managed-settings.json" in small monospace type to the right of the list, at a height between the "Personal" and "Project" rows (not on the highlighted row); highlighted: "Enterprise"; dimmed: "Personal", "Project", "Plugins")*

Two is the personal, which lives in your root directory configuration like we're doing right now.

<!-- diagram from video at 02:16 -->
*(on screen at 02:16: "Enterprise", "Personal", "Project", "Plugins", "~/.claude/skills"; "~/.claude/skills" in small monospace type to the right of the list, at a height between the "Personal" and "Project" rows; highlighted: "Personal"; dimmed: "Enterprise", "Project", "Plugins")*

Three is the project, which is the .claude directory inside of your repository.

<!-- diagram from video at 02:20 -->
*(on screen at 02:20: "Enterprise", "Personal", "Project", "Plugins", "project/.claude/skills"; "project/.claude/skills" in small monospace type to the right of the list, at a height between the "Personal" and "Project" rows; highlighted: "Project"; dimmed: "Enterprise", "Personal", "Plugins")*

And the lowest is the plugins, where you store your plugins that you got online.

<!-- diagram from video at 02:24 -->
*(on screen at 02:24: "Enterprise", "Personal", "Project", "Plugins", "project/.claude/skills"; "project/.claude/skills" still shown, fading out, in small monospace type to the right of the list, at a height between the "Personal" and "Project" rows (not on the highlighted row); highlighted: "Plugins"; dimmed: "Enterprise", "Personal", "Project")*

<!-- diagram from video at 02:25 -->
*(on screen at 02:25: "Enterprise", "Personal", "Project", "Plugins", "project/.claude-plugins/skills"; "project/.claude-plugins/skills" in small monospace type to the right of the list, at a height between the "Personal" and "Project" rows (not on the highlighted row); highlighted: "Plugins"; dimmed: "Enterprise", "Personal", "Project")*

This lets organizations enforce standards while allowing individual customization through differently named skills. If your company has an enterprise code review skill, and you create a personal code review skill, the enterprise version of that takes precedence. To avoid conflicts, use descriptive names. Instead of review, use frontend PR review or security review.

<!-- on-screen at 02:44 -->
*(on screen at 02:44: the editor, zoomed in, on the frontend review skill; lines cut off at the right edge end in "…")*

```text
1  ---
2  name: pr-review
3  description: Reviews a pull request for quality, accessibility, performan…
   reviewing React components, CSS/styles, HTML structure, or any frontend c…
4  ---
5
6  When reviewing frontend code:
7
8  1. Identify the frontend files to review (look for `.tsx`, `.jsx`, `.ts`,…
   in the changes or specified scope)
9
10 2. Analyze each file for the following categories:
```

<!-- on-screen at 02:50 -->
*(on screen at 02:50: line 2 now reads "name: frontend-pr-review"; the rest is unchanged)*

```text
2  name: frontend-pr-review
```

To update a skill, edit its SKILL.md file.

<!-- on-screen at 02:51 -->
*(on screen at 02:51: VS Code titled "SKILL.md — skills"; the SKILLS explorer with "commit-message", "debugging", "documentation" and "pr-description" > "SKILL.md"; the pr-description SKILL.md (the 00:49 text) is open and line 8 is being edited)*

```text
1. Run `git diff main..` to see all changes on this branch
```

Simple. To remove one, delete its directory.

<!-- diagram from video at 02:57 -->
*(on screen at 02:57: VS Code, zoomed in; Explorer "FASTAPI-PROJECT" on the left; open tabs "SKILL.md ...\pr-description U" and a second "SKILL.m" (cut off); breadcrumb ".claude > skills > frontend-review > SKILL.m" (cut off); editor lines cut off at the right edge)*

```text
.claude
  agents
  skills
    frontend-review
    pr-description
  settings.local.json    U
.pytest_cache
.venv
app
frontend
tests
.gitignore
```

```text
1  ---
2  name: frontend-pr-rev
3  description: Reviews
   practices. Use when r
4  ---
5
6  When reviewing fronte
```

<!-- on-screen at 02:58 -->
*(on screen at 02:58: Explorer "FASTAPI-PROJECT", zoomed in; "frontend-review" is right-clicked and a context menu is open)*

```text
New File...                    A
New Folder...                  Shift+A
Reveal in File Explorer        Shift+Alt+R
Open in Integrated Terminal
Share                          >
Find in Folder...
```

<!-- on-screen at 03:00 -->
*(on screen at 03:00: the frontend-review folder is gone: ".claude" > "agents", "skills\pr-description" > "SKILL.md U", "settings.local.json U"; the open tab is "SKILL.md U" with breadcrumb ".claude > skills > pr-description > SKILL.md")*

Restart Claude Code after changes for them to take effect.

<!-- diagram from video at 03:04 -->
*(on screen at 03:04: a Claude Code terminal window, zoomed in)*

```text
● Skill(pr-description)
  ⎿  Successfully loaded skill

● Bash(git diff main...HEAD)
  ⎿  Error: Exit code 128
     fatal: ambiguous argument 'main...HEAD': unknown revision or path
     not in the working tree.
     Use '--' to separate paths from revisions, like this:
     'git <command> [<revision>...] -- [<file>...]'

● Bash(git branch -a && git log --oneline -10)
  ⎿    master
     * sg-221
       remotes/origin/master
     … +7 lines (ctrl+o to expand)

✳ Churning… (esc to interrupt · thinking)
  ⎿  Tip: Use /mobile to get Claude on your phone

❯
  ? for shortcuts
```

Creating a skill means making a directory with a SKILL.md file containing metadata and instructions.

<!-- diagram from video at 03:08 -->
*(on screen at 03:08: a terminal window titled "~" over the editor; the command is typed out)*

```text
❯ mkdir -p ~/.claude/skills/pr-description
```

<!-- visual at 03:10 skipped: live editor UI creating pr-description/SKILL.md; the file's full text is reproduced in the code block under "Creating a Skill" below -->

Claude loads skill names and descriptions at startup, matches incoming requests against those descriptions, and asks for confirmation before loading the full content.

<!-- diagram from video at 03:15 -->
```mermaid
flowchart TD
  S1["name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes."]
  S2["name: frontend-review<br/>description: Reviews frontend code for accessibility issues and ux blunders."]
  S3["name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps."]
  R["Review my REST API for any issues"]
  S1 ~~~ S2 ~~~ S3 ~~~ R
  classDef faded opacity:0.35
  class S1,S3 faded
```

<!-- diagram from video at 03:17 (backend-review bold, the others faded) -->
```mermaid
flowchart TD
  S1["name: pr-review<br/>description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes."]
  S2["name: frontend-review<br/>description: Reviews frontend code for accessibility issues and ux blunders."]
  S3["name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps."]
  R["Review my REST API for any issues"]
  S1 ~~~ S2 ~~~ S3 ~~~ R
  classDef faded opacity:0.35
  class S1,S2 faded
```

<!-- diagram from video at 03:18 -->
```mermaid
flowchart TB
  S3["---<br/>name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps.<br/>---"]
  R["Review my REST API for any issues"]
  S3 ~~~ R
```

<!-- diagram from video at 03:21 -->
```mermaid
flowchart TB
  S3["---<br/>name: backend-review<br/>description: Reviews backend code for security issues and compliance mishaps.<br/>---"]
  Q["Use backend-review Skill?"]
  S3 ~~~ Q
```

Priority rules handle name conflicts. Enterprise overrides personal. Personal overrides project. Project overrides plugins.

<!-- diagram from video at 03:29 -->
*(on screen at 03:29: "Enterprise", "Personal", "Project", "Plugins", shaded darkest (Enterprise) to lightest (Plugins): "Enterprise" and "Personal" dark, "Project" lighter, "Plugins" lightest)*

Edit the SKILL.md file to update a skill and restart Claude Code for changes to take effect.

<!-- visual at 03:33 skipped: end card "claude.com/resources/courses" -->

**Summary:** This video walks through building a skill from scratch — a personal PR description skill that works across all your projects. You'll see exactly how to structure the SKILL.md file, test it, and understand how Claude Code discovers and matches skills to your requests. The video also covers the priority hierarchy that determines which skill wins when names conflict.

### Key takeaways

- A skill is a **directory containing a `SKILL.md` file** with metadata (name, description) in frontmatter and instructions below
- Claude loads **only skill names and descriptions at startup** , then matches incoming requests against those descriptions using semantic matching
- On a match, a skill with only a name, description, and instructions **loads in full without asking you** . If a skill pre-approves tools or adds hooks, Claude Code may ask for your approval first
- Priority for name conflicts: **Enterprise → Personal → Project** . Plugin skills are namespaced, so they load alongside a skill with the same name
- To update a skill, edit its `SKILL.md`. To remove one, delete its directory. Claude Code **picks up the change in the current session** , without a restart. If `~/.claude/skills` is new in this session, run `/reload-skills` after each change

Let's walk through creating a skill from scratch, then look at how Claude Code actually loads and matches skills behind the scenes.

### Creating a Skill

We'll build a personal skill that teaches Claude how to write PR descriptions in a consistent format. Since it's a personal skill, it lives in your home directory and works across all your projects.

First, create a directory for your skill inside the skills folder. The directory name should match your skill name:

mkdir -p ~/.claude/skills/pr-description

Then create a `SKILL.md` file inside that directory. The file has two parts separated by frontmatter dashes:

```markdown
---
name: pr-description
description: Writes pull request descriptions. Use when creating a PR, writing a PR, or when the user asks to summarize changes for a pull request.
---

When writing a PR description:

1. Run `git diff main...HEAD` to see all changes on this branch
2. Write a description following this format:

## What
One sentence explaining what this PR does.

## Why
Brief context on why this change is needed

## Changes
- Bullet points of specific changes made
- Group related changes together
- Mention any files deleted or renamed
```

The **name** identifies your skill. The **description** tells Claude when to use it — this is the matching criteria. Everything after the second set of dashes is the instructions Claude follows when the skill is activated.

![SKILL.md for pr-description open in an editor, beside commit-message, debugging and documentation skill folders.](images/23910a9d33eb.png)

### Testing Your Skill

Claude Code watches your skills directories, so a new skill is available in the current session without a restart. If a new skill doesn't show up, run `/reload-skills`. You can verify your skill is available by checking the available skills list.

![Claude Code Available Skills output, with skills such as "documentation", "debugging", pr-description and commit-message.](images/d0528266edd1.png)

You should see your skill listed. To test it, commit some changes on a branch, because the skill's `git diff` shows only committed work. If your default branch isn't `main`, update that command in the skill. Then say something like "write a PR description for my changes." Claude will indicate it's using the PR description skill, check your diff, and write a description following your template — same format every time.

### How Skill Matching Works

When Claude Code starts, it scans several locations for skills but only loads the **name and description** , not the full content. This is an important detail.

When you send a request, Claude compares your message against the descriptions of all available skills. For example, "explain what this function does" would match a skill described as "explain code with visual diagrams" because the intent overlaps.

Once a match is found, Claude reads the complete `SKILL.md` file and follows its instructions. A skill with only a name, description, and instructions (like `pr-description`) loads without asking you. If a skill pre-approves tools or adds hooks, Claude Code may ask you to approve it first, depending on your permission mode. The video above and the image below show the approval step that Claude Code v2.1.19 removed for skills like `pr-description`.

![Frontmatter for a skill reviewing backend code for security issues and compliance mishaps, and "Use backend-review Skill?".](images/96c5355edb53.png)

### Skill Priority

If you clone a repository that has a skill with the same name as one of your personal skills, which one wins? There's a clear priority order:

1. **Enterprise** — managed settings, highest priority
2. **Personal** — your home directory (`~/.claude/skills`)
3. **Project** — the `.claude/skills` directory inside a repository

This lets organizations enforce standards through enterprise skills while still allowing individual customization. If your company has an enterprise "code-review" skill and you create a personal "code-review" skill with the same name, the enterprise version takes precedence. Skills from installed plugins sit outside this order. They're namespaced as `/plugin-name:skill-name`, so a plugin skill and another skill with the same name both load.

To avoid conflicts, use descriptive names. Instead of just "review," use something like "frontend-review" or "backend-review."

### Updating and Removing Skills

To update a skill, edit its `SKILL.md` file. To remove one, delete its directory. Claude Code picks up the change in the current session, so you don't need to restart. If you ran `/reload-skills` earlier in this session because `~/.claude/skills` was new, run it again after each change.

### Lesson reflection

- What's one task in your daily workflow that you could turn into a skill right now? What would the description look like?
- How might the priority hierarchy affect your team's skill management strategy? Would you rely more on personal or project-level skills?
