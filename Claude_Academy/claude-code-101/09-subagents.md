# Subagents

> Source: https://academy.claude.com/courses/claude-code-101/subagents · 6 min

### Video: Subagents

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

**Summary:** Claude can delegate tasks to subagents that break them down and run component tasks in parallel, improving your context management. Each subagent operates in its own isolated context window.

### How It Works

Managing context in Claude Code is important. A lot of the context window gets consumed by things like tool calls exploring your codebase or running web searches for research. What Claude discovers during that exploration isn't always relevant to the main feature you're developing.

This is where subagents come in. Claude spawns a subagent to handle a task like "explore this codebase for me." The subagent runs in parallel with its own context window, does all the exploration work, and once finished, summarizes its findings and returns that summary back to Claude.

The result: you get the answer you were looking for, without the entire journey it took to get there cluttering your main context.

### Creating Your Own Subagent

Subagents are defined in Markdown files with YAML frontmatter. The easiest way to get started is to let Claude generate one for you. Describe the subagent you want and where to save it:

Create a code-reviewer subagent in .claude/agents/ that reviews code for bugs and readability. Make it read-only.

A subagent in `.claude/agents/` works in the current project, and one in `~/.claude/agents/` works in all your projects. If the folder you chose didn't exist when your session started, restart Claude Code to load the new subagent.

Claude will generate a name, description, and prompt for the subagent. This also tells Claude when to call the subagent based on the prompts you give it.

### Further Customization

Subagents can be customized further. Here are some highlights:

- **Persistent memory** lets your subagent retain memory across conversations. This is great if you're using it consistently on the same projects.
- **Preload skills** into subagents by adding the `skills` key and listing skills by name. Note that unlike skills in your main conversation, the entire skill is loaded into context here.

### Recap

Keeping your context window clean is one of the best ways to stay productive with Claude Code. With subagents, you can run an agent in the background to handle the heavy lifting and return just the answer to your main context window.

**Want to go deeper?** Check out our dedicated course: [Introduction to subagents](https://academy.claude.com/courses/introduction-to-subagents)
