# Cut the cost of tool-heavy workflows

> Source: https://academy.claude.com/courses/tool-use-with-the-messages-api/cut-the-cost-of-tool-heavy-workflows · 15 min

### Video: Cut the cost of tool-heavy workflows

<!-- visual at 00:00 skipped: title card "Cut the cost of tool-heavy workflows" -->

Your agent works, then traffic arrives and the bill becomes the bug.

<!-- diagram from video at 00:03 -->
*(on screen at 00:03: a line chart with two curves that start together at the left and both rise to the right; the gray "traffic" curve rises gently, the orange "bill" curve rises much faster and ends several times higher; a warning icon appears to the right once the bill curve is drawn; in the sketch █ is the bill curve and · the traffic curve, shapes drawn from the frame; the chart has only a thin baseline, with no axis labels, scale or numbers)*

```text
                                          bill
                                           █
                                         ██
                                       ██
                                     ██
                                   ██
                                ███                 (warning icon)
                            ████         traffic
                      ██████          ······
            █████████·················
·····················
```

Here's how you can cut the cost of tool-heavy workflows.

<!-- visual at 00:11 skipped: title card "The problem with the loop" -->

Answering the utilization question the normal way means dozens of model turns.

<!-- diagram from video at 00:15 -->
```mermaid
flowchart TB
  P["prompt<br/>Which engineers were under-utilized last month?"]
```

Call get_employee_hours for one engineer, get a timesheet back into context, call again, again, again, again, again.

<!-- diagram from video at 00:20 (rows appear one by one and the counter climbs from 19,740 to 192,000 while the rows scroll on to eng_40, twelve visible at once; at about 34 s a return-arrow icon appears under the counter and at about 36 s the name chips; the rows are a list under the prompt with the counter beside them, and the only arrows on screen are the small ones inside each row) -->
```mermaid
flowchart TB
  P["prompt<br/>Which engineers were under-utilized last month?"]
  R1["get_employee_hours(eng_01)<br/>timesheet · 2.4 KB → context"]
  R2["get_employee_hours(eng_02)<br/>timesheet · 2.4 KB → context"]
  R3["get_employee_hours(eng_03)<br/>timesheet · 2.4 KB → context"]
  R4["get_employee_hours(eng_04)<br/>timesheet · 2.4 KB → context"]
  R5["get_employee_hours(eng_05)<br/>timesheet · 2.4 KB → context"]
  R6["get_employee_hours(eng_06)<br/>timesheet · 2.4 KB → context"]
  R7["get_employee_hours(eng_07)<br/>timesheet · 2.4 KB → context"]
  R8["get_employee_hours(eng_08)<br/>timesheet · 2.4 KB → context"]
  R9["get_employee_hours(eng_09)<br/>timesheet · 2.4 KB → context"]
  R10["get_employee_hours(eng_10)<br/>timesheet · 2.4 KB → context"]
  R11["get_employee_hours(eng_11)<br/>timesheet · 2.4 KB → context"]
  R12["get_employee_hours(eng_12)<br/>timesheet · 2.4 KB → context"]
  R13["get_employee_hours(eng_13)<br/>timesheet · 2.4 KB → context"]
  R14["get_employee_hours(eng_14)<br/>timesheet · 2.4 KB → context"]
  R15["get_employee_hours(eng_15)<br/>timesheet · 2.4 KB → context"]
  R16["get_employee_hours(eng_16)<br/>timesheet · 2.4 KB → context"]
  R17["get_employee_hours(eng_17)<br/>timesheet · 2.4 KB → context"]
  R18["get_employee_hours(eng_18)<br/>timesheet · 2.4 KB → context"]
  R19["get_employee_hours(eng_19)<br/>timesheet · 2.4 KB → context"]
  R20["get_employee_hours(eng_20)<br/>timesheet · 2.4 KB → context"]
  R21["get_employee_hours(eng_21)<br/>timesheet · 2.4 KB → context"]
  R22["get_employee_hours(eng_22)<br/>timesheet · 2.4 KB → context"]
  R23["get_employee_hours(eng_23)<br/>timesheet · 2.4 KB → context"]
  R24["get_employee_hours(eng_24)<br/>timesheet · 2.4 KB → context"]
  R25["get_employee_hours(eng_25)<br/>timesheet · 2.4 KB → context"]
  R26["get_employee_hours(eng_26)<br/>timesheet · 2.4 KB → context"]
  R27["get_employee_hours(eng_27)<br/>timesheet · 2.4 KB → context"]
  R28["get_employee_hours(eng_28)<br/>timesheet · 2.4 KB → context"]
  R29["get_employee_hours(eng_29)<br/>timesheet · 2.4 KB → context"]
  R30["get_employee_hours(eng_30)<br/>timesheet · 2.4 KB → context"]
  R31["get_employee_hours(eng_31)<br/>timesheet · 2.4 KB → context"]
  R32["get_employee_hours(eng_32)<br/>timesheet · 2.4 KB → context"]
  R33["get_employee_hours(eng_33)<br/>timesheet · 2.4 KB → context"]
  R34["get_employee_hours(eng_34)<br/>timesheet · 2.4 KB → context"]
  R35["get_employee_hours(eng_35)<br/>timesheet · 2.4 KB → context"]
  R36["get_employee_hours(eng_36)<br/>timesheet · 2.4 KB → context"]
  R37["get_employee_hours(eng_37)<br/>timesheet · 2.4 KB → context"]
  R38["get_employee_hours(eng_38)<br/>timesheet · 2.4 KB → context"]
  R39["get_employee_hours(eng_39)<br/>timesheet · 2.4 KB → context"]
  R40["get_employee_hours(eng_40)<br/>timesheet · 2.4 KB → context"]
  C["input tokens<br/>192,000<br/>ILLUSTRATIVE"]
  I["(return-arrow icon)"]
  N["Amara O · Bram L · Cora M · Dev R · Esi T · Faye B"]
  P ~~~ R1 ~~~ R2 ~~~ R3 ~~~ R4 ~~~ R5 ~~~ R6 ~~~ R7 ~~~ R8 ~~~ R9 ~~~ R10 ~~~ R11 ~~~ R12 ~~~ R13 ~~~ R14 ~~~ R15 ~~~ R16 ~~~ R17 ~~~ R18 ~~~ R19 ~~~ R20 ~~~ R21 ~~~ R22 ~~~ R23 ~~~ R24 ~~~ R25 ~~~ R26 ~~~ R27 ~~~ R28 ~~~ R29 ~~~ R30 ~~~ R31 ~~~ R32 ~~~ R33 ~~~ R34 ~~~ R35 ~~~ R36 ~~~ R37 ~~~ R38 ~~~ R39 ~~~ R40
  P ~~~ C ~~~ I ~~~ N
```

Every intermediate result lands in the context window, and you pay for all of it on every subsequent turn.

The model reads kilobytes of timesheets to produce one short list.

<!-- visual at 00:39 skipped: title card "Programmatic tool calling" -->

Programmatic tool calling flips it.

<!-- diagram from video at 00:42 -->
```mermaid
flowchart LR
  C["Claude"]
```

Claude writes a Python script inside the code execution sandbox, and that script calls your tools in a loop.

<!-- diagram from video at 00:46 -->
*(on screen at 00:46, an arrow from "Claude" to a dashed box "sandbox" with a code card)*

```python
short = []
for eng in engineers:          # 40
    r = get_employee_hours(eng)
    if r["utilization"] < 0.7:
        short.append(r["name"])
print(short)
```

The intermediate results flow through the script, not the context window.

<!-- diagram from video at 00:49 (the line `r = get_employee_hours(eng)` is highlighted; dots move along the plain line that joins the sandbox to "your tools") -->
```mermaid
flowchart LR
  C["Claude"] --> S["sandbox<br/>r = get_employee_hours(eng)"] --- T["your tools"]
```

So only the final output reaches the model.

<!-- diagram from video at 00:56 (`print(short)` is highlighted) -->
```mermaid
flowchart LR
  C["Claude"] --> S["sandbox<br/>print(short)"] --- T["your tools"]
  S --> O["stdout<br/>['Amara O', 'Bram L', …]"]
```

The setup is your normal tool definition plus one field: allowed_callers, which points at the code execution tool.

<!-- diagram from video at 00:59 (typed in, complete by about 61 s) -->
*(on screen at 00:59, a tool definition)*

```python
{
    "name": "get_employee_hours",
    "description": (
        "Returns one engineer's hours for the month as JSON: "
        '{"name": str, "billable_hours": float, "utilization": float 0-1}'
    ),
    "input_schema": {...},
    "allowed_callers": ["code_execution_20260120"],
}
```

<!-- diagram from video at 01:03 (the `"input_schema"` and `"allowed_callers"` lines highlighted, and a second block with its `"type"` line highlighted) -->
*(on screen at 01:03, a second block under the definition, with the note "AS OF SEPTEMBER 2026")*

```python
tools=[
    {"type": "code_execution_20260120", "name": "code_execution"},
    get_employee_hours,
]
```

Current identifier in the tool reference.

<!-- diagram from video at 01:07 -->
```mermaid
flowchart LR
  D["Docs › Tool use › Tool reference"]
```

Make sure that you document each tool's output JSON shape in this description, because Claude's script is going to json.loads your result, and it can only parse what it knows the shape of.

<!-- on-screen at 01:09 -->
*(on screen at 01:09, the highlight moves to the two description lines of the tool definition)*

<!-- diagram from video at 01:14 -->
```mermaid
flowchart LR
  J["json.loads(result)"]
```

<!-- visual at 01:19 skipped: title card "Let's run both" -->

<!-- on-screen at 01:22 -->
*(on screen at 01:22, a terminal with an empty prompt)*

So let's run this normal loop first, the classic way.

<!-- on-screen at 01:26 -->
*(on screen at 01:26, `python cost_utilization.py --classic` runs; a live panel counts the turns)*

```text
((.venv) ) ➜  meridian-tools git:(main) ✗ python cost_utilization.py --classic

Classic loop — one lookup per turn (parallel tool use is switched off on purpose: this
is the serial loop most agents actually ship, and the shape of any workflow whose calls
depend on earlier results): every timesheet lands in the context window, and the
conversation re-reads itself on every turn.

╭──────────────────────────── Classic loop ────────────────────────────╮
│                                                                      │
│  one tool call per turn — every timesheet lands in the context window and gets
│  re-read on every later turn                                         │
│                                                                      │
│  Model turn                    1  tool calls so far: 1               │
│  Input tokens this turn      606                                     │
│  Input tokens so far         606                      of 1.2M        │
│  Running cost            $0.0021                                     │
│                                                                      │
│  → list_employees()  →  664 chars into context                       │
│                                                                      │
╰─────────────────────────── claude-sonnet-5 ──────────────────────────╯
```

40 engineers, 40 tool calls, and 40 timesheets accumulating in context. Now watch the input token counter climb. On every turn as the conversation rereads itself.

*(on screen at about 93 s, the counter has climbed and a bar fills toward "of 1.2M"; at about 95 s a zoom shows turn 27, at about 98 s turn 35 with the bar turned pink)*

```text
  Model turn                   20  tool calls so far: 20
  Input tokens this turn   24,422
  Input tokens so far     240,671                      of 1.2M
  Running cost            $0.4985

  → get_employee_hours('Judah K')       →  3,026 chars into context
```

Yeah, look at that.

<!-- on-screen at 01:40 -->
*(on screen at 01:40, the answer prints, the "Total" line boxed in red)*

```text
Answer:
I checked all 39 engineers on the roster for June 2026 (billable hours ÷ 160 available
hours each). Six engineers fell below 70% utilization:

| Engineer | Billable Hours | Utilization |
|---|---|---|
| Theo V           | 67 / 160 | 41.9% |
| Dana K          | 68 / 160 | 42.5% |
| Farah N       | 73 / 160 | 45.6% |
| Duncan F    | 77 / 160 | 48.1% |
| Caleb F         | 80 / 160 | 50.0% |
| Odessa F      | 87 / 160 | 54.4% |

All other 33 engineers on the roster were at or above 70% utilization for the month. Let
me know if you'd like a breakdown of any of these individuals' weekly entries (e.g.,
PTO, overhead, or specific project gaps) to understand the cause of the lower
utilization.

Total: 42 API calls, 41 tool calls, 1,124,799 input tokens, $2.29

Saved:
/Users/[user]/Videos/tooluse201/meridian-tools/results/20260917_110949_cost_class
ic.json
((.venv) ) ➜  meridian-tools git:(main) ✗
```

The classic run miscounts the roster, but both runs land on the same six names.

<!-- on-screen at 01:46 -->
*(on screen at 01:46, `python cost_utilization.py --programmatic` is typed)*

Now, programmatically, Claude writes one script.

<!-- on-screen at 01:49 -->
*(on screen at 01:49, the second run starts)*

```text
((.venv) ) ➜  meridian-tools git:(main) ✗ python cost_utilization.py --programmatic

Programmatic tool calling — Claude's script loops over the roster inside the sandbox;
timesheets flow through the script, not the context window:

╭────────────────────── Programmatic tool calling ─────────────────────╮
│                                                                      │
│  Claude's script loops over the roster inside the sandbox — timesheets flow
│  through the script, not the context window                          │
│                                                                      │
│  Model turn                    2  tool calls so far: 41              │
│  Input tokens this turn    4,538                                     │
│  Input tokens so far       8,908                      of 1.2M        │
│  Running cost            $0.0240                                     │
│                                                                      │
│  → 40 get_employee_hours calls from the paused script  →  results go back into
│  the sandbox, not the context                                        │
│                                                                      │
╰─────────────────────────── claude-sonnet-5 ──────────────────────────╯
```

It loops over the engineers. It calls a tool. It filters below the threshold and prints just that short list right here.

<!-- on-screen at 01:55 -->
*(on screen at 01:55, the answer prints; from about 117 s a zoom moves over the table)*

```text
Answer:
There's a clear gap between the bottom six engineers and everyone else (who are all
above ~74%). After checking all 40 engineers on the roster, **6 were under 70%
utilization** in June 2026:

| Engineer | Billable Hours | Utilization |
|---|---|---|
| Theo V           | 67 / 160 | **41.9%** |
| Dana K          | 68 / 160 | **42.5%** |
| Farah N       | 73 / 160 | **45.6%** |
| Duncan F    | 77 / 160 | **48.1%** |
| Caleb F         | 80 / 160 | **50.0%** |
| Odessa F      | 87 / 160 | **54.4%** |

All other 34 engineers were at 74.4% utilization or higher (available hours were 160 for
everyone), so the six above represent the full list of engineers falling below the 70%
threshold.

Total: 3 API calls, 41 tool calls, 28,486 input tokens, $0.0667

Saved:
/Users/[user]/Videos/tooluse201/meridian-tools/results/20260917_111006_cost_progr
ammatic.json
((.venv) ) ➜  meridian-tools git:(main) ✗
```

The script runs in the sandbox and 40 results flow through it. And the model sees six names. One, two, three, four, five, six. But the token counter barely moves. Now, while a programmatic call is paused waiting on one of your tool results, include the container ID on the follow-up request and know that a pending call times out after a few minutes.

<!-- on-screen at 02:06 -->
*(on screen at 02:06, a light card over the terminal, "FOLLOW-UP WHILE THE CALL IS PAUSED", its middle line highlighted)*

```python
resp = client.messages.create(
    ..., container=container_id)
container_id = resp.container.id
```

<!-- on-screen at 02:09 -->
*(on screen at 02:09, a third command is typed)*

```text
((.venv) ) ➜  meridian-tools git:(main) ✗ python make_dashboard.py cost results/20260917
_110949_cost_classic.json results/20260917_111006_cost_programmatic.json
```

Cool.

<!-- on-screen at 02:18 -->
*(on screen at 02:18, it runs and prints a path ending `meridian-tools/dashboards/token_cost.html`)*

So we got this token cost right here. Let's go ahead and open it.

<!-- diagram from video at 02:22 (an HTML bar chart; the y-axis labels are cut at the left) -->
*(on screen at 02:22, the dashboard: a tall blue bar "1,124,799" for the classic loop next to a thin green bar "28,486" for the programmatic run)*

```text
Total input tokens to answer
Programmatic tool calling routes intermediate results through the sandbox, not the context window.
Classic loop   Programmatic

1,124,799   28,486
Input tokens

Generated from 20260917_110949_cost_classic.json, 20260917_111006_cost_programmatic.json. Costs from real usage blocks.
```

And you can see right here that our classic loop takes way more input tokens by an order of magnitude versus the programmatic one. The saving is this big because the 40 lookups don't depend on each other. When each call needs Claude to reason over the last result, programmatic calling helps a lot less.

<!-- visual at 02:43 skipped: title card "The one-line quick win" -->

Now prompt caching can work on your tools.

<!-- diagram from video at 02:46 (a list of 14 rows and, beside it, five tall beige bars side by side under the heading "re-sent on every request"; from about 169 s the bars turn pink one after another, each then labeled "~9k tok", all five by about 174 s; no arrows) -->
```mermaid
flowchart LR
  subgraph L["14 tool definitions"]
    direction TB
    T1["tool_01"] ~~~ T2["tool_02"] ~~~ T3["tool_03"] ~~~ T4["tool_04"] ~~~ T5["tool_05"] ~~~ T6["tool_06"] ~~~ T7["tool_07"] ~~~ T8["tool_08"] ~~~ T9["tool_09"] ~~~ T10["tool_10"] ~~~ T11["tool_11"] ~~~ T12["tool_12"] ~~~ T13["tool_13"] ~~~ T14["tool_14"]
  end
  subgraph R["re-sent on every request"]
    B1["~9k tok"] ~~~ B2["~9k tok"] ~~~ B3["~9k tok"] ~~~ B4["~9k tok"] ~~~ B5["~9k tok"]
  end
  L ~~~ R
  R ~~~ N["ILLUSTRATIVE"] ~~~ D["(dollar icon)"]
```

Your tool definitions are re-sent on every request and a 14-tool agent re-pays for them every single time.

So put cache_control on the last tool in the list and the whole tools prefix caches.

<!-- diagram from video at 02:56 (typed in, the last tool line highlighted, complete by about 178 s) -->
*(on screen at 02:56, a code slide)*

```python
tools=[
    lookup_project_status,
    get_employee_hours,
    # … 11 more
    {**queue_stamp_request, "cache_control": {"type": "ephemeral"}},
]
```

One thing though is that the cache invalidates through the tools, system, messages prefix in that order.

<!-- diagram from video at 03:00 (a green cache icon and dark chips under the code, `tools` → `system`, and at about 184 s → `messages`) -->
```mermaid
flowchart LR
  T["tools"] --> S["system"] --> M["messages"]
```

So rewriting any tool definition busts the hit. So we have one line of code here. Watch the before-and-after input cost across eight real queries.

<!-- diagram from video at 03:12 (a horizontal bar chart: one gray bar with its row label and its price; no axis) -->
```mermaid
flowchart TB
  H["Input cost · 8 queries · 14 tool definitions"]
  H ~~~ A["Without caching<br/>27,691 input tokens<br/>$0.0554"]
```

<!-- diagram from video at 03:16 (a second, much shorter green bar in three segments with a legend under it; no axis and no arrows; at about 197 s the note line and the small footer appear) -->
```mermaid
flowchart TB
  H["Input cost · 8 queries · 14 tool definitions"]
  H ~~~ A["Without caching<br/>27,691 input tokens<br/>$0.0554"]
  A ~~~ W["With caching<br/>27,691 input tokens<br/>$0.0154<br/>72% less"]
  W ~~~ U["1,251 uncached"]
  W ~~~ CW["3,305 cache write"]
  W ~~~ CR["23,135 cache read"]
  CW ~~~ N["On Claude Sonnet 5, reading from the cache costs a tenth of the normal input price."]
  N ~~~ F["CLAUDE-SONNET-5 · INPUT TOKENS ONLY · PRICES AS OF SEPTEMBER 2026"]
```

Programmatic tool calling routes intermediate results through a sandbox script, so the model only sees the final answer.

<!-- diagram from video at 03:20 (recap tile 1) -->
```mermaid
flowchart LR
  A["(box icon)<br/>Intermediate results route through a sandbox script"]
```

Document your output shapes, carry the container ID while paused, and cache your tool definitions with one cache_control line.

<!-- diagram from video at 03:27 -->
```mermaid
flowchart LR
  A["(box icon)<br/>Intermediate results route through a sandbox script"] ~~~ B["(code icon)<br/>Document output shapes; carry the container ID"]
```

<!-- diagram from video at 03:32 -->
```mermaid
flowchart LR
  A["(box icon)<br/>Intermediate results route through a sandbox script"] ~~~ B["(code icon)<br/>Document output shapes; carry the container ID"] ~~~ C["(cache icon)<br/>Cache tool definitions with one line<br/>cache_control"]
```

The bill was the bug, but these two knobs are the patch.

<!-- diagram from video at 03:35 -->
```mermaid
flowchart LR
  B["the bug<br/>the bill"]
```

<!-- diagram from video at 03:37 -->
```mermaid
flowchart LR
  B["the bug<br/>the bill"] --> P["the patch<br/>programmatic tool calling<br/>prompt caching on tools"]
```

<!-- visual at 03:39 skipped: end card "claude.com/courses" -->

**Summary:** An agent that uses tools sends everything again on every request. Programmatic tool calling and prompt caching each cut a different part of its cost.

> **Update:** The demo in this video was recorded in September 2026. It ran on Claude Sonnet 5 (`claude-sonnet-5`). Results may differ on newer models.

**An agent that uses tools sends everything again on every request, so its cost grows with each tool call.** Each request carries the tool definitions, the system prompt, the question, and every tool result so far. Those are its input tokens, and each one is billed.

Programmatic tool calling and prompt caching both cut that cost.

Meridian is a fictional engineering consultancy with 40 engineers. Its agent got one question: Which engineers were under 70% utilization in June 2026? The agent had two tools. `list_employees` returns the roster, and `get_employee_hours` returns one engineer's timesheet.

Answering that question took the agent 42 requests and 1,124,799 input tokens. The whole run cost $2.29 in tokens.

### Measure the input tokens in each request

**Print `usage.input_tokens` each time a response comes back, because those counts show you where the cost is.**

```python
resp = client.messages.create(...)
print(resp.usage.input_tokens, "input tokens")
```

Meridian's agent runs a classic loop, where each response asks for one tool call. Here are two of its counts.

| Request | What it carries | Input tokens |
| --- | --- | --- |
| Request 1 | Tool definitions, system prompt, and question | 606 |
| Request 37 | The same, plus 36 earlier tool results | 47,905 |

Request 1 carries only what every request sends. Later requests add tool calls and their results. Compare the two counts to see which part grew.

### Keep tool results out of what Claude reads

With [programmatic tool calling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling#how-programmatic-tool-calling-works), Claude writes a script that calls your tools, and the code execution tool runs it in a container. **Only what the script prints reaches Claude.** Meridian's 40 timesheets stay with the script, and Claude gets its short printout.

**Check your tools and your model first.** As of October 2026, programmatic tool calling [doesn't support tools marked `strict: true`](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling#constraints-and-limitations). It also doesn't support `disable_parallel_tool_use`, the `tool_choice` setting that limits Claude to one tool call in each response. `tool_choice` can't force Claude to call a tool from the script.

Claude Haiku 4.5 doesn't support the feature. The feature runs on the Claude API, Claude Platform on AWS, and Microsoft Foundry deployments hosted on Anthropic.

Turning on programmatic tool calling takes four changes.

1. **Add the code execution tool to your `tools` list.**
2. **Mark the tools the script may call.** Give each one an `allowed_callers` field that names the code execution tool at [version `code_execution_20260120` or later](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference).
3. **Send the container's ID back.** Read it from each response that stops for a tool call, and send it with the request that returns your tool results.
4. **Describe each tool's result.** Say in the description what shape it takes, because the script has to parse it. Here's Meridian's description for `get_employee_hours`.

`Returns one engineer's hours for the month as JSON: {"name": str, "billable_hours": float, "utilization": float 0-1}`

Here's Meridian's loop after these changes.

```python
CODE_EXECUTION = "code_execution_20260120"
TOOLS = [
    {"type": CODE_EXECUTION, "name": "code_execution"},
    {**LIST_EMPLOYEES, "allowed_callers": [CODE_EXECUTION]},
    {**GET_EMPLOYEE_HOURS, "allowed_callers": [CODE_EXECUTION]},
]

messages = [{"role": "user", "content": QUESTION}]
container = None
while True:
    resp = client.messages.create(
        model="claude-sonnet-5", max_tokens=4096,
        tools=TOOLS, messages=messages, container=container,
    )
    print(resp.usage.input_tokens, "input tokens")
    if resp.stop_reason not in ("tool_use", "pause_turn"):
        break
    container = resp.container.id
    messages.append({"role": "assistant", "content": resp.content})
    if resp.stop_reason == "tool_use":
        messages.append({"role": "user", "content": run_tools(resp)})
print("".join(b.text for b in resp.content if b.type == "text"))
```

- `LIST_EMPLOYEES` and `GET_EMPLOYEE_HOURS` are Meridian's tool definitions.
- Your own `run_tools` runs each tool call and returns the results.
- On `pause_turn`, the loop sends the response back and continues.

When the script calls a tool, the response's `stop_reason` is `"tool_use"`. Your code runs the tool, and the result goes to the script, not to Claude. The script can run tools in parallel, so one response can hold more than one tool call.

Here's the same question answered both ways.

| Run | Requests | Tool calls | Input tokens | Token cost |
| --- | --- | --- | --- | --- |
| Classic loop | 42 | 41 | 1,124,799 | $2.29 |
| Programmatic tool calling | 3 | 41 | 28,486 | $0.0667 |

*Both runs used the same question, the same tools, and `claude-sonnet-5`. Costs use [prices as of September 2026](https://claude.com/pricing), and code execution time is billed separately from tokens.*

Programmatic tool calling fits lookups that don't depend on each other. It helps little when Claude has to reason over each result before it makes the next tool call.

### Cache tool definitions that repeat

With prompt caching, the API stores the prefix of your request, the part up to a cache point you mark. Reading that prefix again costs far less.

A second Meridian agent has 14 tools, and their definitions come to 3,305 tokens that every request sends again.

**Mark the cache point by putting `cache_control` on the last tool, and the whole list is cached.** That takes one line:

```python
TOOLS[-1]["cache_control"] = {"type": "ephemeral"}
```

On Claude Sonnet 5, reading the prefix costs [a tenth of the normal input price](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing). Writing it costs 1.25 times the normal input price.

The cached prefix lasts five minutes by default, and each use renews it. For requests further apart, add `"ttl": "1h"` to `cache_control` to keep it for an hour. Writing a one-hour cache costs [twice the normal input price](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing).

Meridian ran the same eight questions with the cache and without it. Its total input cost fell from $0.0554 to $0.0154.

With [automatic caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#automatic-caching), you put one `cache_control` field at the top level of the request, and the API places the cache point for you.

Watch for three things once caching is on:

1. Change any tool definition and you lose the whole cache.
2. On Sonnet 5, a cached prefix has to be at least 1,024 tokens. When it's shorter, nothing is cached and no error says so.
3. With caching on, `input_tokens` leaves out the cached prefix, so a request's true total is `input_tokens`, `cache_read_input_tokens`, and `cache_creation_input_tokens` added together.

### Combine the features where they fit

Add them in this order.

1. **Start with caching.** It takes one line.
2. **Test programmatic tool calling.** Run some of your usual traffic with and without `allowed_callers`, then compare each run's billed input tokens.

For each of the two Meridian requests below, find the part that holds most of the input tokens, then pick the feature that cuts it.

Exercise: bars on two cards show how input tokens split by source, for one recorded request late in a long agent run and an average request from another agent's run. Pick whether programmatic tool calling, prompt caching, or neither saves the most, with feedback.

The numbers come from Meridian's recorded runs in September 2026. Nothing on this page calls Claude.

The bars on each card split a Meridian agent's input tokens by where they come from. Read the bars, then answer the question under them.

The classic loop, request 37 of 42

47,905 input tokens

In the classic loop each response asks for one tool call, and every timesheet is sent again with every later request. The tool calls don't depend on each other.

- Sent with every request: tool definitions, system prompt, and question606 (1%)
- Added by earlier requests47,299 (99%)

Request 1 held only what every request sends, and that came to 606 tokens.

Which feature saves the most on this request's input tokens?

Programmatic tool calling

Prompt caching

Neither

A Meridian agent with 14 tools, an average request

3,461 input tokens

All 14 tool definitions go out with every request.

- Tool definitions3,305 (95%)
- System prompt and question156 (5%)

The tool definitions come to 3,305 tokens.

Which feature saves the most on this request's input tokens?

Programmatic tool calling

Prompt caching

Neither

Clear picks

*(interactive: all states captured from the page)*

#### Card 1 (the classic loop) — Programmatic tool calling

Right. Programmatic tool calling keeps the 99% away from Claude.

#### Card 1 (the classic loop) — Prompt caching

A cache point on the last tool covers only the tool definitions in the 1%, and they're too short to cache. Caching the earlier tool results too would still bill them at a tenth of the normal input price on Claude Sonnet 5. Programmatic tool calling keeps the 99% out.

#### Card 1 (the classic loop) — Neither

The 99% came from lookups that don't depend on each other, so programmatic tool calling fits.

#### Card 2 (14 tools) — Programmatic tool calling

This request has no tool results to keep out.

#### Card 2 (14 tools) — Prompt caching

Right, because tool definitions are 95% of this request.

#### Card 2 (14 tools) — Neither

The 95% repeats on every request, so caching it cuts the cost.

#### After both right picks

Each request had one part that held most of its input tokens. The feature that cuts that part saves the most.

### Key takeaways

- Every request sends everything again, so you pay for old tool results over and over.
- Print `usage.input_tokens` each time a response comes back, so you know which part of the request costs the most.
- Start with caching. Add `cache_control` to the last tool in your list.
- When your tool calls don't depend on each other, set up programmatic tool calling with the code execution tool and `allowed_callers`. Send the container's ID with every later request.
