# What are subagents?

> Source: https://academy.claude.com/courses/introduction-to-subagents/what-are-subagents · 5 min

### Video: What are subagents?

Subagents are specialized assistants that Claude Code can delegate tasks to. Each subagent runs in its own conversation context window with a custom system prompt that you define. When finished, it returns a summary to the main thread while all the intermediate work stays isolated.

<!-- visual at 00:00 skipped: title card "Claude Code Subagents" -->
<!-- visual at 00:07 skipped: speaker lower third "Lewis Menelaws / Education" -->
<!-- diagram from video at 00:11 -->
*(on screen at 00:11: terminal, right edge cut off)*

```
> Where in this app handles refunds

● I'll explore the codebase to find where refunds are handled.

  Explore(Find refund handling code)
  ⎿ > Search the codebase to find all locations where refunds are handled
     Waiting…d /Users/[user]/fastapi-project -type f -name "*.py"
     /Users/[user]/fastapi-project/app/routers/auth.py

✻ Pouncing… (esc to interrupt)

>
  ? for shortcuts
```
<!-- visual at 00:35 skipped: transition (single Claude mascot alone) -->

One of the main advantages of subagents is that they help manage context window usage. When you chat with Claude Code, you're adding context to the main context window. Every tool call and its results gets stored in this main context window.

<!-- diagram from video at 00:43 -->
```mermaid
flowchart LR
  M["(large mascot)"] ~~~ C1["(long row of token chips that grows and fades)"]
```

And so when Claude uses a subagent, a separate window starts.

<!-- diagram from video at 00:58 -->
```mermaid
flowchart LR
  M["(large mascot)"] ~~~ C1["(long row of token chips that grows and fades)"]
  S["(smaller mascot)"] ~~~ C2["(short trace of token chips)"]
```

The subagent receives two inputs: a custom system prompt from your configuration file, and a task description written by the parent or parent agent based on what you ask for.

The subagent then works autonomously. When it reads files, edits files, or uses tools, none of these will appear in the main conversation. Just a summary is returned back. The entire subagent conversation then gets completely discarded.

<!-- visual at 01:13 skipped: section title card "What this means in practice" -->

Consider a task like investigating how the payment system works in an unfamiliar code base. Maybe you're trying to use Claude Code to figure out which service handles refunds. Well, without a subagent, Claude might read 15 files, run several searches, and trace through multiple function calls. All of that context fills your context window even if you only needed one single fact: which service handles refunds. With a subagent, you get the answer without the journey. The subagent explores, discovers the answer, and returns a focused summary keeping your main context clean. But the main window loses visibility into how the subagent reaches its conclusions and what it discovered along the way.

Claude Code includes several built-in subagents that you can use immediately, like the general purpose subagent—use for multi-step tasks that require both exploration and action.

<!-- diagram from video at 02:05 -->
```mermaid
flowchart LR
  A["(mascot 1)"] ~~~ B["(mascot 2)"] ~~~ C["(mascot 3)"]
```

<!-- diagram from video at 02:07 -->
```mermaid
flowchart LR
  A["(mascot 1, turned)"] ~~~ B["(mascot 2, slightly faded)"] ~~~ C["(mascot 3, faded)"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

The explore subagent—use for fast searching of code bases.

<!-- diagram from video at 02:11 -->
```mermaid
flowchart LR
  A["(mascot 1)"] ~~~ B["(mascot 2)"] ~~~ C["(mascot 3, faded)"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

The plan subagent—use during plan mode for research and analysis of your code base before presenting a plan.

<!-- diagram from video at 02:16 -->
```mermaid
flowchart LR
  A["(mascot 1, faded)"] ~~~ B["(mascot 2)"] ~~~ C["(mascot 3, faded)"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,C dim
```

And you can also create your own subagents with custom system prompts and tool access.

Subagents let Claude Code break work into focused pieces, keep your main context window clean, and bring back just what you need. Whether you're using the built-in ones or creating your own, they're a practical way to get more out of longer Claude Code sessions.

<!-- diagram from video at 02:43 -->
*(on screen at 02:43: /context output; the usage grid is drawn with icons)*

```
> /context
  ⎿
   Context Usage
                      claude-haiku-4-5-20251001 · 64k/200k tokens (32%)

                      System prompt: 2.9k tokens (1.4%)
                      System tools: 14.6k tokens (7.3%)
                      Messages: 1.3k tokens (0.7%)
                      Free space: 136k (68.1%)
                      Autocompact buffer: 45.0k tokens (22.5%)

  SlashCommand Tool · 0 commands
  └ Total: 864 tokens
```
<!-- visual at 02:47 skipped: end card "claude.com/resources/courses" -->

**Summary:** Subagents are specialized assistants that Claude Code can delegate tasks to. Think of them as focused helpers: each one runs in its own conversation context window, does its work, and returns a summary to the main thread. The intermediate steps -- all the file reads, searches, and tool calls -- stay isolated and never clutter your main conversation.

### Why Subagents Matter

Every time you chat with Claude Code, you're adding to the main context window. Every tool call, every file read, every search result gets stored there. That space is finite, and once it fills up, Claude starts losing track of earlier parts of the conversation.

Subagents solve this by spinning up a separate context window. The subagent's starting context includes:

- **A custom system prompt** from your configuration file that defines the subagent's role and behavior
- **A task description** written by the parent agent based on what you asked for

The subagent then works on its own. It reads files, runs searches, edits code -- whatever it needs to do. When it's done, only a summary comes back to your main conversation. Claude Code saves the rest of the subagent's conversation in a separate transcript file.

This means your main context stays clean. You get the answer without all the noise of the journey it took to find it. The tradeoff is that your main conversation doesn't see how the subagent reached its conclusions.

### A Practical Example

Say you're exploring an unfamiliar codebase and you want to know which service handles refunds. Without a subagent, Claude might read 15 files, run several searches, and trace through multiple function calls. All of that fills your context window, even though you only needed one fact.

With a subagent, the experience is much cleaner. You ask the question, the Explore subagent spins up, does all that digging in its own context, and hands back a focused answer.

Your main context window only records the question and the summary -- not the 15 files that were read along the way.

### Built-in Subagents

Claude Code ships with several built-in subagents you can use right away:

- **General purpose subagent** -- for multi-step tasks that require both exploration and action
- **Explore** -- for fast searching and navigation of codebases
- **Plan** -- used during plan mode for research and analysis of your codebase before presenting a plan

### Custom Subagents

Beyond the built-in options, you can create your own subagents with custom system prompts and tool access. This lets you define specialized agents tailored to your workflow -- a code reviewer, a test writer, a documentation generator, or anything else you need.

### Key Takeaways

Subagents give you three main benefits:

- They break work into focused pieces, letting each subagent concentrate on a specific task
- They keep your main context window clean by isolating all the intermediate work
- They bring back just the information you need as a concise summary

Whether you're using the built-in subagents or creating your own, they're a practical way to get more out of longer Claude Code sessions. The less noise in your main context, the longer and more effectively you can work.
