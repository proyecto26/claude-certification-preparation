# How Claude Code works

> Source: https://academy.claude.com/courses/claude-code-101/how-claude-code-works · 5 min

### Video: How Claude Code works

Correction: The video says every shell command asks for permission. Some don't. The words in brackets, at 1:54 and 2:04, correct what the video says.

We know that Claude Code is different from usual chat applications, but how does it work? Claude Code is best explained through the agentic loop.

<!-- visual at 00:13 skipped: section title card "The Agentic Loop" -->
You enter a prompt into Claude Code. Claude Code will then gather context required to complete your prompt. It does so by interacting with the model which will return text or a tool call that Claude Code can execute. Then it takes action. For example, editing a file or running a command. Finally, it verifies those results and determines if they achieve what your prompt set out to do in the first place.

<!-- diagram from video at 00:42 -->
```mermaid
flowchart LR
    P["Your prompt"] --> L
    subgraph L["Agentic Loop"]
        G["Gather context"] --> T["Take action"] --> V["Verify results"]
    end
```

If they do, then Claude finishes and waits for the next prompt. And if they don't, Claude goes back and runs the loop again until the results are complete and verifiable. Throughout this loop, you're able to add context, interrupt it, or steer the model to help guide it towards your end goal.

<!-- diagram from video at 00:57 -->
```mermaid
flowchart LR
    P["Your prompt"] --> L
    subgraph L["Agentic Loop"]
        G["Gather context"] --> T["Take action"] --> V["Verify results"]
        V --> G
    end
    L --> D["Done"]
    U["You interrupt, steer or add context"] --> L
```

<!-- visual at 01:03 skipped: section title card "Context" -->

Claude has a context window, which determines how much of your conversation, file contents, command outputs, and more, it can store and look back on. Once you reach that limit, Claude Code compacts your conversation, which automatically determines what it can take out of the context window and what it can summarize in order to bring the context window back down.

<!-- visual at 01:27 skipped: section title card "Tools" -->

Tools are the backbone of how agents work. Currently, most AI assistants are simply input text and output text. Nothing in between. Tools let Claude Code and other agents determine when to execute code to get closer to a task. This could be Read File Tool or Search Web Tool, for example. Claude Code uses semantic searching to determine when to call a tool and get the output of it.

<!-- diagram from video at 01:35 -->
*(on screen at 01:35: part of a subagent definition file, edges cut off)*

```text
comprehensive review. (3) Proactively suggest running this agent
after major code changes by saying 'Let me use the
code-quality-reviewer agent to examine this for potential issues
before we proceed.' This agent focuses on recently modified code
historical or unrelated code in the repository.
4 tools: Bash, Glob, Grep, Read, WebFetch, TodoWrite, WebSearch,
BashOutput, Skill, SlashCommand, mcp__ide__getDiagnostics,
mcp__ide__executeCode
```

Claude Code also has permission modes. [In manual mode,] it has to ask explicit permission before editing a file or running a shell command[, apart from a built-in set of read-only commands like ls and git status]. You can use Shift and Tab to toggle between different modes. Auto Accept edits files without asking [and runs common filesystem commands like mkdir, mv, and rm. On your computer, other commands ask as they do in manual mode]. Plan Mode uses read-only tools to help compile a plan of action before starting. It's worth being cautious when skipping permissions. Giving Claude Code free rein to run commands means a mistake could be harder to catch before it even happens.

Claude Code works by combining different agentic concepts, an agentic loop, a managed context window, tools, and configurable permissions into your terminal.

<!-- diagram from video at 02:23, 02:32 -->
```mermaid
flowchart LR
    P["Your prompt"] --> L
    subgraph L["Agentic Loop"]
        G["Gather context"] --> T["Take action"] --> V["Verify results"]
        V --> G
    end
    L --> D["Done"]
    U["You interrupt, steer or add context"] --> L
```

<!-- visual at 02:37 skipped: live product UI whose full text is already reproduced in the lesson (the same subagent file frame as 01:35) -->

It can read your code base, take action, and verify its own work, and that makes it fundamentally different from a chat window.

<!-- visual at 02:49 skipped: end card "claude.com/courses" -->

**Summary:** Claude Code is different from typical chat applications. Understanding how it works under the hood will help you use it more effectively.

### The Agentic Loop

Claude Code is best explained through the **agentic loop** :

1. You enter a prompt into Claude Code.
2. Claude gathers the context it needs by interacting with the model, which returns text or a tool call that Claude Code can execute.
3. It takes action — for example, editing a file or running a command.
4. It verifies the results and determines whether they achieve what your prompt set out to do.
5. If they do, Claude finishes and waits for the next prompt. If they don't, it loops back and tries again until the results are complete and verifiable.

Throughout this loop, you can add context, interrupt, or steer the model to help guide it toward your goal.

![Diagram of the agentic loop: Your prompt flows into the loop of Gather context, Take action, and Verify results, with the ability to interrupt, steer, or add context at any point](images/141ad1329bac.jpg)

### Context

Claude has a **context window** that determines how much of your conversation, file contents, command outputs, and more it can store and reference. Once you reach that limit, Claude Code compacts your conversation — automatically determining what it can remove or summarize to bring the context window back down to a usable size.

### Tools

Tools are the backbone of how agents work. Most AI assistants simply take text in and return text out. Tools let Claude Code determine *when* to execute code to get closer to completing a task. This could be a file-reading tool, a web search tool, or any number of other capabilities. Claude Code uses semantic understanding to determine when to call a tool and how to use the output.

### Permissions

Claude Code has several permission modes:

- **Manual:** Claude asks for explicit permission before editing a file or running a shell command, apart from a built-in set of read-only commands like `ls` and `git status`.
- **Accept edits:** Files are edited without asking, and common filesystem commands like `mkdir`, `mv`, and `rm` run without asking too. On your computer, other commands ask as they do in manual mode. In most cloud sessions, such as Claude Code on the web, [most commands run without asking](https://code.claude.com/docs/en/desktop#choose-a-permission-mode).
- **Plan mode:** Claude reads files and runs shell commands to explore, without editing your source files, and compiles a plan of action before starting any work.
- **Auto mode:** Claude works without routine permission prompts while a classifier checks most actions in the background, targeted at blocking actions that are irreversible, destructive, or aimed outside your environment. When something is blocked, Claude usually finds a safer approach or asks you for the go-ahead.

Which mode a new session starts in depends on your Claude Code version and settings.

![Claude Code asking for permission before running a bash command](images/8d2d1170d15c.jpg)

You can configure all of this in your settings file. Be cautious when skipping permissions — giving Claude Code free rein to run commands means a mistake could be harder to catch before it happens.

### Recap

Claude Code combines several agentic concepts: an agentic loop, a managed context window, tools, and configurable permissions — all inside your terminal. It can read your codebase, take action, and verify its own work. That's what makes it fundamentally different from a chat window.
