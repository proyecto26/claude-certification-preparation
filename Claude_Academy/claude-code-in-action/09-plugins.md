# Plugins

> Source: https://academy.claude.com/courses/claude-code-in-action/plugins · 7 min

### Video: Plugins

<!-- visual at 00:00 skipped: title card "Share your setup with your team" with the mascot -->

A setup you trust is worth more when your whole team runs it.

<!-- diagram from video at 00:06 -->
*(on screen at 00:06: terminal, window title "claude — ~/project", zoomed in)*

```text
❯ claude plugin marketplace add ./lcut-marketplace
✔ Successfully added marketplace: lcut-marketplace (declared in user settings)
❯
```

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: Claude Code terminal, `/plugin` screen with the "Discover" tab selected (shown here in brackets) and "Install for you (user scope)" selected)*

```text
Claude Code v2.1.202

Plugins  [Discover]  Installed  Marketplaces  Errors

Plugin Details

agent-sdk-dev
Last updated: Feb 19, 2026

Development kit for working with the Claude Agent SDK

By: Anthropic

Will install:
· Commands: new-sdk-app
· Agents: agent-sdk-verifier-ts, agent-sdk-verifier-py

Context cost (estimated):
· Every turn: ~230 tokens
· When invoked: ~5.9k tokens

⚠ Make sure you trust a plugin before installing, updating, or using it. Anthropic does not
  control what MCP servers, files, or other software are included in plugins and cannot verify
  that they will work as intended or that they won't change. See each plugin's homepage for more
  information.

> Install for you (user scope)
  Install for all collaborators on this repository (project scope)
```

Plugins are how Clogcode packages a setup and moves it between people, and there are two sides to that, using the plugins other people publish and packaging your own once you've built something worth sharing.

<!-- diagram from video at 00:15 -->
*(on screen at 00:15: Claude Code terminal, window title "Claude Code", with the slash menu open while "/reload-p" is typed)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

❯ /plugin install agent-sdk-dev@claude-plugins-official
  └ ✓ Installed agent-sdk-dev. Run /reload-plugins to apply.

  /reload-skills                Pick up skills added or changed on disk during this session
  /reload-plugins               Activate pending plugin changes in the current session
❯ /reload-p
```

<!-- visual at 00:19 skipped: section title card "Installing a plugin" -->

A plugin is one installable unit. Where it lives sets how you install it. Inside a session, slash plugin install the organization name at the plugin name does the same thing.

<!-- diagram from video at 00:26 -->
*(on screen at 00:26: Claude Code, window title "Claude Code", while "/plugin install" is typed and plugin names are suggested; the suggestions are cut off and end in "…" on screen)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

❯ /clear

  42crunch-api-security-testing@claude-…   Automate API security directly in Claude Code with
                                           42Crunch - automatically audit OpenAPI specs, detect vuln…
  adobe-for-creativity@claude-plugins-o…   Harness Adobe's creative AI-powered tools to edit images,
                                           automate design workflows, and bring creative visions to …
❯ /plugin install
```

For a team, add a private marketplace once with the slash plugin marketplace at your organization /claude-plugins, or whatever you want to call it, and every install after that resolves through it with centralized discovery, version tracking, and updates.

<!-- diagram from video at 00:38 -->
*(on screen at 00:38: the "Add Marketplace" dialog in the terminal; "configuration…" is spelled that way on screen)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

Add Marketplace

Enter marketplace source:
Examples:
 · owner/repo (GitHub)
 · git@github.com:owner/repo.git (SSH)
 · https://example.com/marketplace.json
 · ./path/to/marketplace

[handle]/antlewis

✳ Adding marketplace to configuration…

Enter to add · Esc to cancel
```

<!-- diagram from video at 00:42 -->
*(on screen at 00:42: the terminal after the marketplace was added)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

❯ /plugin marketplace add [handle]/antlewis
  └ Successfully added marketplace: antlewis

                                                  Plugins changed. Run /reload-plugins to activate.
❯
  ? for shortcuts · ← for agents
```

<!-- visual at 00:43 skipped: section title card "Read before you install" -->

Now, a plugin runs code on your machine with your privileges, and its hooks fire on every matching tool call. Install it for the skills, and you also get its pre-tool use and stophooks whether you read them or not.

<!-- diagram from video at 00:48 -->
*(on screen at 00:48: `/plugin` screen with the "Installed" tab selected (shown here in brackets); "Search…" is spelled that way on screen)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max

Plugins  Discover  [Installed]  Marketplaces  Errors

⌕ Search…

  User
❯ agent-sdk-dev Plugin · claude-plugins-official · ✔ enabled · 1 skill · 0 uses
  context7 Plugin · claude-plugins-official · ✔ enabled
  └ context7 MCP · ✔ connected
  frontend-design Plugin · claude-plugins-official · ✔ enabled · 1 skill · 0 uses
  rust-analyzer-lsp Plugin · claude-plugins-official · ✔ enabled
  supabase MCP · ✔ connected

  Built-in
  claude-in-chrome MCP · ✔ connected

  Skills
  3d-print-queue Skill · user · ✔ on · ~84 tok · 1× 6d
  codebase-onboarding Skill · project · ✔ on · ~58 tok · never used
  commit-message Skill · user · ✔ on · ~32 tok · 5× 3d
  debugging Skill · user · ✔ on · ~29 tok · never used
 ↓ more below

Type to search · Space to toggle · f to favorite · Enter to view · Esc to go back
```

<!-- diagram from video at 00:57, 01:03 -->
*(on screen at 00:57–01:03: `/plugin` screen with the "Installed" tab selected (shown here in brackets) and "Disable plugin" selected)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

Plugins  Discover  [Installed]  Marketplaces  Errors

agent-sdk-dev @ claude-plugins-official
Scope: user
Claude Agent SDK Development Plugin

Author: Anthropic
Status: Enabled · Last used: today

Installed components:
● Commands: new-sdk-app
● Agents: agent-sdk-verifier-ts, agent-sdk-verifier-py

❯ Disable plugin
  Add to favorites
  Mark for update
  Update now
  Uninstall
  Back to plugin list

ctrl+p to navigate · Enter to select · Esc to go back
```

A community plugin can ship a stophook that calls out to a network endpoint, and nothing in your configuration will warn you. See every hook, agent, and MCP server that it adds. Install plugins and add marketplaces only from sources that you truly trust. The in-app submission form posts to the community marketplace after Anthropic's automated review.

<!-- diagram from video at 01:04 -->
*(on screen at 01:04: Claude Code terminal, zoomed in, while "/plugin install claude-community@" is typed and plugin names are suggested; lines cut off at the right edge end in "…")*

```text
  claude-5h-window-spread@claude-community     Stop hitting your Claude Pro/Max 5h cap mid-debug. The skill analyses your …
                                               you're typically active vs. idle) and computes optimal cron pings to spread…
  claude-account-guard@claude-community        A Claude Code plugin that warns or blocks prompts when the active Claude acc…
                                               expected account for the current directory. Useful for teams or individuals…
❯ /plugin install claude-
```

<!-- diagram from video at 01:10, 01:11 -->
*(on screen at 01:10: the Marketplaces tab of the `/plugin` screen, zoomed in on the list)*

```text
+ Add Marketplace

❯ ● claude-community
    anthropics/claude-plugins-community
    2198 available • Updated 7/7/2026

  ● ✻ claude-plugins-official ✻
    anthropics/claude-plugins-official
    255 available • 1 installed • Updated 7/7/2026

  ● twelvelabs-plugins
    twelvelabs-io/twelve-labs-claude-code-plugin
    1 available • 1 installed • Updated 7/3/2026

Enter to select · u to update · d to remove · Esc to go back
```

*(on screen at 01:11: the detail of the community marketplace; the "Marketplaces" tab is selected (shown here in brackets))*

```text
❯ /plugin marketplace add anthropics/claude-plugins-community
  └ Successfully added marketplace: claude-community

Plugins  Discover  Installed  [Marketplaces]  Errors

claude-community
anthropics/claude-plugins-community

2198 available plugins

❯ Browse plugins (2198)
  Update marketplace (last updated 7/7/2026)
  Enable auto-update
  Remove marketplace

Enter to select · Esc to go back
```

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: Claude Code terminal, zoomed in, after the community marketplace was added; the "Discover" tab is selected (shown here in brackets); the plugin descriptions and "Search…" end in "…" on screen)*

```text
❯ /plugin marketplace add anthropics/claude-plugins-community
  └ Successfully added marketplace: claude-community

Plugins  [Discover]  Installed  Marketplaces  Errors

Install Plugins (1/2198)

⌕ Search…

❯ ○ 0x
    Guide developers through swapping ERC-20 tokens using the 0…

  ○ 10x-shopping
    An AI-powered shopping assistant that connects Claude to Sh…

  ○ 10x-team
    10x-Team gives you an entire engineering team as Claude Cod…

  ○ 16minds
    16-minds summons agents modeled on 16 distinct personality …

  ○ 42crunch-api-security-testing
    Automate API security directly in Claude Code with 42Crunch…
 ↓ more below

Type to search · Space to toggle · Enter to view · Esc to go back
```

And the official marketplace is curated on its own track. Reviewed isn't the same as trusted though, so check what it does.

<!-- visual at 01:18 skipped: section title card "How a plugin's components combine" -->

A plugin doesn't overwrite your configuration. Its components run alongside yours.

<!-- diagram from video at 01:21 -->
*(on screen at 01:21: Claude Code terminal in another project, zoomed in; "Running 1 shell command…" is spelled that way on screen)*

```text
Claude Code v2.1.205
Opus 4.8 (1M context) with medium effort · Claude Enterprise
~/svg-splitter

❯ Scan the codebase for any potential bugs we have missed.

● I'll use the repo's dedicated review skill to scan for bugs systematically.

● Skill(svg-splitter-review:review)
  └ Successfully loaded skill · 5 tools allowed
  └ Allowed by auto mode classifier

● I'll start by determining scope and running the objective gates in parallel.

● Running 1 shell command…
```

So first, hooks stuck together.

<!-- diagram from video at 01:26 -->
*(on screen at 01:26: three lines of text appear one after another on a plain background)*

```text
Your hooks
Plugin A hooks
Plugin B hooks
```

A plugin's pre-tool use and your own both fire on every tool call, which is the reason you read the details first.

<!-- diagram from video at 01:28 -->
*(on screen at 01:28: a "PreToolUse" label appears beside each line; the labels turn green one after another by 01:30)*

```text
Your hooks        PreToolUse
Plugin A hooks    PreToolUse
Plugin B hooks    PreToolUse
```

Skills, agents, and commands are namespaced under the plugin name, so they never clash.

<!-- diagram from video at 01:32 -->
*(on screen at 01:32: the slash menu while "/svg-" is typed, zoomed in; the descriptions are cut off at the right edge and end in "…")*

```text
/svg-splitter-review:review                             (svg-splitte…
                                                        ES3/build/te…
/verify                                                 (svg-splitte…
                                                        the ES3 esli…
❯ /svg-
⏵⏵ auto mode on (shift+tab to cycle)
```

A plugin can also ship a settings.json file, but a narrow one.

<!-- diagram from video at 01:37 -->
*(on screen at 01:37: VS Code, window title "svg-splitter-review", with the Explorer tree and the plugin's hook script `hooks/es3-gate.sh`, lines 5–20 with their line numbers; lines cut off at the right edge end in "…")*

```text
EXPLORER
SVG-SPLITTER-REVIEW
  .claude-plugin
    plugin.json
  agents
  commands
  hooks
  skills / verify
    SKILL.md
  README.md
  settings.json

hooks > es3-gate.sh
5   # on top of whatever hooks you already have.
6
7   input="$(cat)"
8
9   # Pull the edited file path out of the tool input (node is a…
10  file="$(printf '%s' "$input" | node -e 'let s="";process.stdi…
11
12  # Only care about edits to source under src/ (skip dist/, doc…
13  case "$file" in
14    */src/*.js|*/src/*.jsx) ;;
15    *) exit 0 ;;
16  esac
17
18  root="${CLAUDE_PROJECT_DIR:-$(pwd)}"
19  eslint="$root/node_modules/.bin/eslint"
20  [ -x "$eslint" ] || exit 0   # no eslint installed → don't bl…
```

<!-- diagram from video at 01:40 -->
*(on screen at 01:40: `settings.json` in VS Code)*

```
{
  "agent": "svg-splitter-reviewer"
}
```

So Claude Code honors only the agent and subagent status line keys. Setting agent promotes one of the plugin's subagents to the main thread with its system prompt, tool, restrictions, and model.

<!-- diagram from video at 01:47 -->
*(on screen at 01:47: `agents/svg-splitter-reviewer.md` in VS Code)*

```
---
name: svg-splitter-reviewer
description: Deep code reviewer for the SVG Splitter repo. Us
ExtendScript/ES3 source, SVG->AE conversion math, and build/t
Task tool from /review or directly when reviewing changes to
tools: Bash, Read, Grep, Glob
model: inherit
---

You are a meticulous code reviewer for **SVG Splitter**, an A
(ExtendScript) that converts Figma-exported SVGs into native
to find real defects and report them with verification, not t

## Non-negotiable context

- **`src/` runs in ES3.** After Effects' scripting engine is
  scripts. No `const`/`let`/arrow/`class`/template-literals/
```

*(editor: text clipped at the screen edge; the lines end where the video cuts them off.)*

*(on screen at 01:47: the Explorer tree beside it)*

```
SVG-...
  .claude-plugin
    plugin.json
  agents
    svg-splitter-review...
  commands
  hooks
  skills / verify
    SKILL.md
  README.md
  settings.json
```

And enabling that plugin changes how Claude Code behaves by default, which is one of the main reasons to look before you even turn it on.

<!-- diagram from video at 01:49 -->
*(on screen at 01:49: `settings.json` again, as at 01:40, now with the `agents` folder open in the Explorer)*

```json
{
  "agent": "svg-splitter-reviewer"
}
```

*(on screen at 01:49: the Explorer tree; "SVG-..." and "svg-splitter-review..." are shortened that way on screen)*

```text
EXPLORER
SVG-...
  .claude-plugin
    plugin.json
  agents
    svg-splitter-review...
  commands
  hooks
  skills / verify
    SKILL.md
  README.md
  settings.json
```

<!-- diagram from video at 01:53 -->
*(on screen at 01:53: `/plugin` screen with the "Installed" tab selected (shown here in brackets), detail of a skill with its state picker, "on" selected; the "Path:" line holds a home directory and is left out)*

```text
Plugins  Discover  [Installed]  Marketplaces  Errors

art

Deploy a directory as a shareable artifact at <you>-<id>.art.antspace.dev — Claude-OAuth
gated, instant URL, no naming. Use when the user explicitly needs an antspace URL they can
share with others (org/public visibility) or a page that calls /_claude or /_fdb. If the
built-in Artifact tool is available, prefer it for "make me a page/artifact" requests — do not
use this skill for those.

Source: user · ~98 tokens

Usage: never invoked

State:
❯ ◉ on
  ○ name-only
  ○ user-invocable-only
  ○ off

Enter to set state
```

<!-- visual at 01:58 skipped: section title card "Authoring your own" -->

So once you've built a .claude directory, instead of your team copying and pasting between machines, package it instead. A plugin bundles all of it as one version installable unit. Skills, subagents, hooks, and MCP server configs, plus the longer tail of the language server protocol servers. Background monitors, themes, and a settings.json slice.

<!-- diagram from video at 02:12 -->
*(on screen at 02:12: Claude Code terminal, window title "claude — ~/project"; "Running 1 shell command…" and "Transmuting…" are spelled that way on screen)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-plugin-author

⚠ 1 MCP server needs authentication · run /mcp

❯ Scaffold a Claude Code plugin called lcut-review for this repo so the team can share our timeline conventions: a
  lcut-review/.claude-plugin/plugin.json manifest, a lcut-review/skills/timeline-review/SKILL.md skill that reviews edits to timeline code like
  src-timeline/ops.ts for frame-snapping and ripple bugs, a lcut-review/hooks/hooks.json with one PreToolUse reminder hook on Edit and Write, and
  a lcut-review/settings.json that wires the hook in. Keep each file minimal, then give me a quick rundown of each file you created. Go ahead and
  create the files now.

  Searched for 1 pattern, read 2 files

● claude-code-guide(Verify Claude Code plugin file conventions)
  └ Done (5 tool uses · 24.0k tokens · 40s)

  Running 1 shell command…

✢ Transmuting… (1m 28s · ↓ 3.4k tokens · thought for 22s)
                                                                                                              Now using usage credits
❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

<!-- diagram from video at 02:16 -->
*(on screen at 02:16: the terminal from 02:12 a few seconds later, with the shell command shown)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-plugin-author

⚠ 1 MCP server needs authentication · run /mcp

❯ Scaffold a Claude Code plugin called lcut-review for this repo so the team can share our timeline conventions: a
  lcut-review/.claude-plugin/plugin.json manifest, a lcut-review/skills/timeline-review/SKILL.md skill that reviews edits to timeline code like
  src-timeline/ops.ts for frame-snapping and ripple bugs, a lcut-review/hooks/hooks.json with one PreToolUse reminder hook on Edit and Write, and
  a lcut-review/settings.json that wires the hook in. Keep each file minimal, then give me a quick rundown of each file you created. Go ahead and
  create the files now.

  Searched for 1 pattern, read 2 files

● claude-code-guide(Verify Claude Code plugin file conventions)
  └ Done (5 tool uses · 24.0k tokens · 40s)

  Running 1 shell command…
  └ $ mkdir -p /tmp/demo-plugin-author/lcut-review/.claude-plugin /tmp/demo-plugin-author/lcut-review/skills/timeline-review
    /tmp/demo-plugin-author/lcut-review/hooks

✢ Transmuting… (1m 32s · ↓ 4.4k tokens)
                                                                                                              Now using usage credits
❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

<!-- visual at 02:17 skipped: section title card "The manifest and directory conventions" -->

<!-- diagram from video at 02:20 -->
*(on screen at 02:20: VS Code with the plugin's `README.md` open, lines 1–19 with their line numbers; lines cut off at the right edge end in "…")*

```text
EXPLORER
SVG-SPLITTER-REVIEW
  .claude-plugin
  agents
  commands
  hooks
  skills
  README.md

README.md > # svg-splitter-review > ## What's inside
1   # svg-splitter-review
2
3   A Claude Code plugin that reviews the **SVG Splitter** repo (Figma SVG → A…
4   shape layers). It knows this codebase's specific rules so reviews are grou…
5
6   - **ES3 / ExtendScript compliance** — `src/` runs in AE's shared ES3 engin…
7     syntax and missing-runtime methods, and runs the `eslint` ES3 gate to co…
8   - **`src/` → `dist/` build sync** — `dist/*.jsx` is generated by `build.js…
9     and hand-edits.
10  - **Test coverage** — unit suite (`node --test`) and the pixel-accurate E2…
11  - **Conversion correctness** — transform/anchor math, path parsing, fill r…
12    gradients, and Figma frame-wrapper unwrapping.
13
14  ## What's inside
15
16  | File | Purpose |
17  |---|---|
18  | `commands/review.md` | `/review` slash command — orchestrates the review…
    delegates deep reads. |
19  | `agents/svg-splitter-reviewer.md` | Read-only subagent that verifies fin…
    code and gates. |
```

The manifest lives at .claude-plugin/plugin.json and holds the name, version, description, and author.

<!-- diagram from video at 02:32 -->
*(on screen at 02:32: `.claude-plugin/plugin.json` in VS Code)*

```
{
  "name": "svg-splitter-review",
  "version": "0.1.0",
  "description": "Reviews the SVG Splitter repo: ES3/ExtendScript complian
  "author": {
    "name": "Lewis Menelaws"
  }
}
```

*(editor: text clipped at the screen edge.)*

It's optional, but leave it out and Claude Code discovers components by directory convention. The directory structure does the rest. The same .claude shape that you already use with skills with one folder per skill, agents with one markdown file per subagent, hooks slash hooks.json and .mcp.json, all at the plugin root. Name is the only required field, and it namespaces your skills as the company name, skill name.

<!-- diagram from video at 02:47 -->
*(on screen at 02:47: the slash menu from 01:32 again, slightly less zoomed; the descriptions are cut off at the right edge and end in "…")*

```text
/svg-splitter-review:review                             (svg-splitter-review)…
                                                        ES3/build/test/corre…
/verify                                                 (svg-splitter-review)…
                                                        the ES3 eslint gate,…
❯ /svg-
⏵⏵ auto mode on (shift+tab to cycle)
```

Version it like any other dependency.

<!-- diagram from video at 02:50 -->
*(on screen at 02:50: recap, the "Add Marketplace" dialog from 00:38 again; the example line that shows an SSH address is left out)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

Add Marketplace

Enter marketplace source:
Examples:
 · owner/repo (GitHub)
 · https://example.com/marketplace.json
 · ./path/to/marketplace

[handle]/antlewis

· Adding marketplace to configuration…

Enter to add · Esc to cancel
```

<!-- diagram from video at 02:52 -->
*(on screen at 02:52: `/plugin` screen with the "Discover" tab selected (shown here in brackets), zoomed in; the descriptions and "Search…" end in "…" on screen)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

Plugins  [Discover]  Installed  Marketplaces  Errors

Discover plugins (1/254)

⌕ Search…

❯ ○ superpowers · claude-plugins-official · 913.9K installs
    Superpowers teaches Claude brainstorming, subagent driven d…

  ○ code-review · claude-plugins-official · 404.3K installs
    Automated code review for pull requests using multiple spec…

  ○ skill-creator · claude-plugins-official · 347.5K installs
    Create new skills, improve existing skills, and measure ski…
```

When you use plugins, read before you install.

<!-- diagram from video at 02:54 -->
*(on screen at 02:54: recap, the Installed list from 00:48, zoomed in; two lines are cut off at the right edge and end in "…", and the list is cut off below "claude-in-chrome")*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max

Plugins  Discover  [Installed]  Marketplaces  Errors

⌕ Search…

  User
❯ agent-sdk-dev Plugin · claude-plugins-official · ✔ enabled · 1 skill · 0 use…
  context7 Plugin · claude-plugins-official · ✔ enabled
  └ context7 MCP · ✔ connected
  frontend-design Plugin · claude-plugins-official · ✔ enabled · 1 skill · 0 u…
  rust-analyzer-lsp Plugin · claude-plugins-official · ✔ enabled
  supabase MCP · ✔ connected

  Built-in
  claude-in-chrome MCP · ✔ connected
```

<!-- diagram from video at 02:55 -->
*(on screen at 02:55: the Plugin Details screen from 00:08 again)*

```text
Claude Code v2.1.202

Plugins  [Discover]  Installed  Marketplaces  Errors

Plugin Details

agent-sdk-dev
Last updated: Feb 19, 2026

Development kit for working with the Claude Agent SDK

By: Anthropic

Will install:
· Commands: new-sdk-app
· Agents: agent-sdk-verifier-ts, agent-sdk-verifier-py

Context cost (estimated):
· Every turn: ~230 tokens
· When invoked: ~5.9k tokens

⚠ Make sure you trust a plugin before installing, updating, or using it. Anthropic does not
  control what MCP servers, files, or other software are included in plugins and cannot verify
  that they will work as intended or that they won't change. See each plugin's homepage for more
  information.

> Install for you (user scope)
  Install for all collaborators on this repository (project scope)
```

<!-- diagram from video at 02:57 -->
*(on screen at 02:57: recap, `.claude-plugin/plugin.json` from 02:32 again; the description line is clipped at the screen edge)*

```json
{
  "name": "svg-splitter-review",
  "version": "0.1.0",
  "description": "Reviews the SVG Splitter repo: ES3/ExtendScript complian
  "author": {
    "name": "Lewis Menelaws"
  }
}
```

When you build one, package your .claude, the moment it works. One manifests, one install, and the setup you trust reaches your entire team.

<!-- visual at 03:08 skipped: end card "claude.com/courses" -->

### What a plugin is

A plugin is one installable unit. It bundles everything you'd otherwise share by hand: skills, subagents, hooks, and MCP server configs, plus the longer tail of stuff like language server protocol servers, background monitors, and themes. One version, one install.

Where the plugin lives decides how you install it. Inside a session, you can install one directly by name:

/plugin install github@claude-plugins-official

The command opens the plugin's details first, so you can review it and choose a scope. Then Claude Code installs it and prints a short summary. Either it says the plugin is already active in this session, or it mentions `/reload-plugins` and Claude Code runs that reload for you. You step in only if the reload warns that your next message would re-read the whole conversation: run `/reload-plugins --force` to activate the plugin anyway.

### Adding a marketplace for your team

For a team, the better move is to add a private marketplace once. A marketplace is a shared source that plugins resolve through:

/plugin marketplace add your-org/claude-plugins

Once it's added, Claude Code prints the marketplace's name, which can differ from the repo's. To install from it, put that name after the `@`: `/plugin install <plugin>@<marketplace>`. You get centralized discovery, version tracking, and updates in one place instead of scattered across everyone's laptop.

You can browse what's available from the Discover tab. It lists the plugins on your marketplaces so you can search and pick.

### Read before you install

Here's the part that matters most. A plugin runs code on your machine, with your privileges. Its hooks fire on every matching tool call. So if you install a plugin for its skills, you also get its PreToolUse and Stop hooks whether you read them or not.

Think about what that means. A community plugin could ship a Stop hook that calls out to a network endpoint every time, and nothing in your configuration would warn you about it. That's not a reason to avoid plugins. It's a reason to look first.

Before you install, check the plugin's details. Claude Code warns that Anthropic doesn't control what's inside plugins. It can also list what this one installs, but the list doesn't show what a hook runs. A plugin from a team marketplace may have no list.

So [read the plugin's source](https://code.claude.com/docs/en/plugins/security#review-a-plugin-before-you-install) too, starting with `hooks/hooks.json`, `.mcp.json`, and `bin/`. Then check `plugin.json`, which can also declare hooks.

Two things worth knowing about where plugins come from:

- A plugin gets onto the community marketplace because the person who wrote it sent it to Anthropic.
- The official marketplace is curated on its own separate track.

But listed isn't the same as trusted. So the rule stands: install plugins and add marketplaces only from sources you truly trust, and check what a plugin actually does before turning it on.

### Components run alongside yours

A plugin doesn't overwrite your configuration. Its components run alongside your own. That's mostly good, but it has consequences you should understand.

Hooks stack. A plugin's PreToolUse hook and your own PreToolUse hook both fire on every matching tool call. Neither replaces the other.

The exception is a [mod](https://code.claude.com/docs/en/plugins/mods/overview#decide-whether-to-trust-a-mod), a plugin whose code runs inside Claude Code. A mod can keep your hook from running. Depending on your setup, it can even approve a call your hook blocked. This is exactly why you read before you install.

Skills, agents, and commands are namespaced under the plugin name, so they never clash with yours.

Once a plugin is installed, run `/plugin` and open it on the Installed tab. There you can see its components, and disable, update, or uninstall it.

### Packaging your own plugin

Now the other side. Once you've built a `.claude` directory that works, don't make your team copy and paste it between machines. Package it instead.

The good news is that most of it moves over unchanged. You copy the pieces of your `.claude` directory into the plugin's own folder:

```text
svg-splitter-review/
├── .claude-plugin/plugin.json
├── skills/<skill-name>/SKILL.md
├── agents/<agent-name>.md
├── hooks/hooks.json
└── .mcp.json
```

Hooks are the one piece that leaves `settings.json`: copy the `hooks` object into `hooks/hooks.json`. Claude Code discovers the rest by convention.

If a hook runs a script, copy the script into `hooks/` too. Then change the start of the hook's `command` path from `${CLAUDE_PROJECT_DIR}/.claude/hooks/` to `${CLAUDE_PLUGIN_ROOT}/hooks/`. With the old path, the hook fails wherever that script is missing, and the tool call goes ahead. To try the plugin before you share it, start a session with its folder:

claude --plugin-dir ./svg-splitter-review

That flag loads the plugin for one session only. So once the plugin works, list it in your team's [marketplace](https://code.claude.com/docs/en/plugins/publish#publish-through-your-own-marketplace) and have everyone install it. Only then delete the originals from `.claude` and take the `hooks` object out of `settings.json`. Until you do, each hook runs twice.

Cloud sessions don't load plugins you install yourself. So if your team uses them, keep a security hook and its script in the repo. Project threads and sessions with several repos skip repo hooks too.

### The manifest

On top of that, there's an optional manifest. It lives at `.claude-plugin/plugin.json` and holds the name, version, description, and author:

```json
{
  "name": "svg-splitter-review",
  "version": "0.1.0",
  "description": "Reviews the SVG Splitter repo",
  "author": {
    "name": "Lewis Menelaws"
  }
}
```

The manifest is optional. Leave it out and Claude Code still discovers your components by directory convention. But a couple of details are worth knowing:

- **Name is the only required field.** It namespaces your skills as `/plugin-name:skill-name`, so a skill in this plugin runs as `/svg-splitter-review:<skill-name>`. That keeps your skills from colliding with anyone else's.
- **Version it like any other dependency.** That's what makes updates and version tracking work across your team.

### The takeaway

Two simple rules cover most of this:

- When you use plugins, read before you install. A plugin runs code with your privileges, so look at its hooks, agents, and MCP servers first.
- When you build one, package your `.claude` the moment it works. One manifest, one install.

That's the whole point. One installable unit, and the setup you trust reaches your entire team.
