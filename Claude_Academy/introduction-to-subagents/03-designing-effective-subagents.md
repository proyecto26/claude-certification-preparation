# Designing effective subagents

> Source: https://academy.claude.com/courses/introduction-to-subagents/designing-effective-subagents · 10 min

### Video: Designing effective subagents

<!-- visual at 00:00 skipped: title card "Claude Code Subagents" -->

<!-- diagram from video at 00:07 -->
*(on screen at 00:07: terminal, the subagent's input prompt collapsed to one line, cut off at the right)*

```text
> please use the @agent-code-quality-reviewer to review my code

● code-quality-reviewer(Review code quality)
  ⎿  > The user wants a comprehensive code review of their FastAPI project. Based on the git st…

✶ Stewing… (esc to interrupt)
```

<!-- diagram from video at 00:09 -->
*(on screen at 00:09: same run, the input prompt expanded, cut off at the right and bottom)*

```text
> please use the @agent-code-quality-reviewer to review my code

● code-quality-reviewer(Review code quality)
  ⎿  Prompt:
       The user wants a comprehensive code review of their FastAPI project. Based on the git st…
        they have modified files on the `profile-change` branch:

       Modified files:
       - `.claude/agents/code-quality-reviewer.md` (staged)
       - `app/routers/users.py` (unstaged modification)

       New untracked files:
       - `.claude/agents/code-quality-reviewer-next.md`
       - `.claude/agents/web-research-citator.md`
       - `.claude/settings.local.json`
       - `code-quality-reviewer-formatted.md`

       The recent commit message indicates: "Enhance user profile management with additional fi…
       and password change functionality"

       Please perform a thorough code quality review focusing on:
```

<!-- visual at 00:10 skipped: section card "Subagent config" -->

First, let's get a better idea of how some of the data in the subagent config file is used.

<!-- diagram from video at 00:15 -->
*(on screen at 00:15: VS Code, code-quality-reviewer.md, lines 2–5 of the frontmatter)*

```markdown
name: code-quality-reviewer
description: Proactively use this agent when you need to review recently written or modified code for quality, security, and best practice compliance. This agent is particularly valuable after completing a feature implementation, fixing a bug, or making significant refactoring changes. You must tell the agent precisely which files you want it to review. Examples of when to invoke this agent... (1) After writing a new router module for the FastAPI project, you should have the code-quality-reviewer agent examine it for security vulnerabilities, proper error handling, and alignment with project patterns. (2) When a user asks 'Please review my new authentication logic' or 'Check this code for issues', use the Task tool to launch the code-quality-reviewer agent to perform a comprehensive review. (3) Proactively suggest running this agent after major code changes by saying 'Let me use the code-quality-reviewer agent to examine this for potential issues before we proceed.' This agent focuses on recently modified code, not historical or unrelated code in the repository.
tools: Bash, Glob, Grep, Read, WebFetch, TodoWrite, WebSearch, BashOutput, Skill, SlashCommand, mcp__ide__getDiagnostics, mcp__ide__executeCode
model: sonnet
```

Whenever you send a message to the main context window agent, the name and description of each subagent is included in the system prompt. So if you want to better control when the main agent launches a subagent automatically, you should modify the name and description.

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: the Claude Code panel, the prompt sent)*

```text
> Use the @agent-code-quality-reviewer

✻ Herding… (esc to interrupt)
```

Next, remember that when a subagent is launched, the main agent writes an input prompt.

<!-- diagram from video at 00:34 -->
*(on screen at 00:34: the panel zoomed in, the input prompt the main agent wrote)*

```text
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

When writing this input prompt, it uses the description as guidance. So if you want to better control when the main agent launches a subagent automatically, you should modify the name and description.

<!-- visual at 00:48 skipped: section card "Write descriptions that modify the input prompt" -->

Let's consider our review subagent again.

<!-- visual at 00:54 skipped: live product UI already reproduced (the same run and input prompt as at 00:34, zoomed) -->

Right now, when the main agent runs the subagent, the subagent is given an input prompt telling it to use git diff to find the current changes. If we wanted the main agent to more reliably tell the subagent exactly which files to review, we would update the description: "You must tell the agent precisely which files you want it to review." Now, if we ask Claude to run the code reviewer agent, we'll see a different input.

<!-- diagram from video at 01:07 -->
*(on screen at 01:07: VS Code, the Claude Code panel ends the review with)*

```text
- No audit logging for sensitive operations
- Account deactivation doesn't invalidate active tokens
- Missing input sanitization for fields like bio and
avatar_url

Positive Change Noted:

- The HTTP method for password change was correctly updated
 from POST to PUT

High Priority Recommendations:

1. Add rate limiting (especially on password change)
2. Implement stronger password validation
3. Add proper error handling with rollback logic
4. Add audit logging for sensitive operations

Security Status:

- ✅ Authentication properly required on all endpoints
- ✅ Password verification before changes
- ✅ Passwords properly hashed
- ⚠️Weak password requirements
- ❌ No rate limiting
- ❌ No audit logging

Verdict: Conditionally approved for development/staging.
Requires security enhancements before production
deployment.
```

<!-- visual at 01:10 skipped: live editor already reproduced (the sentence typed into the description, as shown at 00:15) -->

<!-- diagram from video at 01:18 -->
*(on screen at 01:18: terminal, a new request)*

```text
> Please review the code changes in my project with @agent-code-quality-reviewer

✻ Deliberating… (esc to interrupt)
```

<!-- diagram from video at 01:22 -->
*(on screen at 01:22: the subagent's input prompt expanded, cut off at the bottom)*

```text
> Please review the code changes in my project with @agent-code-quality-reviewer

  code-quality-reviewer(Review code changes)
  ⎿  Prompt:
       Please review the code changes in this project. Based on the git status, the following files
       have been modified or added:

       Modified files:
       - .claude/agents/code-quality-reviewer.md
       - app/routers/users.py

       New/untracked files:
       - .claude/agents/code-quality-reviewer-next.md
       - .claude/agents/web-research-citator.md
       - .claude/settings.local.json

       Focus your review on the code changes, particularly app/routers/users.py which is the main
       application code change. Review for:
       1. Code quality and best practices
       2. Security vulnerabilities
       3. Error handling
       4. Alignment with the project's patterns (FastAPI, SQLAlchemy, Pydantic)
       5. Any potential issues or improvements

       The project is a FastAPI task management API with user authentication, as described in the
```

You can also influence what the main thread tells the subagent through the description. So adding "return sources that can be cited" to a web search subagent's description causes the main thread to include that instruction when delegating the task.

<!-- diagram from video at 01:29 -->
*(on screen at 01:29: VS Code, web-research-citator.md, lines 1–3)*

```markdown
---
name: web-research-citator
description: Use this agent when you need to find authoritative sources, gather evidence for claims, research unfamiliar topics, verify information with citations, or compile references for documentation. This agent proactively searches for and validates sources that can be properly cited. Return sources that can be cited. \n\nExamples:\n\n<example>\nContext: User asks about a technical concept that requires authoritative backing.\nuser: "What are the best practices for JWT token expiration times?"\nassistant: "I'll use the web-research-citator agent to find authoritative sources on JWT token expiration best practices that we can cite.
"\n<commentary>\nSince the user is asking about best practices that
```

<!-- diagram from video at 01:33 -->
*(on screen at 01:33: the Claude Code panel runs the subagent)*

```text
● web-research-citator(Research JWT best practices for FastAPI)
  ⎿  > Research and find authoritative sources on best practices for

     ctrl+b to run in background

✻ Discombobulating… (esc to interrupt)
  ⎿  Tip: Run claude --continue or claude --resume to resume a
     conversation
```

<!-- diagram from video at 01:35 -->
*(on screen at 01:35: its input prompt expanded)*

```text
● web-research-citator(Research JWT best practices for FastAPI)
  ⎿  Prompt:
       Research and find authoritative sources on best practices for
       implementing JWT (JSON Web Tokens) in a FastAPI project.

       Focus on:
       1. Security best practices for JWT implementation
       2. Token expiration and refresh token patterns
       3. Secret key management (environment variables, key rotation)
       4. Password hashing recommendations
       5. OAuth2 integration with FastAPI
       6. Common security pitfalls to avoid

       Please provide properly cited sources from official
       documentation, security research papers, OWASP guidelines, and
       reputable developer resources. I need sources I can reference
       for improving a production FastAPI API that currently has
       hardcoded secrets.

     > Research and find authoritative sources on best practices for
     ctrl+b to run in background
```

<!-- visual at 01:39 skipped: section card "Define an output format" -->

The most important improvement that you can make is defining an output format in the system prompt.

<!-- diagram from video at 01:45 -->
*(on screen at 01:45: the output format in the Markdown preview, right edge cut off)*

```text
• Incomplete error handling or improper HTTP status codes
• Performance concerns (N+1 queries, inefficient algorithms)
• Missing test coverage or testability concerns

Output Format Provide your review in a structured format:

1. Summary: Brief overview of what you reviewed and overall assessment (e.g., "Good, minor issu…
   found" or "Significant security concerns")
2. Critical Issues: Any security vulnerabilities, data integrity risks, or logic errors that must be fixe…
   immediately
3. Major Issues: Quality problems, architecture misalignment, or significant performance concern…
4. Minor Issues: Style inconsistencies, documentation gaps, or minor optimizations
5. Recommendations: Suggestions for improvement, refactoring opportunities, or best practices t…
   apply
6. Approval Status: Clear statement of whether the code is ready to merge/deploy or requires
   changes

Decision Framework
```

This creates natural stopping points for the subagent. Without a defined output format, subagents struggle to decide when enough research has been done, and they tend to run much longer than subagents are given an output format.

<!-- diagram from video at 01:55 -->
*(on screen at 01:55: a copy of the reviewer without the output format, running in the panel)*

```text
> Review my code in its current state @agent-code-quality-reviewer-no-of

● I'll launch the code-quality-reviewer-no-of agent to review the code
  changes in your current branch.

● code-quality-reviewer-no-of(Review code quality)
  ⎿  Waiting… diff master...profile-change --
     (No content)
     +6 more tool uses (ctrl+o to expand)
     ctrl+b to run in background

✢ Shimmying… (esc to interrupt · 1m 32s · ↓ 238 tokens)
```

<!-- diagram from video at 01:57 -->
*(on screen at 01:57: zoom on the two finished runs; "1m 7s" marked green and "1m 36s" red)*

```text
● code-quality-reviewer(Review code quality)
  ⎿  Done (5 tool uses · 20.1k tokens · 1m 7s)

● code-quality-reviewer-no-of(Review code quality)
  ⎿  Done (7 tool uses · 23.6k tokens · 1m 36s)
```

<!-- visual at 02:02 skipped: section card "Report obstacles" -->

When a subagent discovers a workaround to some issue like solving a dependency issue or finding that a certain command needs particular flags, these details should appear in the summary. Otherwise, the main thread has to rediscover the same solutions. Obstacles encountered: any setup issues, workarounds discovered, or environment quirks, commands that needed special flags or configuration, dependencies or imports that cause problems.

<!-- diagram from video at 02:20 -->
*(on screen at 02:20: code-quality-reviewer.md, lines 53–64, with the new item 7)*

```markdown
Provide your review in a structured format:
1. **Summary**: Brief overview of what you reviewed and overall assessment (e.g., "Good, minor issues found" or "Significant security concerns")
2. **Critical Issues**: Any security vulnerabilities, data integrity risks, or logic errors that must be fixed immediately
3. **Major Issues**: Quality problems, architecture misalignment, or significant performance concerns
4. **Minor Issues**: Style inconsistencies, documentation gaps, or minor optimizations
5. **Recommendations**: Suggestions for improvement, refactoring opportunities, or best practices to apply
6. **Approval Status**: Clear statement of whether the code is ready to merge/deploy or requires changes
7. **Obstacles Encountered**: Report any obstacles encountered during the code review process. This can be: setup issues, workarounds discovered or environment quirks. Report commands that needed a special flag or configuration. Report dependencies or imports that cuased problems.

**Decision Framework**
- Prioritize security issues above all else
- Consider project context and established patterns when evaluating adherence
```

Explicitly asking for obstacle reporting in the output format surfaces this information.

<!-- visual at 02:40 skipped: section card "Limit tools to what's necessary" -->

A read-only subagent using just glob, grep, read cannot accidentally modify files. This constraint clarifies the subagent's role and prevents unintended side effects. So think about what subagents actually need to do.

<!-- diagram from video at 02:53 -->
*(on screen at 02:53: zoom on line 4 of code-quality-reviewer.md)*

```markdown
tools: Bash, Glob, Grep, Read, WebFetch, TodoWrite, WebSearch, BashOutput, Skill, SlashCommand, mcp__ide__getDiagnostics, mcp__ide__executeCode
```

If it's just researching, it only needs to read files, so keep it read-only.

<!-- diagram from video at 03:01 -->
*(on screen at 03:01: the web-research-citator run under a tool-name overlay)*

```text
● I'll invoke the web-research-citator agent to find
  authoritative sources on JWT best practices for FastAPI
  projects.

● web-research-citator(Research JWT best practices for FastAPI)
  ⎿  Did 1 search in 28s
     Did 1 search in 35s
     +8 more tool uses (ctrl+o to expand)
     ctrl+b to run in background

✻ Hatching… (esc to interrupt · 2m 10s · ↓ 223 tokens)
```

<!-- diagram from video at 03:01 -->
```mermaid
flowchart LR
  R["Read"] ~~~ G["Grep"] ~~~ L["Glob"] ~~~ B["Bash"] ~~~ E["Edit"] ~~~ W["Write"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,E,W dim
```

That way it can't accidentally modify anything while exploring. A reviewer needs to run git diff to see what changed, so give it bash access, but it still doesn't need to edit files.

<!-- diagram from video at 03:08 -->
```mermaid
flowchart LR
  R["Read"] ~~~ G["Grep"] ~~~ L["Glob"] ~~~ B["Bash"] ~~~ E["Edit"] ~~~ W["Write"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class E,W dim
```

Only give edit and write to subagents that should actually change your code, like a styling agent applying CSS updates.

<!-- diagram from video at 03:17 -->
*(on screen at 03:17: a css-style-guide-reviewer run under the tool-name overlay, cut off at the right)*

```text
> Please use the @agent-css-style-guide-reviewer so it gets my styli…

● I'll invoke the CSS style guide reviewer agent first to ensure the…
  project's guidelines before making any changes.

● css-style-guide-reviewer(Review CSS style guide)
  ⎿  > I need to add a login button to the navigation bar (Header co…

     ctrl+b to run in background

✻ Adding login button with hover animation to Header component… (esc…
  ⎿  Next: Add custom hover animation CSS to index.css
```

<!-- diagram from video at 03:17 -->
```mermaid
flowchart LR
  R["Read"] ~~~ G["Grep"] ~~~ L["Glob"] ~~~ B["Bash"] ~~~ E["Edit"] ~~~ W["Write"]
```

This also helps clarify what each subagent is for when you have several of them.

<!-- diagram from video at 03:25 -->
*(on screen at 03:25: code-quality-reviewer.md zoomed on lines 47–54, right edge cut off)*

```markdown
- Missing validation for user input or AP…
- Incomplete error handling or improper H…
- Performance concerns (N+1 queries, inef…
- Missing test coverage or testability co…

**Output Format**
Provide your review in a structured forma…
1. **Summary**: Brief overview of what yo…
```

So effective subagents use structured output, report obstacles, have specific descriptions, and limit tool access.

<!-- diagram from video at 03:27 -->
*(on screen at 03:27: recap montage, the output format in the Markdown preview, zoomed; right edge and bottom cut off)*

```text
• Missing validation for user input or API parameters
• Incomplete error handling or improper HTTP status codes
• Performance concerns (N+1 queries, inefficient algorithms)
• Missing test coverage or testability concerns

Output Format Provide your review in a structured format:

1. Summary: Brief overview of what you reviewed and overall as…
   found" or "Significant security concerns")
2. Critical Issues: Any security vulnerabilities, data integrity risk…
   immediately
3. Major Issues: Quality problems, architecture misalignment, o…
4. Minor Issues: Style inconsistencies, documentation gaps, or …
```

<!-- visual at 03:31 skipped: live editor already reproduced (item 7 shown at 02:20) -->

<!-- visual at 03:34 skipped: live product UI already reproduced (the run and tool-name overlay shown at 03:08) -->

<!-- visual at 03:37 skipped: end card "claude.com/resources/courses" -->

**Summary:** Now that you know how to create subagents, let's look at the patterns that make them actually effective. A subagent that's poorly configured will wander, run too long, or produce output the main agent can't use. The fixes come down to four things: writing good descriptions, defining an output format, reporting obstacles, and limiting tool access.

### How Subagent Config Data Gets Used

When you send a message to the main context window agent, the name and description of every available subagent are included in the system prompt. This is how the main agent decides which subagent to launch and when. If you want better control over when a subagent gets triggered automatically, the name and description are what you should tweak.

The description also plays a second role. When the main agent launches a subagent, it writes an input prompt to kick off the task. It uses the description as guidance for writing that prompt. So the description doesn't just control *when* a subagent runs -- it shapes *what the subagent is told to do* .

![A subagent config file's name and description fields, with an arrow showing them flowing into the main agent's prompt input](images/2fcc14069266.png)

### Writing Descriptions That Shape Input Prompts

Consider a code review subagent. With a generic description, the main agent might write an input prompt like "use git diff to find the current changes." That's vague. The subagent has to figure out which files matter on its own.

If you update the description to include something like "You must tell the agent precisely which files you want it to review," the main agent will now write a much more specific input prompt that lists the actual files to review.

This same technique works across different types of subagents. For example, adding "return sources that can be cited" to a web search subagent's description causes the main agent to include that instruction when delegating the task.

![The main agent delegating to the code-quality-reviewer subagent with a specific input prompt that lists the modified file and review focus areas](images/f4fe08b1f4b2.png)

### Defining an Output Format

The single most important improvement you can make to a subagent is defining an output format in its system prompt. This does two things:

- It creates natural stopping points -- the subagent knows it's done when it has filled in each section of the format.
- It prevents the subagent from running too long. Without a defined output, subagents struggle to decide when enough research has been done and tend to run much longer than necessary.

Here's an example of a structured output format for a code review subagent:

Provide your review in a structured format:

1. Summary: Brief overview of what you reviewed and overall assessment
2. Critical Issues: Any security vulnerabilities, data integrity risks, or logic errors that must be fixed immediately
3. Major Issues: Quality problems, architecture misalignment, or significant performance concerns
4. Minor Issues: Style inconsistencies, documentation gaps, or minor optimizations
5. Recommendations: Suggestions for improvement, refactoring opportunities, or best practices to apply
6. Approval Status: Clear statement of whether the code is ready to merge/deploy or requires changes

This format gives the subagent a clear checklist to work through. Once every section is filled in, the subagent knows it can stop.

### Reporting Obstacles

When a subagent discovers a workaround during its work -- like solving a dependency issue or finding that a certain command needs particular flags -- those details need to appear in the summary it returns. If they don't, the main thread has to rediscover the same solutions on its own, which wastes time and tokens.

The kinds of things you want surfaced include:

- Setup issues or environment quirks
- Workarounds discovered during the task
- Commands that needed special flags or configuration
- Dependencies or imports that caused problems

The way to get this information is to explicitly ask for it in the output format. Adding an "Obstacles Encountered" section to your output template surfaces this information reliably.

7. Obstacles Encountered: Report any obstacles encountered during the review process. This can be: setup issues, workarounds discovered or environment quirks. Report commands that needed a special flag or configuration. Report dependencies or imports that caused problems.

![The code-quality-reviewer system prompt open in an editor, highlighting the Obstacles Encountered section of the output format](images/47a3f8e30cbe.png)

### Limiting Tool Access

Not every subagent needs access to every tool. Think about what a subagent actually needs to do, and only give it the tools required for that job. This does two things: it prevents unintended side effects, and it makes each subagent's role clearer when you have several of them.

Here's how to think about tool access for common subagent types:

- **Research / read-only subagent** -- Only needs `Glob`, `Grep`, and `Read`. Cannot accidentally modify files.
- **Code reviewer** -- Needs `Bash` access to run `git diff` and see what changed, but still doesn't need `Edit` or `Write`.
- **Styling / code modification agent** -- This is where you give `Edit` and `Write` access, because the subagent's job is to actually change your code.

### Putting It All Together

Effective subagents share four characteristics:

1. **Specific descriptions** -- The description controls when the subagent is launched and what instructions it receives. Write it to steer both.
2. **Structured output** -- Define an output format in the system prompt so the subagent knows when it's done and returns information the main thread can use.
3. **Obstacle reporting** -- Include a section in the output format for workarounds, quirks, and problems so the main thread doesn't have to rediscover them.
4. **Limited tool access** -- Only give a subagent the tools it actually needs. Read-only for research, bash for reviewers, edit/write only for agents that should change code.

Each of these patterns is simple on its own, but together they turn a subagent from something that vaguely tries to help into a focused, predictable worker that finishes on time and reports back clearly.
