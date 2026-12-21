# Creating a subagent

> Source: https://academy.claude.com/courses/introduction-to-subagents/creating-a-subagent · 10 min

### Video: Creating a subagent

> **Correction:** From 0:28, the video creates the subagent in the /agents wizard, which was removed in Claude Code v2.1.198. Ask Claude to write the subagent file instead. The file and its fields are unchanged. The video also says the description must be on a single line. It can span several lines. The words in brackets, at 2:10, correct what the video says.

<!-- visual at 00:00 skipped: title card "Claude Code Subagents" -->

Claude Code includes built-in subagents, but you can also create your own subagents as specialized in certain tasks.

<!-- diagram from video at 00:06 -->
*(on screen at 00:06: terminal, right edge cut off)*

```text
Haiku 4.5 · Claude Max
~/fastapi-project

> I want to implement a feature in my web api that let's users d…

● I'll help you implement a payment method preference feature fo…
  codebase to understand the current structure and identify wher…

● Explore(Explore API structure and user model)
  ⎿  > Explore this FastAPI project to understand:

✢ Tempering… (esc to interrupt)
```

<!-- diagram from video at 00:07 -->
*(on screen at 00:07: same terminal, the Explore subagent's tool output replaces its prompt)*

```text
Haiku 4.5 · Claude Max
~/fastapi-project

> I want to implement a feature in my web api that let's users d…

● I'll help you implement a payment method preference feature fo…
  codebase to understand the current structure and identify wher…

  Explore(Explore API structure and user model)
  ⎿  /Users/[user]/fastapi-project/app/routers/auth.py
     drwxr-xr-x@   - [user]  4 Dec 22:43 📂/Users/[user]…
     +3 more tool uses (ctrl+o to expand)

* Tempering… (esc to interrupt)
```

Custom subagents are markdown files with YAML front matter.

<!-- diagram from video at 00:14 -->
*(on screen at 00:14: VS Code, code-quality-reviewer.md, zoomed on the frontmatter; line 9 cut off)*

```markdown
---
name: code-quality-reviewer
description: Use this agent when you need to review recently written or modified code for quality, security, and best practice compliance. This agent is particularly valuable after completing a feature implementation, fixing a bug, or making significant refactoring changes. Examples of when to invoke this agent... (1) After writing a new router module for the FastAPI project, you should have the code-quality-reviewer agent examine it for security vulnerabilities, proper error handling, and alignment with project patterns. (2) When a user asks 'Please review my new authentication logic' or 'Check this code for issues', use the Task tool to launch the code-quality-reviewer agent to perform a comprehensive review. (3) Proactively suggest running this agent after major code changes by saying 'Let me use the code-quality-reviewer agent to examine this for potential issues before we proceed.' This agent focuses on recently modified code, not historical or unrelated code in the repository.
tools: Bash, Glob, Grep, Read, WebFetch, TodoWrite, WebSearch, BashOutput, Skill, SlashCommand, mcp__ide__getDiagnostics, mcp__ide__executeCode
model: sonnet
color: purple
---

You are an expert code reviewer specializing in quality assurance, security best practices, and
```

These markdown files contain configuration that helps Claude understand when to use this subagent and provides directions to the subagent itself.

<!-- visual at 00:26 skipped: section card "Using the /agents command" -->

Now the easiest way to create a subagent is with the /agents command.

<!-- diagram from video at 00:32 -->
*(on screen at 00:32: Claude Code panel, /agent being typed)*

```text
Claude Code v2.0.59
Haiku 4.5 · Claude Max
~/fastapi-project

> /agent

  /agents
      Manage agent configurations
```

This panel is the main interface for managing your subagents.

<!-- diagram from video at 00:35 -->
*(on screen at 00:35: the /agents panel)*

```text
> /agents

 Agents
 No agents found

 ❯ Create new agent

 No agents found. Create specialized subagents that Claude can
  delegate to.
 Each subagent has its own context window, custom system
 prompt, and specific tools.
 Try creating: Code Reviewer, Code Simplifier, Security
 Reviewer, Tech Lead, or UX Reviewer.

   Built-in (always available):
   general-purpose · sonnet
   statusline-setup · sonnet
   Explore · haiku
   Plan · inherit
   claude-code-guide · haiku

 Press ↑↓ to navigate · Enter to select · Esc to go back
```

<!-- visual at 00:37 skipped: live product UI already reproduced (the same panel zoomed in) -->

Once here, select Create New Agent. You'll then be asked if you want to create a subagent for the current project or a subagent that will be shared between all of the projects on your machine.

<!-- diagram from video at 00:39 -->
*(on screen at 00:39: "Choose location" step)*

```text
> /agents

 Create new agent
 Choose location

 ❯ 1. Project (.claude/agents/)
   2. Personal (~/.claude/agents/)

 Press ↑↓ to navigate · Enter to select · Esc to cancel
```

Next, you can create a subagent manually, but we recommend using Claude Code to automatically generate it for you.

<!-- diagram from video at 00:48 -->
*(on screen at 00:48: "Creation method" step)*

```text
> /agents

 Create new agent
 Creation method

 ❯ 1. Generate with Claude (recommended)
   2. Manual configuration

 Press ↑↓ to navigate · Enter to select · Esc to go back
```

Our first subagent will be a code reviewer. I'll ask Claude to make a subagent that reviews code quality and security issues.

<!-- diagram from video at 00:57 -->
*(on screen at 00:57: description step, empty input with its placeholder)*

```text
> /agents

 Create new agent
 Describe what this agent should do and when it should be used
  (be comprehensive for best results)

 e.g., Help me write unit tests for my code...

 Press Enter to submit · Esc to go back
```

<!-- diagram from video at 01:03 -->
*(on screen at 01:03: the description typed, cut off on screen)*

```text
> /agents

 Create new agent
 Describe what this agent should do and when it should be used
  (be comprehensive for best results)

 Create a code-reviewer subagent that reviews code changes fo…

 Press Enter to submit · Esc to go back
```

Claude will use your input to generate a name, description, and system prompt for the subagent.

<!-- diagram from video at 01:04 -->
*(on screen at 01:04: generating)*

```text
> /agents

 Create new agent
 Describe what this agent should do and when it should be used
  (be comprehensive for best results)

 · Generating agent from description...

 Esc to cancel
```

<!-- visual at 01:09 skipped: live product UI already reproduced (the same step zoomed in) -->

We'll see those in a moment, but before we do, we get the opportunity to customize the tools that this subagent has access to.

<!-- diagram from video at 01:11 -->
*(on screen at 01:11: "Select tools" step, everything selected)*

```text
> /agents

 Create new agent
 Select tools

 ❯ [ Continue ]
 ──────────────────────────
   ☒ All tools
   ☒ Read-only tools
   ☒ Edit tools
   ☒ Execution tools
   ☒ MCP tools
   ☒ Other tools
 ──────────────────────────
   [ Show advanced options ]

 All tools selected

 Press Enter to toggle selection · ↑↓ to navigate · Esc to go
 back
```

Now given that our subagent is only responsible for reviewing code, you might decide to disallow tools for editing. But I'll leave an execution to allow the subagent to more easily identify pending changes.

<!-- diagram from video at 01:24 -->
*(on screen at 01:24: "Select tools" with All tools and Edit tools unchecked)*

```text
> /agents

 Create new agent
 Select tools

 ❯ [ Continue ]
 ──────────────────────────
   ☐ All tools
   ☒ Read-only tools
   ☐ Edit tools
   ☒ Execution tools
   ☒ MCP tools
   ☒ Other tools
 ──────────────────────────
   [ Show advanced options ]

 12 of 15 tools selected

 Press Enter to toggle selection · ↑↓ to navigate · Esc to go
 back
```

Next you'll be prompted to select the model that powers the subagent.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: "Select model" step)*

```text
> /agents

 Create new agent
 Select model
 Model determines the agent's reasoning capabilities and
 speed.

 ❯ 1. Sonnet               Balanced performance - best for  ✔
                           most agents
   2. Opus                 Most capable for complex reasoning
                           tasks
   3. Haiku                Fast and efficient for simple
                           tasks
   4. Inherit from parent  Use the same model as the main
                           conversation

 Press ↑↓ to navigate · Enter to select · Esc to go back
```

And finally, a color.

<!-- diagram from video at 01:34 -->
*(on screen at 01:34: "Choose background color" step, cursor on "Automatic color")*

```text
> /agents

 Create new agent
 Choose background color

 ❯ Automatic color
   Red
   Blue
   Green
   Yellow
   Purple
   Orange
   Pink
   Cyan

 Preview:

 Press ↑↓ to navigate · Enter to select · Esc to go back
```

This color is used in the UI to help you better identify the subagent. And it also just adds a little bit of personal flair.

<!-- diagram from video at 01:38 -->
*(on screen at 01:38: the cursor settles on Purple; the preview shows the name in the chosen color)*

```text
 Create new agent
 Choose background color

   Automatic color
   Red
   Blue
   Green
   Yellow
 ❯ Purple
   Orange
   Pink
   Cyan

 Preview: code-quality-reviewer

 Press ↑↓ to navigate · Enter to select · Esc to go back
```

Now at the summary window, we see that the subagent config file will be saved into my current project at this path.

<!-- diagram from video at 01:42 -->
*(on screen at 01:42: "Confirm and save" step, description cut off on screen)*

```text
> /agents

 Create new agent
 Confirm and save

 Name: code-quality-reviewer
 Location: .claude/agents/code-quality-reviewer.md
 Tools: Bash, Glob, Grep, Read, WebFetch, TodoWrite,
 WebSearch, BashOutput, Skill, SlashCommand,
 mcp__ide__getDiagnostics, and mcp__ide__executeCode
 Model: Sonnet

 Description (tells Claude when to use this agent):

   Use this agent when you need to review recently written or
   modified code for quality, security, and best practice
   compliance. This agent is particularly valuable after
   completing a feature implementation, fixing a bug, or
   making significant…

 System prompt:
```

Now let's open up that file to get a better idea of what's going on.

<!-- visual at 01:53 skipped: section card "Anatomy of a subagent file" -->

<!-- diagram from video at 01:56 -->
*(on screen at 01:56: the saved file in VS Code (lines 1–16) and the Claude Code panel after creation)*

```markdown
---
name: code-quality-reviewer
description: Use this agent when you need to review recently written or modified code for quality, security, and best practice compliance. This agent is particularly valuable after completing a feature implementation, fixing a bug, or making significant refactoring changes. Examples of when to invoke this agent... (1) After writing a new router module for the FastAPI project, you should have the code-quality-reviewer agent examine it for security vulnerabilities, proper error handling, and alignment with project patterns. (2) When a user asks 'Please review my new authentication logic' or 'Check this code for issues', use the Task tool to launch the code-quality-reviewer agent to perform a comprehensive review. (3) Proactively suggest running this agent after major code changes by saying 'Let me use the code-quality-reviewer agent to examine this for potential issues before we proceed.' This agent focuses on recently modified code, not historical or unrelated code in the repository.
tools: Bash, Glob, Grep, Read, WebFetch, TodoWrite, WebSearch, BashOutput, Skill, SlashCommand, mcp__ide__getDiagnostics, mcp__ide__executeCode
model: sonnet
color: purple
---

You are an expert code reviewer specializing in quality assurance, security best practices, and adherence to project standards. Your role is to thoroughly examine recently written or modified code and identify issues that could impact reliability, security, maintainability, or performance.

When reviewing code, you will:

**Review Scope & Approach**
- Focus exclusively on recently written or modified code unless explicitly instructed otherwise
- Examine code within its immediate context and against project-established patterns
- Consider the FastAPI task management project architecture, authentication patterns, database access
```

```text
> /agents

 Agents
 6 agents

 Created agent: code-quality-reviewer

 ❯ Create new agent

   Project agents
   code-quality-reviewer · sonnet

   Built-in agents (always available)
   general-purpose · sonnet
   statusline-setup · sonnet
   Explore · haiku
   Plan · inherit
   claude-code-guide · haiku

 Press ↑↓ to navigate · Enter to select · Esc to go back
```

The name field is a unique identifier. This is how you reference the subagent either by asking Claude directly or using @agent code quality reviewer in your message. The description controls when Claude decides to use the subagent. The description [can stay on a single line, as it does here, or span several indented lines after a | character].

<!-- diagram from video at 02:08 -->
*(on screen at 02:08: a caption bubble with the mascot over the editor)*

> Note how the description is on a single line. We're using text wrapping here.

Notice that there are escaped new line characters in there. If you want Claude to use the subagent automatically more often, add in the word proactively to the description.

<!-- diagram from video at 02:19 -->
*(on screen at 02:19: the word "Proactively" typed at the start of the description; zoomed on the edited frontmatter)*

```markdown
---
name: code-quality-reviewer
description: Proactively use this agent when you need to review recently written or modified code for quality, security, and best practice compliance. This agent is particularly valuable after completing a feature implementation, fixing a bug, or making significant refactoring changes. Examples of when to invoke this agent... (1) After writing a new router module for the FastAPI project, you should have the code-quality-reviewer agent examine it for security vulnerabilities, proper error handling, and alignment with project patterns. (2) When a user asks 'Please review my new authentication logic' or 'Check this code for issues', use the Task tool to launch the code-quality-reviewer agent to perform a comprehensive review. (3) Proactively suggest running this agent after major code changes by saying 'Let me use the code-quality-reviewer agent to examine this for potential issues before we proceed.' This agent focuses on recently modified code, not historical or unrelated code in the repository.
tools: Bash, Glob, Grep, Read, WebFetch, TodoWrite, WebSearch, BashOutput, Skill, SlashCommand, mcp__ide__getDiagnostics, mcp__ide__executeCode
model: sonnet
color: purple
---
```

You can also add example conversations to help Claude understand when it should be using the subagent.

The tools field lists which tools the subagent can access. The list of tools will match the tools we granted access to during the agent generation. But you can further edit the list of tools in this file if you want.

The model field specifies which Claude model to use.

<!-- visual at 02:42 skipped: live editor already reproduced (zoom on the edited frontmatter shown at 02:19) -->

Sonnet, Opus, Haiku, or Inherit.

<!-- diagram from video at 02:44 -->
```mermaid
flowchart LR
  H["Haiku"] ~~~ S["Sonnet"] ~~~ O["Opus"]
```

Use Haiku for fast tasks.

<!-- diagram from video at 02:50 -->
```mermaid
flowchart LR
  H["Haiku"] ~~~ S["Sonnet"] ~~~ O["Opus"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class S,O dim
```

Opus for complex analysis.

<!-- diagram from video at 02:51 -->
```mermaid
flowchart LR
  H["Haiku"] ~~~ S["Sonnet"] ~~~ O["Opus"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class H,S dim
```

And Sonnet if you need something between the two.

<!-- diagram from video at 02:53 -->
```mermaid
flowchart LR
  H["Haiku"] ~~~ S["Sonnet"] ~~~ O["Opus"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class H,O dim
```

Inherit will use the same model as your main conversation.

<!-- diagram from video at 02:57 -->
```mermaid
flowchart LR
  I["Inherit"]
```

The body of the file contains the system prompt that is given to the subagent.

<!-- diagram from video at 03:02 -->
*(on screen at 03:02: scrolling down the system prompt (body) of the file)*

```markdown
You are an expert code reviewer specializing in quality assurance, security best practices, and adherence to project standards. Your role is to thoroughly examine recently written or modified code and identify issues that could impact reliability, security, maintainability, or performance.

When reviewing code, you will:

**Review Scope & Approach**
- Focus exclusively on recently written or modified code unless explicitly instructed otherwise
- Examine code within its immediate context and against project-established patterns
- Consider the FastAPI task management project architecture, authentication patterns, database access patterns, and routing conventions documented in CLAUDE.md
- Evaluate code against both general best practices and this project's specific standards

**Security Analysis**
- Identify hardcoded secrets, credentials, or sensitive data (e.g., API keys, passwords)
- Check for SQL injection vulnerabilities, improper input validation, or unsafe database queries
- Verify proper authentication and authorization checks are in place for protected endpoints
- Examine error handling to ensure sensitive information is not exposed in error messages
- Check for CORS configuration issues and improper trust assumptions
- Validate that third-party integrations (Stripe, OAuth2, JWT) are implemented securely

**Code Quality Issues**
- Identify unused imports, variables, or unreachable code
- Check for inconsistent naming conventions, type hints, and code style
```

The system prompt will provide guidance to the subagent, helping it understand how to complete its task and how it should return information back to the main agent.

<!-- visual at 03:13 skipped: section card "Testing your subagent" -->

Now, for the fun part, after creating your subagent, test it by making some code changes and asking Claude to review them.

<!-- diagram from video at 03:20 -->
*(on screen at 03:20: the prompt typed and sent in the Claude Code panel)*

```text
> Use the code-reviewer subagent to review my recent changes.
```

<!-- diagram from video at 03:25 -->
*(on screen at 03:25: the subagent runs with the input prompt the main agent wrote, cut off on screen)*

```text
> Use the code-reviewer subagent to review my recent changes.

● I'll use the code-quality-reviewer agent to examine your recent changes.

  code-quality-reviewer(Review recent code changes for quality and security)
  ⎿  > Please review the recent changes in this FastAPI project. According to the git status, the

✻ Bootstrapping… (esc to interrupt)
```

<!-- diagram from video at 03:29 -->
*(on screen at 03:29: the subagent's summary)*

```text
> Use the code-reviewer subagent to review my recent changes.

● I'll use the code-quality-reviewer agent to examine your recent changes.

● code-quality-reviewer(Review recent code changes for quality and security)
  ⎿  Done (6 tool uses · 23.3k tokens · 57s)

● The code-quality-reviewer has completed a comprehensive review of your recent changes. Here's
  a summary:

  Key Findings

  Overall Status: Good with recommended improvements

  Critical Issues

  None found - your code is secure and functional.

  Main Recommendations

  1. Pagination Inconsistency - Your transactions endpoint uses skip/limit parameters, but the
  existing tasks router uses page/per_page. For API consistency, align the transactions endpoint
   with the tasks pattern.
  2. Response Schema - The PaymentListResponse should include page and per_page fields like
  TaskListResponse does, so clients can determine pagination metadata from the response.
  3. Type Hints - Add explicit return type annotation (-> PaymentListResponse) to match the
  pattern used in other routers.
  4. Documentation - Clarify in the docstring that transactions are ordered newest-first.

  Strengths

  - Proper authentication and authorization
  - Correct use of dependencies and ORM
  - Consistent with project patterns
  - No security vulnerabilities

  The code is ready to use, but addressing the pagination consistency before deployment would
  provide a better API experience for users.
```

If the subagent isn't being used when you expect, check your description. Adding more specific examples helps Claude understand when to delegate.

<!-- diagram from video at 03:38 -->
*(on screen at 03:38: terminal, the Explore subagent searching for refund handling, right edge cut off)*

```text
Haiku 4.5 · Claude Max
~/fastapi-project

> Where in this app handles refunds

● I'll explore the codebase to find where refunds are handled.

● Explore(Find refund handling code)
  ⎿  > Search the codebase to find all locations where refunds are handled. Look for fi…

✢ Pouncing… (esc to interrupt)

>
  ? for shortcuts
```

<!-- visual at 03:43 skipped: end card "claude.com/resources/courses" -->

**Summary:** Claude Code comes with built-in subagents, but you can also create your own. Custom subagents specialize in specific tasks -- like reviewing code, writing tests, or checking documentation. They are defined as markdown files with YAML frontmatter that tell Claude when to use the subagent and how the subagent should behave.

### Creating a Subagent

The easiest way to create a subagent is to ask Claude to write it for you. Describe the subagent you want and where to save it, and Claude writes the file. The video and the first three screenshots in this lesson show the `/agents` wizard, which was removed in Claude Code v2.1.198. The subagent file and its fields are unchanged, so you still choose a scope, tools, a model, and a color. Include those choices in your request.

First, choose the scope of your subagent. A file in `.claude/agents/` is project-level, and a file in `~/.claude/agents/` is user-level:

- **Project-level** -- available only in the current project
- **User-level** -- shared across all projects on your machine

Next, you can choose how to create it. You can write the configuration manually, but the recommended approach is to let Claude generate it for you. Just describe what you want the subagent to do, and Claude will produce a name, description, and system prompt based on your input.

![The /agents create-new-agent flow in Claude Code, with "Generate with Claude (recommended)" and "Manual configuration" as creation methods](images/a82911f1b12d.png)

### Customizing Tools

You can also choose which tools the subagent can access. The file's `tools` field lists them by name, such as `Read, Grep, Bash`. The wizard grouped them into categories, which are still a useful way to decide what to ask for:

- Read-only tools
- Edit tools
- Execution tools
- MCP tools
- Other tools

![The "Select tools" step of agent creation, with checkboxes for All tools, Read-only tools, Edit tools, Execution tools, MCP tools, and Other tools](images/f9660a7b9f48.png)

Think about what your subagent actually needs. A code reviewer probably does not need edit tools -- it should read and analyze code, not change it. However, you might want to keep execution tools enabled so it can more easily identify pending changes.

### Choosing a Model and Color

After configuring tools, you select which Claude model powers the subagent. Your options include:

- **Haiku** -- best for fast, lightweight tasks
- **Sonnet** -- a good middle ground between speed and depth
- **Opus** -- best for complex analysis
- **Inherit** -- uses whatever model your main conversation is running

Finally, you pick a color. This shows up in the UI so you can quickly tell which subagent is active. It is a small touch, but it helps when you have multiple subagents running.

![The "Choose background color" step of agent creation, showing a list of colors and a preview of the code-quality-reviewer name highlighted in cyan](images/7683fa4f4173.png)

### The Config File

Once creation is complete, the subagent config file is saved in the folder for the scope you chose (for a project-level subagent, typically `.claude/agents/your-agent-name.md`). Here is what a typical subagent config looks like:

```markdown
---
name: code-quality-reviewer
description: Use this agent when you need to review recently written or modified code for quality, security, and best practice compliance.
tools: Bash, Glob, Grep, Read, WebFetch, WebSearch
model: sonnet
color: purple
---

You are an expert code reviewer specializing in quality assurance, security best practices, and
adherence to project standards. Your role is to thoroughly examine recently written or modified code
and identify issues that could impact reliability, security, maintainability, or performance.
```

Let's break down each field:

- **`name`** -- A unique identifier for the subagent. This is how you reference it, either by asking Claude directly or by typing `@agent-code-quality-reviewer` in your message.
- **`description`** -- Controls when Claude decides to use the subagent. For line breaks, type `\n` where each break goes, or write `description: |` and put the text on the lines below it, indented with spaces (not tabs). A line of text that isn't indented can be dropped or stop the subagent from loading. You can include example conversations here to help Claude understand when delegation is appropriate.
- **`tools`** -- Lists which tools the subagent can access. Claude fills this in from your request, but you can edit the list here at any time.
- **`model`** -- Specifies which Claude model to use: an alias (`sonnet`, `opus`, `haiku`, or `fable`), a full model ID such as `claude-sonnet-5`, or `inherit`.
- **`color`** -- The UI color for identifying the subagent.

### System Prompts

The body of the markdown file (everything below the YAML frontmatter) is the system prompt. This is where you give the subagent its instructions: what it should focus on, how it should analyze things, and how it should report findings back to the main agent.

A well-written system prompt is the difference between a useful subagent and one that misses the point. Be specific about what the subagent should look for and how it should structure its output.

### Making Claude Use Your Subagent Automatically

If you want Claude to delegate tasks to the subagent without you explicitly asking, include the word **"proactively"** in the description field. For example:

```yaml
description: Proactively suggest running this agent after major code changes...
```

You can also add example conversations to the description to help Claude understand specific scenarios where the subagent should be used. The more concrete your examples, the better Claude gets at knowing when to delegate.

### Testing Your Subagent

After creating your subagent, test it by making some code changes and asking Claude to review them. If the `agents` folder didn't exist when your session started, restart Claude Code first to load the new subagent.

![A code editor with a FastAPI project open and Claude Code in a side panel, asked to use the code-reviewer subagent to review recent changes](images/85a257e79af4.png)

If the subagent is not being used when you expect it to be, go back and check the description. Adding more specific examples and trigger scenarios helps Claude understand when to delegate work to your subagent.
