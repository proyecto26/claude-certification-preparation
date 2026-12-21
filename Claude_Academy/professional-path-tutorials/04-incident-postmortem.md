# Draft the incident postmortem

> Source: https://academy.claude.com/use-cases/incident-postmortem · 10 min

Timeline, root cause, and action items from the incident channel.

Engineering

Claude Cowork

Film: a self-playing walkthrough showing the user asking Claude to draft an incident postmortem from a Slack channel and alert timeline, with Claude pausing to ask a judgment call before returning a structured, blameless draft with owned action items.

Draft the incident postmortem

The incident is over and you need to write the postmortem.

Using the Engineering plugin’s incident response skill, ask for a timestamped sequence and owned action items.

*(interactive: all states captured from the page)*

#### Scene 1 — the setup and the prompt

Connectors: Slack · PagerDuty

Folder: 2026-04-22-checkout-5xx · 3 files

postmortem-template.md · Team template · MD

Skill picker: Engineering · /debug · /deploy-checklist · /incident-response (typed: /i)

How can I help you today?

Prompt, typed into Claude:

/incident-response From #inc-2026-04-22-checkout-5xx and the PagerDuty timeline, reconstruct what happened with timestamps, then draft the postmortem in our template: impact, root cause, contributing factors, and action items with an owner on each. Be blameless. Draft a channel note linking it.

Claude reads the channel, the alert timeline and your template.

*(interactive: all states captured from the page)*

#### Scene 2 — Claude reads the sources

Reading #inc-2026-04-22-checkout-5xx · 0s

Reading #inc-2026-04-22-checkout-5xx · 5s · Read #inc-2026-04-22-checkout-5xx

The channel Claude reads (Slack, workspace Meridian):

Channels: # eng-announce · # payments-sre · # inc-2026-04-22-checkout-5xx · # support-escalations · Direct messages: Marco Alvarez · Priya Nair

\# inc-2026-04-22-checkout-5xx · 14 members

PagerDuty APP 14:07 — Triggered #48213 checkout-service: HTTP 5xx rate 8.4% (threshold 5% for 3 min). Assigned to Priya Nair. Acknowledged 14:09

Priya Nair 14:12 — Looking. 5xx on roughly 24% of checkout requests, p95 at 9.2 s, all PoolTimeoutError: could not acquire connection within 8000 ms. The dashboard link in the runbook 404s, using the service overview.

Marco Alvarez 14:15 — Taking IC. Calling it SEV2: checkout is degraded, not down. @Dana Kim can you put a notice on the status page?

Priya Nair 14:21 — Orders DB looks healthy and its connection count is flat, so this is on our side of the pool. What changed on checkout-service since 13:30?

deploy-bot APP 14:22 — checkout-service, last 2 production deploys: 13:31 release 2026.04.22-r3 (canary 13:05, prod 13:31, clean) and 14:02 config cfg-7f3c “pool sizing for canary profile” (prod, no canary stage)

Marco Alvarez 14:26 — r3 sat on canary for 26 minutes with no errors. cfg-7f3c went straight to prod and touches pool sizing. Revert the config first; if that doesn’t move the graph we roll back r3.

deploy-bot APP 14:41 — checkout-service: revert of cfg-7f3c deployed to production (3/3 regions)

Priya Nair 14:44 — Pool is recovering. 5xx down to 3% and dropping, p95 back under 1 s.

PagerDuty APP 14:49 — Resolved #48213 checkout-service: HTTP 5xx rate 0.2%, below threshold for 5 min. Open for 42 min.

Marco Alvarez 14:56 — Resolved as of 14:49. On Priya’s graph the errors start climbing at 14:04, three minutes before the page, so impact starts at 14:04 or 14:07 depending on how we count. Review is Thursday, I own the doc.

Dana Kim 15:20 — Status page set to resolved. Final support count is 62 tickets, all tagged INC-48213. Peak on the shared graph was 31% at 14:16 if you need it for the doc.

Message #inc-2026-04-22-checkout-5xx

Reading error-rate-graph.png · 13s · Read #inc-2026-04-22-checkout-5xx · Read Incident #48213 timeline · Read postmortem-template.md · Read error-rate-graph.png

Read 4 sources: Read #inc-2026-04-22-checkout-5xx · Read Incident #48213 timeline · Read postmortem-template.md · Read error-rate-graph.png

When something is yours to decide, Claude stops and asks.

*(interactive: all states captured from the page)*

#### Scene 3 — Claude stops and asks

Waiting for you · 22s · 4 sources

When did the incident start: first errors or the alert?

- 14:04, first errors on the graph
- 14:07, when the alert fired

Selected: 14:04, first errors on the graph

Your answer: 14:04, from the first errors.

Rebuilding the timeline · 38s

Claude says what it rebuilt and gives you the postmortem and a draft note.

*(interactive: all states captured from the page)*

#### Scene 4 — Claude reports back

Used 4 sources · 44s

I rebuilt the incident from the channel and the PagerDuty timeline as 13 timestamped entries, counted impact from 14:04, and gave all five action items an owner and a date. Two numbers I am unsure of are under Open questions, and the channel note waits for your approval.

checkout-5xx-postmortem-2026-04-22.md · Document · Download

inc-48213-action-items.csv · Spreadsheet · Download

Every timeline entry comes from a message or an alert.

*(interactive: all states captured from the page)*

#### Scene 5 — the drafted postmortem

checkout-5xx-postmortem-2026-04-22.md · MD · Saved to Incidents / 2026-04-22-checkout-5xx

**Postmortem: checkout 5xx errors, 22 April 2026**

SEV2 · Incident #48213 · Impact window 14:04–14:49 UTC (45 min) · Detected by alert at 14:07 · Incident commander Marco Alvarez · Status Draft for review Thu 23 Apr · Template Blameless format v3

**Summary**

A config change shrank checkout-service’s database connection pool far below afternoon load. About a quarter of checkouts failed for 45 minutes until it was reverted.

**Customer impact**

- 4,350 of ~18,900 checkout requests returned 5xx (23%, peak 31% at 14:16)
- ~310 orders not completed, about $18,000 at $58 average order value
- 62 support tickets tagged INC-48213; ~1,870 signed-in customers affected

**Timeline (UTC)** 13 entries · shaded rows are the impact window

| Time | Event | Source |
|---|---|---|
| 14:02 | Config change cfg-7f3c deployed to production, no canary stage | deploy-bot |
| 14:04 | 5xx rate begins climbing | error-rate graph |
| 14:07 | Alert #48213 triggers at 8.4% 5xx | PagerDuty |
| 14:09 | On-call acknowledges | PagerDuty |
| 14:12 | Errors identified as pool timeouts; runbook dashboard link broken | channel |
| 14:15 | Incident commander assigned, SEV2 declared, status page requested | channel |
| 14:16 | Peak error rate 31% | error-rate graph |
| 14:22 | Recent deploys listed; cfg-7f3c identified as untested on canary | deploy-bot |
| 14:26 | Decision: revert cfg-7f3c before considering a release rollback | channel |
| 14:41 | Revert live in all three regions | deploy-bot |
| 14:44 | 5xx at 3% and falling | channel |
| 14:49 | Alert resolves; end of impact window | PagerDuty |
| 15:20 | Status page resolved; 62 tickets counted | channel |

**Root cause**

cfg-7f3c set db.pool.max to 20 connections per instance, a value meant for the canary profile. The canary and production profiles read the same key, so production picked it up at 14:02. At ~420 requests a minute the pool was exhausted within two minutes; requests waited the full 8-second acquire timeout and returned 5xx until the revert at 14:41 let the pool refill.

**Contributing factors**

1. Config changes deploy without the canary stage that releases use.
2. The pool-saturation alert exists on the orders database but not on checkout-service, so detection waited for the 5xx alert.
3. The runbook’s dashboard link pointed at a retired dashboard.
4. An 8 s acquire timeout turns pool pressure into slow failures rather than fast ones.

**What went well**

- The alert fired within three minutes of first errors.
- The deploy-bot listing made the untested change obvious within 15 minutes of the page.
- Reverting first avoided an unnecessary release rollback.

**Action items** 5, each with an owner and a date

| # | Action | Owner | Due | Addresses |
|---|---|---|---|---|
| 1 | Send config changes through the same canary stage as releases | Marco Alvarez (Platform) | 6 May | Factor 1 |
| 2 | Add a pool-saturation alert on checkout-service at 80% for 2 min | Priya Nair (SRE) | 29 Apr | Factor 2 |
| 3 | Split canary and production pool settings into separate keys | Luis Romero (Checkout) | 13 May | Root cause |
| 4 | Fix runbook dashboard links and add a weekly link check | Dana Kim (On-call tooling) | 25 Apr | Factor 3 |
| 5 | Lower the acquire timeout and fail fast when the pool is saturated | Luis Romero (Checkout) | 20 May | Factor 4 |

**Open questions**

- “Orders not completed” assumes no retries after 14:49; confirm against next-day orders before the review.
- The 1,870 customer count covers signed-in sessions only; guest checkouts are not in the logs I had.

Every action item already has an owner and a date.

You approve the channel note first, and can schedule a first draft after every incident.

*(interactive: all states captured from the page)*

#### Scene 6 — the channel note and the schedule

Claude wants to use Send message draft from Slack

To #inc-2026-04-22-checkout-5xx

Postmortem draft for INC-48213: checkout-5xx-postmortem-2026-04-22.md in the incident folder. Impact 14:04–14:49 UTC, root cause cfg-7f3c pool setting, five action items with owners; please comment in the doc before Thursday’s review.

Allow once · Always allow · Deny

Draft saved in Slack for you to send

Scheduled task: Postmortem first draft · Weekdays at 6:00 PM · Each run: Drafts a postmortem for each resolved incident · Saves it to the incident folder for review

The postmortem is written from what actually happened, ready to review.

*(interactive: all states captured from the page)*

#### Scene 7 — end card

Claude Academy

0:03 / 0:56 · 1× · Illustration. Product screens are simplified.

From #inc-2026-04-22-checkout-5xx and the PagerDuty timeline, reconstruct what happened with timestamps, then draft the postmortem in our template: impact, root cause, contributing factors, and action items with an owner on each. Be blameless. Draft a channel note linking it.

When did the incident start: first errors or the alert? 14:04, first errors on the graph / 14:07, when the alert fired

I rebuilt the incident from the channel and the PagerDuty timeline as 13 timestamped entries, counted impact from 14:04, and gave all five action items an owner and a date. Two numbers I am unsure of are under Open questions, and the channel note waits for your approval.

checkout-5xx-postmortem-2026-04-22.md, inc-48213-action-items.csv

Skill: /incident-response (Engineering)

Connectors: Slack, PagerDuty

### Set up

#### Try a plugin

The Engineering plugin ships with `/incident-response` and other incident-and-ops skills as a starting point, already structured to write a blameless postmortem with a timestamped timeline. If your admin manages plugins and it's not available yet, skip this step. The prompt below works without it.

Engineering

Streamline engineering workflows — standups, code review, architecture decisions, incident response, and technical documentation. Works with your existing tools or standalone.

/incident-response

Run an incident response workflow — triage, communicate, and write postmortem.

Open in Claude

/standup

Generate a standup update from recent activity.

Open in Claude

*(interactive: all states captured from the page)*

#### Show all 10 skills (opened)

/architecture

Create or evaluate an architecture decision record (ADR).

/code-review

Review code changes for security, performance, and correctness.

/debug

Structured debugging session — reproduce, isolate, diagnose, and fix.

/deploy-checklist

Pre-deployment verification checklist.

/documentation

Write and maintain technical documentation.

/system-design

Design systems, services, and architectures.

/tech-debt

Identify, categorize, and prioritize technical debt.

/testing-strategy

Design test strategies and test plans.

Show fewer

#### Connect your tools

Claude is more powerful when it works directly with your systems. You control permissions and access. [Learn about tool access](https://support.claude.com/en/articles/13730515-manage-claude-s-tool-access).

[Add a connector](https://claude.ai/desktop/customize/connectors) for each tool you want Claude to use.

Slack

Read the incident channel end to end and pull every timestamp, decision, and status update.

PagerDuty

Pull the alert timeline, who was paged, and when the incident was acknowledged and resolved.

*(interactive: all states captured from the page)*

#### Connect your tools — third connector card

Datadog

Optional

Attach the error-rate and latency graphs for the impact window.

**Want to try this task before setting anything up?** Drag in your files, or give Claude access to a folder in the Claude desktop app. Then start with the prompt.

#### Set your working folder

Drag the files you'll use (your postmortem template, the runbook, any log exports or graph screenshots) into one folder and [give Claude access to it](https://academy.claude.com/tutorials/navigating-the-claude-desktop-app#folders) in the Claude desktop app. Claude reads the template from there and writes the draft back to it. [Create a project](https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork) from your incidents folder so your template, severity definitions, and blameless-language guide stay attached.

Incidents / 2026-04-22-checkout-5xx

postmortem-template.md

Jan 9, 2026

3 KB

checkout-service-logs.txt

Apr 22, 2026

1.4 MB

error-rate-graph.png

Apr 22, 2026

88 KB

In Cowork’s chat bar:

Incidents / 2026-04-22-checkout-5xx

### The prompt

#### Copy this into Claude

From #inc-2026-04-22-checkout-5xx, reconstruct the sequence of events with timestamps, write the customer impact summary, identify the root cause and contributing factors, and draft the postmortem in our template with owners on every action item. Be blameless: describe what the system did, not who made a mistake.

Incidents / 2026-04-22-checkout-5xx

#### Why this works

Prompt

**Reconstruct, don't summarize.** Asking for the timestamped sequence means the timeline is built from evidence, not memory.

Prompt

**Separate root cause from contributing factors.** Forces a real causal chain instead of a single scapegoat line.

Prompt

**State the tone you want.** Language stays on system behavior; the doc survives review.

Source

**Provide your template as context.** Output drops straight into your sections, your severity scale, your action-item format.

#### Get a better draft

*(interactive: all states captured from the page)*

#### Get a better draft — tip labels

Practice

**Add an example to match.** Drop an example you like into the folder and Claude matches your structure and voice.

Practice

**Ask it to flag uncertainty.** Add "flag anything you're not confident about" so you know where to look first when you review the draft.

### Make Claude work for you

Tell Claude your team's standards for postmortems, such as your severity definitions and your blameless-language rules, then save what you've done as a skill of your own. A few minutes of conversation and it runs with your standards from then on.

Make what we've done in this task so far into a skill called /postmortem-draft.

Incidents

Review the skill, and save it if Claude hasn't already.

**Tip:** tell Claude to edit the skill for you.

### Make it repeatable

#### Run it when the incident closes

The draft should exist before the review meeting is scheduled. Ask Claude to set up a scheduled task, or open **Scheduled** in the sidebar, and `/postmortem-draft` runs on each resolved incident and writes the first draft into the matching folder.

Set up a scheduled task for every weekday at 6pm: check PagerDuty for incidents resolved since the last run, run /postmortem-draft on each one, and write the draft to `Incidents/<incident-folder>/postmortem-draft.md`.

Incidents

Scheduled task

Active

Postmortem first draft

Every weekday at 6pm, finds incidents resolved since the last run, runs `/postmortem-draft` against the channel and timeline, and writes the draft to the incident folder.

*(interactive: all states captured from the page)*

#### Scheduled task card — schedule line

Every weekdays at 6:00pm

To use a folder on your computer during a scheduled task, keep your computer on and awake with the Claude desktop app open so Claude can access it.

### Share with your teammates

Your `/postmortem-draft` skill now carries your template, your severity definitions, and your blameless-language rules. Share it so every on-call engineer writes the doc the same way, and the review meeting starts at "is this right" instead of "who's writing this up."

Share the skill

You can share a skill you created. In [your skills](https://claude.ai/customize/skills/yours), open the **...** menu next to `/postmortem-draft`, select **Share** , and pick your teammates. For your whole organization, open the skill and select **Publish to org** , if your admin allows. They get the skill with your template and tone baked in, so they don't have to build it again.

### What changes for incident review

You have a postmortem drafted from the incident record, with an owner on every action item — ready to review instead of write.

You did this for one incident. The same approach covers on-call handoffs, runbook updates, and sprint retros — each one a skill your team runs the same way.
