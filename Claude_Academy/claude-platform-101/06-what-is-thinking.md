# What is thinking?

> Source: https://academy.claude.com/courses/claude-platform-101/what-is-thinking · 5 min

### Video: What is thinking?

<!-- visual at 00:00 skipped: title card "What is thinking?" -->

Some tasks need more than a quick answer, and Claude can work through the problem before responding, and this is called extended thinking.

<!-- diagram from video at 00:07 -->
*(on screen at 00:07: terminal, window title "npx tsx src/lesson-06-thinking.ts", zoomed in; every long line is cut off at the right edge of the frame and the list continues below it)*

```text
❯ npx tsx src/lesson-06-thinking.ts

stop_reason=tool_use

[thinking]
 I'm thinking through potential stops along the rout
 for each location to help plan the itinerary.

[text]
I'll check the weather for several popular weekend r
o, then recommend the best two based on conditions a
  → get_weather({"city":"Monterey"}) = {"temp_f":58
  → get_weather({"city":"Napa"}) = {"error":"unknow
  → get_weather({"city":"Lake Tahoe"}) = {"error":"
```

<!-- visual at 00:12 skipped: section card "What is extended thinking?" -->

Extended thinking lets Claude reason step-by-step before producing a final response.

<!-- diagram from video at 00:14–00:16 -->
*(on screen at 00:14–00:16: "Your App"; with robot icon)*

*(on screen at 00:14–00:16)* Above "Your App": "If I have 3 apples and give half to my friend, then buy 5 more, how many do I have?"

<!-- diagram from video at 00:18 -->
```mermaid
flowchart LR
  A["Your App"] --> R["(robot icon)"]
```

When enabled, Claude generates internal reasoning tokens, often called a chain of thought, and then delivers the answer.

<!-- diagram from video at 00:20–00:22 -->
*(on screen at 00:20–00:22: above the robot, faded thinking lines scroll past; the last line is cut off on screen with "...")*

```text
Start: 3 apples
Give half away: 3 / 2 = 1.5
So I have 1.5 left
Buy 5 more: 1.5 + 5 = 6.5
Wait — you can't really give half an apple cleanly, but mathematically the answer is...
```

You can see the reasoning in the response alongside the final text.

<!-- diagram from video at 00:22–00:27 -->
*(on screen at 00:22–00:26)* Above the robot: "You'd have 6.5 apples." (arrow still shown Your App → robot)

So with Opus 4.7, thinking is adaptive.

<!-- diagram from video at 00:28, 00:37 -->
```python
response = client.messages.create(
    model="claude-opus-4-7",
    max_tokens=4000,
    thinking={
        "type": "adaptive",
        "display": "summarized",
    },
    output_config={"effort": "high"},  # low | medium | high | xhigh | max
    messages=[
        {
            "role": "user",
            "content": "Why is the sum of two even numbers always even?"
        }
    ],
)
```

You don't pick a token budget, you turn it on, and Claude decides dynamically when to think, and for how much. Now to control how much Claude thinks, use the effort parameter. But it goes inside OutputConfig, not next to the thinking block. The levels are low, medium, high, extra high, or max. The default is set to high. Extended thinking helps with math, multi-step logic, code debugging, regulatory analysis, anything that involves trade-offs, or comparing options.

<!-- diagram from video at 00:50–01:04 -->
```mermaid
flowchart TD
  subgraph U["Extended thinking use cases"]
    M["Math"]
    L["Multi-step logic"]
    D["Code debugging"]
    R["Regulatory analysis"]
    C["Complex comparisons"]
  end
```

*(on screen at 00:50–01:04)* The five tiles under "Extended thinking use cases" appear one by one: "Math", "Multi-step logic", "Code debugging", then "Regulatory analysis", "Complex comparisons".

Skip it for simple classification, extraction, or boilerplate. It just adds latency and cost without actually improving those results.

<!-- visual at 01:06 skipped: section card "Demo" -->

So let's see thinking in action. I have this agent loop with one weather tool, and I'm going to ask Claude to plan a road trip out of San Francisco.

Two stops, weighing weather, and drive time. That's a real trade-off. The kind of question where thinking earns its keep. So let's run it.

<!-- diagram from video at 01:22 -->
*(on screen at 01:22: editor `lesson-06-thinking.ts — lessons-simple`, lines 31–53 under the sticky line 29 `const messages: Anthropic.MessageParam[] = [`; line 41 is selected)*

```ts
    role: "user",
    content:
      "Plan a 3-stop weekend road trip from San Francisco. Weigh weather and drive time. Pick the two best stops.",
  },
];

while (true) {
  const res = await client.messages.create({
    model: "claude-opus-4-7",
    max_tokens: 16000,
    thinking: { type: "adaptive", display: "summarized" },
    output_config: { effort: "high" },
    tools,
    messages,
  });

  console.log(`\nstop_reason=${res.stop_reason}`);
  messages.push({ role: "assistant", content: res.content });

  for (const block of res.content) {
    if (block.type === "thinking") console.log(`\n[thinking]\n${block.thinking}`);
  }
```

*(editor: line 52, `if (block.type === "text") console.…`, is partly covered by the screen-recording toolbar and is left out.)*

The output is more interesting than usual. You'll see some thinking blocks where Claude works through the trade-offs, followed by tool calls to check each city, and finally a text block with the actual recommendation. The reasoning is visible.

That's the whole point.

<!-- diagram from video at 01:37 -->
*(on screen at 01:37: terminal, the end of the run with the final answer; wrapped as on screen)*

```text
| **Monterey** | ~2 hrs | ☁️ 58°F, overcast | Cool & gray, typical coastal fog |
| Napa, Tahoe, Mendocino, Yosemite, Sacramento, Reno, Carmel | — | Data unavailable | Could
n't verify conditions |

## 🏆 Recommended Two Stops

### Stop 1: Santa Cruz (Best pick)
- **Why:** Sunny 65°F is perfect weekend weather, and at ~1.5 hours it's an easy first leg
out of SF.
- **Do:** Beach Boardwalk, West Cliff Drive, Natural Bridges State Park.

### Stop 2: Monterey
- **Why:** Logical continuation south along Highway 1 (~45 min from Santa Cruz). Overcast 5
8°F isn't beach weather, but it's perfect for indoor/coastal attractions.
- **Do:** Monterey Bay Aquarium, Cannery Row, 17-Mile Drive.

**Total drive time:** ~2 hrs outbound + ~2 hrs return = very manageable for a weekend.

## About the 3rd Stop
You asked for a 3-stop trip but to pick the best two — so the two above are my picks. For a
 third, I'd typically suggest **Napa** (north) or **Carmel/Big Sur** (further south), but m
y weather tool couldn't return data for those.

👉 Want me to retry weather for a specific third stop (e.g., a different spelling or a near
by larger city)? Some good candidates: **San Jose**, **Oakland**, or **Half Moon Bay** as a
 scenic coastal add-on between SF and Santa Cruz.
~/cdpcourse/projects/apps/lessons-simple                                21s  11:54:09 AM
❯
```

#### Why this matters in production

So in a production app, this is the difference between an agent that finds problems one at a time and an agent that connects them.

<!-- diagram from video at 01:39 -->
*(on screen at 01:39: Meridian "Compliance reviews" page, zoomed in; "Thorough review" is ticked and "Run auto-review" is clicked)*

```text
Compliance reviews
Auto-review uploaded structural reports against Meridian's internal building-code library. Findings cite the exact code section they conflict with.

Harbor Crossing — Structural narrative
Port Authority of Avoca · uploaded 2026-04-26
[ Run auto-review ]  [x] Thorough review  Cross-references findings between sections. Slower.
• Reviewing report against the building-code library...

Lakeshore Pavilion — cantilever roof analysis
City of Avoca · Parks Dept. · uploaded 2026-04-21
```

So in this compliance review app, toggling adaptive thinking on the auto-review call lets the agent reason across report sections, catching things like a winload spec in section 3 that conflicts with a material spec.

<!-- diagram from video at 01:54 -->
*(on screen at 01:54: the review finishes: the button reads "Re-run review" and a "Review trace" panel ("4 code sections cited") scrolls down to the "Findings"; the text below the first finding heading is cut off by the frame)*

```text
[ Re-run review ]  [x] Thorough review  Cross-references findings between sections. Slower.

Review trace                                                        4 code sections cited
• Searched code library for “wind speed risk category pedestrian bridge” — 0 matches
• Searched code library for “exposure category coastal” — 0 matches
• Searched code library for “scour foundation coastal” — 0 matches
• Searched code library for “stay cable prestressing tension limit” — 0 matches
• Searched code library for “slip critical bolt group A” — 0 matches
• Searched code library for “A36 A992 structural steel mast” — 0 matches
• Searched code library for “wind” — 2 matches
• Searched code library for “foundation” — 1 matches
• Searched code library for “bolt” — 0 matches
• Searched code library for “prestress” — 0 matches
• Searched code library for “scour” — 1 matches
• Searched code library for “steel” — 1 matches
• Searched code library for “cable” — 0 matches
• Searched code library for “exposure” — 1 matches
• Searched code library for “risk category” — 2 matches
• Searched code library for “connection” — 0 matches
• Looked up IBC-2021-1609.3 — Wind loads — basic wind speed
• Looked up IBC-2021-1808.4 — Foundation depth — frost protection and bearing capacity
• Looked up AISC-360-22-F2 — Steel beam — flexural design (W-shapes)
• Looked up ASCE-7-22-2.3.1 — Combinations of loads — strength design

✓ Findings
# Harbor Crossing — Structural Narrative: Regulatory Risk Review

Cross-referenced against the Meridian building-code library. Findings below cite only codes verified via lookup.

## Findings

### 🔴 Finding 1 — Basic wind speed below code minimum
```

<!-- diagram from video at 01:57 -->
*(on screen at 01:57: the terminal run again; a second turn scrolls in below the first; wrapped as on screen)*

```text
❯ npx tsx src/lesson-06-thinking.ts

stop_reason=tool_use

[thinking]
 I'm thinking through potential stops along the route from SF and need to pull weather data
 for each location to help plan the itinerary.

[text]
I'll check the weather for several popular weekend road trip destinations from San Francisc
o, then recommend the best two based on conditions and drive time.
  → get_weather({"city":"Monterey"}) = {"temp_f":58,"conditions":"overcast"}
  → get_weather({"city":"Napa"}) = {"error":"unknown city: Napa"}
  → get_weather({"city":"Lake Tahoe"}) = {"error":"unknown city: Lake Tahoe"}
  → get_weather({"city":"Mendocino"}) = {"error":"unknown city: Mendocino"}
  → get_weather({"city":"Yosemite Valley"}) = {"error":"unknown city: Yosemite Valley"}

stop_reason=tool_use

[thinking]
 Most of the cities are throwing errors, so I'll test a few more well-known ones in the are
a to see if I can get better results.

[text]
Let me try some alternative nearby destinations the tool may recognize.
  → get_weather({"city":"Sacramento"}) = {"error":"unknown city: Sacramento"}
  → get_weather({"city":"Santa Cruz"}) = {"temp_f":65,"conditions":"sunny"}
  → get_weather({"city":"Reno"}) = {"error":"unknown city: Reno"}
  → get_weather({"city":"Carmel"}) = {"error":"unknown city: Carmel"}
```

<!-- diagram from video at 02:00 -->
*(on screen at 02:00)* `src/lesson-06-thinking.ts` again:

```ts
    content:
      "Plan a 3-stop weekend road trip from San Francisco. Weigh weather and drive time. Pick the two best stops.",
  },
];

while (true) {
  const res = await client.messages.create({
    model: "claude-opus-4-7",
    max_tokens: 16000,
    thinking: { type: "adaptive", display: "summarized" },
    output_config: { effort: "high" },
    tools,
    messages,
  });

  console.log(`\nstop_reason=${res.stop_reason}`);
  messages.push({ role: "assistant", content: res.content });
```

Extended thinking gives Claude room to reason before it even answers.

<!-- diagram from video at 02:00–02:06 -->
```mermaid
flowchart LR
  A["Your App"] --> R["(robot icon)"]
```

With Opus 4.7, turn it on with thinking type adaptive and dial the depth with output config with your effort level.

<!-- diagram from video at 02:13 -->
```mermaid
flowchart TD
  subgraph U["Extended thinking use cases"]
    M["Math"]
    L["Multi-step logic"]
    D["Code debugging"]
    R["Regulatory analysis"]
    C["Complex comparisons"]
  end
```

Use it for hard, trade-off heavy problems, and skip it for simple ones. It just costs latency and tokens.

<!-- visual at 02:22 skipped: end card "claude.com/courses" -->

### Lesson notes

Here's the failure mode we're trying to avoid. Ask a model a multi-step question and have it answer immediately, and it can confidently get it wrong:

![Diagram of an app sending a multi-step apples question to a model, which immediately replies with the wrong answer: you'd have 6.5 apples](images/f5d4c633d434.png)

### What is extended thinking?

Extended thinking lets Claude reason step by step before producing a final response. When it's enabled, Claude generates internal reasoning tokens — often called a **chain of thought** — and then delivers the answer. On Claude Opus 5, the thinking text stays hidden unless your request's `thinking` setting includes `"display": "summarized"`, as the example below does. When it does, a summary of Claude's reasoning comes back in the response alongside the final text.

### Adaptive thinking on Claude Opus 5

On Opus 5, thinking is **adaptive** and on by default. There's no token budget to pick: Claude decides dynamically when to think and how much.

To control how much Claude thinks, use the **effort** parameter. One gotcha: it goes inside `output_config`, not next to the `thinking` block. The levels are:

- `low`
- `medium`
- `high` (the default)
- `xhigh` (extra high)
- `max`

### When to use it (and when to skip it)

Extended thinking helps with:

- Math and multi-step logic
- Code debugging
- Regulatory analysis
- Anything that involves trade-offs or comparing options

![Slide showing extended thinking use cases: math, multi-step logic, code debugging, regulatory analysis, and complex comparisons](images/b6dff79101ad.png)

Skip it for simple classification, extraction, or boilerplate. For those tasks it just adds latency and cost without actually improving the results.

### Thinking in action

Let's see it work. Here's an agent loop with one fake weather tool, and we'll ask Claude to plan a road trip out of San Francisco — two stops, weighing weather and drive time. That's a real trade-off, the kind of question where thinking earns its keep.

```python
import random

import anthropic
from dotenv import load_dotenv

load_dotenv(".env.local")  # loads ANTHROPIC_API_KEY
client = anthropic.Anthropic()

weather_tool = {
    "name": "get_weather",
    "description": "Get the current weather for a city.",
    "input_schema": {
        "type": "object",
        "properties": {
            "city": {"type": "string", "description": "City name"}
        },
        "required": ["city"],
    },
}

messages = [
    {
        "role": "user",
        "content": "Plan a road trip out of San Francisco with two stops, "
                   "weighing weather and drive time.",
    }
]

while True:
    response = client.messages.create(
        model="claude-opus-5",
        max_tokens=16000,
        thinking={"type": "adaptive", "display": "summarized"},  # summarized = return a summary of the reasoning
        output_config={"effort": "high"},  # low | medium | high | xhigh | max
        tools=[weather_tool],
        messages=messages,
    )

    for block in response.content:
        if block.type == "thinking":
            print(f"Thinking: {block.thinking}")
        elif block.type == "text":
            print(block.text)

    print(f"Stop reason: {response.stop_reason}")
    if response.stop_reason != "tool_use":
        break

    tool_results = []
    for block in response.content:
        if block.type == "tool_use":
            # Made-up weather. A real app would call a weather service.
            result = f"{random.randint(55, 85)}F, {random.choice(['sunny', 'cloudy', 'foggy', 'rainy'])}"
            print(f"Tool call: {block.name} {block.input} -> {result}")
            tool_results.append({"type": "tool_result", "tool_use_id": block.id, "content": result})

    # Send Claude's response back unchanged, thinking blocks included.
    messages.append({"role": "assistant", "content": response.content})
    messages.append({"role": "user", "content": tool_results})
```

Save the script as `road_trip.py` beside your `.env.local` file. Run `python road_trip.py` in the virtual environment from "The agent loop explained."

When you run this, the output is more interesting than usual. You'll see tool calls to check each city and **thinking blocks** that summarize how Claude weighs the trade-offs. A text block with the actual recommendation comes last. Claude decides on each turn whether to think, so thinking can come before the tool calls, after them, or both.

A summary of the reasoning is visible — that's the whole point.

### Why this matters in production

In a production app, this is the difference between an agent that finds problems one at a time and an agent that connects them. Take a compliance review app: toggling adaptive thinking on the auto-review call lets the agent reason *across* report sections — catching things like a wind load spec in section three that conflicts with the material spec elsewhere in the document.

![Compliance review app UI with a Thorough review checkbox enabled, running an auto-review that cross-references findings between report sections](images/965c38096451.png)

### Recap

- **Extended thinking** gives Claude room to reason before it answers. On Opus 5, the response carries a summary of that reasoning only when you ask for it.
- On Opus 5, adaptive thinking is on by default — no token budget needed. Add `"display": "summarized"` to see a summary of the reasoning in the response.
- Dial the depth with the **effort** parameter inside `output_config`: `low`, `medium`, `high` (default), `xhigh`, or `max`.
- Use it for hard, trade-off-heavy problems. Skip it for simple ones — there it just costs latency and tokens.
