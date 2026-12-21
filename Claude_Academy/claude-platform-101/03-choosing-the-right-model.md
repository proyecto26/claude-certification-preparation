# Choosing the right model

> Source: https://academy.claude.com/courses/claude-platform-101/choosing-the-right-model · 5 min

### Video: Choosing the right model

<!-- visual at 00:00 skipped: title card "Choosing the right model" -->

You're shipping an app with Claude.

<!-- diagram from video at 00:04 -->
*(on screen at 00:04: browser tab "Meridian Ops", `http://localhost:3001/documents`; sidebar "Meridian Ops — Technical Operations" with Meetings, Documents, Projects, Settings and the user "Raj Patel, Project Manager"; page "Documents"; the "..." at the end of each preview is on screen)*

```text
Documents                                                        [ Process queue (8) ]
Invoices, permits, change orders, RFPs, and client updates awaiting classification.

Needs classification (8)

invoice_acme_ac-2024-10318.txt
ACME Materials & Supply 1421 Industrial Blvd, Harbor City Invoice #AC-2024-10318 Date: March 14, 2024 Bill to: Meridian Engineering Group — Project MER-2024-0847 (Riverside Bridge) PO: MER-0847-MAT-07 Line items: - 120 CY ready-mix concr...
Pending

invoice_hatch_hgs-2403-112.txt
Hatch Geotechnical Services Invoice #HGS-2403-112 Date: March 18, 2024 Project: MER-2024-0847 Riverside Bridge — geotechnical peer review PO: MER-0847-GEO-02 Services rendered, March 2024: - Senior engineer review hours (42 hrs @ $225) —...
Pending

permit_HPW-2024-0847-B.txt
City of Harbor — Department of Public Works Construction Permit #HPW-2024-0847-B Issued to: Meridian Engineering Group (agent) on behalf of Harbor County Transportation Authority Project: Riverside Bridge Replacement (MER-2024-0847) Permit...
Pending

permit_HPW-2024-0912-G.txt
City of Harbor — Department of Public Works Grading & Excavation Permit #HPW-2024-0912-G Issued to: Meridian Engineering Group (agent) Project: Harbor Crossing Tunnel — staging area grading (MER-2024-0912) Scope: Rough grading of 2.3 acres...
Pending

change_order_03_mer_2024_0847.txt
CHANGE ORDER #03 Project: MER-2024-0847 — Riverside Bridge Replacement Prime contract: Meridian Engineering Group / Harbor County Transportation Authority Subject: Revised west abutment earth pressure design — friction angle reduction Back...
Pending

rfp_HCTA-2024-0847-ENG.txt
REQUEST FOR PROPOSAL Harbor County Transportation Authority RFP #HCTA-2024-0847-ENG Project: Riverside Bridge Replacement Engineering & Construction Support Services Harbor County Transportation Authority (HCTA) invites qualified engineeri...
Pending

client_update_0847_week_of_mar_11.txt
DRAFT — Weekly Client Update — Project MER-2024-0847 Riverside Bridge — Week of March 11 Author: R. Patel (PM) Construction activities on hold pending receipt of revised architectural set (rev E). Site work progressing on access road gradi...
Pending

client_update_0912_mar_1_14.txt
DRAFT — Biweekly Client Update — Project MER-2024-0912 Harbor Crossing — March 1–14 Author: R. Patel (PM) Design progress is tracking to schedule. 30% design deliverable submitted to HCTA March 8 on time. Stakeholder review meeting held Ma...
Pending
```

Which model do you pick though?

<!-- diagram from video at 00:06 -->
*(on screen at 00:06: Claude Console Workbench, zoomed in on the "Model" panel with its model picker open; the "..." after each description is on screen; behind it the cut-off "Welcome to Workbench" tips)*

```text
Model
claude-opus-4-7  latest
Search models...
claude-opus-4-7  latest  Powerful, large ...   ✓
claude-sonnet-4-6  latest  Smart, efficient ...
claude-haiku-4-5-20251001  latest  Fast...
claude-opus-4-6
claude-opus-4-5-20251101
claude-sonnet-4-5-20250929
claude-opus-4-1-20250805
claude-opus-4-20250514
claude-sonnet-4-20250514
```

If you just default to the smartest one, your API bill will surprise you.

<!-- diagram from video at 00:07–00:13 -->
*(on screen at 00:07–00:13: editor `route.ts` (app › api › documents › process-queue), first `draftRfpResponse`, then `classify`)*

```ts
async function draftRfpResponse(content: string): Promise<string> {
  const msg = await anthropic.messages.create({
    model: "claude-opus-4-7",
    max_tokens: 8192,
    messages: [
      {
        role: "user",
        content: `Draft a technical proposal response for the following RFP:\n\n${content}`,
      },
    ],
  });
  return (msg.content[0] as { type: "text"; text: string }).text;
```

```ts
  return Response.json({ processed: unprocessed.length });
}

async function classify(content: string): Promise<string> {
  const msg = await anthropic.messages.create({
    model: "claude-haiku-4-5",
    max_tokens: 20,
    messages: [
      {
        role: "user",
        content: `Classify this document as one of: invoice, permit, change_order, rfp, client_update.
      },
    ],
  });
  const text = msg.content.find((b) => b.type === "text");
  return text ? (text as { type: "text"; text: string }).text.trim().toLowerCase() : "unknown";
}
```

Pick the cheapest and the output might not hold up.

<!-- diagram from video at 00:15 -->
*(on screen at 00:15: Claude Console (sidebar: Default; Build: Workbench, Files, Skills, Batches; Managed Agents; Analytics; Claude Code; Manage; Documentation; Credits $20.02), Workbench prompt while the response is still streaming; the workbench URL is left out)*

```text
Riverside Bridge Seismic Retrofit and Deck Replacement
Last saved Apr 24, 11:38 AM • Save changes
[ Prompt ]  Evaluate                              [ Get Code ]  [ Stop generating ]
claude-haiku-4-5-20251001   { }   Examples        Templatize

System Prompt
You are reviewing an incoming document for Meridian Ops, a civil engineering firm. Draft a one-paragraph technical proposal response. Call out scope, one key risk, and the applicable building code.

User
Document:

City of Meridian RFP MER-2024-0847 - Structural rehabilitation of the Riverside Bridge Deck replacement and seismic retrofit of Pier 3. Must comply with IBC 2021 Chapter 17. Phase traffic control required during construction

Pre-fill response   Add message pair

Response                                           [ Preview ]  API
Technical Proposal Response
**Meridian Ops proposes a comprehensive structural rehabilitation program for Riverside Bridge addressing full deck replacement and seismic retrofit of Pier 3, with project scope including demolition and removal of existing deck components, installation of seismic dampers and reinforced concrete pile encasement for Pier 3, new composite deck installation with integrated drainage systems, and implementation of phased traffic control me
```

Each model has different trade-offs. Picking the right one affects both quality and cost.

#### The model tiers

<!-- visual at 00:20 skipped: section card "The current lineup" -->

Currently, Anthropic offers three model tiers.

<!-- diagram from video at 00:21 -->
*(on screen at 00:21: all three cards at full colour)*

```mermaid
flowchart LR
  H["Claude Haiku<br/>Less intelligent • Fastest • Lowest Cost<br/>Classification<br/>Extraction<br/>Routing"]
  S["Claude Sonnet<br/>Capable • Fast<br/>Suitable for most production work"]
  O["Claude Opus<br/>Most intelligent • Slowest • Highest Cost<br/>Deep reasoning<br/>Complex analysis<br/>Multi-step coding<br/>Nuanced Writing"]
```

Claude Opus, which is the most intelligent, but slowest, as well as the highest cost.

<!-- diagram from video at 00:23, 00:28 -->
*(on screen at 00:23–00:33: "Claude Opus" highlighted, the others faded)*

```mermaid
flowchart LR
  H["Claude Haiku<br/>Less intelligent • Fastest • Lowest Cost<br/>Classification<br/>Extraction<br/>Routing"]
  S["Claude Sonnet<br/>Capable • Fast<br/>Suitable for most production work"]
  O["Claude Opus<br/>Most intelligent • Slowest • Highest Cost<br/>Deep reasoning<br/>Complex analysis<br/>Multi-step coding<br/>Nuanced Writing"]
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class H,S faded
```

Use it for deep reasoning, complex analysis, multi-step coding, and nuanced writing.

<!-- diagram from video at 00:34 -->
*(on screen at 00:34: all three cards highlighted)*

```mermaid
flowchart LR
  H["Claude Haiku<br/>Less intelligent • Fastest • Lowest Cost<br/>Classification<br/>Extraction<br/>Routing"]
  S["Claude Sonnet<br/>Capable • Fast<br/>Suitable for most production work"]
  O["Claude Opus<br/>Most intelligent • Slowest • Highest Cost<br/>Deep reasoning<br/>Complex analysis<br/>Multi-step coding<br/>Nuanced Writing"]
```

Claude Haiku is the fastest and cheapest, but less intelligent.

<!-- diagram from video at 00:36 -->
*(on screen at 00:36–00:46: "Claude Haiku" highlighted, the others faded)*

```mermaid
flowchart LR
  H["Claude Haiku<br/>Less intelligent • Fastest • Lowest Cost<br/>Classification<br/>Extraction<br/>Routing"]
  S["Claude Sonnet<br/>Capable • Fast<br/>Suitable for most production work"]
  O["Claude Opus<br/>Most intelligent • Slowest • Highest Cost<br/>Deep reasoning<br/>Complex analysis<br/>Multi-step coding<br/>Nuanced Writing"]
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class S,O faded
```

Use it for high-volume, low-complexity work like classification, extraction, and routing. And then, in between, we have Claude Sonnet, which is the fast and capable enough for most production work.

<!-- diagram from video at 00:48 -->
*(on screen at 00:48–00:50: "Claude Sonnet" highlighted, the others faded)*

```mermaid
flowchart LR
  H["Claude Haiku<br/>Less intelligent • Fastest • Lowest Cost<br/>Classification<br/>Extraction<br/>Routing"]
  S["Claude Sonnet<br/>Capable • Fast<br/>Suitable for most production work"]
  O["Claude Opus<br/>Most intelligent • Slowest • Highest Cost<br/>Deep reasoning<br/>Complex analysis<br/>Multi-step coding<br/>Nuanced Writing"]
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class H,O faded
```

The middle tier on cost.

#### Pick the right model with an eval

<!-- visual at 00:52 skipped: section card "Pick the right model with an eval" -->

But before you even write production code, let's just set up a simple evaluation.

<!-- diagram from video at 00:55 -->
*(on screen at 00:55: Claude Console home, `https://platform.claude.com/dashboard`; the author name after each date is left out)*

```text
Good morning, Lewis

[ Get started with agents ]  [ Generate a prompt ]  [ Get API Key ]

Untitled               Apr 24, 2026
Customer Support Draft Apr 17, 2026
Untitled               Mar 5, 2026
Untitled               Feb 1, 2026
Untitled               Jan 6, 2026
Untitled               May 23, 2025
Untitled               May 22, 2025
```

*(on screen: then the Workbench with the same Riverside Bridge prompt, run again; the response as far as it has streamed in the sampled frame)*

```text
Riverside Bridge Seismic Retrofit and Deck Replacement
Last saved Apr 24, 11:38 AM • Save changes
[ Prompt ]  Evaluate                              [ Get Code ]  [ Stop generating ]
claude-haiku-4-5-20251001   { }   Examples        Templatize

System Prompt
You are reviewing an incoming document for Meridian Ops, a civil engineering firm. Draft a one-paragraph technical proposal response. Call out scope, one key risk, and the applicable building code.

User
Document:

City of Meridian RFP MER-2024-0847 - Structural rehabilitation of the Riverside Bridge Deck replacement and seismic retrofit of Pier 3. Must comply with IBC 2021 Chapter 17. Phase traffic control required during construction

Pre-fill response   Add message pair

Response                                           [ Preview ]  API
Technical Proposal Response
Meridian Ops proposes a comprehensive structural rehabilitation program for Riverside Bridge addressing full deck replacement and seismic retrofit of Pier 3, with project scope including demolition and removal of existing deck components, installation of seismic dampers and reinforced concrete pile encasement for Pier 3, new composite deck installation with integrated drainage systems, and implementation of phased traffic control measures to maintain one-lane alternating traffic throughout construction operations. The primary risk identified is potential discovery of subsurface utilities and unforeseen foundation conditions during pier excavation, which we will mitigate through advance utility locating surveys and geotechnical investigation; additional contingency will be allocated for adaptive foundation reinforcement strategies.
```

That's a set of example inputs that you run through each model and score against what good output means for your use case. 20 or 30 representative examples from your actual workload is enough to start. So, let's run them through Haiku first.

<!-- diagram from video at 01:13 -->
*(on screen at 01:13: the Workbench "Model" settings panel next to the same prompt)*

```text
Model
claude-haiku-4-5-20251001  latest
Temperature                 1
Max tokens              20000
Thinking      [ Disabled ]  Enabled
View all API options
```

If the quality holds, well, you're done. You just saved a lot of money. And if it doesn't, well, it might be time to step up to Sonnet. Only reach for Opus when the task needs it.

<!-- visual at 01:27 skipped: section card "Demo" -->

But let's see the difference between the tiers, not just talk about it. So, I'm going to send the same prompt through all three and watch the latency and token counts. So, two things are going on here. The loop swaps the model field on each request.

Same prompt, same max tokens, only the model changes.

<!-- diagram from video at 01:42 -->
*(on screen at 01:42: `lesson-03-models.ts`, lines 7–23, zoomed in)*

```ts
const prompt = "Explain prompt caching in two sentences.";

for (const model of MODELS) {
  const start = Date.now();
  const res = await client.messages.create({
    model,
    max_tokens: 256,
    messages: [{ role: "user", content: prompt }],
  });
  const ms = Date.now() - start;

  const text = res.content
    .filter((b) => b.type === "text")
    .map((b) => (b as { text: string }).text)
    .join("");
```

And response.usage gives you the input and output tokens straight back from the API, which is what your bill is calculated on. So, let's run it. You'll see three models and three sets of numbers.

Opus comes back first and takes the longest and reads the most polished.

<!-- diagram from video at 01:57 -->
*(on screen at 01:57–02:27: terminal; the three results appear one after another, wrapped as on screen; when Haiku comes in, the other two are dimmed)*

```text
❯ npx tsx src/lesson-03-models.ts

[claude-opus-4-7]  2511ms  in=25 out=105
Prompt caching is a technique where frequently reused portions of a prompt (like system ins
tructions, context, or documents) are stored by the model provider so they don't need to be
 reprocessed on each request. This reduces latency and costs for repeated queries that shar
e common prefixes, since the cached content is retrieved rather than recomputed.

[claude-sonnet-4-6]  1764ms  in=16 out=55
Prompt caching saves the processed state of a prompt's tokens (like system instructions or
long context) so they don't need to be recomputed on repeated calls. This reduces latency a
nd cost when the same prefix is reused across multiple requests.

[claude-haiku-4-5]  1070ms  in=16 out=53
Prompt caching stores frequently used parts of prompts (like system instructions or long co
ntext) so they can be reused across multiple API calls without reprocessing. This reduces l
atency and costs by avoiding redundant computation on identical input segments.
~/cdpcourse/projects/apps/lessons-simple                                7s  11:32:52 AM
❯
```

But for a two-sentence definition, that polish is wasted. Sonnet comes after and the writing is tightened up a little bit. And then Haiku comes last, often in under a second, with a very competent two-sentence answer.

It's honestly perfect for this type of scenario. And that's the whole point. The rate model is the cheapest one whose output you'd actually ship. For a definition, Haiku is plenty.

For drafting a regulatory response, you'd be running the same comparison and probably ending up on Opus. The eval is the same shape every single time.

And so, in a real app, you'd route different kinds of work to different models inside the same endpoint.

<!-- diagram from video at 02:30 -->
*(on screen at 02:30–03:02: browser tab "Meridian Engineering Ops", `http://localhost:3001/documents`, the "Inbox" page (same sidebar as the other Meridian Engineering Ops pages); the "..." at the end of each preview is on screen; the last preview is cut off by the window)*

```text
Incoming documents are auto-classified and routed for the right downstream draft. Process individually or run the queue.

• 4 unprocessed · Last sync: just now

harbor-crossing-week16-update.txt                                   • Pending
Received 2026-04-29 09:14
Weekly update — Harbor Crossing — week 16 Pier 3 caisson rework on schedule. Pour planned for May 22. Geotech bores received from Avoca Lab yesterday. No surprises in stratigraphy. Wind-load analysis revised to 145 mph 3-sec gust per client. Lateral system holds with two added shear walls at the abutments....
[ Process ]

rfp-greenline-transit.txt                                           • Pending
Received 2026-04-29 11:02
Request for Proposal — Greenline Transit Authority — Civil + Structural design services for the Northgate intermodal facility. Scope: 12,000 sf transit center, 4-platform light rail interface, parking structure (220 stalls). Site: 3.1 acres on filled ground over former rail yard. Phase II ESA pending. Constraints: must achieve...
[ Process ]

monthly-status-bayside-towers.txt                                   • Pending
Received 2026-04-29 14:31
Bayside Towers monthly status (April). Foundations complete on tower B. Tower C excavation 60%. Tilt-up panels for podium scheduled for May 11. Outstanding RFI: 4 open, 2 over 5 days old. Cost: tracking 2.1% under contingency. Owner request: add bike storage to podium L1. Awaiting structural impact analysis.
[ Process ]

rfp-portsmouth-pier-replacement.txt                                 • Pending
Received 2026-04-29 16:45
RFP — Portsmouth Marine District — pier replacement project. Existing 1962 pier is structurally deficient. Replace with 380 ft x 60 ft concrete pier on driven steel piles. Marine borings indicate dense glacial till at -45 ft MLW. Tidal range 9 ft. Designed for hurricane storm surge per ASCE 7-22. Sustainability: precast concret...
```

*(on screen: "Process" is clicked on the first document; its button becomes "Reprocess", a "Client update drafted" tag appears and the draft is shown below; then "Process" is clicked on rfp-greenline-transit.txt)*

```text
[ Reprocess ]  • Client update drafted

Client update drafted
**Harbor Crossing — Week 16 Update**

Structural remediation at Pier 3 remains on track, with the caisson repour scheduled for May 22. Geotechnical borings returned from Avoca Laboratory confirm no subsurface anomalies, clearing a key uncertainty ahead of upcoming foundation work at the adjacent piers.

The wind-load criteria have been revised to a 145 mph 3-second gust per your direction. Analysis confirms the lateral system accommodates this updated demand with the addition of two shear walls at the abutments; no other structural modifications are required.

The project currently sits 9 days behind the original baseline schedule. The precast yard has been directed to prioritize Pier 3 and 4 deliveries, which we expect will recover the majority of that gap in the coming weeks. There were no safety incidents this period.
```

So, in this operations dashboard, a document processing route classifies every incoming file with Haiku, but then drafts client updates with Sonnet, and only reaches for Opus on RFP responses.

One cue, three models, picked per task.

<!-- diagram from video at 02:52 -->
*(on screen at 02:52: the Workbench (prompt "Untitled", empty System Prompt "Define a role, tone or context (optional)" and User "Generate Prompt or enter instructions or prompt for Claude...") with the "Model" picker open; the "..." after each description is on screen)*

```text
Model
claude-opus-4-7  latest
Search models...
claude-opus-4-7  latest  Powerful, large ...   ✓
claude-sonnet-4-6  latest  Smart, efficient ...
claude-haiku-4-5-20251001  latest  Fast...
claude-opus-4-6
claude-opus-4-5-20251101
claude-sonnet-4-5-20250929
claude-opus-4-1-20250805
claude-opus-4-20250514
claude-sonnet-4-20250514
```

When it comes to choosing the right model for the job, choose Opus for hard problems, Sonnet for daily work, and Haiku for volume.

<!-- diagram from video at 02:53 -->
*(on screen at 02:53: "Claude Opus" highlighted, the others faded)*

```mermaid
flowchart LR
  H["Claude Haiku<br/>Less intelligent • Fastest • Lowest Cost<br/>Classification<br/>Extraction<br/>Routing"]
  S["Claude Sonnet<br/>Capable • Fast<br/>Suitable for most production work"]
  O["Claude Opus<br/>Most intelligent • Slowest • Highest Cost<br/>Deep reasoning<br/>Complex analysis<br/>Multi-step coding<br/>Nuanced Writing"]
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class H,S faded
```

<!-- diagram from video at 02:54 -->
*(on screen at 02:54–02:55: "Claude Sonnet" highlighted, the others faded)*

```mermaid
flowchart LR
  H["Claude Haiku<br/>Less intelligent • Fastest • Lowest Cost<br/>Classification<br/>Extraction<br/>Routing"]
  S["Claude Sonnet<br/>Capable • Fast<br/>Suitable for most production work"]
  O["Claude Opus<br/>Most intelligent • Slowest • Highest Cost<br/>Deep reasoning<br/>Complex analysis<br/>Multi-step coding<br/>Nuanced Writing"]
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class H,O faded
```

<!-- diagram from video at 02:56 -->
*(on screen at 02:56: "Claude Haiku" highlighted, the others faded)*

```mermaid
flowchart LR
  H["Claude Haiku<br/>Less intelligent • Fastest • Lowest Cost<br/>Classification<br/>Extraction<br/>Routing"]
  S["Claude Sonnet<br/>Capable • Fast<br/>Suitable for most production work"]
  O["Claude Opus<br/>Most intelligent • Slowest • Highest Cost<br/>Deep reasoning<br/>Complex analysis<br/>Multi-step coding<br/>Nuanced Writing"]
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class S,O faded
```

Run an evaluation from Haiku upward, and you'll land on the cheapest model that still does the job.

<!-- visual at 03:06 skipped: end card "claude.com/courses" -->

### Lesson notes

### The model tiers

Anthropic currently offers four model tiers, and you choose between them with the `model` parameter in your API call. The [models overview](https://platform.claude.com/docs/en/models/overview) lists the current model and ID for each tier.

> **Update:** The video and terminal screenshot in this lesson were recorded with earlier models (Claude
> Opus 4.7 and Claude Sonnet 4.6), so your latency and token numbers will differ. The video
> also leaves out Claude Fable. Where the video and this page differ on which model to use,
> follow the page.

- **Claude Fable** is the tier above Opus, built for your toughest challenges. It comes at a higher cost than Opus, so reserve it for work where that extra capability is worth paying for.
- **Claude Opus** is the most capable of the three core model families, but also the slowest and highest cost of the three. Start with it for most coding, and use it for deep reasoning, complex analysis, and nuanced writing.
- **Claude Haiku** is the fastest and lowest cost, optimized for speed and cost efficiency rather than maximum intelligence. Use it for high-volume, low-complexity work like classification, extraction, and routing.
- **Claude Sonnet** offers a balanced combination of intelligence, speed, and cost that suits well-scoped tasks.

### Start with a simple evaluation

Before you write production code, set up a simple **evaluation** : a set of example inputs that you run through each model and score against what good output means for your use case. You don't need anything fancy — 20 or 30 representative examples from your actual workload is enough to start.

Opus is the starting point for most coding. For a task your app runs many times, find the lowest-cost model that's good enough by working your way up the tiers:

1. Run your examples through **Haiku** first. If the quality holds, you're done — and you just saved a lot of money.
2. If it doesn't, step up to **Sonnet** .
3. If Sonnet falls short, use **Opus**.

### Comparing the tiers side by side

Let's see the difference between the tiers, not just talk about it. We'll send the same prompt through all three models and watch the latency and token counts:

```typescript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();
const models = ["claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5"];
const prompt = "Define prompt caching in two sentences.";

for (const model of models) {
  const start = Date.now();
  const response = await client.messages.create({
    model,
    max_tokens: 1024,
    messages: [{ role: "user", content: prompt }],
  });
  const { input_tokens, output_tokens } = response.usage;
  console.log(`\n[${model}] ${Date.now() - start}ms in=${input_tokens} out=${output_tokens}`);
  for (const block of response.content) {
    if (block.type === "text") console.log(block.text);
  }
}
```

The model IDs in this sample were the latest in November 2026, so copy today's IDs from the [models overview](https://platform.claude.com/docs/en/models/overview) before you run it. Recent models think by default, and their thinking tokens count toward `max_tokens`, so set it high enough to leave room for both the thinking and the response text.

Two things are going on here:

- The loop swaps the `model` field on each request. Same prompt, same max tokens — only the model changes.
- `response.usage` gives you the input and output tokens straight back from the API, which is what your bill is calculated on.

Save the script as `compare.mts` in your project folder from "Your first API call." That folder already has the SDK and your `.env.local` file. Run the script with Node.js 24 or later:

`node --env-file=.env.local compare.mts`

![Terminal output from running the same prompt through Opus, Sonnet, and Haiku, showing each model's latency and input/output token counts](images/f2fcad36116d.png)

Run it and you'll see three models and three sets of numbers. **Opus** usually takes the longest and reads the most polished — but for a two-sentence definition, that polish is wasted. **Sonnet** tightens the writing up a little. And **Haiku** comes back, often in under a second, with a very competent two-sentence answer. It's honestly perfect for this kind of scenario.

And that's the whole point: **the right model is the cheapest one whose output you'd actually ship.** For a definition, Haiku is plenty. For drafting a regulatory response, you'd run the same comparison and probably end up on Opus. The eval is the same shape every single time.

### Routing different work to different models

In a real app, you'd route different kinds of work to different models inside the same endpoint. Take an operations dashboard with a document processing route:

- Every incoming file gets **classified with Haiku** .
- Client updates get **drafted with Sonnet** .
- Only RFP responses **reach for Opus** .

One queue, three models, picked per task.

### Recap

- Anthropic offers four model tiers: **Fable** for the highest available capability, **Opus** for most coding and other complex work, **Sonnet** for well-scoped tasks, and **Haiku** for volume.
- Set up a simple evaluation — 20 or 30 representative examples from your real workload — before writing production code.
- To keep costs down, run the eval from Haiku upward and stop at the cheapest model whose output you'd ship.
- `response.usage` reports input and output tokens, which is what your bill is based on.
- In production, route different tasks to different models inside the same endpoint instead of picking one model for everything.
