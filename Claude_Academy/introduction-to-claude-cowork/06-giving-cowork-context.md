# Standing context: Global instructions and projects

> Source: https://academy.claude.com/courses/introduction-to-claude-cowork/giving-cowork-context · 15 min

**By the end, you'll be able to:**

- Set global instructions so Claude starts every session already knowing how you work
- Decide when a piece of work belongs in a project
- Choose between the three ways to start a project

### Onboard your new collaborator

When memory is on, Claude remembers things from your conversations on its own, and that memory also applies in Cowork tasks when they run remotely. The context that reliably carries from task to task, though, is the context you set up deliberately: **global instructions** , which apply to every Cowork session, and **projects** , where Claude builds memory automatically from the conversations you have inside them. Most people start with global instructions and add projects as recurring work surfaces.

### Global instructions: the brief that applies to every session

Global instructions are a standing brief. You write them once, in Settings, and Claude will reference them during every session — every chat, every scheduled task.

To set them up:

1. Open **Settings** in Claude, search for **instructions** , and select **Instructions for Claude** . If a separate field named **Global instructions** is also listed, use that one for Cowork tasks.
2. Write your brief and save.

What to put in it: who you are and what you do; the shorthand and acronyms you use (so Claude doesn't have to ask what "the QBR deck" is); and how you like output delivered (format, length, tone, etc.). The interactive below shows a few worked examples based on different roles.

Explorer: switches between three role-based examples of a global-instructions brief, showing how each sample text and the default behaviors it produces teach what details belong in standing Claude instructions.

Global instructions

Product Manager

Finance

Legal

Instructions for Claude

Claude will keep these in mind across chats and Cowork within Anthropic’s guidelines. Learn more

I lead product for a 200-person B2B SaaS company in late-stage growth.
My team ships PRDs, launch briefs, and quarterly roadmaps.
Default to crisp, decision-oriented writing — lead with the user problem before the solution.
When citing a metric, name the source doc.
Always flag assumptions I should pressure-test before sharing.

What this gets you

Defaults to PRD and brief formats without you specifying.

Leads with the user problem before the solution.

Cites the source doc for any metric.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 3 role buttons (Product Manager, Finance, Legal) = 3 states; the instructions box is read-only, so there is no free-text state; Product Manager is shown on load and is in the text above, the other 2 captured here; all 3 captured.)*

#### Global instructions — Finance

Instructions for Claude

I run FP&A at a 1,000-person company. We report monthly to the exec team and quarterly to the board.
Variance materiality threshold is 5% — flag anything above without being asked.
All board memos use the in-house template (Variance / Forecast / Risks / Asks, in that order).
Always show the calculation, not just the result.
Never round currency below thousands without flagging it.

What this gets you

Defaults to the board-memo template.

Flags any variance >5% without being asked.

Shows working for every number.

#### Global instructions — Legal

Instructions for Claude

I’m in-house counsel at a B2B SaaS company. I review SaaS, vendor, and NDA contracts.
Apply the house redline playbook: surface indemnity, limitation-of-liability, and termination clauses first.
Use our standard redline conventions (insertions underlined, deletions struck through, comments in margin).
Never produce final language for external use — every output ends “draft — needs your review before sending.”

What this gets you

Applies the house redline style.

Surfaces indemnity and limitation clauses first.

Always ends “draft — needs your review before sending.”

Your global instructions don't need to be complete on day one. As you work with Cowork more, you'll notice corrections you keep giving (*"share the bottom line up front in your responses"* or *"don't use Oxford commas"* ) — those are global-instruction candidates.

### Projects: a scoped workspace for a stream of work

Global instructions cover *you* . Projects cover *what you're working on* .

A project is a workspace tied to a specific stream of work — a customer, a recurring deliverable, a launch. Inside the project are three things you can set up and one that Claude builds for you:

- **Instructions** — like global instructions, but scoped to this project. ("This project is for our weekly transformation team meetings. The purpose is to gather data from across the organization and distill it into a slide deck each week.")
- **Scheduled tasks** — recurring runs you've set up that belong to the project: the Friday status pull, the pre-meeting brief, the end-of-month rollup. You set these up from a conversation inside the project, and they run with the project's context every time.
- **Context** — one or more folders or links Claude should work from. Every conversation in the project has access to them.
- **Memory** — what Claude learns from the conversations you have inside the project. This builds up over time as you work; you don't write it.

That last one is the difference projects make. Outside of a project, each session starts fresh apart from your global instructions and, in tasks that run remotely with memory on, what Claude remembers on its own. Inside one, every conversation adds to what Claude knows about that work, so the next task opens with the client's situation, last week's decisions, and what's still open already in hand.

Review the examples below to get a sense for the makeup of a Cowork project.

Explorer: toggle between three example Cowork project setups—a customer account, a recurring deliverable, and a launch—to see how instructions, scheduled tasks, context, and memory shift for each kind of work.

Three workstreams, three project setups

A customer account

A recurring deliverable

A launch

#### Northwind — account

Instructions

Formal tone. Address the EB by name (Sarah Chen, VP Ops). Always end with “draft for review.”

Scheduled

- Mon 8amPull weekend Northwind activity from CRM and draft a 3-line account update
- Renewal −30 daysDraft the renewal-prep brief

Context

On your computer

Clients/Northwind/

QBR-prep/

Memory

Memory

eb-prefs-sarah-chen.md

renewal-march-15.md

qbr-price-sensitivity.md

Links

Salesforce / Northwind account

Notion / Northwind customer profile

A project for **one customer account** — one folder, one EB, one set of guardrails. Cowork stops asking “who’s this for?” every time.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 3 project buttons (A customer account, A recurring deliverable, A launch) = 3 states, no other controls; A customer account is shown on load and is in the text above, the other 2 captured here; all 3 captured.)*

#### A recurring deliverable — Monthly board memo

Instructions

Match prior memos: Variance → Forecast → Risks → Asks. Flag any variance >5%. Always show the calculation.

Scheduled

- 1st of month, 7am — Pull the close data and draft the variance section
- Fri before board — Self-review the memo against last quarter’s

Context

On your computer

Board-memos/

Monthly-close-data/

Memory

ceo-asks-churn-arr-first.md

dont-say-at-risk-for-contracted.md

Links

Looker / Variance dashboard

NetSuite / Monthly close

A project for a recurring deliverable — the format and standards live in the project so each month’s memo isn’t a fresh negotiation.

#### A launch — Pricing tier launch — Q3

Instructions

Audience is the exec team. Lead with the launch decision and date. Defer detail to the appendix.

Scheduled

- Daily 5pm — Summarize today’s launch-tracker changes in 5 lines
- T−7 days — Draft the go / no-go checklist from open Linear items

Context

On your computer

Analyst-call-transcripts/

Pricing-research/

Launch-plan/

Memory

audience-execs-not-eng.md

launch-date-locked-jun-12.md

Links

Linear / Launch tracker

Notion / Launch roadmap

A project for one launch — lives as long as the launch does. Holds the launch plan, the tracker, and context about the audience.

Some streams of work that are good for a project:

- **A client or account.** The folder of meeting notes and deliverables, and the standing instructions for the account. Every meeting prep, follow-up, and review draft happens inside the project, and Claude picks up the relationship as it goes.
- **A recurring deliverable.** The monthly report, the quarterly review, the weekly leadership update. Each new cycle is a new conversation inside the same project that automatically builds on the insights from the last time.
- **A launch or initiative.** The redesign, the migration, the new program rollout. Briefs, decisions, status updates — the whole thread of the work in one place until it ships.

### Three ways to start a project

There are three ways to create a project, depending on where the materials already live:

- **From scratch** — start empty, add instructions and context as you go.
- **From an existing folder on your computer** — point the project at a folder you already work out of. The folder becomes the project's working directory.
- **From an existing project** — if you've already built up a project in your conversations with Claude, start from it so its instructions and knowledge carry over.

To create one, click **Projects** in the sidebar, then **New project** , and choose whichever option makes the setup easiest for you. You can change the working folder, instructions, and connectors at any time.

### Try it now

Put both layers in place — global instructions for you, and one project for a stream of work you're in right now.

1. **Write a first-pass global instructions block.** Don't overthink it — just start with a few sentences.
A useful starter:
I'm a [role] at [company], working on [main 1–2 streams of work]. Here are
some common [acronyms/shorthand] you need to know. Most of my deliverables
are [docs, decks, briefs, models — whatever]. I want updates and briefs
concise — lead with the recommendation, keep background to one paragraph.
I like to review the .md previews before creating the final document file.
2. **Create a project for one stream of work.** Pick something recurring — a customer account, a monthly deliverable, a current initiative. Point it at the folder where the materials already live, or start fresh if there isn't one yet.
