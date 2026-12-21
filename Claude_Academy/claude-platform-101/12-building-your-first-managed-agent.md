# Building your first managed agent

> Source: https://academy.claude.com/courses/claude-platform-101/building-your-first-managed-agent · 8 min

### Video: Building your first managed agent

<!-- visual at 00:00 skipped: title card "Building your first Managed Agent" -->

We know what it's like to build an agent loop by hand.

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: the earlier hand-written agent loop, editor `lesson-04-agent-loop.ts — lessons-simple`, lines 1–25)*

```ts
import "dotenv/config";
import Anthropic from "@anthropic-ai/sdk";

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

function runTool(name: string, input: Record<string, unknown>): unknown {
  if (name === "get_weather") {
    const city = String(input.city ?? "").toLowerCase();
```

While loops, stop reason switches, tool executions, and all that works. And for a lot of features, it's actually the right shape. But sometimes that loop is going to run for a very long time.

<!-- diagram from video at 00:13 -->
*(on screen at 00:13: Meridian Engineering Ops "Compliance" page, a long review trace scrolling past; the lines visible in the sampled frame)*

```text
• Looked up AISC-360-22-L3 — Unknown code id: AISC-360-22-L3
• Looked up AWS-D1.1-2020-4.13 — Unknown code id: AWS-D1.1-2020-4.13
• Looked up IBC-2021-1605.3 — Unknown code id: IBC-2021-1605.3
• Looked up ASCE-7-22-7.13 — Unknown code id: ASCE-7-22-7.13
• Looked up ASCE-7-22-7.10 — Unknown code id: ASCE-7-22-7.10
• Looked up ASCE-7-22-27.3 — Unknown code id: ASCE-7-22-27.3
• Looked up ASCE-7-22-26.10 — Unknown code id: ASCE-7-22-26.10
• Looked up AISC-360-22-F2.3 — Unknown code id: AISC-360-22-F2.3
• Looked up AISC-360-22-B3 — Unknown code id: AISC-360-22-B3
• Looked up AWS-D1.1-2020-C-4.1 — Unknown code id: AWS-D1.1-2020-C-4.1
• Looked up IBC-2021-1604.8 — Unknown code id: IBC-2021-1604.8
• Looked up ASCE7-22-2.3.1 — Unknown code id: ASCE7-22-2.3.1
• Looked up ASCE7-22-7.6.1 — Unknown code id: ASCE7-22-7.6.1
• Looked up ASCE7-22-26.7.2 — Unknown code id: ASCE7-22-26.7.2
• Looked up AISC360-22-F2 — Unknown code id: AISC360-22-F2
• Looked up AISC360-22-L1 — Unknown code id: AISC360-22-L1
• Looked up IBC2021-1604.3 — Unknown code id: IBC2021-1604.3
• Looked up AWS-D1.1-2020-4.1 — Unknown code id: AWS-D1.1-2020-4.1
• Looked up ASCE7-22-7.3.4 — Unknown code id: ASCE7-22-7.3.4
• Searched code library for “cantilever” — 0 matches
• Searched code library for “snow” — 0 matches
• Searched code library for “wind” — 2 matches
• Searched code library for “weld” — 0 matches
• Searched code library for “deflection” — 0 matches
• Searched code library for “steel” — 1 matches
• Searched code library for “load combination” — 0 matches
```

Minutes, maybe even hours, across many tools with state to keep, files to write, work to resume after a network hiccup. At that point, you don't want to run the loop on your server, you want to delegate it.

<!-- diagram from video at 00:28 -->
*(on screen at 00:28: terminal, window title "npx tsx src/lesson-12-managed-agent.ts", while the run is still streaming)*

```text
❯ npx tsx src/lesson-12-managed-agent.ts
Creating agent...
  agent.id=agent_011Camioy6BMS9Z4fcqgShjf

Creating environment...
  environment.id=env_01XpJenqu7t6uLTDDnagkFFm

Creating session...
  session.id=sesn_011Camip1PLnkr9bZPtZAGHt

Streaming events...

Sure! I'll create the file and count its lines in sequence.

**Step 1: Create the file**
[tool] write
```

#### What's a managed agent?

<!-- visual at 00:30 skipped: section card "What's a Managed Agent?" -->

And that's what managed agents are. A managed agent is an agent loop that runs on Anthropic's infrastructure instead of yours.

<!-- diagram from video at 00:32–00:38 -->
```mermaid
flowchart LR
  R["(robot icon)"] --> S["Session"]
  A["Your App"] <--> S
  S --> E["Environment"]
  S --> ES["Event Stream"]
  E --> ES
  ES --> A
```

You describe the agent once, you give it an environment to work in, and you start a session.

<!-- diagram from video at 00:40 -->
```mermaid
flowchart LR
  R["(robot icon)"] --> S["Session"]
  A["Your App"] <--> S
  S --> E["Environment"]
  S --> ES["Event Stream"]
  E --> ES
  ES --> A
  classDef hl stroke-width:4px
  classDef faded opacity:0.35
  class E hl
  class R,S,A,ES faded
```

Anthropic runs the loop, and you just stream the events back out as it works.

<!-- diagram from video at 00:42 -->
```mermaid
flowchart LR
  R["(robot icon)"] --> S["Session"]
  A["Your App"] <--> S
  S --> E["Environment"]
  S --> ES["Event Stream"]
  E --> ES
  ES --> A
  classDef hl stroke-width:4px
  classDef faded opacity:0.35
  class S hl
  class R,E,A,ES faded
```

<!-- diagram from video at 00:43 (all parts at full colour again for about a second) -->
```mermaid
flowchart LR
  %% shown again at 00:43
  R["(robot icon)"] --> S["Session"]
  A["Your App"] <--> S
  S --> E["Environment"]
  S --> ES["Event Stream"]
  E --> ES
  ES --> A
```

<!-- diagram from video at 00:44 (overview ends ≈00:48) -->
```mermaid
flowchart LR
  R["(robot icon)"] --> S["Session"]
  A["Your App"] <--> S
  S --> E["Environment"]
  S --> ES["Event Stream"]
  E --> ES
  ES --> A
  classDef hl stroke-width:4px
  classDef faded opacity:0.35
  class A,ES hl
  class R,S,E faded
  linkStyle 5 stroke-width:4px
```

So here's the four primitives in order.

First, we have the agent, which is the persona, model, system prompt, and tool set.

<!-- diagram from video at 00:50–00:56 -->
*(on screen at 00:50–00:56: the diagram is rebuilt, robot icon alone)*

This is reusable across many runs. Then you have an environment where the agent runs.

<!-- diagram from video at 00:58 -->
*(on screen at 00:58: "Environment"; with robot icon)*

Cloud, local, networking config, etc. Then you have a session, which is a single run of an agent inside of a certain environment.

<!-- diagram from video at 01:04 -->
*(on screen at 01:04: "Session", "Environment"; with robot icon)*

<!-- diagram from video at 01:06 -->
```mermaid
flowchart LR
  R["(robot icon)"] --> S["Session"]
  S --> E["Environment"]
```

And then you have events, which is the messages flowing in, aka your prompts, and out.

<!-- diagram from video at 01:10 -->
```mermaid
flowchart LR
  R["(robot icon)"] --> S["Session"]
  S --> E["Environment"]
  S --> ES["Event Stream"]
  E --> ES
```

The agent's actions, the tool calls, the results, the replies.

<!-- diagram from video at 01:12, 01:13 (Your App fades in, not yet connected) -->
```mermaid
flowchart LR
  R["(robot icon)"] --> S["Session"]
  S --> E["Environment"]
  S --> ES["Event Stream"]
  E --> ES
  A["Your App"]
```

<!-- diagram from video at 01:14 (connectors drawn in; shown until 01:18) -->
```mermaid
flowchart LR
  R["(robot icon)"] --> S["Session"]
  A["Your App"] <--> S
  S --> E["Environment"]
  S --> ES["Event Stream"]
  E --> ES
  ES --> A
```

So here you're not running a while loop, you're sending events and reading events.

<!-- visual at 01:20 skipped: section card "Demo" -->

I want the smallest possible managed agent that does something. So let's create a file in our temp drive, count its lines, report back. And that uses the agent tool set. Anthropic's bundled file slash bash slash web tools will work fine. So I don't have to define any of the tools myself.

So first, we create our agent here.

<!-- diagram from video at 01:37–03:42 -->
```ts
const client = new Anthropic();

console.log("Creating agent...");
const agent = await client.beta.agents.create({
  name: "lesson-12-line-counter",
  model: "claude-sonnet-4-6",
  system:
    "You are a tiny utility agent. Use your tools to create files and count their lines. Report the result and stop.",
  tools: [{ type: "agent_toolset_20260401" }],
});
console.log(`  agent.id=${agent.id}`);

console.log("\nCreating environment...");
const environment = await client.beta.environments.create({
  name: "lesson-12-env",
  config: {
    type: "cloud",
    networking: { type: "unrestricted" },
  },
});
console.log(`  environment.id=${environment.id}`);

console.log("\nCreating session...");
const session = await client.beta.sessions.create({
  agent: agent.id,
  environment_id: environment.id,
  title: "Lesson 12 - line counter",
});
console.log(`  session.id=${session.id}`);

// Open the stream BEFORE sending the user message. The stream only delivers
// events that occur after it opens — stream-after-send means early events
// arrive buffered in one batch.
console.log("\nStreaming events...\n");
const stream = await client.beta.sessions.events.stream(session.id);

await client.beta.sessions.events.send(session.id, {
  events: [
    {
      type: "user.message",
      content: [
        {
          type: "text",
          text: "Create /tmp/sample.txt with three lines, then count its lines and tell me the number.",
        },
      ],
    },
  ],
});

for await (const event of stream) {
  if (event.type === "agent.message") {
    for (const block of event.content) {
      if (block.type === "text") process.stdout.write(block.text);
    }
  } else if (event.type === "agent.tool_use") {
    process.stdout.write(`\n[tool] ${event.name}\n`);
  } else if (event.type === "session.status_idle") {
    console.log("\n\nDone.");
    break;
  }
}
```

Note that we have the agent tool set defined right here. That's the bundle tool set.

Then we create our environment. This spins up the container template. Cloud, networking, unrestricted. This is the sandbox where the file actually gets written to.

Then we create a session with our agent and environment, as well as an optional title. And the session is the unit of work.

And then we open the event stream. Notice how we do this first. The stream only delivers events that occur after it opens. So always open it before sending the kickoff. And that's when we send the user message into the live stream. Notice it's events. It's plural. Events are how everything flows in this API.

And then we consume the stream. Here are three event types that matter for this demo. First, we have the agent dot message, which is Claude's text. Then we have agent dot tool use, which is what tool Claude picked. And then we have session dot status idle. And this is when the agent is done.

So let's run it. As you can see, the output is the agent reasoning out loud. There's actual text here and the tools that it picks, as well as a final answer. And this is all running inside of Anthropix container.

#### The trade

Managed agents is enabled by default for every API account.

<!-- diagram from video at 02:54 -->
*(on screen at 02:54: the same terminal run)*

```text
❯ npx tsx src/lesson-12-managed-agent.ts
Creating agent...
  agent.id=agent_011Camioy6BMS9Z4fcqgShjf

Creating environment...
  environment.id=env_01XpJenqu7t6uLTDDnagkFFm

Creating session...
  session.id=sesn_011Camip1PLnkr9bZPtZAGHt

Streaming events...

Sure! I'll create the file and count its lines in sequence.

**Step 1: Create the file**
[tool] write
**Step 2: Count the lines**
[tool] bash
`/tmp/sample.txt` was created with the following three lines:
1. `Line one`
2. `Line two`
3. `Line three`

The file contains **3 lines**. ✅

Done.
~/cdpcourse/projects/apps/lessons-simple                                17s  01:37:49 PM
❯
```

No special access needed. And this is the trade. Usually with agents, we have our own loop where we have to control everything.

<!-- diagram from video at 02:57 -->
*(on screen at 02:57: the earlier hand-written agent loop again, `lesson-04-agent-loop.ts`, zoomed in on lines 19–32)*

```ts
  "san francisco": { temp_f: 62, conditions: "foggy" },
  austin: { temp_f: 88, conditions: "sunny" },
};

function runTool(name: string, input: Record<string, unknown>): unknown {
  if (name === "get_weather") {
    const city = String(input.city ?? "").toLowerCase();
    return WEATHER[city] ?? { error: `unknown city: ${input.city}` };
  }
  return { error: `unknown tool: ${name}` };
}

const messages: Anthropic.MessageParam[] = [
  { role: "user", content: "What should I wear in Austin today?" },
```

But with managed agents, you just delegate that loop, the sandbox, the resumability, and just consume the event stream as a

So in a production app, this is the shape for long running file touching, go organize this for me tasks.

<!-- visual at 03:11 skipped: section card "In real life" (shown as "So in a production app" begins; the transcript sentence runs across the paragraph break above, so the comment sits here) -->

So in this file share cleanup, a managed agent reads a target directory structure spec, walks the messy income folder, moves files into the right project folders, archives duplicates and zero by garbage.

<!-- diagram from video at 03:22–03:37 -->
*(on screen at 03:22: browser tab "Meridian Fileshare — Agent S…", a session page of the "Meridian Fileshare — Managed agent portal" demo (sidebar Sessions, Agents, Fileshare, Settings; user "Mateo Alvarez, Senior Engineer"); the session ID in the URL and breadcrumb is left out; the Activity list keeps growing while the agent works)*

```text
Fileshare cleanup
Pending

FILES SCANNED 1    MOVED 0    ARCHIVED 8    FLAGGED 0

fileshare/
v fileshare/              4
  > archive/              0
  > incoming/            55
  > projects/             4
    target_structure.md   1360b

Activity                                                                      15 EVENTS
18:46:27  THINKING  Reading the target structure spec and surveying the incoming dump. Convention is {project_id}/<doctype>s/<canonical_name>. Four projects in scope: 0847, 0912, 1043, 1158.
18:46:27  READ      /workspace/fileshare/target_structure.md
18:46:28            $ ls /workspace/fileshare/incoming | wc -l
18:46:29            $ find /workspace/fileshare/incoming -type f -size 0
18:46:29  THINKING  Found 4 zero-byte files — those go to archive/corrupt/. Now I'll work through the rest.
18:46:30  MV        incoming/empty1.txt → archive/corrupt/empty1.txt
18:46:30  MV        incoming/notes_placeholder.txt → archive/corrupt/notes_placeholder.txt
18:46:30  MV        incoming/scan_0007.pdf → archive/corrupt/scan_0007.pdf
18:46:30  MV        incoming/site-photo-0042.jpg → archive/corrupt/site-photo-0042.jpg
18:46:31  THINKING  Now scanning for content duplicates with md5sum so identical content is collapsed to one canonical file plus archived dups.
18:46:32            $ md5sum /workspace/fileshare/incoming/*.txt | sort
18:46:32  MV        incoming/change_order_0847_v3_final.txt → archive/duplicates/change_order_0847_v3_final_dup.txt
18:46:33  MV        incoming/proposal_v1.txt → archive/duplicates/proposal_v1_dup.txt
18:46:33  MV        incoming/rfp_riverside_FINAL-final.txt → archive/duplicates/rfp_riverside_FINAL-final_dup.txt
18:46:33  MV        incoming/rfp_riverside_FINAL-v2.txt → archive/duplicates/rfp_riverside_FINAL-v2_dup.txt

Raw agent log
```

And then it flags anything it can't confidently place all in a session that can run for minutes against thousands of files.

#### Recap

Managed agents are the agent loop run for you, create an agent, create an environment, create a session, send events in and stream events out.

<!-- diagram from video at 03:40 -->
```mermaid
flowchart LR
  R["(robot icon)"] --> S["Session"]
  A["Your App"] <--> S
  S --> E["Environment"]
  S --> ES["Event Stream"]
  E --> ES
  ES --> A
```

Reach for them when the loop would run too long, do too much or need to survive a hiccup and then reach for a manual loop when you want full control.

<!-- diagram from video at 03:48 -->
*(on screen at 03:48: the same terminal run)*

```text
❯ npx tsx src/lesson-12-managed-agent.ts
Creating agent...
  agent.id=agent_011Camioy6BMS9Z4fcqgShjf

Creating environment...
  environment.id=env_01XpJenqu7t6uLTDDnagkFFm

Creating session...
  session.id=sesn_011Camip1PLnkr9bZPtZAGHt

Streaming events...

Sure! I'll create the file and count its lines in sequence.

**Step 1: Create the file**
[tool] write
**Step 2: Count the lines**
[tool] bash
`/tmp/sample.txt` was created with the following three lines:
1. `Line one`
2. `Line two`
3. `Line three`

The file contains **3 lines**. ✅

Done.
~/cdpcourse/projects/apps/lessons-simple                                17s  01:37:49 PM
❯
```

<!-- visual at 03:58, 04:01 skipped: end card "claude.com/courses", then a black end frame -->

### Lesson notes

### What is a managed agent?

A managed agent is an agent loop that runs on Anthropic's infrastructure instead of yours. You describe the agent once, you give it an environment to work in, and you start a session. Anthropic runs the loop, and you just stream the events back out as it works.

Managed agents are enabled by default for every API account — no special access needed.

### The four primitives

There are four primitives, and they come in order:

1. **Agent** — the persona: model, system prompt, and toolset. This is reusable across many runs.
2. **Environment** — where the agent runs: cloud or self-hosted, networking config, and so on.
3. **Session** — a single run of an agent inside a certain environment. The session is the unit of work.
4. **Events** — the messages flowing in and out: the agent's actions, the tool calls, the results, the replies.

Here's how the pieces fit together: your app talks to a session, the session drives work inside the environment, and everything that happens flows back out through the event stream:

![Architecture diagram showing an agent connected to a Session, which drives an Environment, with results flowing back through an Event Stream to your app](images/0f28503f2b59.png)

Notice the shift here: you're not running a while loop. You're sending events and reading events.

### The smallest possible managed agent

Let's build the smallest managed agent that does something useful: create a file in the temp drive, count its lines, and report back.

For tools, we'll use the **agent toolset** — Anthropic's bundled file, bash, and web tools. They work fine for this task, so we don't have to define any tools ourselves.

### Step 1: Create the agent

First, we create the agent. Note the agent toolset defined right in the `tools` array — that's the bundled toolset:

```python
import anthropic

client = anthropic.Anthropic()

agent = client.beta.agents.create(
    name="Line Counter",
    model="claude-opus-5",
    system="You are a helpful agent that completes small file tasks.",
    tools=[
        {"type": "agent_toolset_20260401", "default_config": {"enabled": True}}
    ],
)
```

Remember: the agent is reusable. Create it once and run it across many sessions.

### Step 2: Create the environment

Next, the environment. It defines the sandbox your agent runs in: cloud, with `limited` networking. With `limited`, the sandbox and the web tools reach only the hosts you list in `allowed_hosts`. This task needs no network, so we list none. Use `unrestricted` only when the agent must reach sites you can't list in advance. Each session gets its own sandbox, and that's where the file gets written:

```python
environment = client.beta.environments.create(
    name="line-counter-env",
    config={
        "type": "cloud",
        "networking": {"type": "limited"},
    },
)
```

### Step 3: Create the session

Then we create a session with our agent and environment, plus an optional title. The session is the unit of work:

```python
session = client.beta.sessions.create(
    agent=agent.id,
    environment_id=environment.id,
    title="Count lines demo",
)
```

### Step 4: Open the stream, then send the kickoff

Now we open the event stream — and notice that we do this **first** . The stream only delivers events that occur after it opens, so always open it before sending the kickoff message. Then we send the user message into the live stream:

```python
with client.beta.sessions.events.stream(session_id=session.id) as stream:
    # Stream is open — now send the kickoff
    client.beta.sessions.events.send(
        session_id=session.id,
        events=[
            {
                "type": "user.message",
                "content": [
                    {
                        "type": "text",
                        "text": "Create a file in the temp directory, "
                                "count its lines, and report back.",
                    }
                ],
            }
        ],
    )
```

Notice it's `events` — plural. Events are how everything flows in this API.

### Step 5: Consume the stream

Finally, we consume the stream, still inside the `with` block from step 4. There are three event types that matter for this demo:

- `agent.message` — Claude's text
- `agent.tool_use` — what tool Claude picked
- `session.status_idle` — the agent has stopped and is waiting for input

This demo stops at the first idle event. In your own app, check `event.stop_reason.type` before you treat the work as done: `end_turn` means the agent finished its turn or you interrupted it, and `requires_action` means a tool call needs an answer from you.

```python
    for event in stream:
        if event.type == "agent.message":
            for block in event.content:
                if block.type == "text":
                    print(block.text, end="", flush=True)
        elif event.type == "agent.tool_use":
            print(f"\n[tool] {event.name}")
        elif event.type == "session.status_idle":
            print("\n--- Agent done ---")
            break
```

Run it, and the output is the agent reasoning out loud — actual text, the tools it picks, and a final answer. All of it running inside Anthropic's container, not yours:

![Terminal output of the managed agent run: agent, environment, and session IDs are created, then the event stream shows the agent writing the file, running its tools, and reporting that the file contains 3 lines](images/03c04c48b719.png)

### The trade

Usually with agents, we have our own loop where we have to control everything. With managed agents, you delegate that loop, the sandbox, and the resumability — and just consume the event stream as it comes in. The session's event history is stored on the server. So if your connection drops, open a new stream, list the past events to see what you missed, and skip any live event the list already returned. See [Reconnect without missing events](https://platform.claude.com/docs/en/managed-agents/events-and-streaming#reconnect-without-missing-events) for the code.

In a production app, this is the shape for long-running, file-touching, "go organize this for me" tasks. Picture a file share cleanup: a managed agent reads a target directory structure spec, walks the messy incoming folder, moves files into the right project folders, archives duplicates and zero-byte garbage, and flags anything it can't confidently place — all in a session that can run for minutes against thousands of files. Here's what that looks like in a real app — a fileshare cleanup dashboard streaming the agent's activity live as it sorts, archives, and flags files:

![A fileshare cleanup web app powered by a managed agent, showing the folder tree being organized alongside a live activity feed of the agent's events as it moves and archives files](images/95406d68d7a0.png)

### Recap

- **Managed agents are the agent loop, run for you** — on Anthropic's infrastructure instead of your server.
- The flow is: **create an agent, create an environment, create a session, send events in, and stream events out** .
- The **agent** (model, system prompt, toolset) is reusable across runs; the **session** is a single run; **events** are how everything flows.
- Open the event stream **before** sending your kickoff message — it only delivers events that occur after it opens.
- Watch for three events: `agent.message` (text), `agent.tool_use` (tool picks), and `session.status_idle` (stopped and waiting for input, with `stop_reason.type` saying why).
- Reach for managed agents when the loop would run too long, do too much, or need to survive a hiccup. Reach for a manual loop when you want full control.
