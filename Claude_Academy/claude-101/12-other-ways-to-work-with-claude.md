# Other ways to work with Claude

> Source: https://academy.claude.com/courses/claude-101/other-ways-to-work-with-claude · 15 min

**By the end, you'll be able to:**

- Understand when to use Claude Code, Claude Tag, Claude Design, Claude for Microsoft 365, and Claude in Chrome

As we mentioned at the start of this course, Claude is an intelligence. [Claude.ai](https://Claude.ai) is just one way of working with it.

Claude is also available in several specialized tools designed to meet you where you already work. This lesson introduces additional ways to work with Claude, each tailored to specific workflows and use cases.

### Claude Code

### Video: Claude Code

*(silent demo, described from video frames)*

The video has no narration (background music only). Frames sampled every 2.5 seconds show two tasks run in parallel in Claude Code on the web:

<!-- visual at 00:00 skipped: animated hand-drawn icon (title animation) -->
<!-- visual at 00:02 skipped: blank card (transition) -->
<!-- diagram from video at 00:05 -->
1. 00:05 – A message from "Matt": "Morning team! Standup is in 90 minutes. Friendly reminder - let's try to close out those QA bugs from last week's testing round before we kick off new work. We've still got 2 open:" with the bullets "Make the inventory dashboard update in real-time" and "Round subscription discount amounts down to the nearest dollar". "got 2 open:" is circled.

<!-- diagram from video at 00:10, 00:12, 00:15 -->
2. 00:10 – The "Claude Code – Research preview" web UI at claude.ai/code: an "Ask Claude to write code..." input, repository "acme/tea-sales", environment "Cloud", and a Sessions list ("Tax calculation details" marked "Answered", "Add fall welcome banner" on acme/mobile-tea with a "+263 −11" diff marked "Open"); the right pane shows a pixel mascot and "let's git together and code".
3. 00:12 – The first request is typed: "Add real-time inventory to the ACME tea store dashboard".
4. 00:15 – It becomes the session "Add real-time inventory tracking". Claude's steps: "Read Dashboard.tsx", "I can see you're using React with a modular component structure. Let me check the API setup...", "Read teas.ts", "Found your REST endpoints. I'll need to add WebSocket support for real-time".

<!-- diagram from video at 00:22, 00:25, 00:27 -->
5. 00:22 – While that session keeps working ("Edit TeaInventory.tsx", "Added grouping logic for green, black, herbal, and oolong teas. Now let me write some helper functions for computing expiration dates and warnings:", "Reticulating..."), a second request is typed in the input and circled by hand: "round subscription discounts down to nearest dolla..." (cut off).
6. 00:25 – A second session, "Round subscription amounts to dollar", appears above the first one in the Sessions list.
7. 00:27 – In the second session, under the request "round subscription discounts down to nearest dollar", Claude replies "I'll get right on that!", runs "Grep discount", "Read pricing_utils.ts" and "Read models.ts", and says "I've found the logic for computing subscription discounts. Let me make that change."

<!-- diagram from video at 00:32, 00:35 -->
8. 00:32 – After "Edit pricing_utils.ts", the user adds "don't forget to write tests", and Claude replies "Good idea! Let me see if there are any existing tests".
9. 00:35 – Claude runs "Grep test" and "Read src/tests/pricing.ts": "Looks like we've got a robust set of pricing tests already, but none related to subscription discounts. I'll add a few." Meanwhile the inventory session shows "+211 −33" and "Draft".

<!-- diagram from video at 00:40, 00:42, 00:49 -->
10. 00:40 – The inventory session finishes: "Write teaHelpers.ts", "Now, let me add an ExpirationBadge component for teas expiring within 30 days:", "Let me make sure the tests pass:" ("Bash npm run lint && npm run test" → "Build succeeded in 6 seconds", "Errors: 0; warnings: 2"), "Great! This all looks good. Let me push this to Github." (a "git add -A && git commit -m "Add real-time inventory tracking" && git push" step), "Done!". The branch "claude/realtime-inventory +211 -33" is shown with "Create PR" and "Open in CLI" buttons and a "Reply to Claude..." input, and the cursor clicks "Create PR".
11. 00:42 – GitHub "Open a pull request" page for acme/tea-sales (base "main" ← a "claude/realtime..." branch), titled "Update inventory dashboard in real-time", described as "Use websockets to update the inventory dashboard in realtime." with the bullets "Add websocket library", "Add useInventory() hook", "Add test for hook", "Remove manual refresh button". The cursor clicks "Create pull request".
12. 00:49 – The created pull request on GitHub: "Update inventory dashboard in real-time", "Open", "acme-user wants to merge 3 commits into main from claude/realtime-inventory", tabs "Conversation 4", "Commits 3", "Checks 17", "Files changed 3"; "acme-user commented 1 minute ago" with the "Summary" "Use websockets to update the inventory dashboard in realtime." and the same four bullets; the sidebar shows "Reviewers", "Assignees" ("No one—assign yourself"), "Labels" and "Projects" ("None yet").

<!-- diagram from video at 00:50, 00:52 -->
13. 00:50 – Matt's message again, with a "Message Matt" reply box.
14. 00:52 – A reply is typed and posted by "Nate": "#847 ✅ #852 ✅ Two bugs down, PRs ready for review #891, you're next on my list".

<!-- visual at 00:57 skipped: end card ("Claude Code" logo) -->

**Summary:** Claude Code is an agentic coding tool that works where you work — in your terminal, IDE, browser, or even in Slack. It understands your codebase, executes commands, and handles entire development workflows through natural language.

**When to use Claude Code:**

- You want to build features by describing what you need in plain English, and have Claude write the code, run tests, and create commits
- You need to debug issues by pasting error messages and having Claude analyze your codebase to identify and fix problems
- You're navigating an unfamiliar codebase and want to ask questions about how different parts work together
- You want to automate tedious tasks like fixing lint errors, resolving merge conflicts, or writing release notes
- You prefer working in your terminal alongside your existing IDE and development tools rather than switching to a separate interface

### Claude Tag

### Video: Claude Tag

<!-- visual at 00:00 skipped: logo (Claude app icon over a blurred office background) -->

<!-- on-screen at 00:02 -->
*(on screen at 00:02, two chat cards over a blurred office; the first has a check-mark reaction "1", the reply is added at 00:04 and ends with a clapperboard emoji)*

> **lydia**

> @Claude can you take triage for the next few hours?

> **Claude**

> On it. Good luck at the shoot — you're on in 15

<!-- visual at 00:06 skipped: title "Tag @Claude in", typed in over the office footage -->
<!-- visual at 00:10 skipped: speaker shot (overhead, she walks to the desk) -->
<!-- visual at 00:14 skipped: lower-third "Lydia Hallie, Claude Code Team" -->

<!-- on-screen at 00:22 -->
*(on screen at 00:22, a Slack message box floats beside a close-up of the speaker)*

> hey @Claude

At Anthropic, we've been tagging Claude in for most of this year, so honestly, all of this is just how we work now. And across Anthropic, Claude Tag opens 65% of our product pull requests. So, for example, here, we have a team about a week out from shipping a product.

<!-- visual at 00:34 skipped: logo (Slack logo on a green background) -->

So, what's going on in engineering?

<!-- on-screen at 00:37 -->
*(on screen at 00:37, a Slack workspace with the channel open; the oldest message is half hidden behind a date pop-up "Thursday, June 4th"; each message carries an evening time label, Drew's an afternoon one; the window zooms in and "scheduled exports" in Drew's message is highlighted a few seconds later)*

> Silvern Capital

> Threads · Huddles · Drafts & sent · Directories

> Channels: cards-credit-risk · complaints-compliance · exec-team · group-risk · launch · leadership · legal-team · marketing-squad · paylater-ops · product-eng-launches · sales

> Direct messages: Tomás · Drew · Rena · Priya · Sam · Vik · Marcus

> # product-eng-launches · Messages · Add canvas

> Nadia: fyi ATL-421 (cadence picker desig… s in the ticket

> Yesterday

> Nadia: export job telemetry streaming. throughput nominal, p99 latency 180ms, delivery SLO green

> 2 replies · Last reply 24 hours ago

> Vik: job failure alerts wired to pagerduty. tested w/ a forced failure, paged in 40s

> 3 replies · Last reply 24 hours ago

> Vik: queue prototype's live. pushed it to 50k/sec on the load box, p99 under 200ms

> 5 replies · Last reply 23 hours ago

> Today

> Drew: @Nadia did scheduled exports land? Sam keeps telling me it's the thing his deals are stuck on

> Message #product-eng-launches

Drew heard from a sales rep that one feature, scheduled exports, is the thing their biggest deals are waiting on. He doesn't own it, so he asked the person who does. Notice that this is all multiplayer.

<!-- on-screen at 00:47 -->
*(on screen at 00:47, the thread window "Thread in #product-eng-launches"; Nadia's reply appears at 00:48)*

> **Thread** # product-eng-launches

> Drew · Just now: @Nadia did scheduled exports land? Sam keeps telling me it's the thing his deals are stuck on

> 1 reply

> Nadia · Just now: backend's half there, never got wired up.

> @Claude build scheduled exports. there's a stub in services/export, design's on ATL-421

> Reply… · Also send to # product-eng-launches

Nadia tags Claude, then Claude keeps up with the group thread, reacting to product decisions made in real-time.

<!-- on-screen at 00:51 -->
*(on screen at 00:51, the thread grows one reply at a time: Claude at 00:51, Nadia at 00:53, Claude's new plan at 00:55, Drew and Nadia at 00:56, Claude's question at 00:57; the time labels change from "Just now" to "1 minute ago" and "2 minutes ago")*

> Claude · AGENT: On it — **Scheduled exports** will have per-user toggle in account settings; anyone who turns it on gets their export run nightly. Reuses the existing job, ~150 lines.

> Nadia: hold up... not per-user. workspace-level, admins set it for everyone. that's a different surface

> Claude · AGENT: Replanning — *workspace* setting, admin-only panel.

> Means a new workspace_schedules table instead of a user column.

> Drew: also @Sam said Harlow specifically asked for "every Monday" not just on/off. they want to pick the cadence

> Nadia: cadence picker, let's do at least: daily / weekly (choose which day) / monthly

> Claude · AGENT: ✓ Noted, cadence picker added. New workspace_schedules table means migrating 2.1M rows — (a) blocking, ~5 min lock, or (b) additive + backfill, zero downtime. Any preference?

<!-- on-screen at 00:58 -->
*(on screen at 00:58, Nadia answers and Claude posts its finished checklist; below the heading comes a line "todos as of" with an afternoon time and "(just now)")*

> Nadia · Just now: b, always b

> Claude · AGENT · Just now

> ✓ Design workspace_schedules table

> ✓ Admin panel + cadence picker

> ✓ Cron dispatcher

> ✓ Backfill job

> ✓ Integration suite

> Scheduled exports — workspace-level

> Open session in Claude

It opens the PR, and it lands the change.

<!-- on-screen at 00:59 -->
*(on screen at 00:59, the pull request line is added under the checklist, then the replies follow; Drew's last reply is a raised-hands emoji)*

> Up: #4131 feat: scheduled exports (workspace-level, cadence picker) · +612 −38 · suite green · migration is additive

> Nadia · Just now: looks good to me

> Drew · Just now: lgtm from me too. ship it

> Claude · AGENT · Just now: Great, merging now.

And the cool part is that Claude knew what the feature was and where in the code base to go. It scoped each channel and the context each team has, and over time, it builds memory as the work happens.

<!-- visual at 01:05 skipped: speaker close-up and desk shots -->

Claude knows here that what it just pushed affects launch marketing.

<!-- on-screen at 01:18 -->
*(on screen at 01:18, a thread in another channel; "scheduled exports landed this afternoon" and "But the blog draft and the beta invite email don't" are highlighted)*

> **Thread** # launch

> Claude · AGENT · Just now: Heads up for this channel — scheduled exports landed this afternoon in #product-eng-launches (#4131 merged). It's now in the beta. Launch date doesn't move. But the blog draft and the beta invite email don't mention it. Want me to add it to both?

> Reply… · Also send to # launch

Claude keeps the team moving without the typical cross-team communication lag.

<!-- on-screen at 01:22 -->
*(on screen at 01:22, Priya replies, then a few seconds later Claude posts a to-do list; "✱" marks the step in progress, "○" a step not started; under it a line "todos as of" with an afternoon time and "(just now)")*

> 2 replies

> Priya · Just now: Oh nice, yes to both!

> Claude · AGENT · Just now

> ✱ Grabbing latest blog from Drive

> ○ Add line to blog under 'What's in the beta'

> ○ Update feature table

> ○ Update beta invite email

> Open session in Claude

Also, notice that Priya didn't open Drive. Claude made the edit itself.

<!-- on-screen at 01:33 -->
*(on screen at 01:33, the same to-do list after each step was ticked in turn)*

> ✓ Grabbed latest blog from Drive

> ✓ Added line to blog under 'What's in the beta'

> ✓ Updated feature table

> ✓ Updated beta invite email

> Blog + beta invite updated

It has its own account and its own permissions. Claude has access to the systems it needs on a per-team, per-channel basis.

<!-- visual at 01:35 skipped: speaker at the laptop, before the overlay appears -->

So, Claude in the legal channel can see contract information.

<!-- diagram from video at 01:40 -->
```mermaid
flowchart TB
  L["#legal"] --> C1["(Claude icon)"] --> K["Contracts"]
```

In the engineering channel, it edits the code base.

<!-- diagram from video at 01:43 (second column added) -->
```mermaid
flowchart TB
  L["#legal"] --> C1["(Claude icon)"] --> K["Contracts"]
  E["#eng"] --> C2["(Claude icon)"] --> CB["Codebase"]
```

But if you tag Claude in the legal channel to edit the code base, it won't.

<!-- diagram from video at 01:46 (a dashed vertical divider appears between the two columns; an unlabeled arrow branches off the #legal Claude's arrow toward the #eng column and ends before the divider) -->
```mermaid
flowchart TB
  L["#legal"] --> C1["(Claude icon)"] --> K["Contracts"]
  C1 --> X[" "]
  D[" "]
  E["#eng"] --> C2["(Claude icon)"] --> CB["Codebase"]
  X ~~~ D
  style X fill:none,stroke:none
  style D fill:none,stroke-width:1px,stroke-dasharray: 5 5
```

*(editor: on screen the divider is an unlabeled dashed vertical line between the two columns, drawn here as a blank node with a thin dashed outline; the third arrow ends in empty space just before it, so its end is drawn as a blank node, and it does not reach "Codebase".)*

Not because it's being polite, but because it literally could not see it. Memory respects the same boundaries, so what it learned in a private channel or a DM stays there. And just to repeat, Claude has its own account, so every credential used is logged.

<!-- visual at 01:53 skipped: speaker close-ups and wide shots at the desk -->

Tagging in Claude has changed how I work and how our team's at Anthropic work. Just add Claude to one channel, tag it in, and see what happens. 

<!-- visual at 02:12 skipped: speaker shot (overhead, typing on the laptop) -->

<!-- on-screen at 02:15 -->
*(on screen at 02:15, two chat cards over the office; Claude's reply is added at 02:16)*

> **lydia**

> Back! How's triage going?

> **Claude**

> Smooth — 11 sorted, 3 worth your eyes tomorrow. How was the shoot?

<!-- visual at 02:19 skipped: title "@Claude", typed in over a blurred office -->
<!-- visual at 02:22 skipped: end card "Claude" logo -->

**Summary:** Claude Tag brings Claude directly into Slack, allowing you to get help in channels and threads or bring Slack context into your Claude conversations — just tag Claude in any thread.

**When to use [Claude Tag](https://claude.com/product/tag):**

- You want to draft responses to messages, summarize lengthy threads, or break down complex discussions without leaving Slack
- You need to prepare for meetings by having Claude pull together relevant conversations and shared documents from your workspace
- You're onboarding to a new team and want help understanding ongoing projects by reviewing channel history
- You want to hand off coding tasks directly from a bug report or feature discussion—just tag Claude and it can spin up a Claude Code session using the surrounding context
- You need to quickly get answers about industry trends, technical concepts, or company information during a conversation

### Claude Design

Claude Design turns ideas into working interfaces. Describe what you want in plain language — or start from a sketch or screenshot — and Claude builds an interactive prototype as an artifact you can edit directly, share with your team, or hand to Claude Code to build. It works inside any conversation with Claude and in the Artifacts tab.

**When to use Claude Design:**

- You want to go from a written brief, sketch, or reference screenshot to a working UI prototype without writing code
- You're exploring design directions and want to generate and compare several variations quickly
- You need to iterate on layout, copy, or interactions without editing markup — on the canvas, with a comment, or by asking (the "Creating with artifacts" lesson covers the mechanics)
- You want a prototype that uses your team's design system, so what you hand off matches what engineering will build

> **Availability:** Claude Design inside your conversations is available on every plan, including Free. On Team an admin can turn it off, and on Enterprise an admin manages it in Organization settings > Artifacts. The "Creating with artifacts" lesson covers how it fits alongside Claude Slides and Claude Docs.

### Claude for Excel

### Video: Claude for Excel

This is Claude for Excel. So you may be familiar with Claude in other contexts. Claude has a mobile app and a desktop application, as well as our website Claude.ai and even Claude Code. But Claude is also available inside the environment that you use the most, inside your Excel workbooks. And I wanna show you today what that looks like.

So here I've got an HR headcount plan. Let's say you just inherited this headcount planning model from a colleague. It's got multiple tabs, formulas linking everywhere, and you need to get up to speed. But instead of clicking through each sheet trying to piece it together, let's just ask Claude.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00–00:30)* "Assumptions" sheet, "HR Planning Model - Key Assumptions" table (tabs: Assumptions, Headcount, Compensation, Summary):

| Assumption | Value | Unit | Notes |
| --- | --- | --- | --- |
| Annual Attrition Rate | 10.0% | % | Historical average |
| Annual Merit Increase | 3.0% | % | Budget guidance |
| Benefits Loading | 28.0% | % of base | Includes health, 401k, etc. |
| Bonus Target - IC | 10.0% | % of base | Individual contributors |
| Bonus Target - Manager | 15.0% | % of base | People managers |
| Bonus Target - Director+ | 20.0% | % of base | Director and above |
| Avg Days to Backfill | 60 | days | Recruiting estimate |
| Contractor Markup | 1.35 | multiplier | Agency fee included |
| Payroll Tax Rate | 7.7% | % | FICA employer portion |

So the first thing I'm going to do is open Claude from the upper right. I'm going to make it a little bit bigger so we can see it a little bit better. And then I'm going to start asking it questions.

<!-- visual at 00:24 skipped: live product view, cell A1 is selected before Claude is opened -->

<!-- on-screen at 00:40 -->
*(on screen at 00:40, the Claude panel opens at the right of the sheet and is dragged wider)*

> Claude for Excel

> Opus 4.5 · BETA

> Take actions in Excel

> Build financial models · Explain this workbook · Transform messy data · Debug my formulas

> What can I do for you? · Accept all edits

<!-- diagram from video at 00:45 -->
*(on screen at 00:45)* empty Claude panel with suggestion chips: "Build financial models", "Explain this workbook", "Transform messy data", "Debug my formulas".

So the first question I have here is really just about context. Walk me through this workbook. What's on each tab and how do they connect?

<!-- on-screen at 00:54 -->
*(on screen at 00:54, the first question sent in the Claude panel)*

> Walk me through this workbook—what's on each tab and how do they connect?

And what you'll see Claude doing is starting to explore the workbook. It's not just listing the tabs. It's explaining the data flow. It's reading everything and understanding how everything links together.

<!-- on-screen at 00:57 -->
*(on screen at 00:57–01:15, Claude's reply streaming in the panel; the "Purpose" column of its table is cut off at the panel edge, cut-off text ends in "…")*

> I'll read all four sheets to understand the workbook structure and how they connect.

> Read Assumptions sheet

> Read Headcount sheet

> Read Compensation sheet

> Read Summary sheet

> Here's a walkthrough of this HR Planning Model workbook:

> **1. `Assumptions` – Central Input Hub**

> This sheet contains all the key assumptions that drive the model:

> | Assumption | Value | Purpose |
> | --- | --- | --- |
> | Annual Attrition Rate | 10% | Calculates projec… departures |
> | Annual Merit Increase | 3% | Budget guidance |
> | Benefits Loading | 28% | Health, 401k, etc… base |
> | Bonus Targets | 10%/15%/20% | By level (IC/Manager/Dir… |
> | Avg Days to Backfill | 60 | Recruiting timel… estimate |
> | Contractor Markup | 1.35x | Agency fee inclu… |
> | Payroll Tax Rate | 7.65% | FICA employer p… |

> The blue-highlighted values in column B are inputs that cascade throughout the model.

> **2. `Headcount` – Workforce Planning**

> Details 21 roles across 6 departments with:

> - **Current HC** – Starting headcount (64 total)
> - **Planned Hires** – New positions to fill
> - **Projected Attrition** – Calculated using `=ROUND(CurrentHC × Assumptions!$B$4, 0)` *(links to Assumptions)*
> - **Year-End HC** – Formula: Current + Hires – Attrition
> - **Base Salary** – Per-role salary data

> **3. `Compensation` – Total Cost Model**

> Calculates fully loaded cost per role by pulling data from both other sheets:

> - **Base Salary** → Links from `Headcount H:H`
> - **Benefits** → `Base × Assumptions!$B$6` (28%)
> - **Bonus Target** → Links to IC/Manager/Director rates from Assumptions
> - **Payroll Tax** → `Base × Assumptions!$B$12` (7.65%)
> - **Fully Loaded Cost** → Sum of all components (~$4.78M total)
> - **HC** → Links to Year-End HC from Headcount sheet

> **4. `Summary` – Executive Dashboard**

> Aggregates everything into an executive view:

> - **Key Metrics**: Total current HC, planned hires, attrition, year-end HC, total comp cost, average fully loaded cost
> - **By Department**: Uses `SUMIF` to roll up headcount and costs from the detail sheets

And you can see here it's talking about how assumptions is the place where the central inputs come in that affect the model. And then that links into headcount, which feeds into compensation, which ultimately rolls up into a summary tab.

<!-- visual at 01:04 skipped: live product view, the same reply scrolling in the panel as it streams -->

<!-- diagram from video at 01:15 -->
```mermaid
flowchart TD
  subgraph F["How They Connect (Data Flow)"]
    A["Assumptions<br/>Central inputs (attrition %, benefits %, bonus %, tax %)"] --> H["Headcount<br/>Uses attrition % to calculate projected departures<br/>Stores base salaries"]
    H --> C["Compensation<br/>Pulls salaries + year-end HC from Headcount<br/>Pulls benefits/bonus/tax rates from Assumptions"]
    C --> S["Summary<br/>Aggregates totals from Headcount & Compensation"]
  end
```

So in seconds, you can understand how the whole model works. This is exactly the kind of analysis that you could get from the person who created the model in the first place. But in this case, Claude is really just doing it for you inside your context.

Now you can see here, something interesting came up. It's found an error. There's a ref error in the headcount tab.

<!-- on-screen at 01:20 -->
*(on screen at 01:20–01:45, the end of the same reply)*

> **⚠️ Issue Detected**

> There are **#REF! errors** propagating through the model, starting in `Headcount E15` (formula `=#REF!+2`). This cascades to:

> - Headcount totals (E25, G25)
> - Compensation (J15, J25)
> - Summary metrics (B5, B7, B9, C16, C20, D16, D20)

> Would you like me to investigate and fix the broken reference?

And we can go over here to the headcount tab to take a look at that. So you can see, yep, there's at least one, maybe several ref errors here. The first one is in E15. And so Claude is offering to investigate and fix the references that are cascading throughout this workbook. So let's do that.

<!-- visual at 01:29 skipped: live product view, the cursor moves to the Headcount tab -->

<!-- on-screen at 01:32 -->
*(on screen at 01:32, the "Headcount" sheet, "2025 Headcount Plan by Department"; the next column is cut off at the panel edge as "Year-…" and shows "#R…" in rows 15 and 25)*

> | Department | Role | Level | Current HC | Planned Hires | Projected Attrition |
> | --- | --- | --- | --- | --- | --- |
> | Engineering | Software Engineer | IC3 | 12 | 4 | 1 |
> | Engineering | Software Engineer | IC4 | 8 | 2 | 1 |
> | Engineering | Engineering Manager | M1 | 3 | 1 | 0 |
> | Engineering | Senior Manager | M2 | 1 | 0 | 0 |
> | Engineering | Director | D1 | 1 | 0 | 0 |
> | Product | Product Manager | IC3 | 4 | 2 | 0 |
> | Product | Product Manager | IC4 | 3 | 1 | 0 |
> | Product | Group PM | M1 | 1 | 0 | 0 |
> | Product | Director, Product | D1 | 1 | 0 | 0 |
> | Sales | Account Executive | IC2 | 8 | 3 | 1 |
> | Sales | Account Executive | IC3 | 6 | 2 | 1 |
> | Sales | Sales Manager | M1 | 2 | #REF! | 0 |
> | Sales | Director, Sales | D1 | 1 | 0 | 0 |
> | Marketing | Marketing Specialist | IC2 | 3 | 1 | 0 |
> | Marketing | Marketing Manager | IC3 | 2 | 1 | 0 |
> | Marketing | Director, Marketing | D1 | 1 | 0 | 0 |
> | HR | HR Generalist | IC2 | 2 | 0 | 0 |
> | HR | HR Manager | M1 | 1 | 0 | 0 |
> | Finance | Financial Analyst | IC2 | 2 | 1 | 0 |
> | Finance | Senior Analyst | IC3 | 1 | 0 | 0 |
> | Finance | Controller | D1 | 1 | 0 | 0 |
> | **TOTAL** | | | **64** | **#REF!** | **4** |

So we'll tell Claude there's a ref error in cell E15 on the headcount tab. You know, can you diagnose and can you fix this?

<!-- on-screen at 01:51 -->
*(on screen at 01:51, the second message sent)*

> There's a #REF! error in cell E15 on the Headcount tab. What's causing it and can you fix it?

And what Claude will do is trace the error. It already understands a fair amount of the specific context from its initial analysis. And here it can see the issue, right? It can see what's going on. It understands what the broken problem is.

<!-- on-screen at 01:54 -->
*(on screen at 01:54, Claude's diagnosis)*

> Check E15 and nearby cells

> I can see the issue. The formula in `Headcount E15` is `=#REF!+2`, which means it was referencing a cell that has since been deleted (likely a row or column removal).

> Looking at the pattern in the Planned Hires column:

> - E13 (Account Executive IC2): 3
> - E14 (Account Executive IC3): 2
> - **E15 (Sales Manager M1)**: `=#REF!+2` ← Broken
> - E16 (Director, Sales D1): 0
> - E17 (Marketing Specialist): 1

> The other cells in this column contain simple numeric values (hardcoded inputs), not formulas. This cell likely should also be a hardcoded number. Given the context (Sales Manager planned hires), a reasonable value would be **0** or **1** to match the pattern of managerial roles.

Now, it's giving you a choice. It's saying, well, my recommendation would be to replace the formula with zero, and there's other ways to do this. You could set it to one if you are planning to hire someone, or it could be a different value you specify.

<!-- on-screen at 02:04 -->
*(on screen at 02:04, the rest of the diagnosis)*

> **My recommendation:** Replace the broken formula with **0** (matching the Director role pattern, since manager-level hires are typically fewer).

> Would you like me to:

> 1. Set E15 to **0** (conservative, matches other manager rows)
> 2. Set E15 to **1** (if you're planning to hire one Sales Manager)
> 3. Set it to a different value you specify

So in this case, I'm actually just gonna say to Claude, use your best judgment.

<!-- on-screen at 02:27 -->
*(on screen at 02:27, the answer sent)*

> Use your best judgment

I could give it a specific answer to the question, saying zero, one, or other, but in this case, I wanna see what Claude does. And so Claude is going to analyze and decide essentially as it recommended to set the planned hires to zero.

<!-- on-screen at 02:30 -->
*(on screen at 02:30–03:00, Claude's reply)*

> Based on the pattern—E16 (Director, Sales) has 0 planned hires, and managerial roles typically have fewer hires than individual contributors—I'll set E15 to **0**.

> Fix #REF! error

> Fixed! I set `Headcount E15` to **0** planned hires for the Sales Manager role.

> This will cascade through and resolve the #REF! errors in:

> - **Headcount**: E25 (total planned hires), G15 & G25 (year-end HC)
> - **Compensation**: J15 & J25 (HC column)
> - **Summary**: B5, B7, B9, C16, C20, D16, D20

> Let me know if you'd like to adjust this value or verify the downstream calculations.

<!-- on-screen at 02:33 -->
*(on screen at 02:33, the Headcount sheet once the fix is applied; every other row is unchanged)*

> | Department | Role | Level | Current HC | Planned Hires | Projected Attrition |
> | --- | --- | --- | --- | --- | --- |
> | Sales | Sales Manager | M1 | 2 | 0 | 0 |
> | **TOTAL** | | | **64** | **18** | **4** |

<!-- visual at 02:37 skipped: live product view, the same reply streaming in the panel -->

So now you can see that on the left, the problem has been fixed, the ref errors have gone away. And in fact, the cascade has already happened through the rest of the sheets, you know, creating the appropriate data.

<!-- visual at 02:57 skipped: live product view, the panel scrolled to the end of the same reply -->
<!-- visual at 03:05 skipped: live product view, the Assumptions sheet again, unchanged -->

So now let's look at something like a scenario model, which is exactly what this model was designed for. And here's where Claude really shines. So let's say leadership asks, what if attrition runs higher than expected this year? So instead of manually updating cells and hoping you didn't break anything, you just say what you want. So I'll go back to the assumptions tab, take a look at this. I've got 10% as my attrition rate. Let's say instead that I want to update my plan to assume 15% attrition instead of 10%. Show me what changes.

<!-- on-screen at 03:15 -->
*(on screen at 03:15, the scenario request sent)*

> Update the plan to assume 15% attrition instead of 10%. Show me what changes across departments.

And what you'll see here is that Claude will make the edit and then give you an analysis across the other tabs of what actually has changed.

<!-- on-screen at 03:18 -->
*(on screen at 03:18–03:45, Claude's reply; the fourth column of the table is cut off at the panel edge, cut-off text ends in "…")*

> Update attrition to 15%

> Get updated department data

> Get updated totals

> Done! I've updated the attrition rate from 10% to 15% in `Assumptions B4`. Here's the impact across departments:

> **Impact Summary**

> | Department | Current HC | Year-End HC | Net C… |
> | --- | --- | --- | --- |
> | Engineering | 25 | 29 | +4 (w… |
> | Product | 9 | 11 | +2 (w… |
> | Sales | 17 | 20 | +3 (w… |
> | Marketing | 6 | 8 | +2 (n… |
> | HR | 3 | 3 | 0 (no… |
> | Finance | 4 | 5 | +1 (n… |
> | **TOTAL** | **64** | **76** | **+12 (…** |

> **Key Changes**

> - **Projected attrition increased**: 4 → 6 employees expected to leave
> - **Year-end headcount decreased**: 82 → 76 employees
> - **Net growth reduced**: +18 → +12 (a reduction of 6 due to higher attrition)

> The higher attrition rate hits **Engineering** and **Sales** hardest since they have the largest teams. Would you like me to model backfill costs or adjust planned hires to compensate?

<!-- on-screen at 03:22 -->
*(on screen at 03:22, the Assumptions sheet after Claude's edit; only cell B4 changed)*

> | Assumption | Value | Unit | Notes |
> | --- | --- | --- | --- |
> | Annual Attrition Rate | 15.0% | % | Historical average |

This will also be reflected in the model itself so you can go and look at it on your own, but Claude is gonna give you a walkthrough and it's gonna help you understand what actually changed. Now the headcount projections, compensation costs, all of those things recalculated correctly because the formulas are helping to do that. It's not just individual cells. And some of this is purely built into Excel. Other things are things that Claude is able to pull out for you and also help you recalculate based on those relationships.

So now let's try to visualize this data. Let's say that leadership wants a visual breakdown of headcount by department and level. We'll go over to the summary tab because that's probably the most logical place to put it.

<!-- visual at 03:54 skipped: live product view, the cursor moves to the Summary tab -->

<!-- on-screen at 04:00 -->
*(on screen at 04:00, the Summary sheet, "Executive Summary - 2025 Headcount Plan")*

> **Key Metrics**

> | | |
> | --- | --- |
> | Current Headcount | 64 |
> | Planned Hires | 18 |
> | Projected Attrition | 6 |
> | Year-End Headcount | 76 |
> | Total Compensation Cost | $4,782,670 |
> | Avg Fully Loaded Cost | $62,930 |

> **Headcount by Department**

> | Department | Current HC | Year-End HC | Net Change | Total Comp Cost |
> | --- | --- | --- | --- | --- |
> | Engineering | 25 | 29 | 4 | $1,526,848 |
> | Product | 9 | 11 | 2 | $1,112,060 |
> | Sales | 17 | 20 | 3 | $813,760 |
> | Marketing | 6 | 8 | 2 | $527,775 |
> | HR | 3 | 3 | 0 | $267,670 |
> | Finance | 4 | 5 | 1 | $534,558 |
> | **TOTAL** | **64** | **76** | **12** | **$4,782,670** |

So now what we really want, let's just say a pivot table and a chart would be really helpful. So we'll give Claude that direction.

<!-- on-screen at 04:09 -->
*(on screen at 04:09, the request sent)*

> Create a pivot table showing headcount by department and level, then add a stacked bar chart to visualize it.

And let's see what Claude does. So you can see Claude is planning to create a pivot table from the headcount data, and it's also gonna create a bar chart to go with it.

<!-- on-screen at 04:12 -->
*(on screen at 04:12, the start of Claude's reply)*

> I'll create a pivot table from the Headcount data and then add a stacked bar chart to visualize it.

> Create HC pivot table

> Get pivot table output

> Now I'll create a stacked bar chart from the pivot table data (excluding the blank column and totals):

And you can see this is the pivot table right here.

<!-- on-screen at 04:15 -->
*(on screen at 04:15, the pivot table written to the Summary sheet from row 23)*

> | Sum of Year-End HC | Column Labels | | | | | | | |
> | --- | --- | --- | --- | --- | --- | --- | --- | --- |
> | **Row Labels** | **D1** | **IC2** | **IC3** | **IC4** | **M1** | **M2** | **(blank)** | **Grand Total** |
> | Engineering | 1 | | 14 | 9 | 4 | 1 | | 29 |
> | Finance | 1 | 3 | 1 | | | | | 5 |
> | HR | | 2 | | | 1 | | | 3 |
> | Marketing | 1 | 4 | 3 | | | | | 8 |
> | Product | 1 | | 5 | 4 | 1 | | | 11 |
> | Sales | 1 | 10 | 7 | | 2 | | | 20 |
> | TOTAL | | | | | | | 76 | 76 |
> | **Grand Total** | **5** | **19** | **30** | **13** | **8** | **1** | **76** | **152** |

<!-- on-screen at 04:21 -->
*(on screen at 04:21, the Summary sheet scrolled down to row 12; the pivot table has narrowed columns C to E, so their headers are cut short and the cost column shows "##")*

> | Department | Current HC | Yea | Net | Tot |
> | --- | --- | --- | --- | --- |
> | Engineering | 25 | 29 | 4 | ## |
> | Product | 9 | 11 | 2 | ## |
> | Sales | 17 | 20 | 3 | ## |
> | Marketing | 6 | 8 | 2 | ## |
> | HR | 3 | 3 | 0 | ## |
> | Finance | 4 | 5 | 1 | ## |
> | **TOTAL** | **64** | **76** | **12** | **##** |

And it managed to produce that pretty quickly. And then it's gonna create a stacked bar chart. That sounds like the right basic visual. And you can see down here, yep, that's exactly what I get.

<!-- on-screen at 04:27 -->
*(on screen at 04:27, the chart below the pivot table: a horizontal stacked bar chart titled "Year-End Headcount by Department and Level")*

> Bars, top to bottom: TOTAL, Sales, Product, Marketing, HR, Finance, Engineering

> Horizontal axis: 0, 10, 20, 30, 40, 50, 60, 70, 80

> Legend: D1, IC2, IC3, IC4, M1, M2, (blank)

I could have given it more specific direction on formatting or on exactly how to produce this, but that really seems just about right to me. And so you can see over here, you know, essentially it's giving me the option of continuing to adjust the formatting.

<!-- on-screen at 04:39 -->
*(on screen at 04:39, the end of Claude's reply once the PivotChart Fields pane no longer covers it; the top of its table is scrolled out of view and further columns are cut off at the panel edge)*

> | Product | 1 | - | 5 |
> | --- | --- | --- | --- |
> | Sales | 1 | 10 | 7 |
> | **Total** | **5** | **19** | **30** |

> **Stacked Bar Chart**

> Anchored at `Summary A34`, visualizing headcount distribution by level within each department.

> **Key insights:**

> - **IC3** is the largest level (30 people), concentrated in Engineering and Sales
> - **Engineering** has the most diverse level mix (IC3 through M2)
> - **Sales** is heavily weighted toward IC2/IC3 (individual contributors)
> - Only **Engineering** has an M2-level employee

> Would you like me to adjust the chart formatting or add any additional analysis?

But there's no digging through menus. There's no formatting headaches. You just tell Claude what you need and it builds it.

All right, one last thing. Let's say that you wanna add a new calculation that doesn't exist yet. So if I scroll over a little bit here, you'll see I have base salary as my last item in here. And what I'd really like is something like fully loaded cost. So let's add that. Let's add a column that calculates the fully loaded cost per employee using the rates on the assumptions tab, but in the context in this case of the headcount tab.

<!-- on-screen at 04:54 -->
*(on screen at 04:54, the Headcount sheet again after the attrition change; Projected Attrition now reads 2, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1 and then 0 for every other row; the status bar reads "Accessibility: Investigate")*

> | Department | Role | Level | Current HC | Planned Hires | Projected Attrition |
> | --- | --- | --- | --- | --- | --- |
> | **TOTAL** | | | **64** | **18** | **6** |

<!-- on-screen at 04:57 -->
*(on screen at 04:57, the sheet scrolled right to columns C to H; the title is cut to "…ment"; the rows hold the same values as the table shown when the new column is added, below)*

> | Level | Current HC | Planned Hires | Projected Attrition | Year-End HC | Base Salary |
> | --- | --- | --- | --- | --- | --- |
> | | **64** | **18** | **6** | **76** | |

<!-- visual at 05:04 skipped: live product view, the request is pasted into the input box -->

<!-- on-screen at 05:12 -->
*(on screen at 05:12, the last request sent)*

> Add a column that calculates the fully-loaded cost per employee using the rates on the Assumptions tab.

So Claude's gonna add this column and it's gonna use a formula that references the assumptions tab, right? It's not just copying the numbers, it's building formulas. These are the things that you would need to ultimately maintain this model yourself.

<!-- on-screen at 05:15 -->
*(on screen at 05:15, Claude's working steps)*

> Check structure and levels

> Now I'll add column I with the fully-loaded cost calculation. The formula needs to apply:

> - Base Salary + Benefits (28%) + Bonus (based on level) + Payroll Tax (7.65%)

> Add header

> Add fully loaded formula

> Add total row

> Verify new column

<!-- on-screen at 05:28 -->
*(on screen at 05:28, the header of the new column appears in I3 while the column is still empty)*

> Fully Loaded Cost

And so you can see here, it's putting in place fully loaded costs.

<!-- on-screen at 05:33 -->
*(on screen at 05:33, the Headcount sheet scrolled to columns D–I with the new column I; columns A–C are out of view and the header of column D is cut off at the left edge)*

> | …rrent HC | Planned Hires | Projected Attrition | Year-End HC | Base Salary | Fully Loaded Cost |
> | --- | --- | --- | --- | --- | --- |
> | 12 | 4 | 2 | 14 | $145,000 | $211,193 |
> | 8 | 2 | 1 | 9 | $175,000 | $254,888 |
> | 3 | 1 | 0 | 4 | $195,000 | $293,768 |
> | 1 | 0 | 0 | 1 | $225,000 | $338,963 |
> | 1 | 0 | 0 | 1 | $275,000 | $428,038 |
> | 4 | 2 | 1 | 5 | $140,000 | $203,910 |
> | 3 | 1 | 0 | 4 | $165,000 | $240,323 |
> | 1 | 0 | 0 | 1 | $185,000 | $278,703 |
> | 1 | 0 | 0 | 1 | $250,000 | $389,125 |
> | 8 | 3 | 1 | 10 | $85,000 | $123,803 |
> | 6 | 2 | 1 | 7 | $110,000 | $160,215 |
> | 2 | 0 | 0 | 2 | $145,000 | $218,443 |
> | 1 | 0 | 0 | 1 | $200,000 | $311,300 |
> | 3 | 1 | 0 | 4 | $75,000 | $109,238 |
> | 2 | 1 | 0 | 3 | $95,000 | $138,368 |
> | 1 | 0 | 0 | 1 | $180,000 | $280,170 |
> | 2 | 0 | 0 | 2 | $70,000 | $101,955 |
> | 1 | 0 | 0 | 1 | $110,000 | $165,715 |
> | 2 | 1 | 0 | 3 | $80,000 | $116,520 |
> | 1 | 0 | 0 | 1 | $100,000 | $145,650 |
> | 1 | 0 | 0 | 1 | $175,000 | $272,388 |
> | **64** | **18** | **6** | **76** | | **$4,782,670** |

And it's going to, again, calculate this based on the various things that it knows are going on in this worksheet, and then gives you a fully loaded cost for your team.

<!-- on-screen at 05:42 -->
*(on screen at 05:42–06:00, the end of Claude's reply; the last column of its table is cut off at the panel edge, cut-off text ends in "…")*

> Done! I've added a **Fully Loaded Cost** column (`Headcount I3:I25`) to the Headcount sheet.

> **Formula Logic**

> The formula calculates: **Base Salary × (1 + Benefits % + Bonus % + Payroll Tax %)**

> Where bonus % varies by level:

> - **IC levels** (IC2, IC3, IC4): 10% bonus
> - **Manager levels** (M1, M2): 15% bonus
> - **Director levels** (D1): 20% bonus

> **Sample Results**

> | Role | Level | Base Salary | Fully L… |
> | --- | --- | --- | --- |
> | Software Engineer | IC3 | $145,000 | $211,19… |
> | Software Engineer | IC4 | $175,000 | $254,8… |
> | Engineering Manager | M1 | $195,000 | $293,7… |
> | Senior Manager | M2 | $225,000 | $338,9… |
> | Director | D1 | $275,000 | $428,0… |

> **Total across all roles: $4,782,670**

> The formulas reference the Assumptions sheet, so if you change any rates (benefits loading, bonus targets, payroll tax), this column will automatically update.

So that's Claude for Excel. Whether you're exploring an unfamiliar model, debugging errors, running scenarios, or building visualizations, Claude's working alongside you. It's helping to analyze the work and actually working within your frameworks rather than giving you something that you have to copy and paste. Claude works alongside you, right in your spreadsheet. 

**Summary:** Claude for Excel brings Claude directly into Microsoft Excel through a sidebar, allowing you to analyze, understand, and modify spreadsheets through conversation.

**When to use Claude for Excel:**

- You're working with a complex multi-tab workbook and want to understand how specific formulas or calculation flows work across sheets
- You need to update assumptions or inputs across your model while preserving formula dependencies and relationships
- You're debugging spreadsheet errors like #REF!, #VALUE!, or circular references and want Claude to trace them to their source and suggest fixes
- You want to create new spreadsheets or populate existing templates with data while maintaining proper formula structure
- You need to quickly build pivot tables or charts to visualize your data

### Claude for PowerPoint

Claude for PowerPoint brings Claude into Microsoft PowerPoint as a sidebar, so you can draft, edit, and restructure presentations through conversation while keeping your existing template and brand styling intact.

**When to use Claude for PowerPoint:**

- You want to turn an outline, document, or set of notes into a first-draft slide deck without building each slide by hand
- You need to rewrite or tighten slide copy — shortening bullets, adding speaker notes, or adjusting tone for a specific audience
- You're restructuring an existing deck and want help reordering sections, splitting dense slides, or merging overlapping ones
- You want consistent formatting applied across the deck — titles, bullet styles, and layouts — without manually fixing each slide
- You'd like quick visual suggestions for a slide, such as which layout or chart type best fits the point you're making

### Claude for Word

Claude for Word brings Claude into Microsoft Word as a sidebar, so you can draft, revise, and restructure the document you have open — working with tracked changes and comments, and pulling context from connected sources to ground what you write.

**When to use Claude for Word:**

- You want to turn an outline or rough notes into a structured first draft in your team's template
- You need to revise a section — tighten the writing, adjust the tone for a specific reader, or rework the structure — without leaving the document
- You're responding to reviewer comments and tracked changes and want help working through them in place
- You want the draft grounded in source material you've connected, so claims in the document trace back to where they came from

### Claude for Outlook

Claude for Outlook brings Claude into your inbox as a sidebar, so you can triage mail, draft replies with context from related threads and your calendar, and turn a long email chain into a clear summary or a set of next steps.

> **Setup:** Claude for Outlook is installed from its own Microsoft AppSource listing. See [Claude for Outlook](https://support.claude.com/en/articles/14855664-use-claude-for-outlook) for the steps.

### Claude in Chrome

### Video: Claude in Chrome

Claude for Chrome brings the power of Sonnet 4.5, our state-of-the-art model for computer use, directly to your browser.

<!-- visual at 00:00 skipped: title card "Claude for Chrome" -->
<!-- diagram from video at 00:04 -->
*(on screen at 00:04–00:09)* the cursor clicks the Claude icon in the Chrome toolbar and a "Claude" side panel opens, labelled "Research preview".

In this example, Claude is helping with a home renovation.

<!-- on-screen at 00:10 -->
*(on screen at 00:10, zoomed in on the Claude side panel; the request is already sent, Claude's first line types in below it and the first action chip follows at about 12 s)*

> Hi Claude! I'm halfway through a home renovation and my budget's gotten away from me. Could you review my planning doc and emails for contractor statements and receipts, and update my budgeting spreadsheet, and draft a summary email to Jordan?

> I'd be happy to help you organize your renovation budget and create a summary for Jordan!

> Take screenshot

It will organize your renovation budget, which is currently spread across a planning doc and several contractor email exchanges.

<!-- on-screen at 00:13 -->
*(on screen at 00:13, the whole browser window, tab "Google Docs", address docs.google.com/document, document name "Home renovation", the side panel open on the right; the top of the planning doc; the open items, after "Actual so far:", "Backsplash tile:" and "Lighting fixtures:", are red)*

```text
Our dream home reno

Budget: $85,000
Actual so far: need to count up receipts

Kitchen
- Cabinets: $18,500 (ordered from CustomCabinets Co - paid in full)
- Countertops: $7,200 (granite - installed last week)
- Backsplash tile: $??? - ordered 3 weeks ago, still waiting on invoice
- New sink & faucet: $890
- Appliances:
  - Fridge: $2,300
  - Dishwasher: $850
  - Range: $1,950
- Lighting fixtures: ~$600? (need to check email from electrician)
- Misc: paint, hardware, molding... probably another $1,200
```

<!-- on-screen at 00:16 -->
*(on screen at 00:16, the planning doc scrolls down to its end while the panel lists "Extract page text" and "Scroll down"; a second tab chip "Renovation budget" is now shown; the open amounts and the last note are red; a hand-drawn red stroke is drawn beside the Plumbing list)*

```text
Master bathroom
- Vanity + mirror: $3,400 (invoice somewhere...)
- Shower tiles: Custom order $4,800 (or $4,200? Check Tony's email)
- New toilet: $620
- Fixtures/hardware: Brushed nickel set = $890
- Waterproofing: $??? (contractor mentioned this but no invoice yet)

Plumbing
- New water heater: $2,100 (installed month ago)
- Pipe replacement in basement: $??? (URGENT - get quote from Mario)
- Master bath plumbing: $3,600? (need final invoice)

Notes:
- Call CustomCabinets about missing drawer hardware
- Get final invoice from tile guy (Tony)
- Check if home insurance covers any water damage repair in bathroom
- Save receipts for tax deduction???
- Remember to leave good review for CW painting
- We want: heated floors in bathroom ($$$$!)
```

Once prompted, Claude gets to work to collect the right context.

<!-- on-screen at 00:18 -->
*(on screen at 00:18, zoomed in on the side panel, the steps Claude has taken on the planning doc; the last paragraph is added at about 20 s; the note quoted from the doc is bold; below it the input box "What are we doing today?" with the mode "Ask before acting")*

> Take screenshot

> I can see this is a Google Doc titled "Our dream home reno". Let me get the full text content to understand your plan.

> Extract page text

> Scroll down

> Perfect! Now I have all the information from your planning document. I can see you have a note at the bottom that says "We want: heated floors in bathroom ($$$$!)" Let's try to see if we can work that in.

> Now let me move to Gmail to search for contractor statements and receipts.

<!-- on-screen at 00:21 -->
*(on screen at 00:21, a permission card appears in the side panel; a hand-drawn black ring is drawn around "Always allow actions on this site" and the pointer clicks it at about 23 s)*

> Permission required

> Claude wants to navigate to: mail.google.com/

> Allow this action

> Decline · ESC

> Always allow actions on this site · Browse, click and type

> Claude will not purchase items, create accounts, or bypass captchas without input. Revoke site permissions in settings.

In this case, finding all the relevant emails and receipts you've requested.

<!-- on-screen at 00:25 -->
*(on screen at 00:25, the whole browser window; after the click the panel adds "Navigate", the tab changes to "Gmail", address mail.google.com/mail/u/0/#inbox, and the inbox loads, "1–50 of 7,964"; a hand-drawn red frame flashes around the page; the panel then adds "Take screenshot" and starts the sentence quoted under the table; each subject is followed by a grey preview cut off by Gmail; clock times are written here as a placeholder, and a preview that contains a clock time is cut before it with "…")*

| From | Subject and preview | Time |
|---|---|---|
| Amazon | Your delivery is arriving tomorrow - Package containing 2 items will arrive by 8pm tomorrow | (clock time) |
| Mario Rodriguez | Updated estimate - master bathroom plumbing - Hey, so after looking behind that wall, we found... | (clock time) |
| LinkedIn | You appeared in 12 searches this week - People are looking at your profile! Connect with recruite... | (clock time) |
| Home Depot | Flash sale: 25% off power tools - Weekend warriors! Get ready for spring projects with these deal... | (clock time) |
| Tony (Precision Tile) | Final invoice - kitchen backsplash - Thanks for being so patient! Here's the breakdown: Labor $1,4... | (clock time) |
| Netflix | Your monthly bill is ready - Hi there! Your Netflix subscription for this month is $15.49. See what's... | (clock time) |
| Bob Walsh Electric | Under Cabinet Lighting - Quote - Hi, For the under-cabinet LED lighting in your kitchen: 6 LED ... | (clock time) |
| Groupon | 50% off local restaurants near you - Weekend dining deals you can't miss! Reserve now and save... | (clock time) |
| City Permits | Building Permit #2024-8392 Approved - Your residential alteration permit has been approved. You... | (clock time) |
| Sarah Chen | Re: Book club next Thursday? - Yes! I can host. Can you bring that amazing cheese plate again? A... | (clock time) |
| Mike Wilson | Neighbor BBQ this Saturday - Hey! Having some folks over Saturday around 4pm. Bring the kids! W... | Sep 15 |
| Costco | This week's warehouse savings - Members save big on appliances this week! Samsung refrigerato... | Sep 15 |
| RenovatePro | Project timeline update - Quick update on your renovation schedule. Drywall completion pushed to... | Sep 15 |
| AC Credit Union | September statement ready - Your checking account statement is now available for viewing. Curren... | Sep 15 |
| Amazon | Your order has been delivered (Order 114-8923) - Delivered today at … | Sep 15 |
| Thompson & Sons | Re: Cabinet installation schedule - We can start the cabinet install Monday morning. Should take 2... | Sep 15 |
| Dr. Patterson | Appointment reminder for Tuesday - This is a reminder of your appointment on Oct 8 at … | Sep 15 |
| Amazon | Your order has been delivered (Order 112-6557) - Delivered today at … | Sep 15 |
| Will Mayfield | Neighbor BBQ this Saturday - Hey! Having some folks over Saturday around 4pm. Bring the kids! W... | Sep 15 |

> Navigate

> Take screenshot

> I can see Gmail is loaded. Now I need to search for contractor-related emails, invoices, and receipts. Let me search for renovation-related keywords.

<!-- on-screen at 00:28 -->
*(on screen at 00:28, zoomed in on the Gmail search box as Claude clicks it; filter chips and the list of recent searches)*

> Search mail

> Has attachment · Last 7 days · From me

> thompson sons

> budget

> book club

> coupon deal offer

> permit

> demolition

<!-- on-screen at 00:30 -->
*(on screen at 00:30, the query is typed into the search box and Gmail suggests five threads, each with its participants)*

> contractor invoice receipt renovation

> Updated estimate · Mario, me

> Final invoice - kitchen backsplash · Tony, Jordan, me

> Project timeline update · Simon, Jordan, me

> Re: Cabinet installation schedule · Isla, Jordan, me

> Re: demo day 9/10 · Jordan, me

<!-- on-screen at 00:31 -->
*(on screen at 00:31, for about half a second the search results are shown before the view moves to the side panel; clock times are written as a placeholder)*

| From | Subject and preview | Time |
|---|---|---|
| Mario Rodriguez | Updated estimate - master bathroom plumbing - Hey, so after looking behind that wall, we found... | (clock time) |
| Tony (Precision Tile) | Final invoice - kitchen backsplash - Thanks for being so patient! Here's the breakdown: Labor $1,4... | (clock time) |
| RenovatePro | Project timeline update - Quick update on your renovation schedule. Drywall completion pushed to... | Sep 15 |
| Thompson & Sons | Re: Cabinet installation schedule - We can start the cabinet install Monday morning. Should take 2... | Sep 15 |
| Jordan | Re: demo day 9/10 - Well that went better than expected! | Sep 12 |
| Premier Tile & Stone | Samples ready for viewing - Hi! We have the marble and porcelain samples you requested ready in... | Sep 10 |
| GreenBuild Supply | Eco-friendly insulation options - Following up on our conversation about sustainable materia... | Sep 9 |

<!-- on-screen at 00:32 -->
*(on screen at 00:32, zoomed in on the side panel, the search steps; the last paragraph finishes typing at about 33.5 s)*

> Take screenshot

> Type: "contractor invoice receipt ren..."

> Press key: Return

> Perfect! I can see several contractor emails here. Let me check the one from Tony at Precision Tile to get their final amount.

<!-- on-screen at 00:34 -->
*(on screen at 00:34, the opened e-mail, zoomed in; a hand-drawn red ring is drawn around the total at about 35.5 s; the sender's address is shown on screen and not reproduced here)*

```text
Tony (Precision Tile) - Backsplash Invoice    Inbox

Tony Chen (sender's e-mail address)
to me

Hey Micah,

Thanks for your patience while I got this all sorted out! Here's the final breakdown for your kitchen backsplash:

Labor (2 days): $1,400
Materials (Italian porcelain tiles): $2,850
Additional trim pieces: $240
Grout & sealant: $180
Tax: $374.60

TOTAL: $5,044.60

Payment due within 30 days. Let me know if you need the invoice in a different format.
Thanks again for the business - and enjoy that beautiful backsplash!

Best,
Tony Chen
Precision Tile & Design
(555) 234-8901

Reply    Forward
```

<!-- on-screen at 00:36 -->
*(on screen at 00:36, zoomed in on the side panel; first Claude's reading of an e-mail that the video does not show, then of Tony's invoice; the last paragraph is still typing when the scene changes at about 38.3 s, its full text is read from the panel at about 39.6 s)*

> Take screenshot

> Got it - this shows an updated cost of $4,600, which is higher than the initial estimate due to unforeseen water damage. Let me check the one from Tony (Precision Tile) next for the kitchen backsplash costs.

> Click

> Take screenshot

> This invoice is for $5,044.60 for the kitchen backsplash, which includes the cost of labor and materials.

> Excellent! I've found all the necessary contractor amounts. Now let me open your renovation budget tracker to add these invoice amounts and see where things stand.

Claude uses what it learns and actively works with your spreadsheet, tracking down the missing numbers and updating your budget in real time.

<!-- on-screen at 00:38 -->
*(on screen at 00:38, the whole browser window, tab "Google Sheets", file "Renovation budget tracker" with the badges ".XLSX" and "Confidential NTK", sheet tab "Renovation Budget", title row "HOME RENOVATION FINAL BUDGET"; the two missing costs are empty cells highlighted yellow; the panel adds the steps quoted under the table, the last sentence is cut off by the scene change)*

| Category | Item | Cost | Notes |
|---|---|---|---|
| KITCHEN |  |  |  |
|  | Cabinets | $18,500.00 | CustomCabinets - paid |
|  | Countertops | $7,200.00 | Granite installed |
|  | Backsplash | (empty cell, highlighted yellow) | Tony invoice 3/8 |
|  | Sink & faucet | $890.00 |  |
|  | Appliances | $12,500.00 | Fridge, dishwasher, range |
|  | Under-cabinet lights | $800.00 | Bob quote |
| BATHROOM |  |  |  |
|  | Vanity & mirror | $1,280.00 |  |
|  | Shower tiles | $4,800.00 | Custom order |
|  | Toilet & fixtures | $1,510.00 |  |
|  | Plumbing work | (empty cell, highlighted yellow) | Mario final estimate |
| OTHER WORK |  |  |  |
|  | Flooring (oak + carpet) | $8,920.00 | Not including heated floors |
|  | Painting (interior + exterior) | $7,000.00 |  |
|  | Electrical & plumbing upgrades | $7,210.00 |  |
|  | Permits & misc items | $4,480.00 |  |
| BUDGET SUMMARY |  |  |  |
|  | Original Budget: | $85,000.00 |  |
|  | Total Spent: | $75,090.00 |  |
|  | REMAINING BUDGET | $9,910.00 |  |

> Navigate

> Take screenshot

> I can see your budget tracker here with a couple of blank entries. Let me fill in…

<!-- on-screen at 00:40 -->
*(on screen at 00:40, zoomed in on the sheet; Claude types the first missing cost, a small red stroke marks the cell; the cells that changed)*

> Backsplash · $5,044.00 · Tony invoice 3/8

> Plumbing work · (empty cell, highlighted yellow) · Mario final estimate

> REMAINING BUDGET · $4,866.00

<!-- on-screen at 00:41 -->
*(on screen at 00:41, the second missing cost is typed and the yellow highlight is gone; a hand-drawn red ring is drawn around the remaining budget; "Total Spent:" still reads $75,090.00)*

| Category | Item | Cost | Notes |
|---|---|---|---|
| KITCHEN |  |  |  |
|  | Cabinets | $18,500.00 | CustomCabinets - paid |
|  | Countertops | $7,200.00 | Granite installed |
|  | Backsplash | $5,044.00 | Tony invoice 3/8 |
|  | Sink & faucet | $890.00 |  |
|  | Appliances | $12,500.00 | Fridge, dishwasher, range |
|  | Under-cabinet lights | $800.00 | Bob quote |
| BATHROOM |  |  |  |
|  | Vanity & mirror | $1,280.00 |  |
|  | Shower tiles | $4,800.00 | Custom order |
|  | Toilet & fixtures | $1,510.00 |  |
|  | Plumbing work | $4,600.00 | Mario final estimate |
| OTHER WORK |  |  |  |
|  | Flooring (oak + carpet) | $8,920.00 | Not including heated floors |
|  | Painting (interior + exterior) | $7,000.00 |  |
|  | Electrical & plumbing upgrades | $7,210.00 |  |
|  | Permits & misc items | $4,480.00 |  |
| BUDGET SUMMARY |  |  |  |
|  | Original Budget: | $85,000.00 |  |
|  | Total Spent: | $75,090.00 |  |
|  | REMAINING BUDGET | $266.00 |  |

<!-- on-screen at 00:42 -->
*(on screen at 00:42, the sheet with the side panel beside it, the steps Claude took in the sheet)*

> Click

> Type: "$5,044"

> Press key: Return

> Click

> Type: "$4,600"

> Press key: Return

> Okay, the spreadsheet just updated - we have $266 remaining in the budget. With heated floors at $5,000, we'd be about $4,734 over. Let me head back to Gmail to draft that update to Jordan...

Finally, Claude makes it easy for you to share your plans with your partner by drafting an email for you.

<!-- on-screen at 00:44 -->
*(on screen at 00:44, the view changes to the Gmail inbox with the side panel beside it)*

> Navigate

> Take screenshot

> I can see Gmail is loaded. Now I need to create a new message to respond to Jordan's text about the renovation budget and heated floors.

<!-- on-screen at 00:47 -->
*(on screen at 00:47, an empty "New Message" window opens over the inbox with the fields "Recipients" and "Subject" and a "Send" button; the panel adds)*

> Click

> Take screenshot

> Great! A new message window is open. Let me add Jordan's email address first, then I'll update the subject line.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50)* Gmail compose window with recipient (Jordan's e-mail address, not reproduced here) and subject "Budget update on our reno"; side panel: "Great! A new message window is open. Let me add Jordan's email address first, then I'll update the subject line." → "Click" → "Type:" (the e-mail address) → "Click" → "Type: "Budget update on our reno"" → "Now I'll draft an email that explains the budget situation and gives her some options for getting those heated floors."

<!-- on-screen at 00:52 -->
*(on screen at 00:52, the finished draft in the "New Message" window, typed in between about 51 s and 52 s; the three options are bold; the recipient's address is shown on screen and not reproduced here; the panel adds the lines quoted under the draft; the pointer then moves to "Send" and clicks it at about 56 s)*

```text
New Message
(Jordan's e-mail address)
Budget update on our reno

(three waving-hand emoji) Just organized all our contractor receipts and invoices

The numbers: We're at $84,734, so we have $266 left in our budget. The heated floors would be ~$5,000, which means we'd go about $4,734 over.

But we have options! We could:
- Use standard flooring in the guest room (~$1,500 saved)
- DIY the paint touch-ups and hardware (~$800 saved)
- Get the regular fridge instead of the smart one (~$1,000 saved)

That's $3,300 in savings - bringing us closer to fitting in those heated floors! Or...we keep everything as-is, skip the heated floors for now, and if we save $250/month, I can surprise you with them for your birthday next summer (gift emoji) The house already looks incredible, so either way we win.

Want to look at the spreadsheet together tonight?

Send
```

> Click

> Type: "(three waving-hand emoji) Just organized all our con..."

> Perfect! I've drafted an email with the budget details and two paths forward for the heated floors. You can review it and hit send when you're ready!

But don't worry, you're still in control of the final edits before you send that email.

<!-- on-screen at 00:58 -->
*(on screen at 00:58, the whole browser window again, the Gmail inbox after sending; a new unread message from Jordan arrives at the top of the list, above the rows shown before; its clock time is written as a placeholder)*

> Jordan · Budget update on our reno - (raised-hands emoji) Thank you!!! Heated floors coming summer 2026 (three fire emoji) · (clock time)

We took many steps to build this product with safety and security at its core.

For example, you control what actions Claude can take through granular permissions.

<!-- diagram from video at 01:01 (one line-drawn icon with its label fades in on a blank card) -->
```mermaid
flowchart LR
  A["Permissions"]
```

We've also implemented protection against prompt injection attacks and added restrictions around what websites Claude can use.

<!-- diagram from video at 01:06 (a second icon and label fade in to the right) -->
```mermaid
flowchart LR
  A["Permissions"] ~~~ B["Prompt injections"]
```

<!-- diagram from video at 01:09 (a third icon and label fade in to the right) -->
```mermaid
flowchart LR
  A["Permissions"] ~~~ B["Prompt injections"] ~~~ C["Site restrictions"]
```

And it always asks before taking sensitive actions like making purchases.

<!-- visual at 01:16 skipped: end logo "Claude" -->

**Summary:** Claude in Chrome is a browser extension that adds Claude as a sidebar in Google Chrome. It can observe what you're working on and take actions directly within your browser.

**When to use Claude in Chrome:**

- You want to summarize articles, research papers, or web pages while browsing
- You need help drafting email responses or managing your inbox
- You're filling out repetitive forms and want to automate the process
- You want to test website features or navigate multi-step workflows without manually clicking through each step
- You need a browsing assistant that maintains context as you move between tabs and tasks. This makes it great for pulling context from niche internal tools, CRMs, or dashboards.

> **Important note:** Claude in Chrome is available on all paid plans (Pro, Max, Ultra, Team, and Enterprise); it isn't available on the Free plan. On Team and Enterprise plans, admins can turn it on or off for the whole organization and limit which sites it can access. Anthropic recommends using it for low-risk tasks on trusted websites. How often Claude asks before it acts depends on the permission mode you choose, and if you skip all approvals it doesn't pause to ask. It cannot access certain types of high-risk websites. See [Use Claude in Chrome safely](https://support.claude.com/en/articles/12902428-use-claude-in-chrome-safely#h_34f8d5ca87).

### Summary

Each of these tools extends Claude's capabilities into the specific environments where you work:

| Tool | Best for | Where it runs |
| --- | --- | --- |
| Claude.ai | General tasks, research, writing, analysis, file creation | Web, desktop, and mobile apps |
| Claude Code | Software development, codebase navigation, git workflows | Terminal/command line, IDE, or your browser |
| Claude Cowork | Complex, multi-step tasks: research briefs, document creation, file organization, data analysis | Desktop (plus web and mobile — on Pro, Max, Ultra, and Team plans, in beta on Team, and on Enterprise plans where an Owner has enabled it) |
| Claude Tag | Team collaboration, meeting prep, quick answers in context | Slack workspace |
| Claude Design | UI prototypes, design exploration, design-system-aware mockups | Any conversation with Claude |
| Claude for Microsoft 365 | Editing in place and carrying context across documents | Excel, PowerPoint, Word, and Outlook sidebars |
| Claude in Chrome | Web research, email management, browser automation | Chrome browser sidebar |

### My notes

- *(outdated: Claude in Slack is now called Claude Tag; you tag Claude in any thread.)* Claude in Slack: Claude integrates directly with Slack, allowing you to get help in channels and threads or bring Slack context into your Claude conversations.
- *(outdated: renamed, now "When to use Claude Tag:".)* When to use Claude in Slack:
- *(reworded: the course words this differently now)* You want to hand off coding tasks directly from a bug report or feature discussion—just tag @Claude and it can spin up a Claude Code session using the surrounding context
- *(outdated: Claude for Chrome is now called Claude in Chrome.)* When to use Claude for Chrome:
- *(outdated: Claude in Chrome is no longer described as a research preview; it is on all paid plans (not Free), admins can turn it on or off and limit sites on Team and Enterprise, and how often it asks before acting depends on the permission mode you choose.)* Important note: Claude for Chrome is currently in research preview. Anthropic recommends using it for low-risk tasks on trusted websites. The extension asks for permission before taking high-risk actions like purchasing or sharing personal data, and certain categories of websites (financial services, adult content) are blocked by default.

*(outdated: the summary table now shows Cowork on desktop plus web and mobile, Claude Tag instead of Claude in Slack, Claude Design as a new row, one Claude for Microsoft 365 row instead of separate Excel and PowerPoint rows, and Claude in Chrome instead of Claude for Chrome.)* *(editor: earlier rows of the owner's summary table)*

| Tool | Best for | Where it runs |
|------|----------|---------------|
| Claude Cowork | Complex, multi-step tasks: research briefs, document creation, file organization, data analysis | Desktop (and mobile apps via Dispatch) |
| Claude/Claude Code in Slack | Team collaboration, meeting prep, quick answers in context | Slack workspace |
| Claude for Excel | Spreadsheet analysis, financial modeling, formula debugging | Microsoft Excel sidebar |
| Claude for PowerPoint | Slide creation, presentation editing, formatting and design | Microsoft PowerPoint sidebar |
| Claude for Chrome | Web research, email management, browser automation | Chrome browser sidebar |

- *(reworded: the course words this differently now)* Claude for Chrome is a browser extension that adds Claude as a sidebar in Google Chrome. It can observe what you're working on and take actions directly within your browser.

#### Video: Claude in Slack (from my notes)

*(editor: silent demo, described from video frames. The video has no narration (background music only), so there is no transcript. Frames sampled every second show a Slack workspace "Zenyth Labs", channel "# dev-team", where Alex opens the Claude app panel, gets database indexing explained and a performance doc summarized, and then shares the result with the team.)*
<!-- visual at 00:00 skipped: transition -->
1. 00:00 – A hand-drawn outline of an app window animates in on an orange background.
<!-- diagram from video at 00:03 -->
2. 00:03 – Slack channel "# dev-team", divider "Today". "Alex" – "Team, we're getting reports that the checkout process is slow during peak hours. The database queries are timing out and customers are abandoning their carts."; "Jordan" – "I looked at the logs - it's definitely a database performance issue."; "Jordan" – "The queries are taking 8+ seconds during traffic spikes 😳"; "Alex" – "We need to explain this to the product team and propose a solution. The technical details around database indexing are pretty complex - anyone have time to help break this down?"
<!-- diagram from video at 00:05 -->
3. 00:05 – "Jordan" – "I'm debugging the payment gateway issue. Maybe after lunch?"; "Alex" – "Actually, let me try something..."
<!-- diagram from video at 00:07 -->
4. 00:07 – The orange Claude icon in Slack's top bar is clicked.
<!-- diagram from video at 00:09, 00:11 -->
5. 00:09 – The "Claude" panel opens beside the channel: "Claude APP", "Anthropic's helpful, honest, and harmless AI assistant", "How to use Claude?", and the message "Hi there! I'm Claude, an AI assistant created by Anthropic. How can I help you today?" At 00:11, under "How can I help you today?", three suggestion buttons: "Draft email response", "Write product descriptions", "Create project timeline".
<!-- diagram from video at 00:12 -->
6. 00:12 – Alex sends in the Claude panel: "Hi Claude! I need to explain database indexing and performance optimization to our product team. Can you help me break this down in simple terms?" Status: "Claude is typing..."
<!-- diagram from video at 00:14 -->
7. 00:14 – Claude answers: "Absolutely! Think of database indexing like organizing a massive library:" / "Your Database = A Huge Library: Millions of books (records) stored on shelves" / "Without Indexes = No Card Catalog: To find a book, you'd have to check every shelf, row by row" / "With Indexes = Organized Card Catalog: You can instantly find which shelf has the book you need" / "For your product team: When customers search for products or checkout, indexes help the database find their information in milliseconds instead of scanning through millions of records." / "The Problem: During peak traffic, it's like 1000 people asking the librarian for books at once - without proper indexing, everyone waits in a long line."
<!-- diagram from video at 00:17 -->
8. 00:17 – Alex sends: "Perfect analogy! Now I need to pull together performance metrics from this doc: https://docs.google.com/document/ d/46RHBNjd7bYdgH24Jk56kHUdnsLer98dh/" and "Claude is typing..." appears.
<!-- diagram from video at 00:21 -->
9. 00:21 – Claude replies: "I've reviewed your database analysis. Here are the key findings for your product team:" / "Current Performance Issues:" / "Query Response Time: 8.2 seconds during peak hours (target: <2 seconds)" / "Affected Operations: Product search, user authentication, checkout process" / "Customer Impact: 23% cart abandonment rate during slow periods" / "Root Cause Analysis:" / "Missing indexes on frequently queried columns (user_id, product_category, created_date)" / "Inefficient JOIN operations on large tables" / "No query optimization for peak traffic patterns" / "Proposed Solution:" / "Add strategic database indexes (2-hour implementation)" / "Optimize 3 critical queries (1-day effort)" / "Implement query caching (3-day effort)" / "Expected Results: 85% faster response times, reduced cart abandonment".
<!-- diagram from video at 00:23 -->
10. 00:23 – Back in "# dev-team", Alex posts: "Update team! Just got our database performance issue fully analyzed with Claude's help." / "Got the technical problem explained in simple terms, our current metrics summarized, plus industry benchmarks. The fix is actually pretty straightforward - mainly adding indexes and optimizing a few queries."
<!-- diagram from video at 00:27 -->
11. 00:27 – "Jordan" – "That was quick! Usually takes me hours to put together that kind of analysis and research."; "Alex" – "Seriously! Thank you Claude 🙌"; "Alex" – "I can present this to the product team this afternoon"; "Drew" – "This is perfect timing! Can you share the customer impact analysis in our #product-strategy channel?"
<!-- diagram from video at 00:32 -->
12. 00:32 – Alex posts "Already prepared!"
<!-- diagram from video at 00:34 -->
13. 00:34 – In the Claude panel, the more-actions menu of Claude's reply is opened: "Get notified about new replies", "Remind me about this", "Forward message...", "Copy link", "Pin to this conversation", "Add to list...", "More message shortcuts..."; the cursor is on "Forward message...".
<!-- visual at 00:38 skipped: logo end card -->
14. 00:38 – End card with the Claude logo and wordmark.