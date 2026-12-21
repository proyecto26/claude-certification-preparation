# Context management

> Source: https://academy.claude.com/courses/claude-platform-101/context-management · 6 min

### Video: Context management

<!-- visual at 00:00 skipped: title card "What is context management?" -->

Every request that you send Claude has a context window. A million tokens sounds like a lot, but it runs out faster than you think once you're shipping a real agent.

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: a model spec table from the docs, zoomed in; the label of the last row is cut off by the frame after "Reliable")*

```text
Priority Tier         Yes
Comparative latency   Moderate
Context window        1M tokens
Max output            128k tokens
Reliable              Jan 2026²
```

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: Meridian Compliance report with the Findings panel, zoomed in, while the auto-review runs; the memo text to the left is cut off)*

```text
Findings · 0     [ + Add finding ]  [ Auto-reviewing... ]
ALL  HIGH  MEDIUM  LOW  AGENT  MANUAL
Agent reviewing sections and citing codes...

AGENT ACTIVITY
Waiting for first event...
```

*(on screen: when the review is done, the first finding card, tagged "Agent")*

```text
Memo Section 2 — Seismic Loads; IBC-2021-1808.6                                   Agent
The memo cites IBC 2021 §1808.6 as the authority for treating backfill as dynamic during the design seismic event. However, §1808.6 as retrieved governs seismic provisions for foundation systems supporting structures in SDC C–F (pile caps, mat foundations, continuous reinforcement) — it does not directly address dynamic lateral earth pressure on retaining walls. The correct authority for seismic earth pressure on retaining walls is ASCE 7-22 Chapter 11/12 and ASCE 41 or NCHRP-611 Mononobe-Okabe guidance. This incorrect citation creates a documentation gap: the design may be procedurally correct, but the regulatory basis is not properly grounded. The memo must be corrected to cite the applicable seismic lateral earth pressure provision so the Authority Having Jurisdiction (AHJ) can verify compliance. Additionally, the Seismic Design Category (SDC) for this site is never stated; SDC determines whether seismic earth pressure must be included at all and governs the required pseudo-static acceleration coefficient kh used in the M-O calculation.
```

And this is where context management comes in.

<!-- diagram from video at 00:10–00:14 -->
```mermaid
flowchart TD
  subgraph P["Four patterns for managing context"]
    J["Just-in-time context"]
    C["Compaction"]
    K["Caching"]
    M["Memory"]
  end
```

It's how you stay inside the window without losing what matters.

#### What is context?

<!-- visual at 00:16 skipped: section card "What is context?" -->

Context is everything Claude sees on a given turn.

The system prompt, the message history, tool definitions, tool results, attached files, skills, thinking blocks.

<!-- diagram from video at 00:18–00:36 -->
```mermaid
flowchart TD
  subgraph W["What is Context?"]
    SP["System Prompt"]
    MH["Message History"]
    T["Tools"]
    FS["Files and Skills"]
    TB["Thinking Blocks"]
  end
```

It's the input to every single API call. You pay for it on the way in and you pay for it on the way out. And once it's full, the request fails.

So the goal isn't fit everything. The goal is fit the right things in.

<!-- visual at 00:38 skipped: section card "Building with Claude Code" (brief flash) -->

Anthropic publishes four patterns for managing context and long-running agents. Three are first-class API features and one is a design pattern.

<!-- diagram from video at 00:40–00:48 -->
```mermaid
flowchart TD
  subgraph P["Four patterns for managing context"]
    J["Just-in-time context"]
    C["Compaction"]
    K["Caching"]
    M["Memory"]
  end
```

#### Just-in-time context

One is the just-in-time context.

<!-- diagram from video at 00:48 -->
```mermaid
flowchart TD
  subgraph P["Four patterns for managing context"]
    J["Just-in-time context"]
    C["Compaction"]
    K["Caching"]
    M["Memory"]
  end
  classDef hl stroke-width:4px
  classDef faded opacity:0.35
  class J hl
  class C,K,M faded
```

Don't load everything up front. Load what the agent needs now and let it pull more in via tools when it asks. The compliance review agent doesn't get the entire building, codebook in a system prompt.

<!-- diagram from video at 00:55 -->
*(on screen at 00:55: editor `just-in-time.ts — lessons-simple` (tabs caching.ts, compaction.ts, just-in-time.ts, memory.ts), lines 17–37 under the sticky line 14 `const CODE_SECTIONS: Record<string, string> = {`; the entry above line 17 is cut off and ends `additional story of the dwelling.",`)*

```ts
  "R602": "Studs shall be placed with their wide dimension perpendicular to the wall. Three studs minimum at each corner of an exterior wall.",
};

const tools = [
  {
    name: "lookup_building_code",
    description: "Fetch a specific building code section by ID (e.g., 'R311.7')",
    input_schema: {
      type: "object" as const,
      properties: { section_id: { type: "string" as const } },
      required: ["section_id"],
    },
  },
];

const baseline = await client.messages.countTokens({
  model: "claude-sonnet-4-6",
  system: SYSTEM,
  messages: [{ role: "user", content: "What are the requirements for stairway width and tread depth?" }],
});
console.log(`system prompt baseline: ${baseline.input_tokens} tokens`);
```

It calls lookup building code when it needs a section.

<!-- diagram from video at 01:05 -->
*(on screen at 01:05: terminal, window title "npx tsx src/lesson-10/just-in-time.ts"; the lines appear one by one, then the picture fades back to the "Four patterns for managing context" grid with "Just-in-time context" highlighted)*

```text
❯ npx tsx src/lesson-10/just-in-time.ts
system prompt baseline: 41 tokens
  loaded R311.7.1: 11 tokens
  loaded R311.7.5.2: 11 tokens
  loaded R311.7: 49 tokens

codebook tokens loaded via tools: 71
(vs. dumping the entire codebook into the system prompt up front)
~/cdpcourse/projects/apps/lessons-simple                                12s  01:19:17 PM
❯
```

#### Compaction

When a conversation runs long, Anthropic server-side compaction summarizes older turns into a single block.

<!-- diagram from video at 01:07 -->
```mermaid
flowchart TD
  subgraph P["Four patterns for managing context"]
    J["Just-in-time context"]
    C["Compaction"]
    K["Caching"]
    M["Memory"]
  end
  classDef hl stroke-width:4px
  classDef faded opacity:0.35
  class C hl
  class J,K,M faded
```
 Add a context management key that holds a edits and then a type. Just like this.

The API auto-summarizes when input crosses the triggered threshold.

#### Prompt caching

Prompt caching lets you mark stable parts of the request.

<!-- diagram from video at 01:22 -->
```mermaid
flowchart TD
  subgraph P["Four patterns for managing context"]
    J["Just-in-time context"]
    C["Compaction"]
    K["Caching"]
    M["Memory"]
  end
  classDef hl stroke-width:4px
  classDef faded opacity:0.35
  class K hl
  class J,C,M faded
```

The system prompt, the tool definitions, a long document, and reuses them across calls at a fraction of the cost. So if your system prompt is 4,000 tokens and you call it 100 times an hour, well, caching is the difference between a usable bill and a phone call from finance.

<!-- diagram from video at 01:22–01:30 -->
*(on screen at 01:22: `src/lesson-10/caching.ts`)*

```ts
const client = new Anthropic();

const codebook = readFileSync("./fixtures/codebook-excerpt.md", "utf8");

async function ask(question: string, label: string) {
  const message = await client.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 256,
    system: [
      {
        type: "text",
        text: codebook,
        cache_control: { type: "ephemeral" },
      },
    ],
    messages: [{ role: "user", content: question }],
  });

  const { input_tokens, cache_creation_input_tokens, cache_read_input_tokens } =
    message.usage;
  console.log(
    `${label}: input=${input_tokens} cache_create=${cache_creation_input_tokens} cache_read=${cache_read_input_tokens}`,
  );
}
```

<!-- diagram from video at 01:37 -->
*(on screen at 01:37: terminal, window title ".../projects/apps/lessons-simple"; the two "Run" lines are selected)*

```text
❯ npx tsx src/lesson-10/caching.ts
Run 1 (cold): input=15 cache_create=2713 cache_read=0
Run 2 (warm): input=3 cache_create=12 cache_read=2713
~/cdpcourse/projects/apps/lessons-simple                                6s  01:17:15 PM
❯
```

#### Memory

Some context needs to survive across sessions, user preferences, the agent's running notes, what was decided last week. The recommended primitive is the memory tool. Claude Reason writes a memories directory via tool calls. You implement the storage backend client-side.

So this could be like a file system, database, encrypted store, whatever you want.

<!-- diagram from video at 01:52 -->
*(on screen at 01:52: editor `memory.ts — lessons-simple`, lines 110–128; the line above 110 is cut off)*

```ts
      break;
    }

    if (res.stop_reason === "tool_use") {
      messages.push({ role: "assistant", content: res.content });
      const results: Anthropic.ToolResultBlockParam[] = [];
      for (const block of res.content) {
        if (block.type !== "tool_use") continue;
        const input = block.input as Record<string, any>;
        console.log(`  [memory ${input.command}] ${input.path ?? input.old_path ?? ""}`);
        const out = handleMemory(input);
        results.push({ type: "tool_result", tool_use_id: block.id, content: out });
      }
      messages.push({ role: "user", content: results });
    }
  }

console.log(`\nMemory directory: ${ROOT}`);
console.log("Run again to see Claude read what it wrote.");
```

And Anthropic auto-injects a system instruction telling Claude to check the memory directory before starting work.

#### Layering the patterns

In a production app, you'll usually layer all four at once. The compliance review agent caches a system prompt and tool definitions and pulls building code sections in just-in-time via lookup building code.

<!-- diagram from video at 02:07 -->
*(on screen at 02:07: Meridian Compliance report with the Findings panel, zoomed in, while the auto-review runs; the "AGENT ACTIVITY" list scrolls as events arrive; the "…" inside the entries is on screen; the memo text to the left is cut off)*

```text
Findings · 0     [ + Add finding ]  [ Auto-reviewing... ]
ALL  HIGH  MEDIUM  LOW  AGENT  MANUAL
Agent reviewing sections and citing codes...

AGENT ACTIVITY
Waiting for first event...
```

```text
AGENT ACTIVITY
I'll begin the compliance review immediately. Let me run all independent…
search_building_codes(retaining wall seismic dynamic earth pre…)
search_building_codes(retaining wall surcharge load pedestrian…)
search_building_codes(ACI 318 lap splice Class B tension devel…)
```

```text
AGENT ACTIVITY
I'll begin the compliance review immediately. Let me run all independent…
lookup_building_code(IBC-2021-1808.6)
lookup_building_code(ACI-318-25-25.4)
lookup_building_code(ACI-318-25-26.7)
lookup_building_code(IBC-2021-1807.2)
lookup_building_code(IBC-2021-1610)
cache_read=0 cache_create=0 input=2179
```

```text
AGENT ACTIVITY
okups in parallel to ground every finding before filing.Search results were empty …
lookup_building_code(ASCE-7-22-12.1)
lookup_building_code(IBC-2021-1604.8)
lookup_building_code(IBC-2021-1808.4)
lookup_building_code(ACI-318-25-25.4.2)
lookup_building_code(IBC-2021-1605.3)
cache_read=2924 cache_create=596 input=551
```

And each pattern handles a different failure mode. Cost, window size, statelessness. Pick the ones that match what's breaking.

<!-- diagram from video at 02:22 -->
*(on screen at 02:22: compaction)*

```ts
  betas: ["compact-2026-01-12"],
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  messages,
  context_management: {
    edits: [{ type: "compact_20260112" }],
  },
});

const compactionBlock = response.content.find((b...
```

#### Recap

Context isn't free and it isn't infinite.

<!-- diagram from video at 02:24–02:26 -->
```mermaid
flowchart TD
  subgraph W["What is Context?"]
    SP["System Prompt"]
    MH["Message History"]
    T["Tools"]
    FS["Files and Skills"]
    TB["Thinking Blocks"]
  end
```

Load just-in-time. Compact what's old. And remember what has to survive across sessions. Four patterns but one goal.

<!-- diagram from video at 02:34 -->
```mermaid
flowchart TD
  subgraph P["Four patterns for managing context"]
    J["Just-in-time context"]
    C["Compaction"]
    K["Caching"]
    M["Memory"]
  end
  classDef hl stroke-width:4px
  classDef faded opacity:0.35
  class J,C,K,M hl
```

Either wire these up by hand or use Claude Managed Agents, which ship with caching and compaction on by default.

<!-- diagram from video at 02:38 -->
*(on screen at 02:38: Claude Console, Default / Memory stores / managed-agents-demo, zoomed in; the store's ID is left out; the "incidents" folder is being opened and its entries are still loading)*

```text
managed-agents-demo   Active
Created 1 minute ago   Updated 1 minute ago

v incidents
> saas-pricing

Select a memory to view its contents.
```

<!-- visual at 02:45 skipped: end card "claude.com/courses" -->

### Lesson notes

### What counts as context

Context is **everything Claude sees on a given turn** :

- The system prompt
- The message history
- Tool definitions and tool results
- Attached files and skills
- Thinking blocks

![Diagram of the five components of context: system prompt, message history, tools, files and skills, and thinking blocks](images/0223d85fc703.png)

It's the input to every single API call. You pay for it on the way in, and you pay for it on the way out. And once the window is full, the request fails.

So the goal isn't to fit everything in. The goal is to **fit the right things in** .

Anthropic publishes **four patterns** for managing context in long-running agents. Three are first-class API features, and one is a design pattern.

![Diagram of the four patterns for managing context: just-in-time context, compaction, caching, and memory](images/aa9eae1644ea.png)

### Pattern 1: Just-in-time context

Don't load everything upfront. Load what the agent needs *now* , and let it pull more in via tools when it asks.

Think of a compliance review agent. It doesn't get the entire building code book stuffed into its system prompt — it calls a `lookup_building_code` tool when it needs a specific section. This is the design pattern of the four: nothing special in the API, just a deliberate choice about what you load and when.

### Pattern 2: Server-side compaction

When a conversation runs long, Anthropic's **server-side compaction** summarizes old turns into a single block. You opt in by adding a `context_management` key to your request, holding an edit with a type:

```python
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5",
    max_tokens=16000,
    context_management={
        "edits": [
            {"type": "compact_20260112"}
        ]
    },
    messages=messages,
)
```

The API auto-summarizes when the input crosses the trigger threshold. You don't have to track conversation length yourself.

`max_tokens` limits the summary as well as the reply, so this sample sets it to 16,000. If the limit is too low, the summary can stop partway with no error. That partial summary still replaces the old turns, so Claude loses whatever was left out.

### Pattern 3: Prompt caching

**Prompt caching** lets you mark the stable parts of a request — the system prompt, the tool definitions, a long document — and reuse them across calls at a fraction of the cost.

The math matters more than it looks. If your system prompt is 4,000 tokens and you call it 100 times an hour, caching is the difference between a usable bill and a phone call from finance.

### Pattern 4: The memory tool

Some context needs to survive *across sessions* : user preferences, the agent's running notes, what was decided last week. The recommended primitive for this is the **memory tool** .

Here's how it works:

- Claude reads and writes to a memory directory via tool calls.
- You implement the storage backend client-side — a file system, a database, an encrypted store, whatever you want.
- Anthropic auto-injects a system instruction telling Claude to check the memory directory before starting work.

![A memory directory viewed in the browser, with folders for incidents and saas-pricing and a saved incident note from a previous session](images/151cfe356d66.png)

### Layering the patterns

In a production app, you'll usually layer all four at once. The compliance review agent caches its system prompt and tool definitions, and pulls building code sections in just in time via `lookup_building_code`.

Each pattern handles a different failure mode: **cost** , **window size** , **statelessness** . Pick the ones that match what's breaking for you.

### Recap

- Context is everything Claude sees on a turn — and it isn't free or infinite. Once the window fills, the request fails.
- **Just-in-time context** : load what's needed now, let tools pull in the rest. This is the design pattern of the four.
- **Server-side compaction** : add a `context_management` key, and the API summarizes old turns automatically when input crosses the trigger threshold.
- **Prompt caching** : mark stable parts of the request and reuse them across calls at a fraction of the cost.
- **The memory tool** : Claude reads and writes a memory directory via tool calls; you own the storage backend, so context survives across sessions.
- Four patterns, one goal. Wire them up by hand, or use Claude managed agents, which ship with caching and compaction on by default.
