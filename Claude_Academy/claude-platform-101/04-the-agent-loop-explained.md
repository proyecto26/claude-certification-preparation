# The agent loop explained

> Source: https://academy.claude.com/courses/claude-platform-101/the-agent-loop-explained · 7 min

### Video: The agent loop explained

<!-- visual at 00:02 skipped: title card "What is an agent?" -->

You've made API calls, but a single call only returns one response. If you want to replace workflows, well, Claude needs to act, look at the result, decide what's next, and keep going.

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: Claude Console Workbench "Riverside Bridge Seismic Retrofit and Deck Replacement" (model claude-haiku-4-5-20251001) with its finished response, zoomed in; the left side of the prompt is cut off by the frame and the workbench URL is left out)*

```text
[ Prompt ]  Evaluate                                       [ Get Code ]  [ Run ]
Templatize

Response                                                      [ Preview ]  API
Technical Proposal Response
Meridian Ops proposes a comprehensive structural rehabilitation program for Riverside Bridge addressing full deck replacement and seismic retrofit of Pier 3, with project scope including demolition and removal of existing deck components, installation of seismic dampers and reinforced concrete pile encasement for Pier 3, new composite deck installation with integrated drainage systems, and implementation of phased traffic control measures to maintain one-lane alternating traffic throughout construction operations. The primary risk identified is potential discovery of subsurface utilities and unforeseen foundation conditions during pier excavation, which we will mitigate through advance utility locating surveys and geotechnical investigation; additional contingency will be allocated for adaptive foundation reinforcement strategies. All work will comply with International Building Code 2021 Chapter 17 (Seismic Design) requirements, incorporating current seismic force-resisting system standards and acceleration-based design parameters applicable to the project location.
```

<!-- diagram from video at 00:06, 00:09 -->
*(on screen at 00:06 / 00:09: Meridian Compliance report "Main St Retaining Wall" (MER-2024-1003, "Updated Apr 22, 2026") with the Findings panel while the auto-review runs; the left edge and the lower part of the memo are cut off by the frame)*

```text
Findings · 0     [ + Add finding ]  [ Run auto-review ]
ALL  HIGH  MEDIUM  LOW  AGENT  MANUAL
No findings yet. Run auto-review or add one manually.
```

*(on screen: "Run auto-review" is clicked)*

```text
Findings · 0     [ + Add finding ]  [ Auto-reviewing... ]
ALL  HIGH  MEDIUM  LOW  AGENT  MANUAL
Agent reviewing sections and citing codes...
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
```

And this is what's commonly known as agentic workflows.

<!-- visual at 00:16 skipped: title card "The agent loop explained" -->

An agent is an autonomous version of Claude, running both sides of the messaging loop without human involvement.

<!-- diagram from video at 00:18 -->
*(on screen at 00:18: robot icon alone)*

```mermaid
flowchart LR
  R["(robot icon)"]
```

<!-- diagram from video at 00:20 -->
*(on screen at 00:20: "Your App" box appears)*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
```

#### The agent loop

Agents receive a task, pick a tool, and execute code in a loop until Claude deems the task done.

<!-- diagram from video at 00:24 -->
*(on screen at 00:24: arrow Your App → robot)*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  A --> R
```

<!-- diagram from video at 00:26 -->
*(on screen at 00:26: arrow robot → Your App)*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  R --> A
```

Here's the easiest way to implement an agent loop. First, send a message to Claude with tools available.

<!-- diagram from video at 00:34 -->
*(on screen at 00:34: arrow Your App → robot again)*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  A --> R
```

Then Claude responds with either a final answer or uses a tool that you define.

<!-- diagram from video at 00:39 -->
*(on screen at 00:39: text bubble above robot: "I am happy to help you with this task!")*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  RB1["I am happy to help you with this task!"] ~~~ R
```

<!-- diagram from video at 00:42 -->
*(on screen at 00:42: a "{...}" bubble above the robot)*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  RB2["{...}"] ~~~ R
```

Then your code executes that tool.

<!-- diagram from video at 00:44 -->
*(on screen at 00:44: arrow robot → Your App)*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  R --> A
```

<!-- diagram from video at 00:46 -->
*(on screen at 00:46: "{...}" bubble now above Your App)*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  AB1["{...}"] ~~~ A
```

And then that result is sent back to Claude.

<!-- diagram from video at 00:47 -->
*(on screen at 00:47: text "CO4523-BA" above Your App)*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  AB2["CO4523-BA"] ~~~ A
```

<!-- diagram from video at 00:48 -->
*(on screen at 00:48: arrow Your App → robot)*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  A --> R
```

And this repeats until stop reason is end turn.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: text above robot: "CO4523-BA")*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  RB3["CO4523-BA"] ~~~ R
```

<!-- diagram from video at 00:52 -->
*(on screen at 00:52: text above robot: "The compliance notebook is named: CO4523-BA")*

```mermaid
flowchart LR
  A["Your App"]
  R["(robot icon)"]
  RB4["The compliance notebook is named: CO4523-BA"] ~~~ R
```

<!-- visual at 00:54 skipped: section card "Demo" -->

I want to see this loop run end-to-end without dragging in a database or a UI.

So I'll wire up a fake tool, get weather, and ask Claude what to wear in Austin today. Claude has no way to know the weather on its own, so it'll have to call the tool, read the result, and then give you an answer. So here's the whole script.

<!-- diagram from video at 01:09 -->
*(on screen at 01:09: `src/lesson-04-agent-loop.ts`)*

```ts
const client = new Anthropic();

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
];

const WEATHER: Record<string, { temp_f: number; conditions: string }> = {
  "san francisco": { temp_f: 62, conditions: "foggy" },
  austin: { temp_f: 88, conditions: "sunny" },
};
```

First, the tools array tells Claude what's available.

Name, description, and a JSON schema for the inputs. Run tool is just a hard-coded lookup.

<!-- diagram from video at 01:24 -->
```ts
function runTool(name: string, input: Record<string, unknown>): unknown {
  if (name === "get_weather") {
    const city = String(input.city ?? "").toLowerCase();
    return WEATHER[city] ?? { error: `unknown city: ${input.city}` };
  }
  return { error: `unknown tool: ${name}` };
}
```

In a real app, this would hit your database, an API, whatever. And then our loop here is the agent loop.

Each iteration sends messages to Claude and switches on the response stop reason. And so if the response is end turn, then Claude is done. Print the final text and just break.

<!-- diagram from video at 01:39–01:52 -->
*(on screen at 01:39–01:52: loop body, lines 45–63)*

```ts
  console.log(`\n--- turn ${turn} (stop_reason=${res.stop_reason}) ---`);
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
      console.log(`  tool: ${block.name}(${JSON.stringify(block.input)}) -> ${JSON.stringify(out)}`);
      results.push({ type: "tool_result", tool_use_id: block.id, content: JSON.stringify(out) });
    }
    messages.push({ role: "user", content: results });
  }
```

But on tool use, find the tool use block in the response, run each one, and push the assistant's response and our tool results back into messages and loop again so Claude can answer.

So let's run it. You'll see two turns. Turn one is the stop reason, which is tool use. Claude requests get weather, which is Austin in this case.

Our code returns, the temp and the conditions. And then turn two, the stop reason is end turn. And so Claude tells you to wear something light and breathable.

<!-- diagram from video at 02:07 -->
*(on screen at 02:07: terminal, window title ".../projects/apps/lessons-simple")*

```text
❯ npx tsx src/lesson-04-agent-loop.ts

--- turn 1 (stop_reason=tool_use) ---
  tool: get_weather({"city":"Austin"}) -> {"temp_f":88,"conditions":"sunny"}

--- turn 2 (stop_reason=end_turn) ---

FINAL: Based on the current weather in Austin — **88°F and sunny** — here are some clothing
 recommendations:

- **Light clothing**: Go for breathable fabrics like cotton or linen to stay cool.
- **T-shirt or tank top**: A light, short-sleeved shirt or tank top is ideal.
- **Shorts or a light skirt/dress**: Keep your legs cool in the heat.
- **Sunglasses**: It's sunny out, so protect your eyes!
- **Sunscreen**: Don't forget SPF — the sun is strong at this temperature.
- **A hat**: A cap or wide-brimmed hat can help shield you from the sun.
- **Comfortable sandals or breathable sneakers**: Keep your feet cool too.

Stay hydrated and enjoy the sunshine! ☀️
~/cdpcourse/projects/apps/lessons-simple                                    6s  11:36:28 AM
❯
```

Two API calls, one tool execution, and one final answer.

And that's the entire loop. Everything that you make with the Claude API is going to be similar to this.

#### The same loop in production

And so in a real environment, this same loop powers something like a auto-review endpoint.

<!-- diagram from video at 02:21–02:50 -->
*(on screen at 02:21–02:50: browser tab "Meridian Engineering Ops", `http://localhost:3001/compliance`, page "Compliance reviews")*

```text
Compliance reviews
Auto-review uploaded structural reports against Meridian's internal building-code library. Findings cite the exact code section they conflict with.

Harbor Crossing — Structural narrative                      • Awaiting review
Port Authority of Avoca · uploaded 2026-04-26
[ Run auto-review ]  [ ] Thorough review  Cross-references findings between sections. Slower.

Lakeshore Pavilion — cantilever roof analysis               • Awaiting review
City of Avoca · Parks Dept. · uploaded 2026-04-21
[ Run auto-review ]  [ ] Thorough review  Cross-references findings between sections. Slower.
```

*(on screen: after a review is run, the button reads "Re-run review" and a "Review trace" panel with the badge "33 code sections cited" is scrolled through; the lines visible in the sampled frames, top of the list first)*

```text
Review trace                                                        33 code sections cited
• Searched code library for “cantilever steel roof deflection limit” — 0 matches
• Searched code library for “W12x26 cantilever girder span capacity steel” — 0 matches
• Searched code library for “snow load roof Risk Category II ASCE 7” — 0 matches
• Searched code library for “wind speed exposure category suburban ASCE 7” — 0 matches
• Searched code library for “full penetration groove weld backing bar connection” — 0 matches
• Searched code library for “load combinations ASCE 7-22 strength design” — 0 matches
• Searched code library for “cantilever deflection” — 0 matches
• Searched code library for “steel beam span-to-depth ratio” — 0 matches
• Searched code library for “snow load unbalanced drift” — 0 matches
• Searched code library for “wind exposure category” — 0 matches
• Searched code library for “groove weld backing bar fatigue” — 0 matches
• Searched code library for “load combinations strength LRFD” — 0 matches
• Looked up ASCE-7-22-2.3.1 — Combinations of loads — strength design
• Looked up ASCE-7-22-7.3 — Unknown code id: ASCE-7-22-7.3
• Looked up ASCE-7-22-7.4 — Unknown code id: ASCE-7-22-7.4
• Looked up ASCE-7-22-26.7 — Unknown code id: ASCE-7-22-26.7
• Looked up AISC-360-22-F2 — Steel beam — flexural design (W-shapes)
• Looked up AISC-360-22-L1 — Unknown code id: AISC-360-22-L1
• Looked up AWS-D1.1-2020-4.12 — Unknown code id: AWS-D1.1-2020-4.12
• Looked up IBC-2021-1604.3 — Unknown code id: IBC-2021-1604.3
• Looked up ASCE-7-22-7.6 — Unknown code id: ASCE-7-22-7.6
• Looked up ASCE-7-22-7.9 — Unknown code id: ASCE-7-22-7.9
• Looked up ASCE-7-22-26.6 — Unknown code id: ASCE-7-22-26.6
```

*(on screen: further down the same list, ending in a "Findings" note)*

```text
• Searched code library for “weld” — 0 matches
• Searched code library for “deflection” — 0 matches
• Searched code library for “steel” — 1 matches
• Searched code library for “load combination” — 0 matches
• Searched code library for “exposure” — 1 matches
• Looked up IBC-2021-1609.3 — Wind loads — basic wind speed
• Searched code library for “lateral torsional buckling unbraced length” — 0 matches
• Searched code library for “groove weld backing bar notch toughness” — 0 matches
• Searched code library for “roof beam serviceability limit” — 0 matches
• Searched code library for “amphitheater assembly occupancy” — 0 matches
• Searched code library for “unbalanced snow load roof projection” — 0 matches
• Searched code library for “Risk Category wind speed” — 0 matches

✓ Findings
Excellent — now I can see exactly what's in the library. Let me immediately look up the two newly discovered code IDs, and simultaneously try more targeted searches to uncover any remaining indexed sections.
```

A compliance agent that reads a structural report, looks up the relevant building codes via a tool, and writes risk-finding back to the database one by one as it works.

The shape of the loop is identical to what you just ran. The differences are real tools instead of a mock weather lookup, results streamed back to the UI as server-sent events, and findings persisted to a risk-finding table. An agent is Claude in a loop. Observe, decide, act, repeat.

You own the loop and the tools.

<!-- diagram from video at 02:53 -->
*(on screen at 02:53: `src/lesson-04-agent-loop.ts` again)*

```ts
const client = new Anthropic();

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
];

const WEATHER: Record<string, { temp_f: number; conditions: string }> = {
  "san francisco": { temp_f: 62, conditions: "foggy" },
  austin: { temp_f: 88, conditions: "sunny" },
};
```

Claude owns the reasoning. And when you don't want to own the loop, managed agents run this exact loop for you on Anthropic's Infrastructure.

<!-- diagram from video at 03:01 -->
*(on screen at 03:01–03:05: the harness diagram builds: Tools, Harness, Sandbox, Orchestration, then Session)*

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

<!-- visual at 03:06, 03:09 skipped: end card "claude.com/courses" -->

### Lesson notes

### What an agent actually is

An **agent** is an autonomous version of Claude, running both sides of the messaging loop without a human in the middle. An agent receives a task, picks a tool, and executes code in a loop until Claude decides the task is done.

The easiest way to implement an agent loop looks like this:

1. Send a message to Claude with tools available.
2. Claude responds with either a final answer or a request to use a tool you defined.
3. Your code executes that tool.
4. You send the result back to Claude.
5. Repeat as long as the **stop reason** is `tool_use`. `end_turn` means Claude is done, and any other stop reason also ends the loop.

Think of it as a conversation where the turns alternate: the user kicks things off, the agent calls a tool, the tool returns a result, and the agent keeps going until it has an answer.

### A minimal working example

To see this loop run end to end without dragging in a database or a UI, we'll wire up a fake tool called `get_weather` and ask Claude what to wear in Austin today. Claude has no way to know the weather on its own, so it has to call the tool, read the result, and then give you an answer.

Here's the whole script:

```python
import anthropic
from dotenv import load_dotenv

load_dotenv(".env.local")  # loads ANTHROPIC_API_KEY
client = anthropic.Anthropic()

# The tools array tells Claude what's available:
# a name, a description, and a JSON schema for the inputs.
tools = [
    {
        "name": "get_weather",
        "description": "Get the current weather for a city.",
        "input_schema": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city to get weather for",
                }
            },
            "required": ["city"],
        },
    }
]

# run_tool is just a hardcoded lookup.
# In a real app, this would hit your database, an API, whatever.
def run_tool(name, tool_input):
    if name == "get_weather":
        return f"Weather in {tool_input['city']}: 95F, sunny"
    raise ValueError(f"Unknown tool: {name}")

messages = [
    {"role": "user", "content": "What should I wear in Austin today?"}
]

# The agent loop. Each iteration sends messages to Claude
# and switches on the response's stop reason.
while True:
    response = client.messages.create(
        model="claude-sonnet-5",
        max_tokens=1024,
        tools=tools,
        messages=messages,
    )

    print(f"Stop reason: {response.stop_reason}")

    if response.stop_reason == "end_turn":
        # Claude is done. Print the final text and break.
        for block in response.content:
            if block.type == "text":
                print(block.text)
        break

    elif response.stop_reason == "tool_use":
        # Find the tool use blocks in the response and run each one.
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                result = run_tool(block.name, block.input)
                print(f"Tool call: {block.name} {block.input} -> {result}")
                tool_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    }
                )

        # Push the assistant's response and our tool results
        # back into messages, then loop again so Claude can answer.
        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})

    else:
        # Any other stop reason, such as max_tokens or refusal.
        # Nothing in messages has changed, so stop here. Looping
        # again would pay for the same request over and over.
        print(f"Stopped early: {response.stop_reason}")
        break
```

Three pieces to notice:

- The **tools array** tells Claude what's available: a name, a description, and a JSON schema for the inputs.
- **`run_tool`** is just a hardcoded lookup. In a real app, this would hit your database, an API, whatever.
- The **loop** is the agent loop. Each iteration sends the messages to Claude and switches on the response's stop reason. On `end_turn`, Claude is done, so print the final text and break. On `tool_use`, find the tool use blocks, run each one, push the assistant's response and your tool results back into `messages`, and loop again so Claude can answer. On anything else, print the stop reason and break.

Don't leave out that last branch. Without it, a reply that's cut off at `max_tokens` adds nothing to `messages`, so the loop sends the same request again and you pay for it every time. The docs list [every stop reason and what to do about it](https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons).

### Running it

Save the script as `agent.py` in the folder that holds your `.env.local` file. Python doesn't read that file on its own, so the script's two `dotenv` lines load your key from it. Add the same two lines to the other Python scripts in this course.

With Python 3.10 or later, create a virtual environment, install the packages, and run the script:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install anthropic python-dotenv
python agent.py
```

In Windows PowerShell, replace the first line with two commands: `py -m venv .venv`, then `.venv\Scripts\Activate.ps1`.

You'll see two turns:

1. **Turn one:** the stop reason is `tool_use`. Claude requests `get_weather` for Austin, and your code returns the temperature and conditions.
2. **Turn two:** the stop reason is `end_turn`, and Claude tells you to wear something light and breathable.

![Terminal output of the agent loop: turn 1 stops with tool_use and calls get_weather for Austin, then turn 2 stops with end_turn and Claude prints its final clothing recommendations](images/1dde6d32a96f.png)

Two API calls, one tool execution, one final answer. That's the entire loop. Everything you build with the Claude API is going to be similar to this.

### The same loop in production

In a real environment, this same loop powers something like an auto-review endpoint: a compliance agent that reads a structural report, looks up the relevant building codes via a tool, and writes risk findings back to the database one by one as it works.

![A compliance review dashboard listing uploaded structural reports, each with a Run auto-review button that kicks off the agent](images/ec53ce30d18a.png)

The shape of the loop is identical to what you just ran. The differences are:

- Real tools instead of a mock weather lookup.
- Results stream back to the UI as server-sent events.
- Findings get persisted to a risk-finding table.

![The review trace of a running compliance agent: dozens of tool calls searching the building-code library and looking up specific code sections as the loop iterates](images/df29fa081f1d.png)

### Recap

- An agent is **Claude in a loop** : observe, decide, act, repeat.
- The loop is simple: send messages with tools, run any tool Claude requests, feed the result back, and stop when the stop reason is anything but `tool_use`.
- **You own the loop and the tools. Claude owns the reasoning.**
- The same loop shape scales from a mock weather demo to a production compliance agent — only the tools and plumbing change.
- When you don't want to own the loop, managed agents run this exact loop for you on Anthropic's infrastructure.
