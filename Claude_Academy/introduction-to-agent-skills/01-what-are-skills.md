# What are skills?

> Source: https://academy.claude.com/courses/introduction-to-agent-skills/what-are-skills · 9 min

**By the end, you'll be able to:**

- Define what Claude Code skills are and how they work
- Explain where skills live (personal vs. project directories)
- Distinguish between skills, CLAUDE.md, and slash commands
- Identify scenarios where skills are the right customization tool

### What are skills?

### Video: What are skills?

<!-- visual at 00:00 skipped: title card "Claude Code Skills" -->

Correction: The video says slash commands require you to type them. Custom commands have been merged into skills, so Claude can run them on its own too. The words in brackets, at 2:17, correct what the video says.

Every time you explain your team's coding standards to Claude, you're repeating yourself.

<!-- diagram from video at 00:06 -->
*(on screen at 00:06: docs/COMPANY_CODING_STANDARDS.md open in the editor, window title "COMPANY_CODING_STANDARDS.md — fastapi-project", all lines selected; line 20 is the last one visible and is cut off at the window edge)*

```
# Coding Standards

## General Rules

- Use TypeScript strict mode always
- No `any` types unless absolutely necessary and documented why
- Prefer `const` over `let`, never use `var`
- Maximum line length: 100 characters
- Use 2 spaces for indentation, not tabs
- Always use semicolons
- Use single quotes for strings, except when the string contains a single quote

## Naming Conventions

- Variables: camelCase
- Functions: camelCase
- Classes: PascalCase
- Constants: SCREAMING_SNAKE_CASE
- Private properties: prefix with underscore `_privateProperty`
- Boolean variables: prefix with `is`, `has`, `should`, `can` (e.g., `isLoading`, …
```

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: the Claude Code prompt, zoomed in so its left edge is cut off; under the input box the indicator "93 lines selected")*

```
… you implement the frontend to this application? This is our
…pany coding standards: [Pasted text #1 +92 lines]
```

Every PR review, you re-describe how you want feedback structured.

Every commit message, you remind Claude of your preferred format.

<!-- diagram from video at 00:16 -->
*(on screen at 00:16: another Claude Code prompt being typed, zoomed in so the start of the sentence is cut off; above the input box the text "No recent activity")*

```
…anch. Remember, no emojis or verbose wording.
```

And skills fix this.

A skill is a markdown file that teaches Claude how to do something once, and Claude applies that knowledge automatically whenever it's relevant.

<!-- diagram from video at 00:20 -->
*(on screen at 00:20: project tree in the editor, auth.py open beside it; the pointer is on pr-review)*

```
.claude
  agents
  skills
    commit-messa...
    pr-review
.venv
app
  routers
    __init__.py
    auth.py
    payments.py
    tasks.py
```

<!-- diagram from video at 00:21 -->
*(on screen at 00:21: pr-review is clicked open and shows its file; the pointer moves to SKILL.md)*

```
.claude
  agents
  skills
    commit-messa...
    pr-review
      SKILL.md
.venv
app
  routers
    __init__.py
    auth.py
    payments.py
```

<!-- diagram from video at 00:22 -->
*(on screen at 00:22: .claude/skills/pr-review/SKILL.md, lines 1–14; the lines below 14 are cut off)*

```
---
name: pr-review
description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes.
---

When reviewing code in this FastAPI project, check for:

## Code Quality
1. **Readability and clear naming** - Variables, functions, and classes should have descriptive names
2. **Consistent patterns** - Follow the existing router/schema/model patterns in the codebase
3. **No hardcoded secrets** - Ensure API keys, tokens, and secrets use environment variables

## FastAPI Specific
4. **Pydantic schemas** - All request/response bodies should have proper Pydantic models in `schemas.py`
```

<!-- diagram from video at 00:24 -->
*(on screen at 00:24: a Claude Code window floating over auth.py; the request is typed with the indicator "In auth.py" under the input box, sent at about 26 s, and the status line follows)*

```
Can you review the pull request on branch sg-221?

Beboppin'… (esc to interrupt · thinking)

? for shortcuts
```

<!-- diagram from video at 00:28 -->
*(on screen at 00:28: the skill loads under the request; the view then zooms in on these two lines)*

```
Skill(pr-review)
  Successfully loaded skill
```

<!-- visual at 00:30 skipped: section title card "What is a Skill?" -->

Agent skills are folders of instructions, scripts, and resources that agents can discover and use to do things more accurately and efficiently.

With Claude Code, we have the SKILL.md file.

<!-- diagram from video at 00:40 -->
*(on screen at 00:40: project tree, zoomed in; the pointer moves down from skills to pr-review)*

```
.claude
  agents
  skills
    commit-messa...
    pr-review
.venv
app
  routers
    __init__.py
    auth.py
    payments.py
    tasks.py
```

<!-- diagram from video at 00:42 -->
*(on screen at 00:42: pr-review is clicked open and SKILL.md is clicked)*

```
.claude
  agents
  skills
    commit-messa...
    pr-review
      SKILL.md
.venv
app
  routers
    __init__.py
    auth.py
    payments.py
```

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: the view zooms out to the whole editor, window title "SKILL.md — fastapi-project", breadcrumb .claude > skills > pr-review > SKILL.md; the editor shows the same lines 1–14 of SKILL.md as at 00:22; the full explorer tree)*

```
.claude
  agents
  skills
    commit-messa...
    pr-review
      SKILL.md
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
  models.py
  schemas.py
docs
.gitignore
CLAUDE.md
requirements.txt
```

The description is how Claude decides whether to use the skill.

<!-- diagram from video at 00:46 -->
*(on screen at 00:46: the editor blurs except for lines 2 and 3 of SKILL.md; line 3, the description, is highlighted)*

```
name: pr-review
description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes.
```

When you ask Claude to review this PR, it matches your request against available skill descriptions and finds this one.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: the whole editor, window title "auth.py — fastapi-project", with a Claude Code window floating over the code; the request is typed in, indicator "In auth.py", and sent at about 52.5 s; the status line "Beboppin'… (esc to interrupt · thinking)" follows; the auth.py code behind the window is partly covered and not reproduced)*

```
Can you review the pull request on branch sg-221?
```

Claude reads your request, compares it to all available skill descriptions, and activates the ones that match.

<!-- diagram from video at 00:58 -->
*(on screen at 00:58: in the same window the skill loads under the request)*

```
Skill(pr-review)
  Successfully loaded skill
```

<!-- diagram from video at 01:01 -->
*(on screen at 01:01: Claude's first line follows at about 61 s and its first command at about 62.5 s; the command is cut off by the window, ending in "…")*

```
I'll review the pull request on branch sg-221. Let me
first gather information about the changes.

Bash(git fetch origin sg-221 2>/dev/null || git fetch
     --all 2>/dev/null; git log
     origin/master..origin/sg-221 --oneline 2>/dev/null
     || git log master..sg-221 --oneli…)
  Waiting…
```

<!-- visual at 01:03 skipped: section title card "Where Skills live" -->

You can store skills in a few places depending on who needs them.

Personal skills go in the home directory .claude/skills, and follow you across all your projects.

<!-- diagram from video at 01:09 -->
*(on screen at 01:09: terminal in the home directory; the command is typed and completed to .claude/skills)*

```
cd .claude/
```

<!-- diagram from video at 01:11 -->
*(on screen at 01:11: the prompt now shows the folder ~/.claude/skills, the window title too; a note with the mascot types in at the bottom of the terminal)*

```
cd .claude/skills

If you're using Windows, this is in C:/Users/<your-user>/.claude
```

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: the personal skills folder is listed; the listing is drawn as a tree with folder icons)*

```
ls
.
  commit-message
  debugging
  documentation
  pr-description
```

These are your preferences, your commit message style, your documentation format, how you like code explained.

<!-- diagram from video at 01:16 -->
*(on screen at 01:16: typed one after another between about 75 s and 81 s; the window title changes to …/.claude/skills/commit-message)*

```
cd commit-message
ls
.
  SKILL.md
cat SKILL.md
```

<!-- diagram from video at 01:21 -->
*(on screen at 01:21: the output of cat SKILL.md for the personal commit-message skill, shown for about a second; the start of the file is scrolled out of view)*

```
<type>: <short summary>

<optional body explaining why, not what>
(a line of three backticks, closing a code block that starts above the visible part)

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation only
- `refactor`: Code change that neither fixes a bug nor adds a feature
- `test`: Adding or updating tests
- `chore`: Build process, dependencies, or tooling changes

Rules:
- Summary line under 50 characters
- Use imperative mood ("add" not "added")
- No period at the end of the summary
- Body wrapped at 72 characters
```

Project skills go in the .claude/skills inside of the root directory of your repository.

<!-- diagram from video at 01:24 -->
*(on screen at 01:24: project tree, zoomed in; the pointer moves over skills and commit-messa...)*

```
.claude
  agents
  skills
    commit-messa...
    pr-review
.venv
app
  routers
    __init__.py
    auth.py
    payments.py
    tasks.py
```

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: project tree; pr-review is clicked open at about 88 s and the pointer moves to SKILL.md)*

```
.claude
  agents
  skills
    commit-messa...
    pr-review
      SKILL.md
.venv
app
  routers
    __init__.py
    auth.py
    payments.py
```

Anyone who clones the repository gets these skills automatically.

<!-- diagram from video at 01:31 -->
*(on screen at 01:31: a browser on the GitHub page of the private repository "fastapi-project", branch master, "2 Branches", "0 Tags", "4 Commits", "Pull requests 1"; the pointer is on .claude; the account name and the sidebar are not reproduced; the file list and the start of the README below it)*

| Name | Last commit message | Last commit date |
|---|---|---|
| .claude | docs: add README and PR review guidelines | now |
| app | docs: add coding standards and review guidelines | 23 minutes ago |
| docs | docs: add coding standards and review guidelines | 23 minutes ago |
| .gitignore | Add code quality reviewer agent and update project docu… | last month |
| CLAUDE.md | Add code quality reviewer agent and update project docu… | last month |
| README.md | docs: add README and PR review guidelines | now |
| requirements.txt | Initial commit | last month |

```
README

Task Management API

A production-ready task management REST API built with FastAPI, featuring user authentication, task CRUD operations, and Stripe payment integration for subscription tiers.

Features
- User Authentication: JWT-based authentication with OAuth2 password flow
```

<!-- diagram from video at 01:33 -->
*(on screen at 01:33: the .claude folder is opened, path fastapi-project / .claude /)*

| Name | Last commit message | Last commit date |
|---|---|---|
| .. |  |  |
| agents | Add code quality reviewer agent and update project documentation | last month |
| skills | docs: add README and PR review guidelines | now |

<!-- diagram from video at 01:35 -->
*(on screen at 01:35: the skills folder is opened, path fastapi-project / .claude / skills /)*

| Name | Last commit message | Last commit date |
|---|---|---|
| .. |  |  |
| commit-message | docs: add README and PR review guidelines | now |
| pr-review | docs: add README and PR review guidelines | now |

<!-- diagram from video at 01:38 -->
*(on screen at 01:38: the pr-review folder is opened, path fastapi-project / .claude / skills / pr-review /)*

| Name | Last commit message | Last commit date |
|---|---|---|
| .. |  |  |
| SKILL.md | docs: add README and PR review guidelines | now |

<!-- diagram from video at 01:40 -->
*(on screen at 01:40: SKILL.md is opened in Preview, "28 lines (22 loc) · 1.41 KB"; GitHub renders the frontmatter as a table; the page is cut off after item 9)*

| name | description |
|---|---|
| pr-review | Reviews pull requests for code quality. Use when reviewing PRs or checking code changes. |

When reviewing code in this FastAPI project, check for:

Code Quality
1. Readability and clear naming - Variables, functions, and classes should have descriptive names
2. Consistent patterns - Follow the existing router/schema/model patterns in the codebase
3. No hardcoded secrets - Ensure API keys, tokens, and secrets use environment variables

FastAPI Specific
4. Pydantic schemas - All request/response bodies should have proper Pydantic models in schemas.py
5. Dependency injection - Use FastAPI's Depends() for database sessions and authentication
6. Protected routes - Endpoints that need auth should use get_current_active_user dependency
7. HTTP status codes - Use appropriate status codes (201 for creation, 204 for deletion, etc.)

Security
8. SQL injection prevention - Use SQLAlchemy ORM methods, never raw SQL with user input
9. Authentication checks - Verify users can only access their own resources

This is where team standards live, like your company's brand guidelines, preferred fonts, and colors that you use for web design.

<!-- visual at 01:41 skipped: section title card "What makes Skills different?" -->

Claude Code has several ways to customize behavior. Skills are unique because they're automatic and task specific. CLAUDE.md files load into every conversation.

<!-- diagram from video at 01:49 -->
*(on screen at 01:49: "SKILL.md", "CLAUDE.md"; with document icon with a purple top line, document icon, Claude mascot, centred below)*

<!-- diagram from video at 01:53 -->
*(on screen at 01:53: "SKILL.md", "CLAUDE.md"; the CLAUDE.md document icon fades out and the mascot shifts toward SKILL.md; with document icon with a purple top line, Claude mascot)*

If you want Claude to always use TypeScript strict mode, that goes in your CLAUDE.md file.

Skills, on the other hand, load on demand when they match your request.

<!-- diagram from video at 01:59 -->
*(on screen at 01:59: "SKILL.md", "CLAUDE.md"; with document icon with a purple top line, Claude mascot)*

It only loads in the name and description, so it doesn't fill up your entire context window.

<!-- diagram from video at 02:03 -->
*(on screen at 02:03: "SKILL.md", "CLAUDE.md"; the purple top line slides out of the SKILL.md document icon to the right and stays between the two labels; with document icon, purple line, Claude mascot)*

<!-- diagram from video at 02:06 -->
*(on screen at 02:06: "SKILL.md", "CLAUDE.md"; the purple line has faded out; with document icon without its purple top line, Claude mascot)*

Your PR review checklist doesn't need to be in the context when you're debugging. It loads when you actually ask for a review.

[You can type /name to run a skill or a custom command, and Claude can also run either one] when it recognizes the situation.

<!-- diagram from video at 02:16 -->
*(on screen at 02:16: Claude Code in a terminal after /clear; "/pr" is typed and the command menu lists three matches with their descriptions cut off; a tip at the right reads "/ide for Visual Studio C de", cut off)*

```
/clear
  (no content)

/pr
/pr-comments        Get comments from a GitHub pul…
/privacy-settings   View and update your privacy s…
/rewind             Restore the code and/or conver…
```

<!-- diagram from video at 02:18 -->
*(on screen at 02:18: the typing continues to "/pr-review"; the menu now lists one other command)*

```
/pr-review
/security-review    Complete a security review of …
```

<!-- visual at 02:24 skipped: section title card "When to use Skills" -->

Skills work best for specialized knowledge that applies to specific tasks.

<!-- diagram from video at 02:30 -->
*(on screen at 02:30: Claude Code prompt, sent; the status line "Beboppin'… (esc to interrupt · thinking)" is under it)*

```
Can you review the pull request on branch sg-221?
```

<!-- diagram from video at 02:33 -->
*(on screen at 02:33: the skill loads within a second of the request and Claude's first line follows at about 153.5 s)*

```
Skill(pr-review)
  Successfully loaded skill

I'll review the pull request on branch sg-221. Let me
first gather information about the changes.
```

Code review standards your team follows, commit message formats that you prefer, brand guidelines of your organization.

<!-- diagram from video at 02:35 -->
*(on screen at 02:35: the SKILL.md of a commit-message skill in the editor, lines 1–12, zoomed in; line 3 is cut off at the window edge and wraps)*

```
1   ---
2   name: commit-message
3   description: Formats commit messages following project conventions. Us…
    commits or writing commit messages.
4   ---
5
6   Write commit messages following this format:
7
8   ## Structure
9   (three backticks, opening a code block)
10  <type>: <short description>
11
12  <optional body explaining why, not what>
```

If you find yourself explaining the same thing to Claude repeatedly, well, that's a skill waiting to be written.

<!-- diagram from video at 02:39 -->
*(on screen at 02:39: the clip of the Claude Code prompt from 00:08 again, first the typed sentence, then zoomed in after the paste; under the input box the indicator "93 lines selected")*

```
… you implement the frontend to this application? This is our
…pany coding standards: [Pasted text #1 +92 lines]
```

<!-- visual at 02:49 skipped: end card "claude.com/resources/courses" -->

**Summary:** This video introduces skills — reusable markdown files that teach Claude Code how to handle specific tasks automatically. Instead of repeating instructions every time you ask Claude to review a PR or write a commit message, you write a skill once and Claude applies it whenever the task comes up. The video covers what skills are, where they live, and how they compare to other Claude Code customization options.

### Key takeaways

- **Skills are folders of instructions** that Claude Code can discover and use to handle tasks more accurately. Each skill lives in a `SKILL.md` file with a name and description in its frontmatter
- **Claude uses the description to match skills to requests.** When you ask Claude to do something, it compares your request against available skill descriptions and activates the ones that match
- **Personal skills** go in `~/.claude/skills` and follow you across all projects. **Project skills** go in `.claude/skills` inside a repository and are shared with anyone who clones it
- **Skills load on demand** : unlike CLAUDE.md (which loads into every conversation), skills activate automatically when Claude recognizes the situation
- If you find yourself **explaining the same thing to Claude repeatedly** , that's a skill waiting to be written

Every time you explain your team's coding standards to Claude, you're repeating yourself. Every PR review, you re-describe how you want feedback structured. Every commit message, you remind Claude of your preferred format. Skills fix this.

A skill is a markdown file that teaches Claude how to do something once. Claude then applies that knowledge automatically whenever it's relevant.

### What Skills Are

Skills are folders of instructions and resources that Claude Code can discover and use to handle tasks more accurately. Each skill lives in a `SKILL.md` file with a name and description in its frontmatter.

![The pr-review SKILL.md open in a code editor, with review checks such as no hardcoded secrets and Pydantic schemas.](images/8be14e8288bb.png)

The description is how Claude decides whether to use the skill. When you ask Claude to review a PR, it matches your request against available skill descriptions and finds the relevant one. Claude reads your request, compares it to all available skill descriptions, and activates the ones that match.

Here's what a skill's frontmatter looks like:

```yaml
---
name: pr-review
description: Reviews pull requests for code quality. Use when reviewing PRs or checking code changes.
---
```

Below the frontmatter, you write the actual instructions — your review checklist, formatting preferences, or whatever Claude needs to know for that task.

### Where Skills Live

You can store skills in different places depending on who needs them:

- **Personal skills** go in `~/.claude/skills` (your home directory). These follow you across all your projects — your commit message style, your documentation format, how you like code explained.
- **Project skills** go in `.claude/skills` inside the root directory of your repository. Anyone who clones the repo gets these skills automatically. This is where team standards live, like your company's brand guidelines, preferred fonts, and colors for web design.

On Windows, personal skills live in `C:/Users/<your-user>/.claude/skills`.

Project skills get committed to version control alongside your code, so the whole team shares them.

### Skills vs. CLAUDE.md vs. Slash Commands

Claude Code has several ways to customize behavior. Skills load automatically and only for the task at hand. Here's how they compare:

- **CLAUDE.md** files load into every conversation. If you want Claude to always use TypeScript's strict mode, that goes in CLAUDE.md.
- **Skills** load on demand when they match your request. Claude only loads the name and description initially, so they don't fill up your entire context window. Your PR review checklist doesn't need to be in context when you're debugging — it loads when you actually ask for a review.
- **Slash commands** are what you type to run something yourself. The video says they run only when you type them, but custom commands have been [merged into skills](https://code.claude.com/docs/en/skills): you can type `/name` to run a skill or a custom command, and Claude can also run either one when it recognizes the situation. To stop Claude from running one on its own, add `disable-model-invocation: true` to its frontmatter.

When Claude matches a skill to your request, you'll see it load in the terminal:

![After a request to review the pull request on branch sg-221, a Skill pr-review line reads "Successfully loaded skill".](images/40cd804fb581.png)

### When to Use Skills

Skills work best for specialized knowledge that applies to specific tasks:

- Code review standards your team follows
- Commit message formats you prefer
- Brand guidelines for your organization
- Documentation templates for specific types of docs
- Debugging checklists for particular frameworks

The rule of thumb is simple: if you find yourself explaining the same thing to Claude repeatedly, that's a skill waiting to be written.

### Lesson reflection

- Think about your most recent interactions with Claude Code. Which instructions did you find yourself repeating? How might a skill have saved you time?
- Consider your team's workflow. Which standards or processes would benefit most from being encoded as skills?
