# Your first API call

> Source: https://academy.claude.com/courses/claude-platform-101/your-first-api-call · 5 min

### Video: Your first API call

<!-- visual at 00:00 skipped: title card "Your first API call" -->

Saying hi to Claude might warm your heart, but it's not really useful.

<!-- diagram from video at 00:02 -->
*(on screen at 00:02: opening preview: Console "Create API key" dialog, then the "Save your API key" dialog; the key itself is left out)*

```text
Create API key
Create in Workspace:
Default
Name your key:
ops-dashboard
[ Add ]  [ Cancel ]
```

```text
Save your API key
Keep a record of the key below. You won't be able to view it again.
[ Copy key ]
[ Close ]
```

<!-- visual at 00:06 skipped: live product UI whose full text is already reproduced (opening preview of the `.env.local` editor, reproduced at 00:23 below) -->

So let's send it a real document and get Structured Insight back in just under 20 lines of code.

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: opening preview: Meridian meeting page, the "AI summary" card of a meeting dated "Mar 26, 2024" tagged "Needs summary"; the button is pressed and reads "Summarizing...")*

```text
AI summary

No summary yet
The transcript has been uploaded but a summary hasn't been generated. Extract action items and insights now.
[ Summarizing... ]
```

*(on screen, a moment later: the card fills with the summary and the page scrolls down)*

```text
AI summary

MEETING SUMMARY — MER-2024-0847 RIVERSIDE BRIDGE
Weekly Standup

KEY INSIGHTS
• Earth pressure calculations are blocked pending two inputs: revised phi values from Collier and a concrete spec decision for the west wingwall.
• Permits HPW-0847-B and HPW-0912-G are both signed — no permit blockers at this time.
• Scupper spacing resolution is pending with a subcontractor; no owner assigned yet beyond Omar's intent to follow up.

ACTION ITEMS
#  Owner  Task                                               Due
1  Omar   Complete revised load combinations                 Wednesday
2  Omar   Deliver west wingwall concrete spec                Friday (48 hrs post-Wednesday)
3  Priya  Assemble change order language                     Thursday
4  Omar   Chase subcontractor on bridge deck scupper spacing  Add to board / ASAP

FLAGGED RISKS
• Dependency Chain Risk — Priya's earth pressure calcs depend on Omar's load combos and the concrete spec. Any slip on Omar's Wednesday delivery cascades directly into Priya's Thursday deadline.
```

#### Setup

<!-- visual at 00:13 skipped: section card "Getting set up" -->

First, let's grab an API key from platform.claud.com. You'll have to purchase some credits beforehand.

<!-- diagram from video at 00:16 -->
*(on screen at 00:16: Claude Console, `https://platform.claude.com/settings/keys`, page "API keys" ("API keys are owned by workspaces and remain active even after the creator is removed"; columns Key, Workspace, Created by, Created at, Last used at, Cost; button "+ Create key"; the listed keys and the account e-mail are left out), then the "Create API key" dialog with the name "ops-dashboard" being typed, then "Save your API key"; the key itself is left out)*

```text
Create API key
Create in Workspace:
Default
Name your key:
ops-dashboard
[ Add ]  [ Cancel ]
```

```text
Save your API key
Keep a record of the key below. You won't be able to view it again.
[ Copy key ]
[ Close ]
```

Take the API key and store it in a .emv.local file so that it stays out of your version control.

<!-- diagram from video at 00:23–00:29 -->
```bash
ANTHROPIC_API_KEY=sk-ant-api03-your-key-here
DATABASE_URL="file:./meridian.db"
```

Next, we install the SDK. npm install at anthropic-ai.sdk Now, every API call goes through the messages.create function.

<!-- diagram from video at 00:37 -->
*(on screen at 00:37: terminal, window title ".../projects/apps/module-1-ops-dashboard")*

```text
❯ npm install @anthropic-ai/sdk

up to date, audited 154 packages in 672ms

31 packages are looking for funding
  run `npm fund` for details

1 high severity vulnerability

To address all issues (including breaking changes), run:
  npm audit fix --force

Run `npm audit` for details.
~/cdpcourse/projects/apps/module-1-ops-dashboard
❯
```

<!-- visual at 00:38 skipped: section card "Anatomy of a request" -->

You specify three things.

<!-- diagram from video at 00:40 -->
*(on screen at 00:40: slide with the minimal call, all lines)*

```ts
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const message = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages: [{ role: "user", content: "Hello, Claude" }],
});
```

<!-- diagram from video at 00:42 -->
*(on screen at 00:42: `const message = await client.messages.create({` highlighted, the rest dimmed)*

A model.

<!-- diagram from video at 00:46 -->
*(on screen at 00:46: `model: "claude-sonnet-4-6",` highlighted, the rest dimmed)*

A max tokens limit.

<!-- diagram from video at 00:48 -->
*(on screen at 00:48: `max_tokens: 1024,` highlighted, the rest dimmed)*

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: all lines)*

And a list of messages, which are objects that contain either user or assistant roles.

<!-- diagram from video at 00:52 -->
*(on screen at 00:52: `messages: [{ role: "user", content: "Hello, Claude" }],` highlighted, the rest dimmed)*

Structured similarly to how you would have a conversation with Claude elsewhere.

<!-- diagram from video at 00:55–00:58 -->
```ts
const message = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages: [
    { role: "user", content: "Hey Claude, I'm planning a trip to Japa
    { role: "assistant", content: "Exciting! How long are you going fo
    { role: "user", content: "Two weeks. Mostly Tokyo and Kyoto." },
    { role: "assistant", content: "Great mix. Are you more into food,
    { role: "user", content: "Definitely food. What should I prioriti
  ],
});
```

*(editor: the five message lines are cut off at the right edge of the screen; the code above is the visible text)*

#### Reviewing buggy code

<!-- visual at 01:00 skipped: section card "Demo" -->

Let's give Claude something a little bit more interesting than hello. I want to point it at some buggy code and ask for a review. So, here's the whole thing. One file.

<!-- diagram from video at 01:02 -->
*(on screen at 01:02: editor `lesson-02-first-call.ts` with the `client.messages.create(` call folded, then unfolded)*

About 20 lines of code. So, two things to notice here. First, the system is where I shape the persona.

<!-- diagram from video at 01:14 -->
*(on screen at 01:14: the `system:` line highlighted)*

<!-- diagram from video at 01:16–01:31 -->
```ts
const client = new Anthropic();

const message = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  system: "You are a terse senior code reviewer. Reply in one short paragraph.",
  messages: [
    {
      role: "user",
      content: "Review this: function add(a, b) {\n  return a - b;\n}",
    },
  ],
});

for (const block of message.content) {
  if (block.type === "text") console.log(block.text);
}
```

I want a terse senior reviewer.

Not a chatty one, so I just say that. And second, the message.content is an array of blocks, not a string.

<!-- diagram from video at 01:22 -->
*(on screen at 01:22: the `messages` array highlighted)*

So, for a basic text reply, there's usually just one block of type text. But Claude can return multiple blocks.

Text, tool calls, thinking. So, we always loop and check the type.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: the `for (const block of message.content)` loop highlighted)*

So, let's run it. And Claude spots that add is subtracting and tells you in one paragraph.

That's it. That's the whole API call.

<!-- diagram from video at 01:45 -->
```text
❯ npx tsx src/lesson-02-first-call.ts
Bug: the function is named `add` but uses subtraction (`a - b`). Change `return a - b` to `
return a + b`.
```

#### From script to product

And so, in a real product, the same messages.create shape is the engine behind something like a summarize endpoint. Pull a meeting transcript out of the database.

<!-- diagram from video at 01:50 -->
*(on screen at 01:50: browser tab "Meridian Engineering Ops", `http://localhost:3001/meetings`; sidebar and "Meetings" page)*

```text
Meridian
Engineering Ops

WORKSPACE
Dashboard
Meetings  2
Inbox  4
ENGINEERING
Compliance  2
Proposals
Daily reports
Tasks
OPERATIONS
Procurement
Fileshare

Lena Park
Project Manager
```

```text
Meetings
Project review meetings across active engagements. Generate AI summaries with action items, decisions, and risks.

Harbor Crossing — Monthly project review  • Recorded
Apr 21, 2026
LENA: Alright we are recordin. So Q2 update for harbor crossing. Riya start with structural. RIYA: Yeah so the new wind-load spec from devon's team came in and it's actually higher then what we were designing for. We wer...
[ Generate summary ]  > Show transcript

Riverside Pavilion — Stakeholder kickoff  • Recorded
Apr 18, 2026
LENA: Welcome everyone, this is the kickoff for the riverside pavilion. Sasha walk us through the design intent. SASHA: Sure. The pavilion sits in the floodplain so the entire structure is on stilts, base elevation +14 f...
[ Generate summary ]  > Show transcript
```

Hand it to Claude with a system prompt that says extract insights and risks and save the result back on the row. Return it to the UI.

<!-- diagram from video at 02:00 -->
*(on screen at 02:00: the same "Meetings" page after "Generate summary" is clicked on the first meeting; its button now reads "Regenerate summary" and a "Meeting summary" panel appears below it, shown as raw Markdown)*

```text
Harbor Crossing — Monthly project review  • Recorded
Apr 21, 2026
LENA: Alright we are recordin. So Q2 update for harbor crossing. Riya start with structural. RIYA: Yeah so the new wind-load spec from devon's team came in and it's actually higher then what we were designing for. We wer...
[ Regenerate summary ]  > Show transcript

Meeting summary
## Harbor Crossing – Monthly Project Review (2026-04-22)

---

### Key Insights

- Wind-load specification has been revised upward from 130 mph to 145 mph (3-second gust), exceeding the current design basis.
- The spec change triggers a mandatory redo of the lateral analysis and may require deepening caissons at Pier 3 and Pier 4 – scope and schedule impact not yet quantified.
- A ~3-week schedule slip is the minimum estimate if only lateral analysis is affected; foundation rework would extend this further.
- Updated geotech bore data from the harbor sediment study is overdue and is blocking foundation decisions.

---

### Action Items

- **Riya** – Re-run lateral analysis with 145 mph wind load | **Deadline: Friday 2026-04-25**
- **Marc** – Re-check Pier 3 and Pier 4 foundation depths against new spec | **Deadline: Friday 2026-04-25**
- **Devon** – Chase lab for overdue geotech bore data (harbor sediment study) | **Deadline: Today 2026-04-22**
- **Riya** – Notify precast team to place a hold on Pier 3 and Pier 4 deliverables | **No deadline stated**

---

### Risks

- **Schedule slip (3+ weeks):** Lateral analysis redo alone costs ~3 weeks; foundation rework compounds this with no ceiling yet established.
- **June pour at risk:** Precast yard requires a new order by **May 10** if foundations change – a hard deadline with little margin given analysis results are not due until April 25.
- **Geotech data dependency:** Overdue bore data is a critical-path blocker; further lab delays directly constrain Marc's foundation review and may compress decision time ahead of the May 10 cutoff.
```

Same call, but wrapped in a route handler.

<!-- diagram from video at 02:04 -->
*(on screen at 02:04: recap: Console "Create API key" dialog)*

```text
Create API key
Create in Workspace:
Default
Name your key:
ops-dashboard
[ Add ]  [ Cancel ]
```

Your first API call is a messages.create function with a model, token limit, and messages.

<!-- diagram from video at 02:06 -->
*(on screen at 02:06: slide with the minimal call, all lines)*

```ts
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const message = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages: [{ role: "user", content: "Hello, Claude" }],
});
```

<!-- diagram from video at 02:09 -->
*(on screen at 02:09: `model: "claude-sonnet-4-6",` highlighted, the rest dimmed)*

<!-- diagram from video at 02:10 -->
*(on screen at 02:10: `max_tokens: 1024,` highlighted, the rest dimmed)*

<!-- diagram from video at 02:11 -->
*(on screen at 02:11: `messages: [{ role: "user", content: "Hello, Claude" }],` highlighted, the rest dimmed)*

Add a system prompt to shape Claude's behavior.

<!-- diagram from video at 02:13 -->
```ts
export async function POST(
) {

  const meeting = await prisma.meeting.findUniqueOrThrow({…
  });

  const message = await anthropic.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 2048,
    system:
      "You are a senior project analyst at an engineering firm. Extract key insights, action items, and risks from meeting transcripts. Be concise.",
    messages: [
      {
        role: "user",
        content: `Here is our monthly review transcript:\n\n${meeting.transcript}\n\nProvide key insights, action items, and flagged risks.`,
      },
    ],
  });

  const summary = message.content
```

And from here, everything builds on this pattern.

<!-- diagram from video at 02:16 -->
*(on screen at 02:16: the opening Meridian "AI summary" card again: first with its "Summarize with Claude" button, then "Summarizing...", then the finished summary)*

```text
AI summary

No summary yet
The transcript has been uploaded but a summary hasn't been generated. Extract action items and insights now.
[ Summarize with Claude ]
```

```text
AI summary

No summary yet
The transcript has been uploaded but a summary hasn't been generated. Extract action items and insights now.
[ Summarizing... ]
```

```text
AI summary

MEETING SUMMARY — MER-2024-0847 RIVERSIDE BRIDGE
Weekly Standup

KEY INSIGHTS
• Earth pressure calculations are blocked pending two inputs: revised phi values from Collier and a concrete spec decision for the west wingwall.
• Permits HPW-0847-B and HPW-0912-G are both signed — no permit blockers at this time.
• Scupper spacing resolution is pending with a subcontractor; no owner assigned yet beyond Omar's intent to follow up.

ACTION ITEMS
#  Owner  Task                                               Due
1  Omar   Complete revised load combinations                 Wednesday
2  Omar   Deliver west wingwall concrete spec                Friday (48 hrs post-Wednesday)
3  Priya  Assemble change order language                     Thursday
4  Omar   Chase subcontractor on bridge deck scupper spacing  Add to board / ASAP
```

<!-- visual at 02:21 skipped: end card "claude.com/courses" -->

### Lesson notes

### Get set up

First, grab an **API key** from platform.claude.com. Before your first API call, check that you have credit on the [Billing page](https://platform.claude.com/spending/billing) in the Claude Console. If you have none, add credit there.

![The Claude Console dialog showing a newly created API key with a Copy key button and a warning that the key won't be viewable again](images/a2c759d789a3.png)

In your project folder, create a file named `.env.local` with one line: `ANTHROPIC_API_KEY=` followed by your key. Add the file to `.gitignore` so it stays out of version control. Hardcoding keys in source files is how they end up leaked on GitHub, so keep them in environment files instead.

Next, install the SDK:

`npm install @anthropic-ai/sdk`

### The anatomy of a request

Every API call goes through the **`messages.create`** function. You specify three things:

- A **model** — which Claude model handles the request
- A **max tokens limit** — a cap on how long the response can be
- A list of **messages** — objects with either `user` or `assistant` roles, structured similarly to how you'd have a conversation with Claude elsewhere

Here's what that looks like in its most basic form:

```typescript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const msg = await client.messages.create({
  model: "claude-sonnet-5",
  max_tokens: 2048,
  messages: [{
    role: "user",
    content: "Hello, Claude",
  }],
});
```

### A real example: reviewing buggy code

Let's give Claude something a little more interesting than "hello." We'll point it at some buggy code and ask for a review. Here's the whole thing — one file, about 20 lines of code:

```typescript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const buggyCode = `
function add(a, b) {
  return a - b;
}
`;

const response = await client.messages.create({
  model: "claude-sonnet-5",
  max_tokens: 2048,
  system: "You are a terse senior code reviewer. Give feedback in one paragraph.",
  messages: [
    { role: "user", content: `Review this code:\n${buggyCode}` },
  ],
});

for (const block of response.content) {
  if (block.type === "text") {
    console.log(block.text);
  }
}
```

Two things to notice here:

1. The **`system`** prompt is where you shape the persona. I want a terse senior reviewer, not a chatty one — so I just say that.
2. The **`message.content`** in the response is an **array of blocks** , not a string. For a basic text reply there's usually just one block of type `text`, but Claude can return multiple blocks — text, tool calls, thinking — so we always loop and check the type.

Save the code as `review.mts` and run it with Node.js 24 or later. The `--env-file` flag loads your key from `.env.local`, and the SDK reads it from the `ANTHROPIC_API_KEY` environment variable.

`node --env-file=.env.local review.mts`

Claude spots that `add` is subtracting and tells you in one paragraph. That's it. That's the whole API call.

![Terminal output from running the script: Claude responds that the function is named add but uses subtraction, and suggests changing return a - b to return a + b](images/dce7c9afcff7.png)

### From script to product

In a real product, this same `messages.create` shape is the engine behind something like a summarize endpoint. Pull a meeting transcript out of the database, hand it to Claude with a system prompt that says "extract insights and risks," save the result back on the row, and return it to the UI. It's the same call — just wrapped in a route handler.

![A meetings dashboard in a demo web app listing recorded project meetings, each with a transcript preview and a Generate summary button powered by the same API call](images/4d065f9ff24a.png)

### Recap

- Your first API call is a **`messages.create`** function with a **model** , a **token limit** , and **messages** .
- Store your API key in a `.env.local` file, and list that file in `.gitignore` to keep it out of version control.
- Add a **system prompt** to shape Claude's behavior.
- The response `content` is an array of blocks — loop and check each block's `type`.
- From here, everything builds on this pattern.
