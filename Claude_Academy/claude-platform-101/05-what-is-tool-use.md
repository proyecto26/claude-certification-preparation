# What is tool use?

> Source: https://academy.claude.com/courses/claude-platform-101/what-is-tool-use · 8 min

### Video: What is tool use?

<!-- visual at 00:00 skipped: title card "Tools" -->

We rely on a lot of different technologies from our existing workflows, whether that's project management softwares, databases, or files. And Claude can't just check these things itself. Instead, it relies on tools, which gives Claude access to external data and actions.

<!-- diagram from video at 00:09–00:16 -->
*(on screen at 00:09–00:16: editor `agent.ts — module-2-compliance-review`, scrolling through the tool definitions)*

```ts
import type {
  Tool,
  ToolUseBlock,
} from "@anthropic-ai/sdk/resources/messages";
import { lookupBuildingCode, searchBuildingCodes } from "@/lib/codebook";
import { prisma } from "@/lib/db";

export const tools: Tool[] = [
  {
    name: "lookup_building_code",
    description:
      "Look up a specific building code section by identifier. Use this whenever you reference a " +
      "code requirement in a finding so the citation is grounded in current code text. Returns " +
      "title, full text, and last_updated date. Throws if the code_id is unknown - prefer " +
      "search_building_codes if unsure.",
    input_schema: {
      type: "object",
      properties: {
        code_id: {
          type: "string",
          description:
            "The code section identifier, e.g. 'IBC-2021-1808.4' or 'ASCE-7-22-26.5'.",
        },
      },
      required: ["code_id"],
    },
  },
  {
    name: "search_building_codes",
    description:
      "Search the codebook by a free-text query. Returns up to 5 entries whose title or text " +
      "contains the query (case-insensitive). Use this when you're unsure of the exact code ID.",
    input_schema: {
      type: "object",
      properties: {
        query: {
          type: "string",
          description: "Free-text query, e.g. 'wind exposure category'.",
        },
      },
      required: ["query"],
    },
  },
  {
    name: "file_finding",
    description:
      "File a RiskFinding against this report. Call once per distinct issue you spot. Include " +
      "severity (low/medium/high) and the specific code citation you grounded the finding in.",
    input_schema: {
      type: "object",
      properties: {
        sectionReference: { type: "string" },
        description: { type: "string" },
        codeCitation: { type: "string" },
        severity: { type: "string", enum: ["low", "medium", "high"] },
```

<!-- visual at 00:17 skipped: title card "What is tool use?" -->

Simply put, a tool is a function you define and expose to Claude. You describe what it does, what inputs it takes, and Claude decides when to call it.

<!-- diagram from video at 00:31 -->
```ts
const tools = [
  {
    name: "lookup_building_code",
    description: "Look up a building code section by identifier. Returns title, text, and last_updated date.",
    input_schema: {
      type: "object",
      properties: {
        code_id: { type: "string", description: "e.g. 'IBC-2021-1808.4'" },
      },
      required: ["code_id"],
    },
  },
];
```

Claude doesn't execute the tool, your code does. And so the flow goes that Claude requests, your code executes, and then results goes back to Claude.

<!-- diagram from video at 00:35 -->
```mermaid
flowchart TD
  A["Claude requests"] --> B["Your code executes"]
  B --> C["Result goes back to Claude"]
```

#### How tools are defined

<!-- visual at 00:40 skipped: section card "Defining a tool" -->

Tools are JSON schemas with a name, a description, and an input schema. The description is the thing that Claude reads to decide whether to call the tool. If you put a vague description, well, that's a bad tool use. This is the number one reason that agents misfire or don't grab the tools that are available.

<!-- diagram from video at 00:46–01:04 -->
```ts
const tools: Anthropic.Tool[] = [
  {
    name: "get_weather",
    description: "Get current weather for a location.",
    input_schema: {
      type: "object",
      properties: {
        location: {
          type: "string",
          description: "City and country",
        },
      },
      required: ["location"],
    },
  },
];
```

So when we send the agent a report, here's what comes back on the first turn. Stop reason, tool use, is our signal.

<!-- diagram from video at 01:06–01:14 -->
*(on screen at 01:06: response slide, with parts progressively highlighted — first the `content` / `tool_use` block, then `stop_reason`)*

```js
{
  id: "msg_01abc...",
  type: "message",
  role: "assistant",
  model: "claude-opus-4-5",
  content: [
    {
      type: "tool_use",
      id: "toolu_01xyz...",
      name: "lookupBuildingCode",
      input: { section: "R301.2.1" }
    }
  ],
  stop_reason: "tool_use",
  stop_sequence: null,
  usage: { input_tokens: 412, output_tokens: 84 }
}
```

Our loop calls lookup building code with the parameter, fees the result back as a tool result, and Claude keeps going.

<!-- diagram from video at 01:16–01:24 -->
```js
{
  role: "user",
  content: [
    {
      type: "tool_result",
      tool_use_id: "toolu_01xyz...",
      content: "R301.2.1: Wind design. Buildings shall be..."
    }
  ]
}
```

And at this point, we can call the tools and return the results to Claude.

<!-- visual at 01:26 skipped: section card "Demo" -->

Here we have an agent loop, but we want to give it multiple tools and watch it pick which one to use in what order. So picture this scenario. I'm packing for a three-day trip to Denver and want both today's weather and the next few days forecast. The loop is identical to what we are used to seeing with agent loops.

<!-- diagram from video at 01:31–02:43 -->
*(on screen at 01:31–02:43: `src/lesson-05-tool-use.ts`)*

```ts
const tools: Anthropic.Tool[] = [
  {
    name: "get_weather",
    description: "Get the current weather for a city.",
    input_schema: {
      type: "object",
      properties: { city: { type: "string" } },
      required: ["city"],
    },
  },
  {
    name: "get_forecast",
    description: "Get a 3-day forecast for a city.",
    input_schema: {
      type: "object",
      properties: { city: { type: "string" } },
      required: ["city"],
    },
  },
];

const WEATHER: Record<string, { temp_f: number; conditions: string }> = {
  austin: { temp_f: 88, conditions: "sunny" },
  denver: { temp_f: 54, conditions: "snow flurries" },
};

const FORECAST: Record<string, { day: string; high: number; low: number }[]> = {
  austin: [
    { day: "Tue", high: 90, low: 71 },
    { day: "Wed", high: 86, low: 68 },
    { day: "Thu", high: 82, low: 65 },
  ],
  denver: [
    { day: "Tue", high: 48, low: 28 },
    { day: "Wed", high: 52, low: 30 },
    { day: "Thu", high: 60, low: 35 },
  ],
};

function runTool(name: string, input: Record<string, unknown>): unknown {
  const city = String(input.city ?? "").toLowerCase();
  switch (name) {
    case "get_weather":
      return WEATHER[city] ?? { error: `unknown city: ${input.city}` };
    case "get_forecast":
      return FORECAST[city] ?? { error: `unknown city: ${input.city}` };
    default:
      return { error: `unknown tool: ${name}` };
  }
}

const messages: Anthropic.MessageParam[] = [
  {
    role: "user",
    content:
      "I'm packing for a 3-day trip to Denver. Tell me today's weather and what to expect over the next few days.",
  },
];

while (true) {
  const res = await client.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 1024,
    tools,
    messages,
  });

  console.log(`\nstop_reason=${res.stop_reason}`);
  messages.push({ role: "assistant", content: res.content });

  if (res.stop_reason === "end_turn") {
    const text = res.content.find((b) => b.type === "text");
    if (text?.type === "text") console.log(`\nFINAL: ${text.text}`);
    break;
  }

  if (res.stop_reason === "tool_use") {
    const results: Anthropic.ToolResultBlockParam[] = [];
    for (const block of res.content) {
      if (block.type !== "tool_use") continue;
      const out = runTool(block.name, block.input as Record<string, unknown>);
      console.log(`  -> ${block.name}(${JSON.stringify(block.input)}) = ${JSON.stringify(out)}`);
      results.push({ type: "tool_result", tool_use_id: block.id, content: JSON.stringify(out) });
    }
    messages.push({ role: "user", content: results });
  }
}
```

But since we've declared two tools instead of one, I have a run tool function here that dispatches on the name with a switch statement. This block of code just basically tells where the code runs. And that's the whole pattern. If you want a third tool, just add it to the array, add a case to the switch, and then there you go.

So let's run this.

<!-- diagram from video at 02:16 -->
```text
FINAL: Here's a full weather breakdown for your Denver trip:

**Current Conditions:**
- (icon) **54°F** with **snow flurries**

**3-Day Forecast:**
| Day | High | Low |
|-----------|------|-----|
| Tuesday | 48°F | 28°F |
| Wednesday | 52°F | 30°F |
| Thursday | 60°F | 35°F |

**Packing Recommendations:**
- (icon) **Warm layers are a must!** Temperatures will be dipping into the upper 20s-low 30s at night, so pack a heavy jacket or coat.
- (icon) **Gloves, a hat, and a scarf** are highly recommended for the cold mornings and evenings.
- (icon) **Waterproof or snow-resistant boots** are a good idea given the current snow flurries.
- (icon) **By Thursday it warms up to 60°F**, so toss in a light layer or two for daytime comfort as well.
- (icon) Denver is known for its high-altitude sun, so **sunglasses and sunscreen** are always smart picks.

Overall, expect a cold and wintry start that gradually warms up — layering will be your bes
```

And you'll see that Claude calls the get weather and then get forecast, and sometimes in the same term, sometimes one after the other. Then it answers, pack layers, expect snow flurries today, warming through the week, whatever. Now watch how Claude chooses.

It reads the descriptions, mapped your prompts to today's weather and next few days, and picked the tool for each. That's why the descriptions of your tools really matter.

#### The tool runner

<!-- visual at 02:33 skipped: section card "Tool runner" -->

You've probably already spotted two red flags with what we just wrote. One, there's a lot of code for two simple lookups.

And two, in a real code base, you don't want to handwrite JSON schemas for every function that you have. It's like writing code twice. But that's where the tool runner comes in. It ships in the Claude SDK for TypeScript, Python, and Ruby.

The runner takes your actual functions, reads the types and docs to build the schema for you, and handles the entire tool use tool result loop internally. So your code now just shrinks down to describe the tool, send the prompt, and wait for the result. So here's the same two-tool weather demo wired through the tool runner.

<!-- diagram from video at 03:05 -->
*(on screen at 03:05: `lesson-05-tool-runner.ts`, excerpt)*

```ts
const get_weather = betaZodTool({
  name: "get_weather",
  description: "Get the current weather for a city.",
  inputSchema: z.object({ city: z.string() }),
  run: ({ city }) =>
    JSON.stringify(
      WEATHER[city.toLowerCase()] ?? { error: `unknown city: ${city}` },
    ),
});

const get_forecast = betaZodTool({
  name: "get_forecast",
  description: "Get a 3-day forecast for a city.",
  inputSchema: z.object({ city: z.string() }),
  run: ({ city }) =>
    JSON.stringify(
      FORECAST[city.toLowerCase()] ?? { error: `unknown city: ${city}` },
    ),
});

const runner = client.beta.messages.toolRunner({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  tools: [get_weather, get_forecast],
  messages: [
    {
      role: "user",
      content:
        "I'm packing for a 3-day trip to Denver. Tell me today's weather and what to expect over the next few days.",
```

We get the same scenario, but a fraction of the code.

So no while loop, no stop reason switch, no manual tool result push back into messages. The runner just handles all that for us. No JSON schemas, so we don't have to write things twice. The two functions are the same lookups we ran by hand a minute ago, just plain TypeScript.

And runner.untildone returns the final assistant message after all the tool ping pong has settled.

<!-- diagram from video at 03:35 -->
```ts
const finalMessage = await runner.runUntilDone();

for (const block of finalMessage.content) {
  if (block.type === "text") console.log(block.text);
}
```
 So let's run it. And when we look it up, we'll just get the same answer. Awesome.

#### Real tools wrap your existing code

So in real life, the tools wouldn't be hard-coded weather data. They'd wrap actual functions that you already have in your application.

<!-- diagram from video at 03:55, 04:10 -->
*(on screen at 03:55 / 04:10: "Meridian Compliance — Technical Portal" (sidebar Reports, Codebook, Findings, Settings; user "Raj Patel, Staff Engineer"), `http://localhost:3001/reports/3`, report "Main St Retaining Wall" before the review is run; the memo continues below the frame)*

```text
Reports > MER-2024-1003
Main St Retaining Wall
Pending   Updated Apr 22, 2026

Findings · 0     [ + Add finding ]  [ Run auto-review ]
ALL  HIGH  MEDIUM  LOW  AGENT  MANUAL
No findings yet. Run auto-review or add one manually.
```

```text
MAIN ST RETAINING WALL — STRUCTURAL CALCULATION MEMO
Project MER-2024-1003, prepared for City of Harbor Public Works
Meridian Engineering Group

1. Purpose

This memo documents the structural design for the Main Street retaining wall between stations
112+00 and 118+40. The wall is a cast-in-place cantilever wall with a maximum retained height of
12 ft. The wall supports the widened roadway shoulder and a 5-ft sidewalk; no vehicle barriers
are integrated into the wall itself.

2. Loads

Soil properties from the project geotechnical report dated 2024-02-05 are as follows: total unit
weight 115 pcf, effective friction angle 28 degrees, cohesion 0 psf, design lateral earth
pressure coefficient Ka = 0.36. A 250 psf surcharge is applied at the back of the wall to
account for pedestrian and maintenance vehicle loads on the sidewalk.

Wind and seismic loads on the wall itself are negligible given the aspect ratio; however, the
backfill shall be considered dynamic during the design seismic event per IBC 2021 §1808.6. A
Mononobe-Okabe pseudo-static increment has been applied to the earth pressure diagram.

3. Geometry and materials

Stem thickness: 16 in at base, tapering to 10 in at top. Heel width: 8 ft. Toe width: 2 ft.
Total footing width: 11 ft 8 in. Concrete strength 4,500 psi. Rebar ASTM A615 Grade 60, #6
vertical bars at 8 in on the retained face, #5 horizontal bars at 12 in. Development lengths
confirmed per ACI 318-25 §25.4.

4. Drainage

A 12-in aggregate drainage layer with a perforated 4-in collector pipe is provided along the
```

*(on screen: while the auto-review runs the panel reads "Findings · 0", then "Findings · 6" and the first card appears)*

```text
Findings · 6     [ + Add finding ]  [ Auto-reviewing... ]
ALL  HIGH  MEDIUM  LOW  AGENT  MANUAL
Agent reviewing sections and citing codes...

Memo Section 2 — Seismic / IBC-2021-1808.6                                        Agent
The memo references IBC 2021 §1808.6 for dynamic seismic earth pressure requirements and states that a Mononobe-Okabe pseudo-static increment has been applied. However, IBC-2021-1808.6 (as retrieved) governs seismic provisions for foundations in SDC C–F, requiring lateral forces to be resisted per §1605 load combinations. The memo does not document the project's Seismic Design Category, confirm that the applicable SDC-specific load combinations from §1605 have been applied to the wall's footing and stem, or verify that the M-O increment is properly combined with static earth pressure and factored loads per LRFD. Without SDC documentation, compliance with the seismic provisions cannot be confirmed.

IBC-2021-1808.6: "Foundations supporting structures assigned to Seismic Design Category C through F shall be designed to resist the lateral forces delivered by the superstructure." The memo invokes this section but does not state the project's SDC or confirm the required load combinations under §1605.
```

*(on screen: the panel is scrolled; the second card, whose title starts "Memo Section 3 / Flagged Item 1 — ACI 318-25 §25.5 (Lap" and is then cut off, is visible from the middle of its text, followed by its code excerpt)*

```text
splice lengths for the vertical #6 bars on the retained face. The memo itself flags that Class B splice lengths are required per ACI 318-25. Class B splices are mandated when more than 50% of the bars are spliced at the same location or when the area of reinforcement provided is less than twice that required by analysis. For a cantilever retaining wall stem under combined lateral earth pressure and seismic loading, the critical tension zone at the base of the stem is highly likely to trigger the Class B requirement. Class B lap splice lengths are 1.3× the basic development length (ℓd), materially longer than Class A (1.0× ℓd). Using Class A lengths where Class B is required would under-develop the vertical reinforcement at the most highly stressed location of the wall, risking a flexural failure at the stem base.

ACI 318-25 §25.5.2: Class B tension lap splices = 1.3ℓd; Class A = 1.0ℓd. Class B is required where As provided < 2× As required at the splice location or where more than 50% of bars are spliced in one location. Rebar schedule must be corrected before construction.
```

*(on screen: the code excerpt under the third card, "Memo Section 4 / Flagged Item 2", is cut off by the bottom of the window after its third line)*

```text
Project Specification Section 03300
(weep holes at 8-ft maximum spacing).
Memo Section 4 as-designed provides
```

*(on screen: the same scrolled view also shows the end of the memo on the left and the third card in full)*

```text
Excavation for the wall footing ranges from 4 to 6 ft below grade and does not trigger OSHA
1926.651 protective system requirements except where slope stability is a concern. Daily
inspections by a competent person are still required during construction.

6. Flagged items for compliance review

  - Section 3: confirm rebar lap splice lengths against ACI 318-25 Class B splice length table,
not Class A as shown on the rebar schedule.
  - Section 4: the 10-ft weep hole spacing exceeds the 8-ft maximum noted in the project
specification Section 03300; investigate whether the memo controls or the spec.
```

```text
Memo Section 4 / Flagged Item 2 — Project Specification Section 03300 vs. Memo Section 4      Agent
The weep holes are spaced at 10 ft on center, but Project Specification Section 03300 requires a maximum of 8 ft spacing. The memo acknowledges this conflict and defers resolution without determining which document governs. Per standard contract hierarchy, the project specifications are typically governing over calculation memos; however, neither document has been formally superseded. Inadequate weep hole frequency can cause hydrostatic pressure buildup behind the wall, significantly increasing net lateral load beyond the design assumptions (Ka = 0.36, non-hydrostatic). A 12-ft retained height wall with even partial hydrostatic head could experience lateral pressure increases of 30–50%, threatening sliding and overturning stability. This discrepancy must be formally resolved by the Engineer of Record before construction; the conservative 8-ft spec maximum should be used until resolved.
```

So in this compliance review, the agent's tools are thin wrappers around existing lookup building code or search building code functions that are already in this code base. And with the tool runner, you pass those functions in directly.

And the agent cites specific code sections in every finding it writes. No schema writing required. Tools give Claude access to your systems. Define a name.

Write a specific description. Set an input schema.

<!-- diagram from video at 04:16 -->
```ts
const tools = [
  {
    name: "lookup_building_code",
    description: "Look up a building code section by identifier. Returns title, text, and last_updated date.",
    input_schema: {
      type: "object",
      properties: {
        code_id: { type: "string", description: "e.g. 'IBC-2021-1808.4'" },
      },
      required: ["code_id"],
    },
  },
];
```

Or hand the SDK's tool runner your actual functions and let it do that for you. Claude decides when to call.

<!-- diagram from video at 04:27 -->
```text
 - **Conditions:** Snow flurries

 ---

 ### (icon) 3-Day Forecast
 | Day | High | Low |
 |-----------|------|-----|
 | Tuesday | 48°F | 28°F |
 | Wednesday | 52°F | 30°F |
 | Thursday | 60°F | 35°F |

 ---

 ### (icon) Packing Tips Based on the Weather:
 - **Warm layers are a must** - Temperatures will dip into the upper 20s/low 30s at night, so pack thermals, sweaters, and a solid winter coat.
 - **Waterproof outerwear** - With snow flurries today, there's a wintry mix possible, so a waterproof jacket and boots are a smart call.
 - **Dress in layers** - Highs are climbing toward 60°F by Thursday, so you'll want flexibility throughout the day.
 - **Don't forget gloves and a hat** - Those overnight lows are cold enough to warrant accessories.
 - **Sunglasses** - Denver is the "Mile High City" and the sun reflecting off snow can be intense!

 Have a great trip! (icon)
```

You execute or you delegate the loop. And at the far end of that spectrum, managed agents delegate the whole agent to Anthropic.

<!-- diagram from video at 04:29 -->
*(on screen at 04:29: Claude Console (sidebar BUILD: Dashboard, Workbench, Agents, Environments, Sessions, Memory stores, Files, Skills; ANALYTICS: Usage, Cost, Logs, Batches; CLAUDE CODE: Usage, Preferences), a Claude Managed Agents session opened from "Sessions"; the page loads as a skeleton first; the session URL and ID are left out; the "…" in the first two event titles is on screen)*

```text
Default / Sessions / (session ID)                         [ Actions ]  [ Ask Claude ]
Kanban: Optimize website performance   Running
Kanban: Optimize website performance · kanban-demo-env · 29.8s · 31.8k/554 · 34 seconds ago
[ Transcript ]  Debug   All events                                      Copy all

Outcome  The website's Lighthouse performance score must be 90 or above. All images m…   0:00:01
User     Run a Lighthouse audit on the mounted website repo. The baseline will likely be …   0:00:02
Tool     Bash ×2          Error   7.6k / 182   9.8s    0:00:07
Tool     Bash ×2                  7.9k / 154   1.7s    0:00:20
Tool     Bash                     8.2k / 79    703ms   0:00:24
Tool     Bash  running...         8.2k / 139           0:00:29
```

```text
User  Message
0:00:02

Content
Run a Lighthouse audit on the mounted website repo. The baseline will likely be around 60. Optimize: compress images, inline critical CSS, defer non-critical CSS, add lazy loading to below-the-fold images, defer/async all scripts, remove unused CSS and JS. Re-run the audit after each major change to track progress. Target: Lighthouse performance score >= 90, no render-blocking resources, all images lazy loaded.
```

<!-- visual at 04:37 skipped: end card "claude.com/courses" -->

### Lesson notes

### What a tool is

Simply put, a tool is a **function you define and expose to Claude** . You describe what it does and what inputs it takes, and Claude decides when to call it.

Here's the key thing to internalize: **Claude doesn't execute the tool — your code does** . The flow looks like this:

1. **Claude requests** a tool call.
2. **Your code executes** the function.
3. **The result goes back to Claude** , and it keeps going.

### How tools are defined

Tools are **JSON schemas** with three parts: a **name** , a **description** , and an **input schema** . You pass them to Claude in the request body as a `tools` array.

The **description** is what Claude reads to decide whether to call the tool. If you write a vague description, you get bad tool use. This is the number one reason agents misfire or don't grab the tools that are available to them. Be specific.

Here's what a tool definition looks like:

```json
{
  "name": "lookup_building_code",
  "description": "Look up a specific building code section by its identifier. Returns the full text of that code section.",
  "input_schema": {
    "type": "object",
    "properties": {
      "section": {
        "type": "string",
        "description": "The building code section to look up"
      }
    },
    "required": ["section"]
  }
}
```

So what happens when we use this? Say we send an agent a compliance report. On the first turn, Claude comes back with **`stop_reason: "tool_use"`** — that's our signal. Here's what that response looks like:

![An API response with stop_reason set to tool_use, containing a tool_use content block that names the tool and the input Claude wants to call it with](images/37e6ac925fbe.png)

Our loop calls `lookup_building_code` with the parameter Claude requested, then feeds the result back as a **tool result** — a user message containing a `tool_result` block tied to the tool call's id:

![A user message containing a tool_result block with the tool_use_id and the looked-up building code text as its content](images/dab8a25e6e7a.png)

And Claude keeps going. At that point, we can keep calling tools and returning results to Claude until it has what it needs.

### Multiple tools: letting Claude pick

One tool is useful, but the interesting part is giving Claude **multiple tools** and watching it pick which one to use, in what order.

Picture this scenario: you're packing for a three-day trip to Denver, and you want both today's weather and the forecast for the next few days. So we declare two tools instead of one:

```typescript
const tools = [
  {
    name: "get_weather",
    description: "Get today's current weather for a city.",
    input_schema: {
      type: "object",
      properties: {
        city: { type: "string", description: "The city to check" }
      },
      required: ["city"]
    }
  },
  {
    name: "get_forecast",
    description: "Get the weather forecast for the next few days for a city.",
    input_schema: {
      type: "object",
      properties: {
        city: { type: "string", description: "The city to check" }
      },
      required: ["city"]
    }
  }
];
```

The loop is identical to the agent loops we've already seen. The only new piece is a `runTool` function that **dispatches on the tool name** with a switch statement — this block of code is just where your code actually runs. It also adds two hardcoded lookups and the opening message so you can run it, and it uses the `client` from "Your first API call":

```typescript
// Two hardcoded lookups. In a real app, these would call a weather service.
const getWeather = (city) => `${city} today: 34F, snow flurries`;
const getForecast = (city) => `${city}, next three days: 38F, 45F, and 52F, sunny`;

const messages = [
  {
    role: "user",
    content:
      "I'm packing for a three-day trip to Denver. What's the weather today and over the next few days?",
  },
];

function runTool(name, input) {
  console.log("Tool call:", name, input);
  switch (name) {
    case "get_weather":
      return getWeather(input.city);
    case "get_forecast":
      return getForecast(input.city);
  }
}

while (true) {
  const response = await client.messages.create({
    model: "claude-sonnet-5",
    max_tokens: 1024,
    messages,
    tools,
  });

  if (response.stop_reason !== "tool_use") {
    // Claude is done — this is the final answer
    for (const block of response.content) {
      if (block.type === "text") console.log(block.text);
    }
    break;
  }

  messages.push({ role: "assistant", content: response.content });

  const toolResults = response.content
    .filter((block) => block.type === "tool_use")
    .map((block) => ({
      type: "tool_result",
      tool_use_id: block.id,
      content: runTool(block.name, block.input),
    }));

  messages.push({ role: "user", content: toolResults });
}
```

And that's the whole pattern. Want a third tool? Add it to the array, add a case to the switch, and you're done.

Run this, and you'll see Claude call `get_weather` and then `get_forecast` — sometimes in the same turn, sometimes one after the other. Then it answers: pack layers, expect snow flurries today, warming through the week.

Now notice *how* Claude chose. It read the descriptions, mapped your prompt to "today's weather" and "the next few days," and picked the right tool for each. That's why your tool descriptions really matter.

### The tool runner: skip the boilerplate

You've probably already spotted two red flags with what we just wrote:

- That's a **lot of code** for two simple lookups.
- In a real codebase, you don't want to **handwrite JSON schemas** for every function you have. It's like writing your code twice.

That's where the **tool runner** comes in. It ships in beta in the Claude SDKs: TypeScript, Python, Ruby, C#, Go, Java, and PHP. You define each tool once, and the runner handles the entire tool use / tool result loop internally.

In TypeScript, the runner's recommended helper, `betaZodTool()`, describes each tool with a short schema written in Zod, a TypeScript library for declaring and validating the shape of data. The helper needs Zod 3.25.0 or later, which a fresh install gets you:

```bash
npm install zod
```

Your code shrinks down to: describe the tool, send the prompt, wait for the result. Here's the same two-tool weather demo wired through the tool runner:

```typescript
import { betaZodTool } from "@anthropic-ai/sdk/helpers/beta/zod";
import { z } from "zod";

// Wrap the same two lookups we ran by hand, each with a short Zod schema
const weatherTool = betaZodTool({
  name: "get_weather",
  description: "Get today's current weather for a city.",
  inputSchema: z.object({
    city: z.string().describe("The city to check"),
  }),
  run: async ({ city }) => getWeather(city),
});

const forecastTool = betaZodTool({
  name: "get_forecast",
  description: "Get the weather forecast for the next few days for a city.",
  inputSchema: z.object({
    city: z.string().describe("The city to check"),
  }),
  run: async ({ city }) => getForecast(city),
});

const runner = client.beta.messages.toolRunner({
  model: "claude-sonnet-5",
  max_tokens: 1024,
  messages: [
    {
      role: "user",
      content:
        "I'm packing for a three-day trip to Denver. What's the weather today and over the next few days?",
    },
  ],
  tools: [weatherTool, forecastTool],
});

// Await the runner to get the final message after all the tool ping-pong has settled
const finalMessage = await runner;
for (const block of finalMessage.content) {
  if (block.type === "text") console.log(block.text);
}
```

Same scenario, a fraction of the code:

- **No while loop** , no stop reason switch, no manually pushing tool results back into messages — the runner handles all of that.
- **No handwritten JSON schemas** , just a short Zod schema per tool, which also validates the input Claude sends.
- Each `run` function wraps the same lookup we ran by hand a minute ago.
- Awaiting the runner returns the final assistant message once everything has settled.

Run it, and you get the same answer.

### Real tools wrap your existing code

In real life, your tools wouldn't be hardcoded weather data. They'd wrap **actual functions you already have in your application** .

Take a compliance review agent: its tools are thin wrappers around `lookup_building_code` and `search_building_code` functions that already exist in the codebase. With the tool runner, you wrap each of those functions in a short tool definition with its own Zod schema, and the agent cites specific code sections in every finding it writes:

![A compliance review app showing a structural report alongside agent findings, each flagged item citing the specific building code section it checked](images/4f12647940db.png)

### Recap

- **Tools give Claude access to your systems.** A tool is a function you define and expose; Claude decides when to call it, and your code executes it.
- Tools are JSON schemas with a **name** , a **description** , and an **input schema** , passed in the request as a `tools` array.
- **Write specific descriptions.** Vague descriptions are the number one reason agents misfire.
- `stop_reason: "tool_use"` is your signal to run the tool and feed the result back as a tool result.
- For multiple tools, dispatch on the tool name. Adding a tool means adding to the array and adding a case.
- The SDK's **tool runner** (available in beta across the Claude SDKs) handles the whole loop, and in TypeScript each tool is a short definition with a Zod schema. Or you can run the loop yourself.
- You execute, or you delegate the loop. At the far end of that spectrum, **managed agents** delegate the whole agent to Anthropic.
