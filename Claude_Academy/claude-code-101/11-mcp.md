# MCP

> Source: https://academy.claude.com/courses/claude-code-101/mcp · 6 min

### Video: MCP

<!-- visual at 00:00 skipped: title card "Model Context Protocol" -->

Model Context Protocol is an open standard that lets Claude Code connect to external tools and data sources.

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: terminal, zoomed in, plan mode on)*

```
❯ /mcp
  ⎿ Authentication successful. Connected to linear-server.

❯ /mcp
  ⎿ MCP dialog dismissed

❯ Can you make a plan off of the linear ticket: MEN-12

● Querying linear-server… (ctrl+o to expand)

· Germinating…
  ⎿ Tip: Use /feedback to help us improve!

❯
  ⏸ plan mode on (shift+tab to cycle) · esc to interrupt
```

When you ask a question, Claude will automatically understand when it should use those tools to better understand your query.

<!-- diagram from video at 00:16 -->
*(on screen at 00:16: terminal, zoomed in, top line cut off)*

```
File modified: C:\Users\[user]\scripter\.mcp.json

[user]  …\scripter  master !?  v24.5.0  09:54  claude
      Claude Code v2.1.81
      Opus 4.6 (1M context) · Claude Max
      ~\scripter

❯ /mcp
  ⎿ Authentication successful. Connected to supabase.

❯ Can you retrieve the 5 most recent database entries in supabase?

✻ Shenaniganing… (thinking)

❯
  esc to interrupt
```

Context is one of the most important parts when working with Claude Code. A lot of your context lives elsewhere, like your databases, your productivity apps, or in public repositories.

<!-- diagram from video at 00:25 -->
*(on screen at 00:25: Supabase log explorer, zoomed in)*

```
Claude Car  /  main  PRODUCTION     Connect                    Feedback    Search...
Analytics     Insert source   Templates   Last hour   1 WARNING

1  select
2    cast(timestamp as datetime) as timestamp,
3    event_message, metadata
4  from edge_logs
5  l
     abc edge_logs
```

*(editor: the left sidebar is clipped at the screen edge.)*

This is where MCP comes in.

<!-- visual at 00:36 skipped: section title card "What can you do with it?" -->

<!-- diagram from video at 00:39 -->
*(on screen at 00:39: terminal, zoomed in, over a code editor)*

```
❯ /clear
  ⎿ (no content)                    ○ /ide for Visual Studio C de

❯ Can you review the PR from branch sg-221?

· Stewing… (esc to interrupt · thinking)

❯
  ? for shortcuts
```

First, it's important to understand the concept of tools when talking about agentic AI. Tools give agents like Claude Code the ability to perform actions in order for them to better complete their tasks. This is different from other AI where you just get an output back directly in text usually.

For example, if your team is using Linear as their project management software, you can add a Linear MCP server to bring in the details of your specific issues.

<!-- diagram from video at 00:51 -->
*(on screen at 00:51: the Linear issue MEN-12)*

```
Menelaws Inc          Scripter › MEN-12 Add a pacing visual viewer for tracking the pacing of a script

Add a pacing visual viewer for tracking the pacing of a script

Add Pacing Visual Viewer for Script Tracking

Summary Build a visual viewer that displays the pacing structure of a script, allowing creators to see
timing distribution across sections at a glance.

Requirements
• Visualize script sections with proportional timing/length representation
• Color-code or label sections by type (hook, setup, payoff, CTA, etc.)
• Show estimated duration per section and total runtime
• Flag sections that are too long or too short relative to target pacing
• Support scrolling/zooming for longer scripts

Acceptance Criteria
• User can load a script and see a timeline-style pacing breakdown
• Sections are visually distinct and labeled
• Hovering/clicking a section shows its content and timing details
• Pacing imbalances are highlighted

+ Add sub-issues

Activity                                                     Unsubscribe
hi created the issue · just now
Leave a comment...

Properties: Backlog · Medium · Assign
Labels: Feature
Project: Scripter
Sidebar: Inbox · My issues · Workspace: Projects, Views, More · Your teams: Menelaws Inc (Issues, Projects, Views) · Try: Import issues, Invite people, Connect GitHub
```

<!-- diagram from video at 00:56 -->
*(on screen at 00:56: the same Linear issue with a "👍 1" reaction added under the acceptance criteria)*

```
Menelaws Inc          Scripter › MEN-12 Add a pacing visual viewer for tracking the pacing of a script

Add a pacing visual viewer for tracking the pacing of a script

Add Pacing Visual Viewer for Script Tracking

Summary Build a visual viewer that displays the pacing structure of a script, allowing creators to see
timing distribution across sections at a glance.

Requirements
• Visualize script sections with proportional timing/length representation
• Color-code or label sections by type (hook, setup, payoff, CTA, etc.)
• Show estimated duration per section and total runtime
• Flag sections that are too long or too short relative to target pacing
• Support scrolling/zooming for longer scripts

Acceptance Criteria
• User can load a script and see a timeline-style pacing breakdown
• Sections are visually distinct and labeled
• Hovering/clicking a section shows its content and timing details
• Pacing imbalances are highlighted

👍 1

+ Add sub-issues

Activity                                                     Unsubscribe
hi created the issue · just now
Leave a comment...

Properties: Backlog · Medium · Assign
Labels: Feature
Project: Scripter
Sidebar: Inbox · My issues · Workspace: Projects, Views, More · Your teams: Menelaws Inc (Issues, Projects, Views) · Try: Import issues, Invite people, Connect GitHub
```

If you want to get up-to-date documentation of a dependency that you're working with, then the Context7 MCP server will provide Claude Code with that.

<!-- diagram from video at 01:04 -->
*(on screen at 01:04: terminal)*

```
[user]  …\scripter  master !?  v24.5.0  10:00  claude
      Claude Code v2.1.81
      Opus 4.6 (1M context) · Claude Max
      ~\scripter

❯ Can you get the latest docs from shadcn ui and see if our implementation matches the newest standards?

● plugin:context7:context7 - resolve-library-id (MCP)

✻ Brewing… (thinking)

❯
  esc to interrupt
```

There are also hundreds of different connectors at claude.com/connectors.

<!-- diagram from video at 01:09 -->
*(on screen at 01:09: the "Browse connectors" page, with a "Search connectors" box)*

| Connector | Description |
|---|---|
| 10x Genomics Cloud | Interact with 10x Genomics Cloud platform |
| ActiveCampaign | Autonomous marketing to transform how you work |
| Ahrefs | SEO & AI search analytics |
| Aiera | Live events, filings, company publications, and more |
| AirOps | Craft content that wins AI search |
| Airtable | Bring your structured data to Claude |
| Airwallex | Integrate with the Airwallex Platform using Claude |
| Aiwyn Tax | Prepare your federal & state tax return 100% accurately |
| Amplitude | Give your teams powerful behavioral insights |
| Apollo.io | Find buyers. Book more meetings. Close more deals. |
| Asana | Connect to Asana to coordinate tasks, projects, and goals |
| Atlassian Rovo | Access Jira & Confluence from Claude |

You can add MCP servers with the Claude MCP add command. There are two main types. HTTP servers are for remote services. These are hosted by the service provider and connect over the network.

<!-- diagram from video at 01:17 -->
*(on screen at 01:17: Windows PowerShell; the command is typed in)*

```
[user]  …\scripter  master !?  v24.5.0  09:51  claude mcp add --transport http linear-server https://mcp.
linear.app/mcp
```

STDIO servers are for local processes that run on your machine.

<!-- diagram from video at 01:32 -->
*(on screen at 01:32: terminal)*

```
[user]  …\scripter  master !?  v24.5.0  10:17  claude mcp add --transport stdio dev-utils -- python C:/Us
ers/[user]/mcp-server/server.py
```

You can manage your servers with the /mcp inside a Claude Code session to see what's connected, the status, and disable servers that you don't want to use.

<!-- diagram from video at 01:35 -->
*(on screen at 01:35: Claude Code started in the C:\WINDOWS\system32\cmd. tab, "/m,c" being typed)*

```
[user]  …\scripter  master !?  v24.5.0  09:52  claude
      Claude Code v2.1.81
      Opus 4.6 (1M context) · Claude Max
      ~\scripter

❯ /m,c
                                                                    ◐ medium · /effort
```

<!-- diagram from video at 01:36, 01:39 -->
*(on screen at 01:36, 01:39: the /mcp panel)*

```
[user]  …\scripter  master !?  v24.5.0  09:52  claude
      Claude Code v2.1.81
      Opus 4.6 (1M context) · Claude Max
      ~\scripter

❯ /mcp

  Manage MCP servers
  4 servers

    Local MCPs (C:\Users\[user]\.claude.json [project: C:\Users\[user]\scripter])
  ❯ linear-server · △ needs authentication

    Built-in MCPs (always available)
    claude-in-chrome · ✔ connected
    plugin:context7:context7 · ✔ connected
    plugin:figma:figma · △ needs authentication

  https://code.claude.com/docs/en/mcp for help
  ↑↓ to navigate · Enter to confirm · Esc to cancel
```

<!-- visual at 01:42 skipped: section title card "Scoping Servers" -->

<!-- visual at 01:45 skipped: transition, the three scope words fade in -->

MCP servers can be scoped in three different ways. One, local means it's only available in the current project for you.

<!-- diagram from video at 01:47 -->
*(on screen at 01:47: "Local", "User", "Project"; highlighted: "Local"; dimmed: "User", "Project"; with Claude mascot)*

<!-- diagram from video at 01:48 -->
*(on screen at 01:48: "Local", "User", "Project", "~/.claude.json"; "~/.claude.json" beside "User"; highlighted: "Local"; dimmed: "User", "Project"; with Claude mascot)*

Two, the user, which means it's available across all your projects.

<!-- diagram from video at 01:50 -->
*(on screen at 01:50: "Local", "User", "Project", "~/.claude.json"; "~/.claude.json" beside "User"; highlighted: "User"; dimmed: "Local", "Project"; with Claude mascot)*

And three, project scope uses a .mcp.json file that you check into your version control, so anyone working on the code base gets the exact same servers automatically.

<!-- diagram from video at 01:54 -->
*(on screen at 01:54: "Local", "User", "Project"; highlighted: "Project"; dimmed: "Local", "User"; with Claude mascot)*

<!-- diagram from video at 01:58, 02:02 -->
*(on screen at 01:58, 02:02: "Local", "User", "Project", "project/.mcp.json"; "project/.mcp.json" beside "User"; highlighted: "Project"; dimmed: "Local", "User"; with Claude mascot)*

<!-- visual at 02:04, 02:05 skipped: section title card "Context Costs" -->

Now, one thing to be aware of is that MCP servers add tool definitions to your context window, even when you're not using them.

<!-- diagram from video at 02:07 -->
*(on screen at 02:07: terminal — the end of a code review, then "/context" typed with the command menu open)*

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

❯ /context

  /context            Visualize current context usage as a colored grid
  /clear              Clear conversation history and free up context
  /compact            Clear conversation history but keep a summary in context. Optional:…
  /status             Show Claude Code status including version, model, account, API conn…
  /remote-control     Connect this terminal for remote-control sessions
```

<!-- diagram from video at 02:16 -->
*(on screen at 02:16: terminal)*

```
[user]  …\scripter  master !?  v24.5.0  10:17  claude mcp add --transport stdio dev-utils -- python C:/Us
ers/[user]/mcp-server/server.py
Added stdio MCP server dev-utils with command: python C:/Users/[user]/mcp-server/server.py to local config
File modified: C:\Users\[user]\.claude.json [project: C:\Users\[user]\scripter]

[user]  …\scripter  master !?  v24.5.0  10:17  claude
      Claude Code v2.1.81
      Opus 4.6 (1M context) · Claude Max
      ~\scripter

❯
  ? for shortcuts                                    ◐ medium · /effort
```

So if you have a lot of servers configured, this eats into your available context. Run the /mcp command to see what's connected and disable anything that you're not actively using or don't think that you're going to use.

If a tool has a CLI equivalent like gh for GitHub or AWS for AWS, the CLI is more context efficient because it doesn't add persistent tool definitions. You also might benefit from using a skill in the scenario.

<!-- diagram from video at 02:40 -->
*(on screen at 02:40: "SKILL.md"; with document icon, Claude mascot)*

A skill has a name and a description that is loaded into context. Similar to MCP, when Claude thinks it needs to use that skill, it then decides to load it into the context window, which is where you could put the command line interface tools.

<!-- diagram from video at 02:52 -->
*(on screen at 02:52: terminal, zoomed in)*

```
❯ Can you review the pull request on branch sg-221?

* Beboppin'… (esc to interrupt · thinking)

❯
  ? for shortcuts
```

<!-- diagram from video at 02:55 -->
*(on screen at 02:55: the skill loads)*

```
❯ Can you review the pull request on branch sg-221?

● Skill(pr-review)
  ⎿ Successfully loaded skill

✳ Beboppin'… (esc to interrupt · thinking)

❯
  ? for shortcuts
```

If your MCP tools exceed 10% of your context window, Claude Code will automatically switch to tool search mode, which will discover the right tools on demand, but this might not work as well since it's just not in the context.

Now a quick recap.

<!-- diagram from video at 03:05 -->
*(on screen at 03:05: the same frame as 02:16, the terminal after `claude mcp add --transport stdio dev-utils -- python C:/Users/[user]/mcp-server/server.py`)*

```
[user]  …\scripter  master !?  v24.5.0  10:17  claude mcp add --transport stdio dev-utils -- python C:/Us
ers/[user]/mcp-server/server.py
Added stdio MCP server dev-utils with command: python C:/Users/[user]/mcp-server/server.py to local config
File modified: C:\Users\[user]\.claude.json [project: C:\Users\[user]\scripter]

[user]  …\scripter  master !?  v24.5.0  10:17  claude
      Claude Code v2.1.81
      Opus 4.6 (1M context) · Claude Max
      ~\scripter

❯
  ? for shortcuts                                    ◐ medium · /effort
```

MCP connects Claude Code to your external tools and data sources.

<!-- diagram from video at 03:08 -->
*(on screen at 03:08: terminal, top lines cut off; the first line, half hidden at the top edge, reads "Added HTTP MCP server supabase with URL: https://mcp.supabase.com/mcp to project config")*

```
File modified: C:\Users\[user]\scripter\.mcp.json

[user]  …\scripter  master !?  v24.5.0  09:54  claude
      Claude Code v2.1.81
      Opus 4.6 (1M context) · Claude Max
      ~\scripter

❯ /mcp
  ⎿ Authentication successful. Connected to supabase.

❯ Can you retrieve the 5 most recent database entries in supabase?

✻ Shenaniganing… (thinking)

❯
  esc to interrupt
```

<!-- diagram from video at 03:15 -->
*(on screen at 03:15: the same frame as 00:25, the Supabase log explorer, zoomed in)*

```
Claude Car  /  main  PRODUCTION     Connect                    Feedback    Search...
Analytics     Insert source   Templates   Last hour   1 WARNING

1  select
2    cast(timestamp as datetime) as timestamp,
3    event_message, metadata
4  from edge_logs
5  l
     abc edge_logs
```

*(editor: the left sidebar is clipped at the screen edge.)*

Add servers with Claude MCP add, scope them to your project with .mcp.json so that your team gets them automatically, and keep an eye on the context usage by disabling servers that you're not actively using.

<!-- diagram from video at 03:21 -->
*(on screen at 03:21: terminal)*

```
[user]  …\scripter  master !?  v24.5.0  09:51  claude mcp add --transport http linear-server https://mcp.
linear.app/mcp
```

<!-- diagram from video at 03:27 -->
*(on screen at 03:27: /context output)*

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
  └ mcp__plugin_context7_context7__query-docs
  └ mcp__claude_ai_Todoist__add-tasks
  └ mcp__claude_ai_Todoist__complete-tasks
  └ mcp__claude_ai_Todoist__update-tasks
  └ mcp__claude_ai_Todoist__find-tasks
```

<!-- visual at 03:36 skipped: end card "claude.com/courses" -->

**Summary:** Model Context Protocol (MCP) is an open standard that lets Claude Code connect to external tools and data sources. When you ask a question, Claude automatically understands when it should use those tools to better handle your query.

A lot of your context lives outside your codebase — in databases, productivity apps, or public repositories. MCP bridges that gap.

### What Can You Do With It?

First, it's important to understand the concept of "tools" in agentic AI. Tools give agents like Claude Code the ability to perform actions that help them complete tasks more effectively. This is different from typical AI, where you just get a text response back.

For example, if your team uses Linear for project management, you can add a Linear MCP server to bring in the details of your specific issues. If you need up-to-date documentation for a dependency, a docs MCP server like Context7 can provide that to Claude Code.

![Claude Code querying a Linear MCP server to retrieve issue details for a ticket](images/9545fe7bf32a.jpg)

![Claude Code using the Context7 MCP server to look up the latest shadcn/ui documentation](images/512be14fb769.jpg)

### Adding an MCP Server

You can add MCP servers with the `claude mcp add` command. There are two main types:

![Running claude mcp add to add an HTTP Linear MCP server from the terminal](images/1ea8559fe4df.jpg)

- **HTTP servers** are for remote services. These are hosted by the service provider and connect over the network.
- **Stdio servers** are for local processes that run on your machine.

![Running claude mcp add to add a local stdio MCP server with a Python script](images/87e84009c9b7.jpg)

You can manage your servers with `/mcp` inside a Claude Code session to see what's connected, check status, and disable servers you don't need.

![The /mcp command showing connected MCP servers and their status](images/0c88203902f4.jpg)

### Scoping Servers

MCP servers can be scoped in three ways:

1. **Local** — only available in the current project, just for you.
2. **User** — available across all your projects.
3. **Project** — uses a `.mcp.json` file that you check into version control so anyone on the codebase gets the exact same servers automatically.

### Context Costs

MCP servers add their tool names and instructions to your context window, even when you're not actively using them. Each connected server takes some space, so run `/mcp` to see what's connected and disable anything you're not actively using.

![The /mcp server detail view with options to view tools, reconnect, or disable a server](images/0b59a0ace894.jpg)

If a tool has a CLI equivalent (like `gh` for GitHub or `aws` for AWS), the CLI is more context-efficient because it doesn't add a listing for each tool.

You might also benefit from pairing an MCP server with a **Skill** that teaches Claude how to use the server's tools well. A Skill has a name and description loaded into context, and Claude only loads the full skill contents when it determines it needs to use it.

Tool search is on by default, so Claude Code keeps the full definition of each MCP tool out of your context until Claude needs it.

### Recap

MCP connects Claude Code to your external tools and data sources. Add servers with `claude mcp add`. Scope them to your project with `.mcp.json` so your team gets them automatically. And keep an eye on context usage by disabling servers you're not actively using.
