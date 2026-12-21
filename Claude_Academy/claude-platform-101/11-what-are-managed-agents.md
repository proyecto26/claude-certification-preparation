# What are managed agents?

> Source: https://academy.claude.com/courses/claude-platform-101/what-are-managed-agents · 7 min

### Video: What are managed agents?

<!-- visual at 00:00 skipped: title card "What is Claude Managed Agents?" (with the presenter caption "Lewis Menelaws, Education") -->

Claude Managed Agents is a suite of APIs for building and deploying agents at scale.

<!-- diagram from video at 00:06 -->
*(on screen at 00:06: the "Development Board" demo, zoomed in; a ticket is already running and TICKET-2 is being grabbed; the "..." in the cards is on screen; the TICKET-4 card and the DONE column are cut off by the frame)*

```text
Development Board
Managed Agents — Drag tickets to "In Progress" to start an agent

BACKLOG  3
TICKET-2   MEDIUM
SaaS pricing audit and weekly report
Track pricing and plan changes across the SaaS tools our company uses. Search th...
Research

TICKET-3   HIGH
Incident response: API latency spike
ALERT: P1 — API response times spiked to 4200ms (threshold: 500ms) at 2026-04-...
Incident

TICKET-4   MEDIUM
Optimize website performance (v2)

IN PROGRESS  1
TICKET-1   0:03
Optimize website performance
• Created hero_banner.png: 739KB...
Created hero_banner.png: 739KB (1...
Show log (25)

REVIEW  0
No tasks

DONE
```

You define agents with specific tools, personas, and capabilities.

<!-- diagram from video at 00:12 -->
*(on screen at 00:12: "Harness")*

<!-- diagram from video at 00:13–00:15 -->
```mermaid
flowchart TD
  T["Tools<br/>+ Resources / MCP"]
  H["Harness"]
  H --> T
  T -.-> H
```

*(on screen at 00:13)* "Claude Managed Agents is currently in public beta." Solid arrows go from Harness to each box; dashed arrows return to Harness.

You configure sandbox environments with the right packages and network controls.

<!-- diagram from video at 00:21–00:22 -->
```mermaid
flowchart TD
  T["Tools<br/>+ Resources / MCP"]
  H["Harness"]
  X["Sandbox"]
  H --> T
  T -.-> H
  H --> X
  X -.-> H
```

You fire off sessions from your own application, and then Claude does the work inside an isolated container with full file system access, bash execution, and web search.

<!-- diagram from video at 00:22–00:23 -->
```mermaid
flowchart TD
  T["Tools<br/>+ Resources / MCP"]
  H["Harness"]
  X["Sandbox"]
  O["Orchestration"]
  H --> T
  T -.-> H
  H --> X
  X -.-> H
  H --> O
  O -.-> H
```

<!-- diagram from video at 00:25–00:26 (complete; builds ≈00:12–00:28) -->
```mermaid
flowchart TD
  T["Tools<br/>+ Resources / MCP"]
  S["Session"]
  H["Harness"]
  X["Sandbox"]
  O["Orchestration"]
  H --> T
  T -.-> H
  H --> X
  X -.-> H
  H --> O
  O -.-> H
  H --> S
  S -.-> H
```

Under the hood, this is an agent loop.

<!-- diagram from video at 00:30–00:32 -->
```ts
const messages: Anthropic.MessageParam[] = [
  { role: "user", content: "What should I wear in Austin today?" },
];

let turn = 0;
while (true) {
  turn++;
  const res = await client.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 1024,
    tools,
    messages,
  });

  console.log(`\n--- turn ${turn} (stop_reason=${res.stop_reason}) ---`);
  messages.push({ role: "assistant", content: res.content });

  if (res.stop_reason === "end_turn") {
    const text = res.content.find((b) => b.type === "text");
    if (text?.type === "text") console.log(`\nFINAL: ${text.text}`);
    break;
  }

  if (res.stop_reason === "tool_use") {
```

Claude reasons, calls a tool, reads the result, and repeats until the job is done.

<!-- diagram from video at 00:33 -->
*(on screen at 00:33: "Your App", "I am happy to help you with this task!"; with robot icon)*

<!-- diagram from video at 00:34 -->
*(on screen at 00:34: "Your App", "{...}"; with robot icon)*

<!-- diagram from video at 00:35 -->
```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  R --> A
```

<!-- diagram from video at 00:36–00:37 -->
```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  R --> A
  AB1["{...}"] ~~~ A
```

<!-- diagram from video at 00:38 -->
```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  R --> A
  AB2["CO4523-BA"] ~~~ A
```

<!-- diagram from video at 00:39–00:41 -->
```ts
const messages: Anthropic.MessageParam[] = [
  { role: "user", content: "What should I wear in Austin today?" },
];

let turn = 0;
while (true) {
  turn++;
  const res = await client.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 1024,
    tools,
    messages,
  });

  console.log(`\n--- turn ${turn} (stop_reason=${res.stop_reason}) ---`);
  messages.push({ role: "assistant", content: res.content });

  if (res.stop_reason === "end_turn") {
    const text = res.content.find((b) => b.type === "text");
    if (text?.type === "text") console.log(`\nFINAL: ${text.text}`);
    break;
  }

  if (res.stop_reason === "tool_use") {
```

We've built this kind of loop before ourselves, but Managed Agents takes that same loop and hosts it on Anthropic's infrastructure.

#### Example 1: a Kanban board that does the work

<!-- visual at 00:44 skipped: section card "Demo: the kanban board" -->

I have right here a Kanban board sitting on top of Managed Agents.

<!-- diagram from video at 00:48 -->
*(on screen at 00:48: the whole demo app at `localhost:8000`: sidebar "Managed Agents — kanban-demo" (Sessions, Board, Memory Store, Settings; API Docs, Support), search box "Search tasks, sessions, or IDs...", user badge "DEMO-001 MA"; all three tickets are still in the backlog and TICKET-1 is being grabbed; the "..." in the cards is on screen)*

```text
Development Board                                                      • Agents Online
Managed Agents — Drag tickets to "In Progress" to start an agent

BACKLOG  3
TICKET-1   HIGH
Optimize website performance
First, create a realistic but deliberately unoptimized landing page website at...
Performance

TICKET-2   MEDIUM
SaaS pricing audit and weekly report
Track pricing and plan changes across the SaaS tools our company uses. Search th...
Research

TICKET-3   HIGH
Incident response: API latency spike
ALERT: P1 — API response times spiked to 4200ms (threshold: 500ms) at 2026-04-...
Incident

IN PROGRESS  0
Drag tickets here to start agents

REVIEW  0
No tasks

DONE  0
No tasks
```

I drag one over to the InProgress, and then that fires off a session automatically. Now, the ticket says Optimize Website Performance. So, my backend creates a session.

<!-- diagram from video at 00:58 -->
*(on screen at 00:58: Claude Console, Default / Sessions; the session IDs in the "ID" column are left out; long names are truncated on screen with "…"; the "Created" column is cut off at the right edge for the first row)*

```text
Sessions
Trace and debug Claude Managed Agents sessions.
[ → Go to session ID ]  [ Created  All time ]  [ Agent  All ]  [ Show archived ]

Name                                        Status    Agent                                        Created
Kanban: Optimize website performance        Running   Kanban: Optimize website performance         30 seconds a
Kanban: Incident response: API latency s…   Idle      Kanban: Incident response: API latency sp    6 hours ago
Kanban: SaaS pricing audit and weekly re…   Idle      Kanban: SaaS pricing audit and weekly rep    6 hours ago
Kanban: Optimize website performance        Idle      Kanban: Optimize website performance         6 hours ago
Kanban: Optimize website performance        Idle      Kanban: Optimize website performance         6 hours ago
Kanban: Optimize website performance        Pending   Kanban: Optimize website performance         7 hours ago
Test: send message immediately              Idle      Quick                                        7 hours ago
```

It points to an environment that I configured with Lighthouse and Puppeteer pre-installed, and mounts my GitHub repo into that container.

<!-- diagram from video at 01:04 -->
*(on screen at 01:04: the running session opened in the Console (Default / Sessions / session ID, left out); the two first event titles are truncated on screen with "…"; the token counts at the right edge are cut off)*

```text
Kanban: Optimize website performance   Running
Kanban: Optimize website performance · kanban-demo-env · 29.8s · 31.8k/554 · 32 seconds ago
[ Transcript ]  Debug   All events

Outcome  The website's Lighthouse performance score must be 90 or above. All images must …
User     Run a Lighthouse audit on the mounted website repo. The baseline will likely be …
Tool     Bash ×2                                                              Error
Tool     Bash ×2
Tool     Bash
Tool     Bash  running...
```

Claude has the code base, the tools, and a rubric. Lighthouse score above 90. No render blocking resources. All images, lazy loaded.

<!-- diagram from video at 01:18 -->
*(on screen at 01:18: session event content: "Run a Lighthouse audit on the mounted website repo. The baseline will likely be around 60. Optimize: compress images, inline critical CSS, defer non-critical CSS, add lazy loading to below-the-fold images, defer/async all scripts, remove unused CSS and JS. Re-run the audit after each major change to track progress. Target: Lighthouse performance score >= 90, no render-blocking resources, all images lazy loaded.")*

And then we can see here that Claude runs the audit.

<!-- diagram from video at 01:20 -->
*(on screen at 01:20: the board again with TICKET-1 running; the session ID under the ticket is left out)*

```text
Development Board                                                      • Agents Online
Managed Agents — Drag tickets to "In Progress" to start an agent

BACKLOG  2
TICKET-2   MEDIUM
SaaS pricing audit and weekly report
Track pricing and plan changes across the SaaS tools our company uses. Search th...
Research

TICKET-3   HIGH
Incident response: API latency spike
ALERT: P1 — API response times spiked to 4200ms (threshold: 500ms) at 2026-04-...
Incident

IN PROGRESS  1
TICKET-1   0:03
Optimize website performance
• Running: write
Running: write
Show log (4)

REVIEW  0
No tasks

DONE  0
No tasks
```

It starts compressing images, inlining CSS, deferring scripts. Every tool call streams back to the board in real time through the event stream. So, the rubric kicks in.

A separate grader running in its own context window evaluates the output against my criteria.

<!-- diagram from video at 01:35 -->
*(on screen at 01:35: the Development Board, zoomed in on the BACKLOG (2), IN PROGRESS (1) and REVIEW (0) columns; the "..." in the cards is on screen; the session ID at the bottom of the ticket is left out)*

```text
BACKLOG  2
TICKET-2   MEDIUM
SaaS pricing audit and weekly report
Track pricing and plan changes across the SaaS tools our company uses. Search th...
Research

TICKET-3   HIGH
Incident response: API latency spike
ALERT: P1 — API response times spiked to 4200ms (threshold: 500ms) at 2026-04-...
Incident
```

```text
IN PROGRESS  1
TICKET-1   0:37
Optimize website performance
• Failed attempt 1: Render-blocking...
SCORE   62 → 78
Failed attempt 1 — revising...
Render-blocking CSS still present in <head>. The main stylesheet is loaded synchronously. Critical CSS must be inlined and non-critical CSS deferred.
Failed attempt 1: Render-blocking C...
Show log (34)

REVIEW  0
No tasks
```

Claude reads that feedback, goes back in, fixes what it misses, and then resubmits. Good. We're up to 96.

And note that I can drag a second ticket over while the first is still running.

<!-- diagram from video at 01:48 -->
*(on screen at 01:48: the zoomed-in board from the opening again, a second ticket (TICKET-2) being dragged while TICKET-1 runs)*

```text
Development Board
Managed Agents — Drag tickets to "In Progress" to start an agent

BACKLOG  3
TICKET-2   MEDIUM
SaaS pricing audit and weekly report
Track pricing and plan changes across the SaaS tools our company uses. Search th...
Research

TICKET-3   HIGH
Incident response: API latency spike
ALERT: P1 — API response times spiked to 4200ms (threshold: 500ms) at 2026-04-...
Incident

TICKET-4   MEDIUM
Optimize website performance (v2)

IN PROGRESS  1
TICKET-1   0:03
Optimize website performance
• Created hero_banner.png: 739KB...
Created hero_banner.png: 739KB (1...
Show log (25)

REVIEW  0
No tasks

DONE
```
 Two sessions, two containers, two separate tasks, running in parallel.

#### Example 2: a recurring research agent with memory

<!-- visual at 01:54 skipped: section card "Demo: the research agent" -->

So, I have another agent here that's job is to track prices and plan changes across every SaaS tool that our company pays for, and have a report ready before stand-up. Common.

<!-- diagram from video at 01:59–02:35 -->
*(on screen at 01:59: the research agent's demo app at `localhost:8001`: sidebar "Pricing Research — research-agent" (Dashboard, Report History, Vendors, Settings; API Docs, Support), header "Week of April 7, 2026", user badge "RESEARCH-01 PR"; before the run)*

```text
[ ▷ Run Weekly Report ]
  Research pricing for all 10 vendors

Agent Activity  0
No activity yet. Run a report to see agent events.

Memory
No previous findings

Deliverables
Excel Report
Executive Summary
```

*(on screen: the report is started; the "…" at the end of the messages is on screen)*

```text
Report in progress...
Agent is researching vendor pricing

Agent Activity  5
Starting weekly SaaS pricing research. Let me check memory for last week's findings first …
2026-04-09T19:18:40.770723+00:00
Running: memory_search
2026-04-09T19:18:41.476567+00:00
Found previous report: Week of 2026-03-31
2026-04-09T19:18:43.219684+00:00
Found last week's data. I can calculate week-over-week deltas. Now researching current pricing for all 10 vendors …
2026-04-09T19:18:43.321447+00:00
Running: web_search
2026-04-09T19:18:43.424494+00:00
```

```text
Vendors  0/10
Cloud Compute          Researching
CDN & Edge             Pending
IaaS Platform          Pending
Deployment & Hosting   Pending
Observability & APM    Pending
Data Warehouse         Pending
Document Database      Pending
Backend Platform       Pending
Managed SQL            Pending
AI Inference           Pending
```

*(on screen: later in the activity list, zoomed in; one line is cut off at the right edge)*

```text
Running: web_search
2026-04-09T19:19:13.327416+00:00
Found AI Inference pricing page
2026-04-09T19:19:14.701195+00:00
Running: web_fetch
2026-04-09T19:19:14.752125+00:00
Large model: $15/$75 per 1M tokens. Mid model: $3/$15. Small model:
last week.
2026-04-09T19:19:16.107653+00:00
All vendor data collected. Running cost analysis in Python …
2026-04-09T19:19:16.648734+00:00
Running: bash
```

*(on screen: the "Memory" card, zoomed in; the two activity lines to its left are cut off)*

```text
Memory
Week of 2026-03-31:
- Cloud Compute vendor reduced VM on-demand pricing by 5% across all regions
- AI Inference vendor launched new small model at $0.25/1M input tokens
- Deployment vendor maintained current Pro pricing ($20/mo)
- Observability vendor introduced new Log Analytics tier at $5/host/mo
- Data Warehouse vendor credits unchanged at $2.00/credit (Standard)
Total monthly spend estimate: $47,200
```

Claude searches the web for current pricing pages, checks for plan tier changes, flags new features that might affect your contracts. It then runs a cost analysis in Python inside of that sandbox. And then it also uses an Excel spreadsheet skill and writes an executive summary.

<!-- diagram from video at 02:19 -->
*(on screen at 02:19: the agent's configuration page in the Console, zoomed in on its MCP servers and Skills)*

```text
Slack
https://mcp.slack.com/sse
> Tool permissions  11

Asana
https://mcp.asana.com/sse
> Tool permissions  15

Skills
xlsx
```

 And when the report is ready, Claude posts a link to Slack and creates a review, task, and Asana, both through MCP servers.

The agent also reads from and writes to a memory store. Before it starts, it checks what it found last week. After it finishes, its stores was changed. So, next Monday's report says, Cloud Compute, 15% lower since last week, instead of listing the same static pricing data.

#### Example 3: incident response with multiple agents

<!-- visual at 02:45 skipped: section card "Demo: multi-agent coordination" -->

I have an alert here that fired from my monitoring stack. A custom tool on my backend receives the alert payload and sends it into a new session as a tool result. This session uses multi-agent coordination.

<!-- diagram from video at 02:56–03:22 -->
*(on screen at 02:56: the incident demo app at `localhost:8002` right after the alert arrives; the "Agent Requests Approval" dialog that appears over it later is reproduced at 03:12 below)*

```text
P1  API Latency Spike                         user-api  auth-service  billing-api   12.3% error rate (Datadog)   • ACTIVE
API response times spiked to 4200ms (normal: 120ms). Error rate increased to 12.3%. Multiple services affected.

Diagnostics      • Pending     Waiting...
Log Analysis     • Pending     Waiting...
Communications   • Pending     Waiting...
Past Incidents                 • Searching memory for patterns...

Timeline
Alert Triggered 11:12:16 AM — Alert received 11:12:15 AM
```

*(on screen: the same board once the three specialists are done; the columns are scrolled, so their first lines are cut off; the "…" inside the entries is on screen; text wrapped as on screen is joined)*

```text
Diagnostics   ✓ Complete
Running: bash
Memory: 14.2GB/16GB used (normal). CPU: 23% idle (normal). No resource pressure — latency is not resource-bound.
Diagnostics complete. DNS resolution times are extremely elevated (2800-3100ms) across all three services. TTL is set to 30s — identical to the March 24 incident pattern. Memory and CPU are within nor …
Running: write
Wrote diagnostics report

Log Analysis   ✓ Complete
Running: bash
Timestamp correlation: latency spikes occur every ~30s, matching TTL expiry. Between TTL refreshes, cached lookups return in <1ms. Root cause confirmed: DNS TTL=30s causing resolver cache storms on ev …
Root cause confirmed: DNS TTL set to 30s is causing resolver floods on every cache expiry. This is the same root cause as the March 24 incident — the TTL was reduced during last month's infrastructure …
Running: write
Wrote log analysis report

Communications   ✓ Complete
PHASE 3: Synthesizing findings and drafting incident communication …
Running: write
Wrote incident summary
Incident summary ready. Root cause: DNS TTL misconfiguration (30s instead of 300s), same as March 24 incident. Recommended fix: increase TTL to 300s on all affected service records. Preparing to post …
Running: bash
Stored incident in memory: DNS TTL misconfiguration repeat, linked to March 24 incident.

Past Incidents
March 24, 2026 — DNS Resolution Spike
Root cause: TTL on internal DNS records was reduced from 300s to 30s during infrastructure migration. Resolver became overwhelmed on cache expiry cycles, causing 2-4s lookup delays across all services.
Resolution: TTL increased back to 300s. Service recovered within 5 minutes of change.
Note: Infrastructure team reduced TTL during migration and forgot to revert.
```

A coordinator agent receives the alert and delegates to three specialists, each running in their own context window on the same shared file system.

<!-- diagram from video at 02:59 -->
*(on screen at 02:59: Claude Console "Agents" page, zoomed in; the agent IDs are left out; the "Created" column is cut off at the right edge; long names are truncated on screen with "…")*

```text
Agents
Create and manage autonomous agents.
[ → Go to agent ID ]  [ Created  All time ]  [ Show archived ]

Name                               Model               Status
Incident Communications Spe…       claude-sonnet-4-6   Active
Log Analysis Specialist            claude-sonnet-4-6   Active
Diagnostics Specialist             claude-sonnet-4-6   Active
Incident Response Coordinator      claude-sonnet-4-6   Active
SaaS Pricing Research Agent        claude-sonnet-4-6   Active
Kanban: Optimize website per…      claude-sonnet-4-6   Active
```

<!-- diagram from video at 03:03 -->
*(on screen at 03:03: still on the Console "Agents" page, a black tooltip appears over the last visible row)*

```text
Multi-agent coordination is currently in research preview.
```

The specialists report back. The coordinator synthesizes their findings into a single incident summary. And before it posts the update to Slack, the permissions policy fires. And so, I see the draft on screen, approve it, and the message goes out.

<!-- diagram from video at 03:12 -->
*(on screen at 03:12: the "Agent Requests Approval" dialog over the dimmed incident board; the ACTION text is in a small scrolling box, read here from two scroll positions and joined (wrapped lines joined))*

```text
Agent Requests Approval

TOOL
slack_post_message

ACTION
Channel: #engineering 🔴 P1 Incident Update — API Latency Spike Root Cause: DNS TTL misconfiguration. Internal service DNS records have TTL=30s (should be 300s), causing resolver cache storms every 30s. This is a repeat of the March 24 incident — TTL was reduced during infrastructure migration and never reverted. Impact: user-api, auth-service, billing-api all experiencing 2-4s response times. Error rate at 12.3%. Recommended Fix: Increase TTL from 30s to 300s on all affected service DNS records. Expected recovery: <5 minutes after TTL change propagates.

[ ✓ Approve & Send ]  [ ✕ Deny ]
```

Memory ties all of this together. The coordinator checks past incidents in the memory store and flags a pattern. This looks like the DNS resolution issue from two weeks ago that was caused by a misconfigured TTL. So, that means that the next time a similar alert fires, the agent starts with that context instead of diagnosing from scratch.

<!-- diagram from video at 03:32 -->
*(on screen at 03:32: Claude Console, Default / Memory stores / managed-agents-demo; the "incidents" folder is opened and its one memory selected; the store ID, the memory ID and the API-key ID are left out; the file name in the tree is truncated on screen with "..."; two "Root cause" lines run past the right edge of the frame and the report continues below it)*

```text
managed-agents-demo   Active
Created 1 minute ago   Updated 1 minute ago

v incidents
    2026-03-24-dns-res...   982 B
> saas-pricing
```

```text
/incidents/2026-03-24-dns-resolution-spike
Updated 26 seconds ago

Incident Report — March 24, 2026: DNS Resolution Spike

Severity: P1
Duration: 47 minutes (03:15 - 04:02 UTC)
Affected services: user-api, auth-service, billing-api

Root cause: DNS TTL on internal service records was reduced from 300s to 30s du
on March 20. The low TTL caused the DNS resolver to flood with cache refresh re
resulting in 2-4 second lookup delays.

Symptoms:
- API response times spiked to 3800ms (normal: 120ms)
- Error rate increased from 0.1% to 9.7%
- All timeouts correlated with DNS resolution phase (getaddrinfo calls)
- Spikes occurred on a 30-second cycle matching TTL expiry
```

<!-- diagram from video at 03:41 -->
*(on screen at 03:41: the Development Board, zoomed in on TICKET-1 in IN PROGRESS (1); the session ID under the ticket is left out)*

```text
TICKET-1   0:26
Optimize website performance
• Running: bash
SCORE   62 → 62
Running: bash
Show log (30)
```

#### The building blocks

Managed agents gives developers the tools to deliver a fully managed, stateful agent experience with agents, sessions, environments, tools, MCP, memory, outcomes, and multi-agent coordination.

<!-- diagram from video at 03:48–03:51 -->
```mermaid
flowchart TD
  T["Tools<br/>+ Resources / MCP"]
  S["Session"]
  H["Harness"]
  X["Sandbox"]
  O["Orchestration"]
  H --> T
  T -.-> H
  H --> X
  X -.-> H
  H --> O
  O -.-> H
  H --> S
  S -.-> H
```

You define what done looks like. Claude works until it gets there.

<!-- visual at 04:05 skipped: end card "claude.com/tutorials" -->

### Lesson notes

### The agent loop, hosted for you

Under the hood, this is an **agent loop** : Claude reasons, calls a tool, reads the result, and repeats until the job is done. If you've built agents before, you've probably written this kind of loop yourself. Managed agents takes that same loop and hosts it on Anthropic's infrastructure, so you don't have to run it.

You'll find Managed Agents in its own section of the Claude Console.

The best way to understand what this unlocks is to walk through a few examples.

### Example 1: A Kanban board that does the work

Picture a Kanban board sitting on top of managed agents. You drag a ticket into the "in progress" column, and that fires off a **session** automatically. Say the ticket reads "optimize website performance." Here's what happens:

1. Your back end creates a session.
2. The session points to an **environment** you configured with Lighthouse and Puppeteer pre-installed.
3. Your GitHub repo gets mounted into the container.

Now Claude has the codebase, the tools, and a **rubric** that defines what done looks like:

- Lighthouse score above 90
- No render-blocking resources
- All images lazy loaded

Claude runs the audit, then starts compressing images, inlining CSS, and deferring scripts. Every tool call streams back to the board in real time through the **event stream** , so you can watch the work as it happens.

Then the rubric kicks in. A separate **grader** , running in its own context window, evaluates the output against your criteria. Claude reads that feedback, goes back in, fixes what it missed, and resubmits. In the demo, that loop takes the Lighthouse score up to 96.

One more thing: you can drag a second ticket over while the first is still running. Two sessions, two containers, two separate tasks running in parallel.

![A Kanban development board with two tickets in the In Progress column, each running its own agent session and streaming tool call events](images/f2c489c96e8b.png)

### Example 2: A recurring research agent with memory

Here's a different shape of agent: one whose job is to track prices and plan changes across every SaaS tool your company pays for, with a report ready before stand-up.

![The Pricing Research app with a Run Weekly Report button, an empty agent activity feed, a memory panel, and a deliverables list with an Excel report and executive summary](images/682c8b1726cb.png)

On each run, the agent:

- Searches the web for current pricing pages, checks for plan tier changes, and flags new features that might affect your contracts
- Runs a cost analysis in Python inside the sandbox
- Uses an Excel spreadsheet skill and writes an executive summary
- Posts a link to Slack and creates a review task in Asana, both through **MCP servers**

The agent also reads from and writes to a **memory store** . Before it starts, it checks what it found last week. After it finishes, it stores what changed. So next Monday's report can say "compute costs are 15% lower since last week" instead of listing the same static pricing data every time.

![The memory panel listing last week's findings, including vendor pricing changes and a total monthly spend estimate the agent stored for its next run](images/86b9b49f11ba.png)

### Example 3: Incident response with multiple agents

Now imagine an alert fires from your monitoring stack. Your back end receives the alert payload and sends it into a new session as a user message. If an agent needs more from your monitoring stack, it calls a **custom tool** : your back end runs it and returns the result to the same session. This session uses **multi-agent coordination** :

- A **coordinator agent** receives the alert and delegates to three specialists.
- Each specialist runs in its own context window on the same shared file system.
- The specialists report back, and the coordinator synthesizes their findings into a single incident summary.

![An incident response dashboard for an API latency spike alert, with Diagnostics, Log Analysis, and Communications specialist panels pending while a Past Incidents panel searches memory for patterns](images/3b13fbf85dfd.png)

Before the summary goes to Slack, the **permission policy** fires. You see the draft on screen, approve it, and the message goes out. Sensitive actions wait for a human.

Memory ties all of this together. The coordinator checks past incidents in the memory store and flags a pattern: "this looks like the DNS resolution issue from two weeks ago that was caused by a misconfigured TTL." The next time a similar alert fires, the agent starts with that context instead of diagnosing from scratch.

### The building blocks

Across these examples, managed agents gives developers the tools to deliver a fully managed, stateful agent experience built on:

- **Agents** — definitions with specific tools, personas, and capabilities
- **Sessions** — individual runs you fire off from your own application
- **Environments** — sandboxes with the right packages and network controls
- **Tools** — including custom tools on your back end
- **MCP** — connections to services like Slack and Asana
- **Memory** — a store the agent reads before starting and writes to when done
- **Outcomes** — rubrics and graders that define and check what done looks like
- **Multi-agent coordination** — coordinators delegating to specialists

### Recap

- **Claude Managed Agents** is a suite of APIs for building and deploying agents at scale, hosted on Anthropic's infrastructure.
- It runs the familiar agent loop — reason, call a tool, read the result, repeat — inside an isolated container with file system access, bash execution, and web search.
- Sessions run in environments you configure, work in parallel, and stream tool calls back to your app in real time.
- Rubrics and separate graders let you define success criteria; Claude iterates until it meets them.
- Memory, MCP servers, custom tools, permission policies, and multi-agent coordination round out the stateful agent experience.
- You define what done looks like. Claude works until it gets there.
