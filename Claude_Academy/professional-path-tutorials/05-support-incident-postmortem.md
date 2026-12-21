# Support incident postmortem

> Source: https://academy.claude.com/use-cases/support-incident-postmortem · 10 min

The customer-facing postmortem, drafted from the war room before anyone forgets.

Operations

Claude Cowork

Film: the user asks Claude to draft a customer-facing postmortem from an incident channel, tickets, and deploys, then Claude checks how much cause detail to share before writing a review and account sheet, and shows running it on a schedule.

Explain an outage to customers

After an outage, your customers need a clear account of what happened.

*(interactive: all states captured from the page)*

#### Scene 1 — the support queue

Views · + Add · Search tickets · EB

| Views ↻ | Tickets |
|---|---|
| Your unsolved tickets | 8 |
| Unassigned tickets | 29 |
| All unsolved tickets | 84 |
| Pending tickets | 12 |
| Recently solved tickets | 40 |
| More › | |

Unassigned tickets · 29 tickets · Play ▾

| Status | Subject | Requester | Updated ▼ | Priority |
|---|---|---|---|---|
| New | Every export erroring out — is this on your end? | Dana Whitfield · Corbel Freight | 2:31 PM | High |
| New | URGENT: CSV download returns error 500 | Priyanka Desai · Larch & Vale | 2:29 PM | Urgent |
| New | Scheduled export didn’t run at 2pm | Tom Becker · Ridgeway Foods | 2:27 PM | Normal |
| New | Export stuck on “Preparing…” | Hannah Cole · Brightwater Utilities | 2:24 PM | High |
| New | Re: weekly finance export missing | Marcus Lindqvist · Fjordline AS | 2:22 PM | Normal |
| New | Can’t export dashboard to Excel | Sofia Marin · Atlas BioLabs | 2:19 PM | Normal |
| Open | 2pm warehouse export never arrived, retry gives 500 | Luis Ortega · Pinegrove Health | 2:17 PM | High |
| Open | Exports failing for all users on our account | Grace Nakamura · Kite & Key Learning | 2:14 PM | High |
| Open | Error when downloading report | Ben Adeyemi · Northgate Logistics | 2:11 PM | Normal |
| Open | Export to CSV error | Rachel Stern · Meridian Dental Group | 2:09 PM | Normal |
| Open | SSO login loop for one user | Ahmed Saleh · Quarry Capital | 1:52 PM | High |
| Open | Question about April invoice | Joanne Park · Willow & Ash | 1:20 PM | Normal |

Ask Claude for a review written for customers, with the impact counted.

*(interactive: all states captured from the page)*

#### Scene 2 — the setup and the prompt

Ask · Zendesk · How can I help you today?

Connectors: Slack · Zendesk · GitHub

Folder: Support / Incidents / INC-4417 · 3 files

customer-postmortem-template.md · Team template · MD

tickets-2026-04-24.csv · Ticket export · CSV

Prompt, typed into Claude:

Draft the customer-facing incident review for INC-4417 from #inc-4417, tickets in the impact window and deploys from the prior 24 hours. Quantify customers impacted and for how long, quote them directly, list the affected accounts in a sheet, and use our template with remediation owners.

Claude reads the incident channel, the tickets opened during the outage and the recent deploys.

*(interactive: all states captured from the page)*

#### Scene 3 — Claude reads the record

Reading #inc-4417-export-failures · 0s

Searching tickets tagged inc_4417 · 7s · Read #inc-4417-export-failures · Searched tickets tagged inc_4417

A ticket Claude reads (Zendesk):

Every export erroring out — is this on your end? #29432 · + Add · Search tickets · EB

Ticket #29432 · Every export erroring out — is this on your end? · Corbel Freight · Dana Whitfield · ›› Apps

Requester Dana Whitfield · Assignee Erin Blake · Followers — · Tags exports inc_4417 sev2 enterprise · Type Incident · Priority High

Dana Whitfield · Via email · Fri 24 Apr, 2:31 PM — Hi team — every export we try is erroring out, scheduled and manual. Is this on your end or ours? We have a board pack due at 4 and the finance dashboard is the source. Screenshot attached (export-error.png).

Erin Blake · Internal note · 2:36 PM — Linked to INC-4417. Macro “Known issue — exports” sent.

Erin Blake · 3:58 PM — Hi Dana — exports are working again as of 3:38 PM and your 2:00 PM scheduled export was re-delivered at 4:06. A written review will follow from your account owner early next week.

Public reply · Internal note · Apply macro · Submit as Solved

Dana Whitfield · Corbel Freight · Email dana.whitfield@corbelfreight.com · Local time Mon 9:12 AM PDT · Language English · Org notes Enterprise, export SLA 99.9%

Interactions: Every export erroring out — is this on your end? (Fri 2:31 PM) · Add a viewer seat for our auditor (9 Apr) · Scheduled export timezone (2 Mar)

Reading the template · 16s · Listed export-service deploys since Thursday · Read customer-postmortem-template.md

Read 4 sources: Read #inc-4417-export-failures · Searched tickets tagged inc_4417 · Listed export-service deploys since Thursday · Read customer-postmortem-template.md

Claude checks with you before it decides anything that is your call.

*(interactive: all states captured from the page)*

#### Scene 4 — Claude checks with you

Waiting for you · 24s · 4 sources

How much should customers be told about the cause?

- Plain cause, no internal detail
- Impact and fix only, no cause

Selected: Plain cause, no internal detail

Your answer: State the cause plainly, without internal detail.

Writing the customer review · 41s

Claude tells you what it counted, then gives you the review and sheet.

*(interactive: all states captured from the page)*

#### Scene 5 — Claude reports back

Used 4 sources · 43s

I read #inc-4417-export-failures, the 38 tickets tagged inc_4417 and the day’s deploys, and drafted the customer review in your template: 212 accounts had failed exports for 96 minutes. The cause is worded plainly, as you chose, and the customer quotes sit in an internal appendix to delete before sending.

INC-4417-customer-review.md · Document · Download

INC-4417-affected-accounts.xlsx · Spreadsheet · Download

Affected accounts and duration are counted from the record.

*(interactive: all states captured from the page)*

#### Scene 6 — the drafted customer review

INC-4417-customer-review.md · MD · Saved to Support / Incidents / INC-4417

Incident review · Reference INC-4417

**Export failures on 24 April 2026**

From: Halyard Support, for affected customers · send via account owner · Draft: v1, 27 April 2026 · review by Tue 28 April · Erin Blake

**Summary**

On Friday 24 April, exports from Halyard failed for some customers for 96 minutes. The cause was a change we released that afternoon; we reversed it, all scheduled exports were re-delivered the same day, and no data was lost.

**What happened**

At 1:47 PM we released a change to how large exports are generated. From 2:02 PM, exports of more than about 5,000 rows failed with an error instead of downloading, and scheduled exports of that size did not send. We identified the change as the cause at 2:58 PM, reversed it at 3:31 PM and confirmed exports were working at 3:38 PM.

**How this affected customers**

Between 2:02 and 3:38 PM Pacific (96 minutes), 212 accounts had at least one export fail: 742 downloads started by users and 1,204 scheduled exports. Scheduled exports re-ran automatically once service recovered and were all delivered by 4:20 PM; downloads had to be retried. Dashboards, data collection and sign-in were not affected, and no data was lost or exposed.

**What we are doing about it**

| Action | Owner | By |
|---|---|---|
| Add large-export cases to the checks every release must pass | Platform engineering | 8 May 2026 |
| Retry a failed scheduled export automatically and email the owner if it still fails | Exports team | 29 May 2026 |
| Post to the status page within 15 minutes of a confirmed customer-facing problem (this time it took 24) | Support | In place from 27 Apr |
| Apply service credits automatically, no request needed | Billing | May invoice |

**Timeline, 24 April (Pacific Time)**

| Time | Event |
|---|---|
| 1:47 PM | Change to large-export generation released |
| 2:02 PM | First failed export |
| 2:09 PM | First customer report (#29418) |
| 2:21 PM | Incident opened |
| 2:26 PM | Status page updated: investigating |
| 2:58 PM | Cause identified |
| 3:31 PM | Change reversed |
| 3:38 PM | Exports confirmed working |
| 3:52 PM | Status page resolved |
| 4:20 PM | All scheduled exports re-delivered |

**Service credits**

Accounts on an Enterprise agreement with the 99.9% export availability commitment (44 affected accounts) receive a 10% credit on the May invoice. The month’s allowance is 43 minutes and this incident ran 96.

**Questions**

Reply to your account owner or to support@halyard.io and reference INC-4417.

**Internal appendix** · delete before sending

Tickets. 38 from 31 accounts between 2:09 and 3:36 PM, against about 5 an hour normally; 9 from Enterprise accounts. All 31 are in the 212 from the export-service log.

What customers said:

- “Every export we try is erroring out — is this on your end or ours? We have a board pack due at 4.” Dana Whitfield, Corbel Freight · #29432, 2:31 PM
- “Scheduled 2pm export to our warehouse never arrived, and a manual retry gives a 500.” Luis Ortega, Pinegrove Health · #29423, 2:17 PM
- “Third time this quarter something breaks on a Friday afternoon. We need to know what you’re changing before you change it.” Amara Okafor, Tessellate Labs · #29447, 3:04 PM

Suspect change. halyard/export-service PR #2871 “Stream large exports through the chunked writer”, merged 1:31 PM, deployed 1:47 PM, 15 minutes before the first failure; reverted by #2874 at 3:31 PM. The other four deploys in the prior 24 hours touched web-app and billing-worker only.

Remediation owners. Joel Park (Platform), Nadia Rahman (Exports), Erin Blake (Support), Chris Mwangi (Billing).

Not sure about. The 212 count is from the export-service log Joel posted at 3:50 PM; accounts that only saw the error banner without starting an export are not in it.

Claude keeps internal detail apart from what the customer reads.

On a weekday schedule, Claude drafts the review for each war room closed the day before.

*(interactive: all states captured from the page)*

#### Scene 7 — the weekday schedule

Run this every weekday at 9am: for each #inc- channel marked resolved in the last 24 hours, draft the customer-facing review and write it to that incident’s folder.

Scheduled task: Customer incident-review draft · Weekdays at 9:00 AM · Each run: Checks for incident channels resolved in the last day · Drafts the customer review for each · Writes the customer draft to that incident’s folder for you to edit and send

Customers get a clear account of the outage, drafted from the record.

*(interactive: all states captured from the page)*

#### Scene 8 — end card

Claude Academy

0:03 / 0:56 · 1× · Illustration. Product screens are simplified.

Draft the customer-facing incident review for INC-4417 from #inc-4417, tickets in the impact window and deploys from the prior 24 hours. Quantify customers impacted and for how long, quote them directly, list the affected accounts in a sheet, and use our template with remediation owners.

How much should customers be told about the cause? Plain cause, no internal detail / Impact and fix only, no cause

I read #inc-4417-export-failures, the 38 tickets tagged inc_4417 and the day’s deploys, and drafted the customer review in your template: 212 accounts had failed exports for 96 minutes. The cause is worded plainly, as you chose, and the customer quotes sit in an internal appendix to delete before sending.

INC-4417-customer-review.md, INC-4417-affected-accounts.xlsx

Connectors: Slack, Zendesk, GitHub

### Set up

#### Connect your tools

Claude is more powerful when it works directly with your systems. You control permissions and access. [Learn about tool access](https://support.claude.com/en/articles/13730515-manage-claude-s-tool-access).

[Add a connector](https://claude.ai/desktop/customize/connectors) for each tool you want Claude to use.

Slack

Read the war-room channel end to end and pull every status update, decision, and timestamp.

Zendesk

Pull every ticket opened during the impact window, with the customer's own words.

Custom connector

GitHub

Optional

List the deploys and merged changes in the 24 hours before the incident started.

**Want to try this task before setting anything up?** Drag in your files, or give Claude access to a folder in the Claude desktop app. Then start with the prompt.

#### Set your working folder

Drag the files you'll use (your customer-postmortem template, an export of the war room, the ticket CSV) into one folder and [give Claude access to it](https://academy.claude.com/tutorials/navigating-the-claude-desktop-app#folders) in the Claude desktop app. Claude reads the template from there and writes the draft back to it. [Create a project](https://support.claude.com/en/articles/14116274-organize-your-tasks-with-projects-in-claude-cowork) from that folder so the template stays attached.

Support / Incidents / INC-4417

customer-postmortem-template.md

Feb 3, 2026

3 KB

tickets-2026-04-24.csv

Apr 25, 2026

62 KB

war-room-export.txt

Apr 25, 2026

340 KB

In Cowork’s chat bar:

Support / Incidents / INC-4417

### The prompt

#### Copy this into Claude

Draft the customer-facing incident review for INC-4417. Pull the war-room thread, tickets from the impact window, deploys from the prior 24 hours, and direct customer quotes. Reconstruct the timeline, quantify how many customers were impacted and for how long, and write the first cut in our template with recommended remediation owners. Put the customer quotes and the suspect deploys in an internal appendix that I'll delete before sending.

Support / Incidents / INC-4417

#### Why this works

Prompt

**Name the audience up front.** The register changes; this is the doc your CSMs forward, not the engineering retro.

Prompt

**Quantify the impact.** "How many, for how long" forces a number you can put in the SLA-credit conversation.

Prompt

**Ask for direct quotes.** The affected-customer voice is the part leadership pays attention to; ask for it explicitly.

Prompt

**Set a time range.** Tickets and deploys are bounded by the incident timestamps, so the suspect list is short and relevant.

#### Get a better draft

*(interactive: all states captured from the page)*

#### Get a better draft — tip labels

Practice

**Delete the appendix before you send.** The customer quotes and suspect deploys are for your team only.

Practice

**Add an example to match.** Drop a past review you were proud of in the folder and Claude matches the structure and the apology tone your brand uses.

### Make Claude work for you

Tell Claude your own rules for this task, such as your tone guide and your SLA-credit language, then save what you've done as a skill of your own. A few minutes of conversation and it runs with your standards from then on.

Make what we've done in this task so far into a skill called /incident-review.

Support / Incidents

Review the skill, and save it if Claude hasn't already.

**Tip:** tell Claude to edit the skill for you.

### Make it repeatable

#### Run it when the war room closes

The customer doc should exist before the first CSM asks for it. Ask Claude to set up a scheduled task, or open **Scheduled** in the sidebar, and `/incident-review` runs each weekday on newly closed war rooms and writes the first cut.

Set up a scheduled task for every weekday at 9am: check for any #inc- channel marked resolved in the last 24 hours, run /incident-review on it, and write the draft to `Support/Incidents/<incident-id>/customer-review.md`. If that file already exists, leave it alone and tell me.

Support / Incidents

Scheduled task

Active

Customer incident-review draft

Each weekday at 9am, finds war rooms resolved in the last 24h, runs `/incident-review` on each, and writes the customer-facing draft to the incident folder, unless one is already there.

*(interactive: all states captured from the page)*

#### Scheduled task card — schedule line

Every weekdays at 9:00am

To use a folder on your computer during a scheduled task, keep your computer on and awake with the Claude desktop app open so Claude can access it.

### Share with your teammates

Your `/incident-review` skill now carries your template, your tone guide, and your SLA-credit language. Share it so every incident gets the same customer doc, whichever support lead was on shift.

Share the skill

You can share a skill you created. In [your skills](https://claude.ai/customize/skills/yours), open the **...** menu next to `/incident-review`, select **Share** , and pick your teammates. For your whole organization, open the skill and select **Publish to org** , if your admin allows. Your teammates get the skill with your instructions baked in, so they don't have to build it again.

### What changes after an incident

The customer-facing incident review is drafted from the source record with impact quantified and remediation assigned — ready to edit and send rather than write from scratch.

You did this for one incident. The same approach covers internal retros, status-page updates, and SLA-credit summaries — each one becomes a skill your team runs the same way.
