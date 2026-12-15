# Sharing skills

> Source: https://academy.claude.com/courses/introduction-to-agent-skills/sharing-skills · 15 min

**By the end, you'll be able to:**

- Share skills with your team by committing them to a Git repository
- Distribute skills across projects through plugins and marketplaces
- Deploy skills organization-wide using enterprise managed settings
- Configure custom subagents to use specific skills

### Sharing skills

### Video: Sharing skills

Correction: The video says built-in subagents can't use skills, and that custom subagents can use only the skills you list. A subagent that has the Skill tool can find and invoke skills. The words in brackets, at 1:56 and 2:04, correct what the video says.

<!-- visual at 00:00 skipped: title card -->

Skills become more valuable when shared. A PR review skill that only you use is helpful.

<!-- on-screen at 00:05 -->
*(on screen at 00:05: a Claude Code window asked to review a pull request)*

```text
❯ Can you review the pull request on branch sg-221?

+ Beboppin'… (esc to interrupt · thinking)

❯
  ? for shortcuts
```

The same skill shared across your team standardizes code review and provides a consistent experience amongst your organization, which is much better.

<!-- diagram from video at 00:10 -->
*(on screen at 00:10: the GitHub repository page on the branch profile-change; the committer's avatar and user name before the commit message are left out; the right-hand column is cut off at the screen edge)*

```text
profile-change had recent pushes 14 seconds ago        Compare & pull request
profile-change   3 Branches   0 Tags   Go to file   Add file   Code
This branch is 3 commits ahead of and 2 commits behind master.   Contribute
Include all hooks, agents and skills for team to use with Claude Code.   a9ce94e · now   5 Commits
.claude            Include all hooks, agents and skills for team to use with Clau...   now
app                Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
frontend           Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
tests              Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
.gitignore         Include all hooks, agents and skills for team to use with Clau...   now
CLAUDE.md          Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
requirements.txt   Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
style-guide.md     Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
README
Add a README
Add a README with an overview of your project.
```

```text
About
No description, website, or topics provide
Activity
0 stars
0 watching
0 forks
Releases
No releases published
Create a new release
Packages
No packages published
Publish your first package
Languages
Python 100.0%
Suggested workflows
Based on your tech stack
Python Package using Anaconda        Configure
Create and test a Python package on
multiple Python versions using Anaconda
for package management.
```

Here are ways you can share your skills.

<!-- visual at 00:17, 00:20 skipped: section card "Share through version control" -->

Now, the simplest sharing method is committing skills to your repository. Place them in .claude/skills.

<!-- diagram from video at 00:22 -->
*(on screen at 00:22: VS Code, zoomed in on the Source Control panel while the commit message is typed; on the right the tab "CLAUDE.md" and an open Markdown file whose breadcrumb and lines are cut off at the screen edge)*

```text
SOURCE CONTROL
REPOSITORIES
  fastapi-project        profile-change+
CHANGES
  Include all hooks, agents and skills for
  team to use with Claude Code
  ✓ Commit
  Staged Changes                                    16
    .gitignore                                      M
    settings.json  .claude                          A
    code-quality-reviewer-next.md  .claude\agents   A
```

```text
.claude > skills > codebas
 7   # Codeba
69   ## Addin
81   ### Prot
88       retu
89   ```
90
91   ## Usefu
```

Anyone who clones a repository gets these skills automatically.

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: the GitHub repository page again, zoomed in on the file list; the committer's avatar and user name before the commit message are left out)*

```text
profile-change had recent pushes 14 seconds ago        Compare & pull request
profile-change   3 Branches   0 Tags   Go to file   Add file   Code
This branch is 3 commits ahead of and 2 commits behind master.   Contribute
Include all hooks, agents and skills for team to use with Claude Code.   a9ce94e · now   5 Commits
.claude            Include all hooks, agents and skills for team to use with Clau...   now
app                Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
frontend           Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
tests              Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
.gitignore         Include all hooks, agents and skills for team to use with Clau...   now
CLAUDE.md          Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
requirements.txt   Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
style-guide.md     Add comprehensive tests for task, transaction, user, and utili...   1 minute ago
```

No extra installation. It's just what you're doing already.

<!-- on-screen at 00:34 -->
*(on screen at 00:34: GitHub, inside the `.claude` folder; the committer's avatar and user name are left out)*

```text
profile-change   fastapi-project / .claude /
Include all hooks, agents and skills for team to use with Claude Code.
This branch is 3 commits ahead of and 2 commits behind master.
Name
..
agents
hooks
skills
settings.json
```

When you push updates, everyone gets them on the next pull. This works well for team coding standards, project-specific workflows, skills that reference your codebase structure.

<!-- visual at 00:45, 00:47 skipped: section card "Plugin distribution" -->

Another way you can distribute your skills is through plugins. Think of plugins as ways to extend Claude Code with custom functionality, but designed to be shared across teams and projects.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: a Claude Code terminal window (tab "Claude Code") after `/plugin`: the plugin browser)*

```text
Discover plugins (1/46)
⌕ Search…

❯ ◯ code-review · claude-plugins-official · 68.6K installs
    Automated code review for pull requests using multiple sp...

  ◯ github · claude-plugins-official · 65.6K installs
    Official GitHub MCP server for repository management. Cre...

  ◯ ralph-loop · claude-plugins-official · 49.9K installs
    Interactive self-referential AI loops for iterative devel...

  ◯ typescript-lsp · claude-plugins-official · 48K installs
    TypeScript/JavaScript language server for enhanced code i...

  ◯ playwright · claude-plugins-official · 43.9K installs
    Browser automation and end-to-end testing MCP server by M...
 ↓ more below

type to search · Space to toggle · Enter to details · Esc to back
```

<!-- on-screen at 00:51 -->
*(on screen at 00:51: the plugin browser on the Marketplaces tab)*

```text
❯ /plugin
Plugins   Discover   Installed   Marketplaces   (←/→ or tab to cycle)

Manage marketplaces

❯ + Add Marketplace

  • ✻ claude-plugins-official ✻
    anthropics/claude-plugins-official
    51 available • 5 installed • Updated 2/4/2026

  • lewis-claude-plugins
    C:\Users\[user]\lewis-demo-marketplace
    1 available • 1 installed • Updated 2/4/2026

Enter to select · u to update · r to remove · Esc to go back
```

<!-- on-screen at 00:53 -->
*(on screen at 00:53: the marketplace "lewis-claude-plugins" opened)*

```text
lewis-claude-plugins
C:\Users\[user]\lewis-demo-marketplace

1 available plugin

Installed plugins (1):
 • fastapi-plugin
   FastAPI development tools including unit testing

❯ Browse plugins (1)
  Update marketplace (last updated 2/4/2026)
  Enable auto-update
  Remove marketplace
  Enter to select · Esc to go back
```

<!-- diagram from video at 00:58 -->
*(on screen at 00:58: VS Code, window title "plugin.json - fastapi-plugin - Visua" (cut off); Explorer "FASTAPI-PLUG..." with one folder; the open file plugin.json is still empty)*

```text
.claude-plugin
```

```text
.claude-plugin > plugin.json
1
```

In your plugin project, create a directory called skills.

<!-- on-screen at 01:02 -->
*(on screen at 01:02: the same empty plugin project; a caption with the mascot types itself out at the bottom)*

```text
Note: we are in a new project at the root directory. This project is
seperate from the one we worked on before.
```

<!-- on-screen at 01:04 -->
*(on screen at 01:04: a new folder `skills` is being named above `.claude-plugin`)*

This will then follow a similar file structure to the .claude directory in our project with the name of the skill with a SKILL.md file.

<!-- on-screen at 01:06 -->
*(on screen at 01:06: the context menu of `skills`)*

```text
New File...                  A
New Folder...                Shift+A
Reveal in File Explorer      Shift+Alt+R
Open in Integrated Terminal
Find in Folder...
Add Folder to Chat
Cut                          Ctrl+X
Copy                         Ctrl+C
Paste                        Ctrl+V
Copy Path                    Shift+Alt+C
```

<!-- on-screen at 01:09 -->
*(on screen at 01:09: a subfolder of `skills` is being named; "fastapi-ui" typed so far)*

<!-- on-screen at 01:11 -->
*(on screen at 01:11: the Explorer shows `skills\fastapi-unit-tester`, and a new file name is being typed in it ("SKILL" so far))*

<!-- diagram from video at 01:13 -->
*(on screen at 01:13: the same plugin project, window title "● SKILL.md - fastapi-plugin - Visual Studio Code"; tabs "plugin.json" and "SKILL.md" (unsaved); line 3 is being typed)*

```text
.claude-plugin
skills\fastapi-unit-tester
  SKILL.md
```

```text
skills > fastapi-unit-tester > SKILL.md
1  ---
2  name: fastapi-unit-tester
3  descro
4  ---
```

And after you distribute your plugin to a marketplace, other users can download it into Claude Code for themselves to use.

<!-- diagram from video at 01:16 -->
*(on screen at 01:16: a terminal window (tab "C:\WINDOWS\system32\cmd.") with Claude Code and "/" typed; the descriptions end in "…" on screen)*

```text
Claude Code v2.1.31
Opus 4.5 · Claude Max
~\fastapi-project

❯ /

  /init                     Initialize a new CLAUDE.md file with codebase docum…
  /codebase-onboarding      Helps new developers understand this codebase. Use …
  /frontend-design          Create distinctive, production-grade frontend inter…
  /anthropic-video-script   Write video scripts for YouTube content about the A…
  /find-skills              Helps users discover and install agent skills when …
  /skill-creator            Guide for creating effective skills. This skill sho…
```

<!-- on-screen at 01:17 -->
*(on screen at 01:17: `/fastapi` typed)*

```text
❯ /fastapi
  /fastapi-plugin:run-unit-tests   Write unit tests for FastAPI endpoints using pytest…
  /codebase-onboarding             Helps new developers understand this codebase. Use …
```

<!-- on-screen at 01:19 -->
*(on screen at 01:19: the command is sent)*

```text
❯ /fastapi-plugin:run-unit-tests

✻ Scurrying…

❯
  esc to interrupt
```

<!-- on-screen at 01:21 -->
*(on screen at 01:21: Claude answers)*

```text
❯ /fastapi-plugin:run-unit-tests

● I'll run the unit tests for this FastAPI project. Let me first check if there are
  existing tests and then run them.

  Searching for 1 pattern… (ctrl+o to expand)

✻ Scurrying…
```

This is best if your skills have functionality that isn't too project-specific and can be used by community members.

<!-- diagram from video at 01:24 -->
*(on screen at 01:24: the same terminal window, `/plugin` typed; one second later the plugin browser opens)*

```text
[user]  …\fastapi-project  profile-change !  [clock]  claude

Claude Code v2.1.31
Opus 4.5 · Claude Max
~\fastapi-project

❯ /plugin
                                                    In auth.py
                                       ◯ /ide for Visual Studio Code
```

```text
Discover plugins (1/46)
⌕ Search…

❯ ◯ code-review · claude-plugins-official · 68.6K installs
    Automated code review for pull requests using multiple sp...

  ◯ github · claude-plugins-official · 65.6K installs
    Official GitHub MCP server for repository management. Cre...

  ◯ ralph-loop · claude-plugins-official · 49.9K installs
    Interactive self-referential AI loops for iterative devel...

  ◯ typescript-lsp · claude-plugins-official · 48K installs
    TypeScript/JavaScript language server for enhanced code i...

  ◯ playwright · claude-plugins-official · 43.9K installs
    Browser automation and end-to-end testing MCP server by M...
 ↓ more below

type to search · Space to toggle · Enter to details · Esc to back
```

<!-- visual at 01:28 skipped: section card "Enterprise deployment" -->

Administrators can deploy skills organization-wide through managed settings.

<!-- diagram from video at 01:33 -->
*(on screen at 01:33: VS Code, tab "managed-settings.json" (unsaved), breadcrumb "C: > Users > [user] > managed-settings.json > ..."; a new key is being typed on line 24)*

```
"permissions": {
  "deny": [
    "Read(./.env.*)",
    "Read(./secrets/**)"
  ]
},
"env": {
  "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
  "OTEL_METRICS_EXPORTER": "otlp"
},
"companyAnnouncements": [
  "Welcome to Acme Corp! Review our code guidelines at docs.acme.com",
  "Our new security policies are now active. For more info check out security.acme.com"
],
"str|
```

*(on screen at 01:33: Autocomplete suggestions: `strictKnownMarketplaces` (tooltip: "(Managed settings only) Allowlist of plugin marketplaces users can add. Undefined = no restrictions, empty array = lockdown. Uses exact matching for source specifications."), `spinnerTipsEnabled`, `showTurnDuration`, `skipWebFetchPreflight`, `awsCredentialExport`, `respectGitignore`)*

<!-- on-screen at 01:37 -->
*(on screen at 01:37: managed-settings.json after the new key is filled in)*

```text
16    "env": {
17      "CLAUDE_CODE_ENABLE_TELEMETRY": "1",
18      "OTEL_METRICS_EXPORTER": "otlp"
19    },
20    "companyAnnouncements": [
21      "Welcome to Acme Corp! Review our code guidelines at docs.acme.com",
22      "Our new security policies are now active. For more info check out security.acme.com"
23    ],
24    "strictKnownMarketplaces": [
25      {
26        "source": "github",
27        "repo": "acme-corp/approved-plugins"
28      },
29      {
30        "source": "npm",
31        "package": "@acme-corp/compliance-plugins"
32      }
33    ]
34  }
```

Enterprise skills take highest priority. Like we discussed before, they override personal project and plugin skills with the same name. This is for mandatory standards, security requirements, compliance workflows, coding practices that must be consistent across the organization. Keyword must.

<!-- visual at 01:51, 01:54 skipped: section card "Sharing to subagents" -->

Here's something that surprises people. [Subagents don't see the skills you've already invoked.] Yeah. When you delegate a task to a subagent, it starts with a fresh, clean context.

<!-- diagram from video at 02:00 -->
*(on screen at 02:00: a Claude Code terminal over the editor)*

```text
> Use the marketing-copy-writer agent to change the copy on my landing page
at /app/static

✶ Tinkering… (esc to interrupt · thinking)

>
  ? for shortcuts
```

<!-- on-screen at 02:02, 02:04 -->
*(on screen at 02:02: the subagent starts; from 02:04 "ctrl+b to run in background" appears under it)*

```text
> Use the marketing-copy-writer agent to change the copy on my landing page
at /app/static

● marketing-copy-writer(Rewrite landing page copy)
  ⎿  > Review and rewrite the marketing copy for the TaskFlow landing page

✻ Tinkering… (esc to interrupt · thinking)
```

[Built-in agents like Explore and Plan don't preload skills, but a subagent that has the Skill tool can still find and invoke them. Only custom subagents you define can preload skills, and only the ones you list.]

To create a custom subagent with skills, add an agent.md file in .claude/agents. The skills field lists which skills to load.

<!-- diagram from video at 02:14 -->
*(on screen at 02:14: VS Code, zoomed in on the Explorer "FASTAPI-PROJECT"; the pointer is on the fourth agent file, whose name is shortened by the panel; the open file CLAUDE.md is cut off at the screen edge)*

```text
.claude
  agents
    code-quality-reviewer-next.md
    code-quality-reviewer.md
    css-style-guide-reviewer.md
    frontend-security-accessibility-re...   U
  hooks
  skills
    codebase-onboarding
    pr-description
    review
```

```text
CLAUDE.md > # CLAUDE.md >
   You, 28 minutes ago | 2 a
1  # CLAUDE.md
2
3  This file provid
   with code in thi
4
```

<!-- on-screen at 02:17 -->
*(on screen at 02:17: the camera pulls back to the whole window: the agent file frontend-security-accessibility-reviewer.md is open, the same file as at 02:28)*

These skills are loaded when the subagent starts, not on demand like in the main conversation. So take that into consideration. First ensure these skills exist.

<!-- diagram from video at 02:28 -->
*(on screen at 02:28: VS Code, window title "frontend-security-accessibility-reviewer.md - fastapi-project - Visual Studio Code"; the Explorer on the left and the agent file, lines 1–18, cut off at the right edge)*

```text
.claude
  agents
    code-quality-reviewer-next.md
    code-quality-reviewer.md
    css-style-guide-reviewer.md
    frontend-security-accessibilit...   U
  hooks
  skills
    accessibility-audit
      SKILL.md                          U
    codebase-onboarding
    performance-check
    pr-description
  settings.json
.venv
app
frontend
tests
.gitignore
CLAUDE.md
requirements.txt
style-guide.md
```

```text
.claude > agents > frontend-security-accessibility-reviewer.md > ...
 1  ---
 2  name: frontend-security-accessibility-reviewer
 3  description: "Use this agent when you need to review frontend code for accessibility c
 4  tools: Bash, Glob, Grep, Read, WebFetch, WebSearch, Skill, TaskCreate, TaskGet, TaskUp
 5  model: sonnet
 6  color: blue
 7  ---
 8
 9  You are an expert frontend code reviewer specializing in accessibility (a11y), securit
10
11  ## Your Core Responsibilities
12
13  ### Accessibility Review (WCAG Compliance)
14  You will thoroughly examine code for:
15  - **Semantic HTML**: Proper use of heading hierarchy, landmarks (main, nav, aside, foo
16  - **Keyboard Navigation**: Focus management, tab order, focus indicators, keyboard tra
17  - **ARIA Implementation**: Correct ARIA roles, states, and properties; avoiding ARIA m
18  - **Form Accessibility**: Labels, error messages, required field indicators, input ass
```

<!-- on-screen at 02:30 -->
*(on screen at 02:30: `.claude/skills/accessibility-audit/SKILL.md` in VS Code)*

```text
 1  ---
 2  name: accessibility-audit
 3  description: Checks for accessibility issues.
 4  ---
 5
 6  Check for:
 7  - Proper ARIA labels and roles
 8  - Keyboard navigation support
 9  - Color contrast ratios
10  - Screen reader compatibility
```

<!-- on-screen at 02:33, 02:34 -->
*(on screen at 02:33: the folder performance-check is expanded, and at 02:34 its SKILL.md opens)*
```
---
name: performance-check
description: Check for performance issues in frontend applications.
---

Perform a frontend focused review. Apply both the accessibility checklist and the performance checklist. Prioritize user experience over anything else.
```

Okay, it exists. Then create the subagent using the Claude Code subagent creator.

<!-- diagram from video at 02:36 -->
*(on screen at 02:36: a Claude Code terminal window after `/agents`)*

```text
Claude Code v2.1.31
Opus 4.5 · Claude Max
~\fastapi-project

❯ /agents

Create new agent
Describe what this agent should do and when it should be used (be comprehensive for best results)

I want you to review the frontend for any issues with accessibility,

  Enter to submit · Esc to go back
```

If you have a subagent that you want to add these skills to already, just go to the existing agent.md file. Then after that, create the skills field and add your skills.

<!-- on-screen at 02:46 -->
*(on screen at 02:46: back in the agent file, lines 1–18 as at 02:28, cursor on the empty line 8)*

<!-- on-screen at 02:49 -->
*(on screen at 02:49: a new line 7 is being typed into the front matter)*

```text
5  model: sonnet
6  color: blue
7  skills: accessi
8  ---
```

When you delegate to the subagent, it has both skills loaded and applies them to every single review.

<!-- on-screen at 02:52 -->
*(on screen at 02:52: a Claude Code terminal; the prompt line shows the user, the folder, the branch and a clock)*

```text
[user]  …\fastapi-project  profile-change ✗!?  [clock]  claude

Claude Code v2.1.31
Opus 4.5 · Claude Max
~\fastapi-project

❯ Please use the @"frontend-security-accessibility-reviewer (agent)" to review my frontend code

✻ Schlepping…

❯
  esc to interrupt                                         ◯ IDE disconnected
```

<!-- visual at 02:57 skipped: section card "When to use Skills with subagents" -->

Now, this pattern works really well when you want isolated task delegation with specific expertise. Different subagents need different skills, front-end reviewer versus back-end reviewer.

<!-- diagram from video at 03:05 -->
*(on screen at 03:05: a terminal window (tab "Frontend Code Review"); the last line of the agent call is cut off at the right edge)*

```text
[user]  …\fastapi-project  profile-change ✗!?  [clock]  claude

Claude Code v2.1.31
Opus 4.5 · Claude Max
~\fastapi-project

❯ Please use the @"frontend-security-accessibility-reviewer (agent)" to review my frontend code

● I'll launch the frontend-security-accessibility-reviewer agent to review your frontend code.

  frontend-security-accessibility-reviewer(Review frontend code for security and accessibility)
  ⎿  Review the frontend code in this codebase for accessibility compliance, security vulnerabilities, and general errors. This

     ctrl+b to run in background

✶ Schlepping… (thought for 3s)

❯
  esc to interrupt
```

<!-- on-screen at 03:08 -->
*(on screen at 03:08: the subagent has worked)*

```text
● frontend-security-accessibility-reviewer(Review frontend code for security and accessibility)
  ⎿

     +18 more tool uses (ctrl+o to expand)
     ctrl+b to run in background

✻ Schlepping… (thought for 3s)
```

You want to enforce standards in delegated work without relying on prompts. Only list skills that are always relevant to the subagent's purpose.

Share skills through project directories for team access, plugins for cross-repository distribution, or enterprise deployment for organization-wide standards.

<!-- diagram from video at 03:17 -->
*(on screen at 03:17: the VS Code Source Control panel from 00:22 again, the commit message now ending in a full stop)*

```text
SOURCE CONTROL
REPOSITORIES
  fastapi-project        profile-change+
CHANGES
  Include all hooks, agents and skills for
  team to use with Claude Code.
  ✓ Commit
  Staged Changes                                    16
    .gitignore                                      M
    settings.json  .claude                          A
    code-quality-reviewer-next.md  .claude\agents   A
```

```text
.claude > skills > codebas
 7   # Codeba
69   ## Addin
81   ### Prot
88       retu
89   ```
90
91   ## Usefu
```

<!-- on-screen at 03:20 -->
*(on screen at 03:20: the Source Control panel after the commit)*

```text
SOURCE CONTROL
REPOSITORIES
  fastapi-project        profile-change  0↓ 1↑
CHANGES
  Message (Ctrl+Enter to commit on "profil...
  Sync Changes 1↑
```

<!-- on-screen at 03:22, 03:24, 03:26 -->
*(on screen at 03:22: the terminal from 01:24 with `/plugin` typed, then the plugin browser as at 00:50, then managed-settings.json as at 01:37)*

Subagents don't inherit skills automatically, so list them explicitly in the subagent's skills field.

<!-- on-screen at 03:32, 03:36, 03:39 -->
*(on screen at 03:32: zoomed in on the agent file; line 7 "skills: access" is typed from 03:36)*

```text
5  model: sonnet
6  color: blue
7  skills: accessibility-audit,
8  ---
```

Built-in agents can't access skills. Only custom subagents can in your .claude/agents.

<!-- on-screen at 03:42 -->
*(on screen at 03:42: the terminal "Frontend Code Review" as at 03:05)*

Skills load when the subagent starts, so only list skills that are always relevant to its purpose.

<!-- visual at 03:48 skipped: end card "claude.com/resources/courses" -->

**Summary:** Skills become much more valuable when they're shared across a team or organization. This video covers the three main distribution methods — repository commits, plugins, and enterprise managed settings — and explains how to configure custom subagents to use skills. You'll learn which approach fits which scenario and how to handle an important gotcha: subagents don't inherit skills automatically.

### Key takeaways

- **Project skills** in `.claude/skills` are shared automatically through Git — anyone who clones the repo gets them
- **Plugins** let you distribute skills across repositories via marketplaces for broader community use
- **Enterprise managed settings** deploy skills organization-wide with the highest priority, ideal for mandatory standards and compliance
- **Subagents don't see the skills you've already invoked** . If they have the Skill tool, they can still find and invoke skills
- Built-in agents (like Explore and Plan) **don't preload skills** . Only custom subagents can list skills to load at startup, in their `skills` field

Skills become much more valuable when they're shared. A PR review skill that only you use is helpful, but that same skill shared across your entire team standardizes code review and creates a consistent experience across your organization. Let's look at the different ways you can distribute skills.

### Committing Skills to Your Repository

The simplest sharing method is committing skills directly to your repository. Place them in `.claude/skills`, and anyone who clones the repo gets those skills automatically — no extra installation needed.

When you push updates, everyone gets them on the next pull. This approach works well for:

- Team coding standards
- Project-specific workflows
- Skills that reference your codebase structure

The `.claude` directory contains your agents, hooks, skills, and settings — all version-controlled and shared with the team through normal Git workflows.

### Distributing Skills Through Plugins

Plugins are a way to extend Claude Code with custom functionality designed to be shared across teams and projects. In your plugin project, create a `skills` directory that follows a similar file structure to the `.claude` directory — each skill gets its own folder with a `SKILL.md` file inside.

After you distribute your plugin to a marketplace, other users can discover and install it into Claude Code for themselves.

![Claude Code Discover plugins, a searchable list of plugins from claude-plugins-official with install counts.](images/de5659fdb867.png)

This approach is best when your skills aren't too project-specific and can be useful to community members beyond your immediate team.

### Enterprise Deployment Through Managed Settings

Administrators can deploy skills organization-wide through managed settings. Each skill goes in `.claude/skills/` inside the managed settings directory on each machine, for example, `/etc/claude-code/.claude/skills/` on Linux. Enterprise skills take the highest priority: they override personal and project skills with the same name.

![managed-settings.json with telemetry environment variables, two company announcements, and a strictKnownMarketplaces list.](images/2373313fe9e5.png)

Managed settings also control plugins. For example, `strictKnownMarketplaces` limits which marketplaces people can add and install plugins from. The screenshot above includes an `npm` entry, which matches nothing, so this example uses a `url` entry instead:

```json
"strictKnownMarketplaces": [
  {
    "source": "github",
    "repo": "acme-corp/approved-plugins"
  },
  {
    "source": "url",
    "url": "https://plugins.example.com/marketplace.json"
  }
]
```

Enterprise deployment is the right choice for mandatory standards, security requirements, compliance workflows, and coding practices that *must* be consistent across the organization. The keyword here is "must."

### Skills and Subagents

Here's something that surprises people: a subagent doesn't see the skills you've already invoked. When you delegate a task to a subagent, it starts with a fresh, clean context, unless it's a [fork](https://code.claude.com/docs/en/sub-agents#fork-the-current-conversation), which starts with a copy of your conversation. A subagent that starts fresh can still find and invoke skills through the Skill tool, as long as it has that tool.

There are important distinctions to understand:

- **Built-in agents** (like Explore and Plan) don't preload skills
- **Custom subagents** you define can preload the skills you list in their `skills` field. If you give one a `tools` list, keep `Skill` in it so the subagent can still invoke unlisted skills
- Preloaded skills are loaded in full when the subagent starts, not on demand like in the main conversation

To create a custom subagent with skills, add an agent markdown file in `.claude/agents`. You can write the file yourself or ask Claude to create it for you. If `.claude/agents` didn't exist when your session started, restart Claude Code to load the new subagent. The screenshot below shows the `/agents` wizard, which was removed in Claude Code v2.1.198.

![Claude Code new agent prompt, typed text starting "I want you to review the frontend for any issues with accessibility".](images/dc6b8b0e1a60.png)

The agent file's `skills` field lists which skills to load. Here's what the frontmatter looks like:

```yaml
---
name: frontend-security-accessibility-reviewer
description: "Use this agent when you need to review frontend code for accessibility..."
tools: Bash, Glob, Grep, Read, WebFetch, WebSearch, Skill
model: sonnet
color: blue
skills: accessibility-audit, performance-check
---
```

When you delegate to this subagent, it has both skills loaded and applies them to every review. First make sure the skills exist in your `.claude/skills` directory, then either create a new subagent or add the `skills` field to an existing agent's markdown file.

This pattern works really well when:

- You want isolated task delegation with specific expertise
- Different subagents need different skills (frontend reviewer vs. backend reviewer)
- You want to enforce standards in delegated work without relying on prompts

### Lesson reflection

- Which sharing method (repository, plugin, enterprise) makes the most sense for the skills you've been thinking about building?
- Do you have workflows where custom subagents with specific skills would improve consistency in delegated work?
