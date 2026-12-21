# Context management

> Source: https://academy.claude.com/courses/claude-code-101/context-management · 7 min

### Video: Context management

Context is Claude's working memory. Every file it reads, every command it runs, every message you send, it all takes up space in the context window.

<!-- visual at 00:00 skipped: title card "Context Management in Claude Code" -->
<!-- diagram from video at 00:08 -->
*(on screen at 00:08: terminal, typing /context)*

```
High priority:
1. Over-permissive CORS (src/index.ts) — origin: '*' allows requests from any origin
2. Unhandled async errors — empty catch {} blocks hide errors
3. Missing input validation — no email format or password strength checks on register/login

(The race condition in file deletion was already fixed as part of the critical fixes.)

Medium:
4. Hardcoded JWT secret fallback — risks using a weak default in production
5. No request correlation IDs for debugging
6. Possible orphaned files if DB update fails after file write

Would you like me to fix any or all of these?

❯ /cont

/context              Visualize current context usage as a colored grid
/resume (continue)    Resume a previous conversation
/remote-control       Connect this terminal for remote-control sessions
/config               Open config panel
/clear                Clear conversation history and free up context
/compact              Clear conversation history but keep a summary in context. Optional:…
```

<!-- diagram from video at 00:12 -->
*(on screen at 00:12: /context output)*

```
/context
⎿ Context Usage
claude-opus-4-6 · 21k/200k tokens (11%)
Estimated usage by category
System prompt: 3.6k tokens (1.8%)
System tools: 9.2k tokens (4.6%)
Custom agents: 335 tokens (0.2%)
Skills: 419 tokens (0.2%)
Messages: 5.8k tokens (2.9%)
Free space: 148k (73.8%)
Autocompact buffer: 33k tokens (16.5%)

MCP tools · /mcp (loaded on-demand)
Available
└ mcp__ide__getDiagnostics
└ mcp__ide__executeCode
└ mcp__plugin_context7_context7__resolve-library-id
```

Think of the context window as the amount of space that Claude can hold in its memory. Whenever you enter a prompt, Claude reads a file, runs a tool call, gets a tool call result. This is adding on to the context window. And since there's only a finite amount you can put in the context window, it becomes extremely important to optimize this as much as possible.

<!-- visual at 00:29 skipped: transition (Claude pixel mascot alone on a beige background) -->
Now, when you approach this limit, the context window is automatically compacted. Compaction will summarize important details and remove the unnecessary tool call results and free up a lot of space in your context window.

<!-- diagram from video at 00:46 -->
*(on screen at 00:46: terminal after compaction)*

```
Skills · /skills

User
└ doc-helper: 48 tokens
└ pr-description: 37 tokens
└ documentation: 36 tokens
└ commit-message: 32 tokens
└ debugging: 29 tokens

✻ Conversation compacted (ctrl+o for history)

● Compact summary
⎿ This session is being continued from a previous conversation that ran out of context. The summary below covers the earlier portion of the conversation.

Summary:
1. Primary Request and Intent:
   The user asked to review recently created code changes in the project using the code-reviewer subagent, then fix critical security issues found, and commit those fixes. They then asked about remaining issues to fix.

2. Key Technical Concepts:
```

Do note, though, that this could potentially lose details in your previous conversation. You can run the compaction manually as well with the /compact command.

<!-- diagram from video at 01:00 -->
*(on screen at 01:00: terminal)*

```
Custom agents · /agents

User
└ code-reviewer: 335 tokens

Skills · /skills

User
└ doc-helper: 48 tokens
└ pr-description: 37 tokens
└ documentation: 36 tokens
└ commit-message: 32 tokens
└ debugging: 29 tokens

❯ /

/doc-helper        Extracts text and tables from PDF files, fills forms and merges doc…
/pr-description    Writes pull request descriptions. Use when create a PR, writing a P…
/init              Initialize a new CLAUDE.md file with codebase documentation
/add-dir           Add a new working directory
/agents            Manage agent configurations
/chrome            Claude in Chrome (Beta) settings
```

This will compact everything that you've done up to that point, which could be handy if you want to clear up context space, but also have a memory of what you previously worked on. If you want to completely start from scratch without memory of what was previously worked on, you can also run /clear, and that will remove everything starting from scratch.

To check the state of your context, run the /context command. Here, you'll get a big picture of how large your context size is, the different categories that are taking up the most context, and a graphic showing you all of this.

A general rule of thumb is when you're working on a specific feature and are going over the context window but need to continue, then compact. Keeping the context relevant for this feature is important when continuing development. If you have finished the plan and want to start on a new feature, then clear. You don't want the previous conversation to present bias in anything new that you want to create. For things that you do want Claude to remember in other sessions, put it in the CLAUDE.md file.

<!-- diagram from video at 02:01 -->
*(on screen at 02:01: CLAUDE.md in the editor)*

```
1   # CLAUDE.md
9   ## Commands
11  ### Backend (root directory)
14  - `npm start` — Run compiled backend
15  - `npm run seed` — Seed database with sample data
16
17  ### Frontend (`web/` directory)
18  - `npm run dev` — Vite dev server
19  - `npm run build` — TypeScript check + Vite build
20  - `npm run lint` — ESLint
21
22  No test suite is configured.
23
24  ## Architecture
```

That way, it doesn't have to rediscover things from scratch all over again.

<!-- diagram from video at 02:05 -->
*(on screen at 02:05: the same CLAUDE.md after the edit)*

```
1   # CLAUDE.md
9   ## Commands
11  ### Backend (root directory)
14  - `npm start` — Run compiled backend
15  - `npm run seed` — Seed database with sample data
16
17  ### Frontend (`web/` directory)
18  - `npm run dev` — Vite dev server
19  - `npm run build` — TypeScript check + Vite build
20  - `npm run lint` — ESLint
21
22  **IMPORTANT**
23  Run the test suite EVERY TIME
24
25  ## Architecture
```

<!-- visual at 02:08 skipped: section title card "Tips on saving context space" -->

Be specific. The irony behind writing a smaller prompt is that in the long run, it will take up more context. Without being explicit, Claude is forced to look around your codebase more and do its own thinking, which takes up a lot more context window space than if you were just a little bit more clear with a sentence or two.

MCP servers load all of the tools available into context by default. So if you have a lot of MCP servers for things that are unrelated to the project, it might be worth turning them off. You can also try out skills, which works similarly to MCP servers, but doesn't put the entire thing into context, saving you space.

<!-- diagram from video at 02:42 -->
*(on screen at 02:42: "SKILL.md", "CLAUDE.md"; with document icon, Claude mascot, the coloured top line of the document slides down onto the mascot)*

Subagents run in parallel with your main agent but have a completely separate context window.

<!-- diagram from video at 02:56 -->
```mermaid
flowchart LR
  M["(large mascot)"] ~~~ C1["(long rows of token chips that fill up and fade)"]
  S["(small mascot)"] ~~~ C2["(short block of token chips)"]
```

So for tasks that require an answer without the journey, like where is the authentication endpoint located, you can have the subagent do the work and return just a summary to your main agent.

Managing context within Claude Code is crucial. Use /compact to summarize long sessions and /clear to start fresh. To use your context window effectively, be specific with what you want. Check what's using your current context window and use subagents to delegate tasks you only need the answer for.

<!-- diagram from video at 03:10 -->
*(on screen at 03:10: terminal, zoomed in)*

```
Skills · /skills

User
└ doc-helper: 48 tokens
└ pr-description: 37 tokens
└ documentation: 36 tokens
└ commit-message: 32 tokens
└ debugging: 29 tokens

❯ 
⏵⏵ accept edits on (shift+tab to cycle)
```
<!-- visual at 03:29 skipped: end card "claude.com/courses" -->

**Summary:** Context is Claude's working memory. Every file it reads, every command it runs, every message you send — it all takes up space in the context window.

### What is the Context Window?

Think of the context window as the amount of space Claude can hold in its memory. Whenever you enter a prompt, Claude reads a file, runs a tool call, or receives a tool call result, it's all adding to the context window. Since there's a finite amount of space, it becomes important to optimize how you use it.

![Diagram showing the context window as a grid of tokens — some taken, most available](images/0b452da83b59.jpg)

### What Happens When Context Fills Up

When you approach the limit, the context window is automatically **compacted** . Compaction summarizes important details and removes unnecessary tool call results to free up space. Note that this process can potentially lose details.

![Claude Code showing 'Compacting conversation...' as it summarizes the context](images/9511065cfe21.jpg)

![Claude Code displaying a compact summary of the previous conversation including key technical concepts and files](images/c3ffa8286804.jpg)

### Commands

You can run compaction manually with the `/compact` command. This compacts everything up to that point. It's handy when you want to free up context space while keeping a memory of what you previously worked on.

![The /compact command in Claude Code's autocomplete menu](images/d348719608e1.jpg)

If you want to completely start from scratch with no memory of the previous session, run `/clear`. This removes everything.

![Running /clear in Claude Code to start a fresh session](images/d4580543d210.jpg)

To check the state of your context, run the `/context` command. You'll get a high-level overview of your context size, the categories taking up the most space, and a visual graphic showing the breakdown.

![Output of the /context command showing context usage breakdown with a visual bar chart](images/d0b6a1d0ad4a.jpg)

### When to Use Which

A general rule of thumb:

- **Use `/compact`** when you're working on a specific feature and running up against the context limit but need to continue. Keeping the context relevant to your current feature is important.
- **Use `/clear`** when you want to start a new feature. You don't want the previous conversation to introduce bias into something new. For things you want Claude to remember across sessions, put them in your CLAUDE.md file so it doesn't have to rediscover things from scratch.

![A CLAUDE.md file with commands, important notes, and architecture sections](images/c31ad4239bea.jpg)

### Tips for Saving Context Space

**Be specific.** A vague prompt might seem smaller, but it actually costs more context in the long run. Without clear instructions, Claude is forced to explore your codebase more and do its own reasoning — which takes up far more context space than a detailed prompt would.

**Manage your MCP servers.** By default, a connected MCP server loads only its tool names and instructions into context, and Claude loads a tool's full details when it needs that tool. Each server still takes some space, so if you have servers configured for things unrelated to the current project, consider turning them off.

**Use subagents.** Subagents run in parallel with your main agent but have a completely separate context window. For tasks where you only need the answer — like "where are the authentication endpoints located?" — a subagent does the work and returns just a summary to your main agent, keeping your primary context clean.

### Try it now

In a session you've been working in for a while, run `/context` and find what takes up the most space. If you're continuing the same feature, run `/compact`. If you're starting something new, run `/clear`. Run `/context` again to see what changed.

### Recap

Managing context within Claude Code is crucial. Use `/compact` to summarize long sessions and `/clear` to start fresh. To use your context window effectively: be specific with your prompts, check what's consuming your current context, and use subagents to delegate tasks where you only need the result.
