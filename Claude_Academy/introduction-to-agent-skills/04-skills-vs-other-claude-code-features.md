# Skills vs. other Claude Code features

> Source: https://academy.claude.com/courses/introduction-to-agent-skills/skills-vs-other-claude-code-features · 6 min

**By the end, you'll be able to:**

- Compare skills to CLAUDE.md, subagents, hooks, and MCP servers
- Choose the right Claude Code customization feature for a given use case
- Design a complementary setup that combines multiple features effectively

### Skills vs. other Claude Code features

### Video: Skills vs. other Claude Code features

<!-- visual at 00:00 skipped: title card -->

Claude Code offers several customization options. Skills, CLAUDE.md, subagents, hooks, MCP servers.

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: a Claude Code docs page, zoomed in on its feature cards; the left part of the page and the cards below "MCP" are cut off)*

```text
ide with setup instructions, examples, and configuration options.

onventions, and        Skills
                       Give Claude domain expertise and
                       reusable workflows

                       MCP
```

<!-- on-screen at 00:07 -->
*(on screen at 00:07: the page zooms out to its "Learn more" section; the cards on the right are cut off)*

```text
Learn more
Each feature has its own guide with setup instructions, examples, a…

CLAUDE.md                                   Skills
Store project context, conventions, and     Give Claude c…
instructions                                reusable work…

Subagents                                   MCP
```

<!-- on-screen at 00:08 -->
*(on screen at 00:08: the page zooms in on the lower cards)*

```text
Subagents                          MCP
Offload work to isolated context   Connec…

Hooks                              Plugins
Automate workflows with hooks      Bundle a…

Marketplaces
```

They solve different problems. Knowing when to use each prevents you from building the wrong thing. So let's run them down.

<!-- visual at 00:16, 00:19 skipped: section card "Skills vs CLAUDE.md" -->

CLAUDE.md loads into every conversation, always. So if you want Claude to use TypeScript strict mode in this project, then put it in your CLAUDE.md file.

<!-- diagram from video at 00:25 -->
*(on screen at 00:25: CLAUDE.md in the editor)*

        # CLAUDE.md
        ## Project Overview
        ## IMPORTANT
        When using TypeScript, A
        ## Development Setup
        ### Initial Setup
        ```bash
        pip install -r requirements.txt
        ```

Skills load on demand when Claude matches a request. Your PR review checklist doesn't need to be in the context when you're writing new code.

<!-- diagram from video at 00:33 -->
```text
Skill: /debugging
Description: Helps debug issues, troubleshoot errors, fix bugs
Skill: /pr-description
Description: Writes pull request descriptions, summarizes changes
Skill: /commit-message
Description: Writes commit messages for your changes
To use a skill, just type the command (e.g., /commit) and I'll
execute it for you.
> Write a PR description for my changes
```

It activates when you ask for a review.

<!-- diagram from video at 00:39 -->
*(on screen at 00:39: the prompt is sent and the skill loads)*

```text
Skill: /commit-message
Description: Writes commit messages for your changes
To use a skill, just type the command (e.g., /commit) and I'll
execute it for you.

❯ Write a PR description for my changes

● Skill(pr-description)
  ⎿ Successfully loaded skill

✳ Churning… (esc to interrupt · thinking)
  ⎿ Tip: Use /mobile to get Claude on your phone

❯
  ? for shortcuts
```

<!-- diagram from video at 00:40 -->
*(on screen at 00:40: "CLAUDE.md", "Skills")*

So use CLAUDE.md for project-wide standards that always apply, constraints like never modify the database schema, framework preferences, and coding style.

<!-- diagram from video at 00:45 (first CLAUDE.md bullet) -->
```mermaid
flowchart LR
  subgraph C["CLAUDE.md"]
    c1["Project wide standards that always apply"]
  end
  S["Skills"]
```

<!-- diagram from video at 00:48 (second CLAUDE.md bullet added) -->
```mermaid
flowchart LR
  subgraph C["CLAUDE.md"]
    c1["Project wide standards that always apply"]
    c2["Constraints like #quot;never modify the database schema#quot;"]
  end
  S["Skills"]
```

<!-- diagram from video at 00:51 (third CLAUDE.md bullet added; the Skills column is still empty) -->
```mermaid
flowchart LR
  subgraph C["CLAUDE.md"]
    c1["Project wide standards that always apply"]
    c2["Constraints like #quot;never modify the database schema#quot;"]
    c3["Framework preferences and coding style"]
  end
  S["Skills"]
```

Then use skills for task-specific expertise, knowledge that's only relevant sometimes, and detailed procedures that would clutter every conversation.

<!-- diagram from video at 00:56 (first Skills bullet) -->
```mermaid
flowchart LR
  subgraph C["CLAUDE.md"]
    c1["Project wide standards that always apply"]
    c2["Constraints like #quot;never modify the database schema#quot;"]
    c3["Framework preferences and coding style"]
  end
  subgraph S["Skills"]
    s1["Task-specific expertise"]
  end
```

<!-- diagram from video at 00:57 (second Skills bullet added) -->
```mermaid
flowchart LR
  subgraph C["CLAUDE.md"]
    c1["Project wide standards that always apply"]
    c2["Constraints like #quot;never modify the database schema#quot;"]
    c3["Framework preferences and coding style"]
  end
  subgraph S["Skills"]
    s1["Task-specific expertise"]
    s2["Knowledge that's only relevant sometimes"]
  end
```

<!-- diagram from video at 01:00 (third Skills bullet added; both columns complete) -->
```mermaid
flowchart LR
  subgraph C["CLAUDE.md"]
    c1["Project wide standards that always apply"]
    c2["Constraints like #quot;never modify the database schema#quot;"]
    c3["Framework preferences and coding style"]
  end
  subgraph S["Skills"]
    s1["Task-specific expertise"]
    s2["Knowledge that's only relevant sometimes"]
    s3["Detailed procedures that would clutter every conversation"]
  end
```

<!-- visual at 01:04 skipped: section card "Skills vs subagents" -->

Skills add knowledge to your current conversation. When a skill activates, its instructions join the existing context. Subagents run in a separate context.

<!-- on-screen at 01:10 -->
*(on screen at 01:10: VS Code with the subagent file `.claude/agents/code-quality-reviewer.md` on the left and the Claude Code panel on the right)*

```text
2  name: code-quality-reviewer
3  description: Proactively use this agent when you need to review recently
   written or modified code for quality, security, and best practice
   compliance. This agent is particularly valuable after completing a
   feature implementation, fixing a bug, or making significant refactoring
   changes. You must tell the agent precisely which files you want it to
   review. Examples of when to invoke this agent... (1) After writing a new
   router module for the FastAPI project, you should have the
   code-quality-reviewer agent examine it for security vulnerabilities,
   proper error handling, and alignment with project patterns. (2) When a
   user asks 'Please review my new authentication logic' or 'Check this
   code for issues', use the Task tool to launch the code-quality-reviewer
   agent to perform a comprehensive review. (3) Proactively suggest running
   this agent after major code changes by saying 'Let me use the
   code-quality-reviewer agent to examine this for potential issues before
   we proceed.' This agent focuses on recently modified code, not
   historical or unrelated code in the repository.
4  tools: Bash, Glob, Grep, Read, WebFetch, TodoWrite, WebSearch,
   BashOutput, Skill, SlashCommand, mcp__ide__getDiagnostics,
   mcp__ide__executeCode
5  model: sonnet
```

```text
> Use the @agent-code-quality-reviewer

• code-quality-reviewer(Review code quality)
  ⎿  > Review the recently modified code in this FastAPI project

✻ Herding… (esc to interrupt)

>
  ? for shortcuts
```

<!-- on-screen at 01:12 -->
*(on screen at 01:12: zoomed in on the panel, with the prompt the subagent received)*

```text
> /clear
  ⎿  (no content)

> Use the @agent-code-quality-reviewer

  code-quality-reviewer(Review code quality)
  ⎿  Prompt:
       Review the recently modified code in this FastAPI project
       for code quality, security, and best practices.

       Based on the git status, the modified file is:
       - app/routers/users.py

       Please perform a comprehensive code review focusing on:
       1. Security vulnerabilities (especially important for
       user-related endpoints)
       2. Code quality and adherence to FastAPI/Pydantic best
       practices
       3. Error handling
       4. Input validation
       5. Any potential issues with the
       authentication/authorization logic
       6. Alignment with the project patterns described in
       CLAUDE.md

       Read the modified file and provide a detailed review with
       specific recommendations.

     > Review the recently modified code in this FastAPI project
     ctrl+b to run in background
```

<!-- on-screen at 01:13 -->
*(on screen at 01:13: the same view; a drawn arrow points at item 2, and a caption with the mascot reads "You can learn more about subagents in our Subagents videos.")*

They receive a task, work on it independently, and return results. They're isolated from the main conversation.

<!-- diagram from video at 01:20, 01:22 -->
*(on screen at 01:20: "Subagents", "Skills")*

Use subagents when you want to delegate a task to a separate execution context.

<!-- diagram from video at 01:23 (first Subagents bullet) -->
```mermaid
flowchart LR
  subgraph A["Subagents"]
    a1["You want to delegate a task to a separate execution context"]
  end
  S["Skills"]
```

You need different tool access than the main conversation does.

<!-- diagram from video at 01:27 (second Subagents bullet added) -->
```mermaid
flowchart LR
  subgraph A["Subagents"]
    a1["You want to delegate a task to a separate execution context"]
    a2["You need different tool access than the main conversation"]
  end
  S["Skills"]
```

You want isolation between delegated work and your main context.

<!-- diagram from video at 01:31, 01:33 (third Subagents bullet added; the Skills column is still empty) -->
```mermaid
flowchart LR
  subgraph A["Subagents"]
    a1["You want to delegate a task to a separate execution context"]
    a2["You need different tool access than the main conversation"]
    a3["You want isolation between delegated work and main context"]
  end
  S["Skills"]
```

Use skills when you want to enhance Claude's knowledge for the current task.

<!-- diagram from video at 01:36 (first Skills bullet) -->
```mermaid
flowchart LR
  subgraph A["Subagents"]
    a1["You want to delegate a task to a separate execution context"]
    a2["You need different tool access than the main conversation"]
    a3["You want isolation between delegated work and main context"]
  end
  subgraph S["Skills"]
    s1["You want to enhance Claude's knowledge for the current task"]
  end
```

The expertise applies throughout a conversation.

<!-- diagram from video at 01:39 (second Skills bullet added; both columns complete) -->
```mermaid
flowchart LR
  subgraph A["Subagents"]
    a1["You want to delegate a task to a separate execution context"]
    a2["You need different tool access than the main conversation"]
    a3["You want isolation between delegated work and main context"]
  end
  subgraph S["Skills"]
    s1["You want to enhance Claude's knowledge for the current task"]
    s2["The expertise applies throughout a conversation"]
  end
```

<!-- visual at 01:41, 01:43 skipped: section card "Skills vs hooks" -->

Hooks fire on events. A hook might run a linter every time Claude saves a file, or validate input before certain tool calls.

<!-- diagram from video at 01:46 -->
```text
> Add a comment to app/auth.py at the top of the file
● Reading 1 file… (ctrl+o to expand)
✢ Befuddling… (thinking)
```

<!-- on-screen at 01:49 -->
*(on screen at 01:49: the edit starts and the hook runs first; the rest is dimmed)*

```text
> Add a comment to app/auth.py at the top of the file

● Read 1 file (ctrl+o to expand)

  Update(app\auth.py)
  ⎿  Running PreToolUse hook…

✻ Befuddling… (thought for 1s)
```

<!-- on-screen at 01:51 -->
*(on screen at 01:51: everything but the hook line is blurred; behind it Claude asks "Do you want to make this edit to auth.py?")*

```text
● Update(app\auth.py)
  ⎿  Running PreToolUse hook…
```

They're all event-driven, while skills, they're request-driven. They activate based on what you're asking.

<!-- diagram from video at 01:57 -->
*(on screen at 01:57: "Hooks", "Skills")*

So use hooks for operations that should run on every file save, validation before specific tool calls, or automated side effects of Claude's actions.

<!-- diagram from video at 02:00 (first Hooks bullet) -->
```mermaid
flowchart LR
  subgraph H["Hooks"]
    h1["Operations that should run on every file save"]
  end
  S["Skills"]
```

<!-- diagram from video at 02:03 (second Hooks bullet added) -->
```mermaid
flowchart LR
  subgraph H["Hooks"]
    h1["Operations that should run on every file save"]
    h2["Validation before specific tool calls"]
  end
  S["Skills"]
```

<!-- diagram from video at 02:06 (third Hooks bullet added; the Skills column is still empty) -->
```mermaid
flowchart LR
  subgraph H["Hooks"]
    h1["Operations that should run on every file save"]
    h2["Validation before specific tool calls"]
    h3["Automated side effects of Claude's actions"]
  end
  S["Skills"]
```

Then use skills for knowledge that informs how Claude handles requests, guidelines that affect Claude's reasoning.

<!-- diagram from video at 02:09 (first Skills bullet) -->
```mermaid
flowchart LR
  subgraph H["Hooks"]
    h1["Operations that should run on every file save"]
    h2["Validation before specific tool calls"]
    h3["Automated side effects of Claude's actions"]
  end
  subgraph S["Skills"]
    s1["Knowledge that informs how Claude handles requests"]
  end
```

<!-- diagram from video at 02:12 (second Skills bullet added; both columns complete) -->
```mermaid
flowchart LR
  subgraph H["Hooks"]
    h1["Operations that should run on every file save"]
    h2["Validation before specific tool calls"]
    h3["Automated side effects of Claude's actions"]
  end
  subgraph S["Skills"]
    s1["Knowledge that informs how Claude handles requests"]
    s2["Guidelines that affect Claude's reasoning"]
  end
```

<!-- visual at 02:14 skipped: section card "Combining them all" -->

A typical setup might include a CLAUDE.md file for always-on project standards, skills for task-specific expertise, hooks for automated operations.

<!-- diagram from video at 02:17 -->
*(on screen at 02:17: CLAUDE.md in the editor, scrolled)*

        This is a **production-ready task management API** built with FastAPI that
        authentication, task management, payment processing with Stripe, and subsc
        API uses SQLite for storage and JWT tokens for authentication.
        ## IMPORTANT
        Always use `pydantic
        ## Development Setup
        ### Initial Setup
        ```bash
        pip install -r requirements.txt
        ```

<!-- on-screen at 02:20 -->
*(on screen at 02:20: a terminal tab "Repository Overview")*

```text
  Claude Code v2.1.31
  Opus 4.5 · Claude Max
  ~\fastapi-project

❯ /clear
  ⎿  (no content)

❯ I just downloaded this repository, can you show me around?

✻ Percolating…
  ⎿  Tip: Use /mobile to get Claude on your phone

❯
  esc to interrupt
```

<!-- on-screen at 02:21 -->
*(on screen at 02:21: the skill asks for permission)*

```text
❯ I just downloaded this repository, can you show me around?

● Skill(codebase-onboarding)
  ⎿  Initializing…

Use skill "codebase-onboarding"?
Claude may use instructions, code, or files from this Skill.

  Helps new developers understand this codebase. Use when someone asks about project
  structure, where to find things, how the system works, or needs orientation to the FastAPI
   task management API.

Do you want to proceed?
❯ 1. Yes
  2. Yes, and don't ask again for codebase-onboarding in C:\Users\[user]\fastapi-project
  3. No

Esc to cancel · Tab to amend
```

<!-- on-screen at 02:22, 02:23 -->
*(on screen at 02:22: the hook terminal from 01:49 again, then blurred with the edit prompt as at 01:51)*

Each handles its own specialty. Don't force everything into skills when another option fits best. You can use multiple at a time.

Skills provide automatic task-specific expertise.

<!-- on-screen at 02:32 -->
*(on screen at 02:32: a SKILL.md for `pr-description` being written in VS Code)*

```text
1  ---
2  name: pr-description
3  description: Writes pull request descriptions. Use when create a PR, writing a
4  ---
```

CLAUDE.md is for always-on instructions.

<!-- diagram from video at 02:37 -->
*(on screen at 02:37: CLAUDE.md in the editor)*

        # CLAUDE.md
        ## Project Overview
        ## IMPORTANT
        When using TypeScript, A
        ## Development Setup
        ### Initial Setup
        ```bash
        pip install -r requirements.txt
        ```

Subagents run in isolated contexts.

<!-- on-screen at 02:41 -->
*(on screen at 02:41: the Claude Code panel starts the Explore subagent)*

```text
> Can you use the explorer subagent to find where a JWT is validated?

● Explore(Find JWT validation code)
  ⎿  > Find where JWT tokens are validated in this FastAPI codebase. Look for

✻ Finagling… (esc to interrupt · thought for 1s)
  ⎿  Tip: Use alt+v to paste images from your clipboard

>
  ? for shortcuts
```

Hooks fire on events.

<!-- on-screen at 02:43 -->
*(on screen at 02:43: the PreToolUse hook in `.claude/settings.json`; line 5 is hidden behind the sticky header and line 9 runs off the right edge)*

```text
2    "hooks": {
3      "PreToolUse": [
4        {
6          "hooks": [
7            {
8              "type": "command",
9              "command": "powershell.exe -NoProfile -Execu…
               hooks/protect-files.ps1\""
10           }
11         ]
```

MCP provides external tools.

<!-- on-screen at 02:45 -->
*(on screen at 02:45: `/mcp` in a terminal; the prompt line above shows the user, the folder, the branch and a clock)*

```text
  Claude Code v2.1.31
  Opus 4.5 · Claude Max
  ~\fastapi-project

❯ /mcp
────────────────────────────────────────
Manage MCP servers
1 server

  Built-in MCPs (always available)
❯ plugin:context7:context7 · ✔ connected

https://code.claude.com/docs/en/mcp for help

↑↓ to navigate · Enter to confirm · Esc to cancel
```

Use skills when you have knowledge that Claude should apply automatically when the topic is relevant and combine them with other features for comprehensive customization.

<!-- visual at 02:56, 02:59 skipped: end card "claude.com/resources/courses" -->

**Summary:** Claude Code offers several customization options, and choosing the wrong one can lead to unnecessary complexity. This video breaks down when to use skills versus CLAUDE.md, subagents, hooks, and MCP servers. You'll learn the key differences between each option and how they complement each other in a typical development setup.

### Key takeaways

- **CLAUDE.md** loads into every conversation and is best for always-on project standards. **Skills** load on demand and are best for task-specific expertise
- **Subagents** run in isolated execution contexts — use them for delegated work. **Skills** add knowledge to your current conversation
- **Hooks** are event-driven (fire on file saves, tool calls). **Skills** are request-driven (activate based on what you're asking)
- **MCP servers** provide external tools and integrations — a different category entirely from skills
- Each feature handles its own specialty — **combine them** rather than forcing everything into one approach

Claude Code offers several customization options: Skills, CLAUDE.md, subagents, hooks, and MCP servers. They solve different problems, and knowing when to use each prevents you from building the wrong thing. Let's break them down.

### CLAUDE.md vs Skills

CLAUDE.md loads into every conversation, always. If you want Claude to use TypeScript strict mode in your project, put it in your CLAUDE.md file.

Skills load on demand. When Claude matches a request to a skill, that skill's instructions join the conversation. Your PR review checklist doesn't need to be in context when you're writing new code — it activates when you ask for a review.

![Side-by-side comparison of what belongs in CLAUDE.md and what belongs in Skills, listed below.](images/5b601bf3261d.png)

**Use CLAUDE.md for:**

- Project-wide standards that always apply
- Constraints like "never modify the database schema"
- Framework preferences and coding style

**Use Skills for:**

- Task-specific expertise
- Knowledge that's only relevant sometimes
- Detailed procedures that would clutter every conversation

### Skills vs Subagents

Skills add knowledge to your current conversation. When a skill activates, its instructions join the existing context.

Subagents run in a separate context. They receive a task, work on it independently, and return results. They're isolated from the main conversation.

**Use Subagents when:**

- You want to delegate a task to a separate execution context
- You need different tool access than the main conversation
- You want isolation between delegated work and your main context

**Use Skills when:**

- You want to enhance Claude's knowledge for the current task
- The expertise applies throughout a conversation

### Skills vs Hooks

Hooks fire on events. A hook might run a linter every time Claude saves a file, or validate input before certain tool calls. They're event-driven.

Skills are request-driven. They activate based on what you're asking.

**Use Hooks for:**

- Operations that should run on every file save
- Validation before specific tool calls
- Automated side effects of Claude's actions

**Use Skills for:**

- Knowledge that informs how Claude handles requests
- Guidelines that affect Claude's reasoning

### Putting It All Together

A typical setup might include:

- **CLAUDE.md** — always-on project standards
- **Skills** — task-specific expertise that loads on demand
- **Hooks** — automated operations triggered by events
- **Subagents** — isolated execution contexts for delegated work
- **MCP servers** — external tools and integrations

Each handles its own specialty. Don't force everything into skills when another option fits better — and you can use multiple at a time. Skills provide automatic task-specific expertise, CLAUDE.md is for always-on instructions, subagents run in isolated contexts, hooks fire on events, and MCP provides external tools.

Use skills when you have knowledge that Claude should apply automatically when the topic is relevant, and combine them with other features for comprehensive customization.

### Lesson reflection

- Look at your current CLAUDE.md file. Is there anything in it that would work better as a skill (loaded only when relevant)?
- Think about your team's development workflow. Which combination of Claude Code features (skills, hooks, subagents, MCP) would address your most common pain points?
