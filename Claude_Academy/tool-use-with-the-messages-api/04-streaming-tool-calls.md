# Streaming tool calls: No more frozen spinners

> Source: https://academy.claude.com/courses/tool-use-with-the-messages-api/streaming-tool-calls · 8 min

### Video: Streaming tool calls: No more frozen spinners

<!-- visual at 00:00 skipped: title card "Streaming tool calls: no more frozen spinners" -->

Your agent takes eight seconds to answer, and your user stares at a frozen spinner for all eight of them.

<!-- diagram from video at 00:04 (the timer counts up while the spinner turns) -->
```mermaid
flowchart LR
  subgraph M["Meridian support"]
    Q["What's the status of the pump station job?"]
    T["(spinner) Thinking..."]
    IL["ILLUSTRATIVE"]
  end
  M ~~~ S["(large timer counting up from 0.0 s)"]
```

The model was actually doing some useful work this whole time, but your UI just couldn't see it.

<!-- diagram from video at 00:11 (the answer appears; faint event lines print under the timer) -->
*(on screen at 00:11, the chat card shows "MEG-2026-0142 is in the design phase, 412 hours logged." and the timer stops at "8.0 s"; under the timer:)*

```text
content_block_start · tool_use
input_json_delta · {"project_
input_json_delta · id": "MEG-2
input_json_delta · 026-0142"}
content_block_stop
message_delta · tool_use
text_delta · MEG-2026-0142 is
```

Say a support agent is looking up a project while an employee waits. Here's how tool calls stream, and how to turn those eight silent seconds into a live status line.

<!-- visual at 00:25 skipped: title card "What streams when" -->

Set stream: true and the response arrives as server-sent events.

<!-- diagram from video at 00:28 -->
```mermaid
flowchart LR
  S["stream: true"]
```

For plain text, you get content_block_delta events carrying text_delta chunks.

<!-- on-screen at 00:34 -->
*(on screen at 00:34, event rows build under the `stream: true` chip)*

```text
message_start
content_block_start  {"type": "text"}
content_block_delta  text_delta · "The pump station"
content_block_delta  text_delta · " job is in"
content_block_delta  text_delta · " design."
content_block_stop
```

Everyone's seen that part already. Tool calls stream a bit differently. A tool call starts with content_block_start.

<!-- on-screen at 00:40 -->
*(on screen at 00:40, the rows are replaced by one highlighted row)*

```text
content_block_start  {"type": "tool_use", "name": "lookup_project_status", "input": {}}
```

The tool name is there, but the input is empty.

The arguments arrive next, as a series of content_block_delta events carrying input_json_delta chunks.

<!-- on-screen at 00:49 -->
*(on screen at 00:49, three highlighted delta rows are added below it)*

```text
content_block_delta  input_json_delta · partial_json: "{\"project_"
content_block_delta  input_json_delta · partial_json: "id\": \"MEG-2"
content_block_delta  input_json_delta · partial_json: "026-0142\"}"
```

Each chunk has a partial_json string, a fragment of the input JSON. Then content_block_stop closes the block, and the message_delta at the end carries stop_reason tool_use, which is your cue to actually run the tool.

<!-- diagram from video at 01:00 (a fifth row is added under the four rows and highlighted; the rows are stacked, with no arrows) -->
```mermaid
flowchart TB
  A["content_block_start  {&quot;type&quot;: &quot;tool_use&quot;, &quot;name&quot;: &quot;lookup_project_status&quot;, &quot;input&quot;: {}}"]
  B1["content_block_delta  input_json_delta · partial_json: &quot;{\&quot;project_&quot;"]
  B2["content_block_delta  input_json_delta · partial_json: &quot;id\&quot;: \&quot;MEG-2&quot;"]
  B3["content_block_delta  input_json_delta · partial_json: &quot;026-0142\&quot;}&quot;"]
  C["content_block_stop"]:::hi
  A ~~~ B1 ~~~ B2 ~~~ B3 ~~~ C
  classDef hi fill:#f6e3dc,stroke:#d97757
```

<!-- diagram from video at 01:04 (a sixth row is added and highlighted; at about 67.3 s the "run the tool" chip appears under the rows; no arrows) -->
```mermaid
flowchart TB
  A["content_block_start  {&quot;type&quot;: &quot;tool_use&quot;, &quot;name&quot;: &quot;lookup_project_status&quot;, &quot;input&quot;: {}}"]
  B1["content_block_delta  input_json_delta · partial_json: &quot;{\&quot;project_&quot;"]
  B2["content_block_delta  input_json_delta · partial_json: &quot;id\&quot;: \&quot;MEG-2&quot;"]
  B3["content_block_delta  input_json_delta · partial_json: &quot;026-0142\&quot;}&quot;"]
  C["content_block_stop"]
  D["message_delta  {&quot;stop_reason&quot;: &quot;tool_use&quot;}"]:::hi
  R["(play icon) run the tool"]
  A ~~~ B1 ~~~ B2 ~~~ B3 ~~~ C ~~~ D ~~~ R
  classDef hi fill:#f6e3dc,stroke:#d97757
```

<!-- visual at 01:09 skipped: title card "Partial JSON is not JSON" -->

Now, taking into consideration that the fragments of the JSON split anywhere.

<!-- diagram from video at 01:12 (three fragment chips side by side) -->
```mermaid
flowchart LR
  F1["{&quot;project_"] ~~~ F2["id&quot;: &quot;MEG-2"] ~~~ F3["026-0142&quot;}"]
```

Mid-key, mid-value, mid-escape-sequence, a chunk might be this right here, and the next might be the rest of it.

<!-- diagram from video at 01:22 (the first chip is outlined in red, the other two fade) -->
```mermaid
flowchart LR
  F1["{&quot;project_"]:::hi ~~~ F2["id&quot;: &quot;MEG-2"]:::dim ~~~ F3["026-0142&quot;}"]:::dim
  classDef hi stroke:#d97757
  classDef dim opacity:0.4
```

<!-- diagram from video at 01:24 (then the second chip is outlined and the other two fade) -->
```mermaid
flowchart LR
  F1["{&quot;project_"]:::dim ~~~ F2["id&quot;: &quot;MEG-2"]:::hi ~~~ F3["026-0142&quot;}"]:::dim
  classDef hi stroke:#d97757
  classDef dim opacity:0.4
```

And some deltas could even be empty strings.

<!-- diagram from video at 01:28 (an empty-string chip, outlined in red, appears to the left of the three faded chips) -->
```mermaid
flowchart LR
  E["&quot;&quot;"]:::hi ~~~ F1["{&quot;project_"]:::dim ~~~ F2["id&quot;: &quot;MEG-2"]:::dim ~~~ F3["026-0142&quot;}"]:::dim
  classDef hi stroke:#d97757
  classDef dim opacity:0.4
```

So the rule is to accumulate partial_json fragments into a buffer of some sort.

<!-- diagram from video at 01:29 (the fragments are then typed in) -->
*(on screen at 01:29, a dark code bar `buffer = ''`, then `buffer = '{"project_id": "MEG-2'`)*

And don't parse until content_block_stop.

<!-- diagram from video at 01:36 (under the complete buffer a chip "content_block_stop" appears at about 94 s, then a small arrow to "json.loads(buffer)" and a green chip with the parsed result) -->
```mermaid
flowchart TB
  B["buffer = '{&quot;project_id&quot;: &quot;MEG-2026-0142&quot;}'"] ~~~ S["content_block_stop"]
  S --> J["json.loads(buffer)"]
  J ~~~ P["(check) {&quot;project_id&quot;: &quot;MEG-2026-0142&quot;}"]
```

If Claude makes several tool calls in one turn, each block has its own index. So keep one buffer per index or the fragments interleave into garbage.

<!-- diagram from video at 01:42 (the two buffers fill with fragments) -->
```mermaid
flowchart LR
  A["index: 0<br/>lookup_project_status<br/>{&quot;project_id&quot;: &quot;MEG-2026-0142&quot;}"] ~~~ B["index: 1<br/>get_site_weather<br/>{&quot;site&quot;: &quot;Riv"]
```

<!-- visual at 01:48 skipped: transition (the buffer cards fade out) -->

If you're using an official SDK, well, the messages.stream does the buffering for you and hands you an accumulated events plus a final parsed message.

<!-- diagram from video at 01:51 -->
*(on screen at 01:51, code slide labeled "SDK")*

```python
with client.messages.stream(
    model="claude-sonnet-5", max_tokens=1024, tools=tools, messages=messages,
) as stream:
    for event in stream:
        if event.type == "input_json":
            ui.status(event.snapshot)   # accumulated so far, by the SDK
    message = stream.get_final_message()  # parsed tool_use blocks
```

<!-- on-screen at 01:53 -->
*(on screen at 01:53, the loop lines highlighted; at about 115.3 s the highlight moves to `message = stream.get_final_message()  # parsed tool_use blocks`)*

Knowing the raw layer still matters, though, because it's what you'll be debugging when something looks wrong on the wire.

<!-- visual at 01:59 skipped: title card "Let's watch it" -->

So here's a support UI that I built with two builds side by side.

<!-- on-screen at 02:02 -->
*(on screen at 02:02, terminal, command typed: `python streaming_status.py --slow 3`)*

Slow down three times so we can watch it. On the left here, we'll have no streaming, just a spinner. But on the right, we have streaming.

<!-- on-screen at 02:05 -->
*(on screen at 02:05, the terminal window with the caption "Scripted event stream, slowed 3x. Timings illustrative."; the Streaming column goes "starting...", "Looking up project...", then "Checking MEG-2026-0142...")*

```text
((.venv) ) ➜  meridian-tools git:(main) ✗ python streaming_status.py --slow 3
No streaming                                            Streaming
> What's the status of the pump station job?            > What's the status of the pump station job?

⋮ thinking...                                           Checking MEG-2026-0142...
```

You can see it says "Checking MEG-2026-0142." My code spotted the project ID before the tool even ran. And then there's the left one.

<!-- on-screen at 02:21 -->
*(on screen at 02:21, both columns finished)*

```text
((.venv) ) ➜  meridian-tools git:(main) ✗ python streaming_status.py --slow 3
No streaming                                            Streaming
> What's the status of the pump station job?            > What's the status of the pump station job?

Here's where MEG-2026-0142 stands:                      done
                                                        MEG-2026-0142 (pump station job) — 90% design, on track
- Phase: 90% design
- Status: on track                                      - Current phase: 90% design
                                                        - Schedule status: on track
So the pump station job is sitting at 90% design and
is currently on track. Let me know if you'd also like   The pump station job is in the 90% design phase and its
the project lead, hours consumed against budget, or     schedule status is on track. Want the lead, hours, or
the deadline — same record, one more lookup.            deadline as well? They're on the same record.

No streaming: answer at 7.3 s   Streaming: status at 1.8 s, text from 5.5 s, answer at 7.6 s
((.venv) ) ➜  meridian-tools git:(main) ✗
```

At normal speed, both take about seven and a half seconds. They both have the same wait, but on the right, I can visually simulate what's actually happening.

So I kind of get a status 1.8 seconds into the run.

<!-- on-screen at 02:36 -->
*(on screen at 02:36, zoom on the summary line; "status at 1.8" selected)*

So here's the raw layer underneath of it.

<!-- on-screen at 02:44 -->
*(on screen at 02:44, terminal cleared, command typed: `python streaming_status.py --raw-only --slow 3`; the raw events stream line by line)*

The fragments are piling up in the buffer.

<!-- on-screen at 02:49 -->
*(on screen at 02:49, the raw run complete)*

```text
((.venv) ) ➜  meridian-tools git:(main) ✗ python streaming_status.py --raw-only --slow 3
content_block_start  index=0  type=tool_use name=lookup_project_status input={}
  input_json_delta      partial_json=''
                        buffer = ''
  input_json_delta      partial_json='{"project_'
                        buffer = '{"project_'
  input_json_delta      partial_json='id": "MEG-2'
                        buffer = '{"project_id": "MEG-2'
  input_json_delta      partial_json='026-0142", '
                        buffer = '{"project_id": "MEG-2026-0142", '
  input_json_delta      partial_json='"fields": ["ph'
                        buffer = '{"project_id": "MEG-2026-0142", "fields": ["ph'
  input_json_delta      partial_json='ase", "st'
                        buffer = '{"project_id": "MEG-2026-0142", "fields": ["phase", "st'
  input_json_delta      partial_json='atus"]}'
                        buffer = '{"project_id": "MEG-2026-0142", "fields": ["phase", "status"]}'
content_block_stop   index=0
message_delta        stop_reason=tool_use
((.venv) ) ➜  meridian-tools git:(main) ✗
```

Once the project ID is there, that's when the status switched to checking.

Tool inputs stream as input_json_delta fragments with the name up front and the arguments trickling in.

<!-- diagram from video at 02:53 (recap tile 1) -->
```mermaid
flowchart LR
  A["(code icon)<br/>Name up front, arguments trickle in<br/>input_json_delta"]
```

Buffer per block index, parse only at block stop, and run the tool when stop_reason says tool_use.

<!-- diagram from video at 03:00 -->
```mermaid
flowchart LR
  A["(code icon)<br/>Name up front, arguments trickle in<br/>input_json_delta"] ~~~ B["(archive icon)<br/>Buffer per block index, parse at block stop"]
```

<!-- diagram from video at 03:03 -->
```mermaid
flowchart LR
  A["(code icon)<br/>Name up front, arguments trickle in<br/>input_json_delta"] ~~~ B["(archive icon)<br/>Buffer per block index, parse at block stop"] ~~~ C["(play icon)<br/>Run the tool at<br/>stop_reason: tool_use"]
```

Let the SDK accumulate for you, but know the wire format for the day that you have to debug it.

<!-- diagram from video at 03:08 -->
```mermaid
flowchart LR
  A["(code icon)<br/>Name up front, arguments trickle in<br/>input_json_delta"] ~~~ B["(archive icon)<br/>Buffer per block index, parse at block stop"] ~~~ C["(play icon)<br/>Run the tool at<br/>stop_reason: tool_use"] ~~~ D["(eye icon)<br/>Let the SDK accumulate; know the wire format"]
```

The model was never frozen.

<!-- diagram from video at 03:14 (a single status card) -->
```mermaid
flowchart LR
  T["(spinner) Thinking..."]
```

Now, your UI knows it too.

<!-- diagram from video at 03:16 (the same card; its text has switched) -->
```mermaid
flowchart LR
  C["(spinner) Checking MEG-2026-0142..."]
```

<!-- visual at 03:17 skipped: end card "claude.com/courses" -->

**Summary:** A streamed tool call arrives with the tool's name first and its input in pieces, so the screen can say what is happening. The video shows two versions of the screen at Meridian, a fictional engineering consultancy, side by side. One has no streaming and the other has streaming. The demo is simulated and runs at one-third speed.

> **Update:** This video was recorded in September 2026, and its code uses Claude Sonnet 5 (`claude-sonnet-5`). Your results may differ on newer models.

Say your user watches a spinner for eight seconds. That happens because your tool loop sends each request, waits, and gets back a finished response.

In that time Claude picks a tool and writes its input, your code runs the tool, and Claude writes the answer. Your code sees each response only once it is finished, so your UI has nothing to show while Claude writes.

Meridian has this problem today. Its support agent is written in Python and answers employees' questions about projects. When an employee asks "What's the status of the pump station job?" the screen says "thinking..." until the answer comes.

Streaming changes what that employee sees. **With streaming, your code gets the response piece by piece, before it is finished.** So Meridian's screen can say "Looking up project..." as soon as Claude picks the tool.

### What a streamed tool call looks like

Where your tool loop sends its request, replace `client.messages.create(...)` with [`client.messages.stream(...)`](https://platform.claude.com/docs/en/build-with-claude/streaming#streaming-with-sdks). The response then arrives as a series of [server-sent events](https://platform.claude.com/docs/en/build-with-claude/streaming), small JSON messages that each have a `type`.

A response is made of content blocks, or blocks for short, with one block for each stretch of Claude's text and one for each tool call. A tool call's block has the type `tool_use`. Current models can also add thinking blocks, which this lesson's code ignores.

Picture a friend reading you a phone number over the phone. First they tell you whose number it is: "Here's the plumber's number." Then they read it out a few digits at a time, stopping wherever they like. Finally they say "That's it."

**A tool call's block arrives the way the phone number did.** One event opens it, one or more events fill it, and one event closes it. Here are the events of Meridian's tool call.

```text
{"type": "content_block_start", "index": 0,
 "content_block": {"type": "tool_use", "id": "toolu_01",
                   "name": "lookup_project_status", "input": {}}}
{"type": "content_block_delta", "index": 0,
 "delta": {"type": "input_json_delta", "partial_json": "{\"project_"}}
{"type": "content_block_delta", "index": 0,
 "delta": {"type": "input_json_delta", "partial_json": "id\": \"MEG-2"}}
{"type": "content_block_delta", "index": 0,
 "delta": {"type": "input_json_delta", "partial_json": "026-0142\"}"}}
{"type": "content_block_stop", "index": 0}
```

### Show the chosen tool as soon as its block opens

**The tool's name is in `content_block_start`, the block's first event.** When that event arrives, your code can update the status line, the one line of text your UI shows while your user waits.

Meridian keeps a small dict, `STATUS`, that maps each tool's name to words for the user, so `lookup_project_status` becomes "Looking up project..." on the screen.

### Put the streaming request together

**When the stream ends, call `stream.get_final_message()` to get the finished response, the same kind of object that `client.messages.create(...)` returns.** So the rest of your tool loop stays as it was.

Here is Meridian's streaming request. `on_status` is a function you write that shows a string as the status line.

Exercise: for a Python loop handling streamed tool-call events, pick the line that does each of five jobs, like opening the stream or surfacing the chosen tool. Wrong picks get a hint. Right ones light the code and explain its role.

Select the line of the program that does this job.

Job 1 of 5

You want to call your status line function with words for the tool Claude chose.

```python
STATUS = {
    "lookup_project_status": "Looking up project...",
    "get_site_weather": "Checking site weather...",
}

with client.messages.stream(
    model="claude-sonnet-5", max_tokens=1024,
    tools=tools, messages=messages,
) as stream:
    for event in stream:
        if event.type == "content_block_start":
            if event.content_block.type == "tool_use":
                on_status(STATUS[event.content_block.name])
    resp = stream.get_final_message()
```

Next job

Start over

*(interactive: all states captured from the page)*

#### Job 1 of 5 — any other line

Wrong line.

on_status is the function that shows a string as the status line.

#### Job 1 of 5 — the right line: `on_status(STATUS[event.content_block.name])`

Right line.

Show the chosen tool

When a tool_use block opens, STATUS turns its name into words, and on_status shows them to the user.

#### Job 2 of 5

You want your code to act only when a block opens, and not when it fills or closes.

#### Job 2 of 5 — any other line

Wrong line.

Every event has a type, and one of those types opens a block.

#### Job 2 of 5 — the right line: `if event.type == "content_block_start":`

Right line.

Catch the block opening

This event opens a block, and it's the first thing to arrive for that block.

#### Job 3 of 5

You want the rest of your loop to carry on as before, with the same kind of object create gave it.

#### Job 3 of 5 — any other line

Wrong line.

When the stream ends, the helper returns the finished response.

#### Job 3 of 5 — the right line: `resp = stream.get_final_message()`

Right line.

Get the finished response

resp is what create used to return. From here your loop carries on as before.

#### Job 4 of 5

You want to change how the request is sent, while keeping the same settings your old request used.

#### Job 4 of 5 — any other line

Wrong line.

An SDK helper opens the stream and takes your old request's settings.

#### Job 4 of 5 — the right line: any of the four lines from `with client.messages.stream(` to `) as stream:`

Right line.

Open the stream

The helper takes the same settings as your old request. The for loop then receives one event at a time.

#### Job 5 of 5

You want the status line left alone when a block of Claude's text opens.

#### Job 5 of 5 — any other line

Wrong line.

A tool call's block and a text block have different types.

#### Job 5 of 5 — the right line: `if event.content_block.type == "tool_use":`

Right line.

Let text blocks pass

A block of Claude's text opens the same way, and this check lets it pass without touching the status line.

#### After the last job

You found the line for every job. On the first try, you picked the right line for 5 of 5 jobs.

### Key takeaways

- A streamed tool call arrives with the tool's name first, then its input in pieces.
- As soon as `content_block_start` arrives, show the chosen tool in words your user understands.
- `stream.get_final_message()` returns the finished response, so the rest of your tool loop doesn't change.
