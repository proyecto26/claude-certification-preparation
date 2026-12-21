# Parallel tool calling: Cut the latency

> Source: https://academy.claude.com/courses/tool-use-with-the-messages-api/parallel-tool-calling · 10 min

### Video: Parallel tool calling: Cut the latency

<!-- visual at 00:00 skipped: title card "Parallel tool calling: cut the latency" -->

Most agents accidentally switch off their biggest latency win.

<!-- diagram from video at 00:03 (the chain builds) -->
```mermaid
flowchart LR
  A["create_drawing"] --> B["submit_for_review"] --> C["notify_client"]
```

When tools don't depend on each other, how can we just run them all at the same time?

<!-- diagram from video at 00:07 (three separate chips with check icons; a lightning icon under the middle one) -->
```mermaid
flowchart TB
  subgraph S[" "]
    direction LR
    A["create_drawing"] --> B["submit_for_review"] --> C["notify_client"]
  end
  subgraph P[" "]
    direction LR
    P1["get_project_status"] ~~~ P2["get_site_weather"] ~~~ P3["get_permit_state"]
  end
  S ~~~ P
  P2 ~~~ L["(lightning icon)"]
```

Say our agent checks whether a job site is ready: project status, weather, and permit state. Three lookups that don't depend on one another.

<!-- visual at 00:21 skipped: title card "Three calls, one turn" -->

Claude 4 and later can emit multiple tool_use blocks in a single turn by default.

<!-- diagram from video at 00:24 -->
*(on screen at 00:24, code slide labeled "assistant turn")*

```json
"content": [
  {"type": "tool_use", "id": "toolu_01", "name": "get_project_status",
   "input": {"job_number": "MEG-2026-0142"}},
  {"type": "tool_use", "id": "toolu_02", "name": "get_site_weather",
   "input": {"site": "Riverside"}},
  {"type": "tool_use", "id": "toolu_03", "name": "get_permit_state",
   "input": {"permit_id": "P-88213"}}
]
```

<!-- on-screen at 00:26 -->
*(on screen at 00:26, the three `{"type": "tool_use", …` lines highlighted)*

Three independent lookups become one model turn with three tool calls, and your handler runs them concurrently.

<!-- diagram from video at 00:29 (spinners, then check icons) -->
```mermaid
flowchart LR
  C["assistant turn"] --> T1["get_project_status"]
  C --> T2["get_site_weather"]
  C --> T3["get_permit_state"]
```

But a couple things that people get wrong here. First, the off switch. disable_parallel_tool_use lives inside tool_choice, not at the top level.

<!-- diagram from video at 00:37 -->
*(on screen at 00:37, code slide)*

```python
client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1024,
    tools=tools,
    disable_parallel_tool_use=True,
    messages=messages,
)
```

<!-- on-screen at 00:40 -->
*(on screen at 00:40, a second code slide to the right, the `tool_choice` lines highlighted, then a check icon under it)*

```python
client.messages.create(
    model="claude-sonnet-5",
    max_tokens=1024,
    tools=tools,
    tool_choice={"type": "auto",
                 "disable_parallel_tool_use": True},
    messages=messages,
)
```

So passing it at the top level just errors out.

<!-- on-screen at 00:44 -->
*(on screen at 00:44, in the first slide the line `disable_parallel_tool_use=True,` is highlighted and an x icon appears under it)*

Second, and this one quietly ruins agents, return all the tool results in a single user message.

<!-- diagram from video at 00:46 (a check icon under the card) -->
```mermaid
flowchart LR
  U["user<br/>tool_result · get_project_status<br/>tool_result · get_site_weather<br/>tool_result · get_permit_state"]
```

If you split them across messages, well, Claude learns from the conversation shape that tools come back one at a time, and it starts serializing calls that could have run together.

<!-- diagram from video at 00:53 (then an x icon) -->
```mermaid
flowchart LR
  U["user<br/>tool_result · get_project_status<br/>tool_result · get_site_weather<br/>tool_result · get_permit_state"]
  subgraph X[" "]
    direction TB
    U1["user<br/>tool_result · get_project_status"] ~~~ U2["user<br/>tool_result · get_site_weather"] ~~~ U3["user<br/>tool_result · get_permit_state"]
  end
  U ~~~ X
  X ~~~ R["get_project_status"]
  R --> R2["get_site_weather"] --> R3["get_permit_state"]
```

A system prompt nudge helps too.

<!-- diagram from video at 01:03 -->
*(on screen at 01:03, a card labeled "system prompt")*

```text
For maximum efficiency, whenever you need to perform multiple independent operations, invoke all relevant tools simultaneously rather than sequentially.
```

Something along the lines of: "For maximum efficiency, whenever you need multiple independent operations, invoke all relevant tools simultaneously." Okay, so why don't we race it?

<!-- visual at 01:13 skipped: title card "Let's race it" -->

<!-- on-screen at 01:16 -->
*(on screen at 01:16, terminal, command typed: `python parallel_site_check.py MEG-2026-0142 --disable-parallel`)*

3.4 seconds.

<!-- on-screen at 01:20 -->
*(on screen at 01:20, the off-switch note prints and `turn 1 @   3.4s  →  get_project_status` appears, the `3.4s` highlighted)*

7.3 seconds.

<!-- on-screen at 01:26 -->
*(on screen at 01:26, zoom on the turn lines as turns 2 and 3 arrive)*

11.8. We have the same site-readiness questions.

All right, there we go.

<!-- on-screen at 01:29 -->
*(on screen at 01:29, turn 4 `(final answer)` and the `Turns: 4, timeline: …` line print)*

So that's sequential where Claude calls project status.

<!-- on-screen at 01:33 -->
*(on screen at 01:33, zoom out; the sequential run complete)*

```text
((.venv) ) ➜  meridian-tools git:(video-3) ✗ python parallel_site_check.py MEG-2026-0142 --disable-parallel
tool_choice = {'type': 'auto', 'disable_parallel_tool_use': True} — the off-switch lives INSIDE tool_choice, not
top-level.

  turn 1 @   3.4s  →  get_project_status
  turn 2 @   7.3s  →  get_site_weather
  turn 3 @  11.8s  →  get_permit_state
  turn 4 @  19.9s  →  (final answer)
Turns: 4, timeline: [{'turn': 1, 'tool_use_blocks': ['get_project_status'], 't': 3.38}, {'turn': 2, 'tool_use_blocks':
['get_site_weather'], 't': 7.32}, {'turn': 3, 'tool_use_blocks': ['get_permit_state'], 't': 11.82}, {'turn': 4,
'tool_use_blocks': [], 't': 19.93}]
((.venv) ) ➜  meridian-tools git:(video-3) ✗
```

Wait, calls weather. Wait, calls permit. Wait.

<!-- on-screen at 01:36 -->
*(on screen at 01:36, zoom on the turn lines and the timeline; `19.9s` selected)*

And you can see right here, we got like 20 seconds there.

<!-- on-screen at 01:42 -->
*(on screen at 01:42, zoom out; at about 103.5 s the next command is typed: `python parallel_site_check.py MEG-2026-0142`)*

It has to do one round trip per call. Then we have parallel. Let's see how fast that takes.

<!-- on-screen at 01:50 -->
*(on screen at 01:50, "Parallel run ..." and `turn 1 @   4.1s  →  get_project_status, get_site_weather, get_permit_state`)*

Okay. So turn one is doing all three right here.

<!-- on-screen at 01:53 -->
*(on screen at 01:53, zoom on the turn 1 line, the three tool names selected)*

And there you go. 10 seconds.

<!-- on-screen at 01:57 -->
*(on screen at 01:57, turn 2 `(final answer)` and the race table print)*

So we halved our time right here.

<!-- on-screen at 01:59 -->
*(on screen at 01:59, zoom out; the run complete)*

```text
((.venv) ) ➜  meridian-tools git:(video-3) ✗ python parallel_site_check.py MEG-2026-0142

Parallel run ...
  turn 1 @   4.1s  →  get_project_status, get_site_weather, get_permit_state
  turn 2 @  10.8s  →  (final answer)
         Site-readiness race — MEG-2026-0142
┌────────────┬─────────────┬────────────┬────────────┐
│ Mode       │ Model turns │ Tool calls │ Wall-clock │
├────────────┼─────────────┼────────────┼────────────┤
│ sequential │           4 │          3 │      19.9s │
│ parallel   │           2 │          3 │      10.8s │
└────────────┴─────────────┴────────────┴────────────┘
Speedup: 1.8x — the wall clock collapses to the slowest single call.
Saved: /Users/[user]/Videos/tooluse201/meridian-tools/results/20260916_111818_race.json
((.venv) ) ➜  meridian-tools git:(video-3) ✗
```

So you can see here that we have three tool_use blocks that are happening right here.

<!-- on-screen at 02:01 -->
*(on screen at 02:01, zoom on the turn 1 line, the three tool names selected again; then zoom on the table)*

They're all happening at the exact same time. And all three results go back to the one message.

<!-- on-screen at 02:07 -->
*(on screen at 02:07, zoom out to the full terminal)*

If you don't need any custom batching logic or anything like that, well, you can use the Tool Runner over here instead, which will handle this entire tool use loop for you.

<!-- on-screen at 02:10 -->
*(on screen at 02:10, VS Code, split editor: left `parallel_site_check.py`, right `site_readiness_runner.py`; zoom on the left pane, lines 228–250, the `if args.disable_parallel:` branch selected)*

<!-- on-screen at 02:15 -->
*(on screen at 02:15, the camera pans to the right pane; `tool_runner` selected on line 68)*

<!-- on-screen at 02:19 -->
*(on screen at 02:19, zoom out to the full window. Left pane, `parallel_site_check.py`, lines 227–253; lines 227, 237 and 238 run off the right edge)*

```python
            save_race(runs, pid, model, replayed_from=Path(args.repla
        return

    client = anthropic.Anthropic(max_retries=3, timeout=45.0)
    from meridian import DB
    city = DB["projects"][args.project_id]["site"]

    if args.disable_parallel:
        console.print(OFF_SWITCH_NOTE)
        run = run_mode(client, args.project_id, city, "parallel",
                       tool_choice={"type": "auto", "disable_parallel_
        console.print(f"Turns: {run['api_calls']}, timeline: {run['timeline']
        return

    runs = {}
    for mode in [args.only] if args.only else ["sequential", "parallel"]:
        console.print(f"\n[bold]{mode.title()} run[/bold] ...")
        runs[mode] = run_mode(client, args.project_id, city, mode)

    if len(runs) == 2:
        print_race(runs, args.project_id)
        save_race(runs, args.project_id, MODEL)

__name__ == "__main__":
    main()
```

*(right pane, `site_readiness_runner.py`, lines 59–86; several lines run off the right edge)*

```python
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("project_id", nargs="?", default="MEG-2026-0142
    args = ap.parse_args()
    city = DB["projects"][args.project_id]["site"]

    client = anthropic.Anthropic(max_retries=3, timeout=45.0)
    t0 = time.perf_counter()

    runner = client.beta.messages.tool_runner(
        model="claude-sonnet-5",
        max_tokens=2000,
        system="You assess site readiness for Meridian field work.",
        tools=[project_status, site_weather, permit_state],
        messages=[{"role": "user", "content":
                   f"Is {args.project_id} ready for field work this week? "
                   f"Check project status, the weather at {city}, and permi
    )

    # Each iteration is one model turn; the runner executes the tool calls
    # in between and stops when Claude answers without calling a tool.
    for turn, message in enumerate(runner, 1):
        calls = [b.name for b in message.content if b.type == "tool_use"]
        elapsed = time.perf_counter() - t0
        print(f"turn {turn} @ {elapsed:4.1f}s  ->  {', '.join(calls) or '(f

    print()
    print("".join(b.text for b in message.content if b.type == "tex
```

<!-- visual at 02:21 skipped: title card "When not to parallelize" -->

Dependent side effects should run in sequence.

<!-- diagram from video at 02:24 -->
```mermaid
flowchart LR
  A["reserve_crew"] --> B["schedule_pour"]
```

And that's your call to make in your loop, not the model's. If step two only makes sense after step one succeeds, well, run them in order. And if you skip a call because an earlier one failed, well, still return a tool_result for it with is_error: true.

<!-- diagram from video at 02:37 (reserve_crew outlined in red with an x icon, schedule_pour dimmed; a code slide types in below) -->
```mermaid
flowchart LR
  A["reserve_crew<br/>(x icon)"] --> B["schedule_pour"]:::dim
  classDef dim opacity:0.4
```

<!-- on-screen at 02:40 -->
*(on screen at 02:40, the code slide complete, the second result highlighted)*

```json
{"role": "user", "content": [
  {"type": "tool_result", "tool_use_id": "toolu_01",
   "is_error": true,
   "content": "reserve_crew failed: no crew available 03/14"},
  {"type": "tool_result", "tool_use_id": "toolu_02",
   "is_error": true,
   "content": "schedule_pour skipped: reserve_crew did not succeed"}
]}
```

Because Claude needs to know that the call just didn't happen.

<!-- diagram from video at 02:45 -->
*(on screen at 02:45: three gray timeline bars, one per row, staggered one after another, each starting about where the bar above it ends; the label is printed inside each bar; the sketch is drawn from the frame, bar lengths and positions approximate; the screen has no axis, scale or numbers)*

```text
get_project_status  ████████████████████████████
get_site_weather                               ███████████████████
get_permit_state                                                 ████████████████████████
```

Claude can call multiple tools per turn, and your job is to not accidentally train it out of the habit. Keep disable_parallel_tool_use inside tool_choice.

<!-- diagram from video at 02:56 (recap tile 1) -->
```mermaid
flowchart LR
  A["(toggle icon)<br/>The off switch lives inside<br/>tool_choice"]
```

Return all results in one message.

<!-- diagram from video at 03:00 -->
```mermaid
flowchart LR
  A["(toggle icon)<br/>The off switch lives inside<br/>tool_choice"] ~~~ B["(chat icon)<br/>All results in one user message"]
```

Run dependent side effects sequentially by choice.

<!-- diagram from video at 03:02 -->
```mermaid
flowchart LR
  A["(toggle icon)<br/>The off switch lives inside<br/>tool_choice"] ~~~ B["(chat icon)<br/>All results in one user message"] ~~~ C["(arrow icon)<br/>Dependent side effects: sequential by choice"]
```

And reach for the Tool Runner when you don't need a custom loop.

<!-- diagram from video at 03:05 -->
```mermaid
flowchart LR
  A["(toggle icon)<br/>The off switch lives inside<br/>tool_choice"] ~~~ B["(chat icon)<br/>All results in one user message"] ~~~ C["(arrow icon)<br/>Dependent side effects: sequential by choice"] ~~~ D["(wrench icon)<br/>Tool Runner when you don't need a custom loop"]
```

One parameter, one message-shape rule, and a query that used to wait on three calls in a row now only waits on the slowest one.

<!-- diagram from video at 03:09 -->
*(on screen at 03:09: sequential, the same three gray bars again, staggered, each starting about where the bar above it ends; sketch drawn from the frame, lengths approximate; no axis, scale or numbers)*

```text
get_project_status  ████████████████████████████
get_site_weather                               ███████████████████
get_permit_state                                                 ████████████████████████
```

<!-- diagram from video at 03:13 -->
*(on screen at 03:13: parallel, the three bars turn orange and slide left until all three start at the same left edge; their lengths do not change, so the row now ends where the longest bar, get_project_status, ends; sketch drawn from the frame, lengths approximate; no axis, scale or numbers)*

```text
get_project_status  ████████████████████████████
get_site_weather    ███████████████████
get_permit_state    ████████████████████████
```

<!-- visual at 03:17 skipped: end card "claude.com/courses" -->

**Summary:** Claude can ask for several tools in one response, and your code can run them together. The video checks a job site for Meridian, a fictional engineering consultancy. One tool call at a time takes 19.9 seconds, while parallel tool calls take 10.8.

> **Update:** The demo in this video was recorded in September 2026. It ran on Claude Sonnet 5 (`claude-sonnet-5`). Results may differ on newer models.

Running tool calls one at a time makes your user wait for each one in turn.

When the tools that Claude wants don't depend on each other, it can ask for them all in one response. **Claude does this by default, so your loop has to handle every tool call and send a result back for each one.**

### Three tool calls in one response

**Parallel tool use means one response holds several `tool_use` blocks.**

Meridian has a Python script that checks whether a job site is ready for fieldwork. The site check needs three lookups that don't depend on each other: the project's status, the weather at the site, and the state of the permit.

Here is Claude's response to Meridian's site check, with one `tool_use` block for each tool it wants.

```json
{
  "role": "assistant",
  "stop_reason": "tool_use",
  "content": [
    {"type": "tool_use", "id": "toolu_01", "name": "get_project_status",
     "input": {"job_number": "MEG-2026-0142"}},
    {"type": "tool_use", "id": "toolu_02", "name": "get_site_weather",
     "input": {"site": "Riverside"}},
    {"type": "tool_use", "id": "toolu_03", "name": "get_permit_state",
     "input": {"permit_id": "P-88213"}}
  ]
}
```

The response's `stop_reason` is `tool_use`, and each tool call has its own `id`.

### Run every tool call

A loop written for one tool call reads only the first `tool_use` block. It sends back one result, two tool calls never get theirs, and the API rejects the request. **So collect every `tool_use` block in the response.**

```python
calls = [b for b in resp.content if b.type == "tool_use"]
```

Next, run those tool calls at the same time. Each lookup spends most of its time waiting on another system. Give each one its own thread, and the three waits overlap instead of adding up.

```python
with ThreadPoolExecutor() as pool:
    results = list(pool.map(run_tool, calls))
```

`run_tool` runs one tool call and returns its result, and the next two sections build it.

Running tool calls at the same time is usually safe when they only read data and don't depend on each other, like Meridian's lookups. When tools change data, or must go in a set order, it might be better to run them one after another.

### Send every result back in one message

Once the three tool calls have run, Claude is waiting for their results. Each result goes back in a `tool_result` block, and its `tool_use_id` holds the `id` of the tool call it answers.

```python
result = {"type": "tool_result", "tool_use_id": call.id}
```

**Every `tool_use` block gets one `tool_result`, and they all go in the next user message.**

```python
messages.append({"role": "assistant", "content": resp.content})
messages.append({"role": "user", "content": results})
```

![A band at the top shows Claude's one response with three tool calls: toolu_01 get_project_status, toolu_02 get_site_weather, and toolu_03 get_permit_state. Below, the left panel, marked with a check, shows one user message holding all three tool results. The right panel, marked with a cross, shows three user messages holding one result each.](images/9ffcb87244d1.png)

*One user message with all three results keeps Claude calling tools in parallel.*

If your loop sends each result in its own message instead, the conversation reads as if Claude had asked for one tool at a time. That is a common reason Claude makes fewer parallel tool calls.

### Return an error result for a bad tool call

Running three tool calls at once means one can fail while the other two succeed. If your code raises an exception and nothing catches it, your loop stops, and the two good results are lost with it.

**So send the failure back as a result.** It's an ordinary `tool_result` with the error message as its `content`, plus `is_error: true`. The message should say what went wrong and what Claude should try next.

```python
try:
    result["content"] = HANDLERS[call.name](**call.input)
except Exception as exc:
    result["content"] = f"{call.name} failed: {exc}"
    result["is_error"] = True
```

`HANDLERS` is a dict from tool names to the Python functions that do each tool's work. Each function returns a string, because a `tool_result`'s `content` is a string or a list of content blocks.

### Put the loop together

The snippets above fit into Meridian's loop below. The script has already set up `client`, `tools`, `prompt`, and `HANDLERS`.

Exercise: given a short Python loop that runs Claude's tool calls in parallel, the learner picks the line that does each stated job, with hints on wrong picks and explanations on right ones.

Select the line of the program that does this job.

Job 1 of 5

Claude asks for all three lookups in one response, and you want the loop to pick up every tool call in it.

```python
from concurrent.futures import ThreadPoolExecutor

def run_tool(call):
    result = {"type": "tool_result", "tool_use_id": call.id}
    try:
        result["content"] = HANDLERS[call.name](**call.input)
    except Exception as exc:
        result["content"] = f"{call.name} failed: {exc}"
        result["is_error"] = True
    return result

messages = [{"role": "user", "content": prompt}]
while True:
    resp = client.messages.create(
        model="claude-sonnet-5", max_tokens=1024,
        tools=tools, messages=messages,
    )
    if resp.stop_reason != "tool_use":
        break
    calls = [b for b in resp.content if b.type == "tool_use"]
    with ThreadPoolExecutor() as pool:
        results = list(pool.map(run_tool, calls))
    messages.append({"role": "assistant", "content": resp.content})
    messages.append({"role": "user", "content": results})
```

Next job

Start over

*(interactive: all states captured from the page)*

#### Job 1 of 5 — any other line

Wrong line.

Each tool call is a separate tool_use block in the response.

#### Job 1 of 5 — the right line: `calls = [b for b in resp.content if b.type == "tool_use"]`

Right line.

Collect every tool call

calls holds every tool_use block in the response. If your loop reads only the first block, this is the line to change.

#### Job 2 of 5

When the weather lookup goes wrong, you want a flag that tells Claude so.

#### Job 2 of 5 — any other line

Wrong line.

A field other than content marks the result as an error.

#### Job 2 of 5 — the right line: `result["is_error"] = True`

Right line.

Return an error result

Unknown tool names, wrong inputs, and failing services all land in except. There the exception's text becomes the content, and is_error is set.

#### Job 3 of 5

You want all three results to go back to Claude together.

#### Job 3 of 5 — any other line

Wrong line.

Every result goes in one user message, after Claude's response.

#### Job 3 of 5 — the right line: `messages.append({"role": "user", "content": results})`

Right line.

Send one user message

Claude's response goes into the conversation first, followed by all the results in one user message. Then while True loops back, and the next request sends the longer conversation.

#### Job 4 of 5

You want Claude to know which tool call each result answers.

#### Job 4 of 5 — any other line

Wrong line.

Each result carries back the id of the tool call it answers.

#### Job 4 of 5 — the right line: `result = {"type": "tool_result", "tool_use_id": call.id}`

Right line.

Match the tool call

The result starts with the tool call's id in tool_use_id.

#### Job 5 of 5

You want the three lookups to wait at the same time instead of one after another.

#### Job 5 of 5 — any other line

Wrong line.

Each tool call gets a thread of its own, so the waits overlap.

#### Job 5 of 5 — the right line: `with ThreadPoolExecutor() as pool:`

Right line.

Run them at the same time

ThreadPoolExecutor comes from Python's standard library and gives each tool call its own thread. pool.map calls run_tool, the function at the top, once for each tool call. It returns the results in the order of the tool calls.

### Key takeaways

- Run every tool call in a response, and run them at the same time when they don't depend on each other.
- Send back one `tool_result` for each tool call, and put them all in one user message.
- Don't send each result in its own message, because that reduces parallel tool use.
- Send a failure back as a result with `is_error: true`, so one bad tool call doesn't stop the loop.
