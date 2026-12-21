# Built-in tools

> Source: https://academy.claude.com/courses/claude-platform-101/built-in-tools · 6 min

### Video: Built-in tools

<!-- visual at 00:00 skipped: title card "Built-in tools" -->

You can build your own custom tools, but some capabilities are common enough that Anthropic ships them pre-built. You don't write the code. You don't host the sandbox. You just declare the tool and Anthropic runs it.

<!-- diagram from video at 00:12 -->
*(on screen at 00:12)* `src/lesson-07-builtin-tools.ts`:

```ts
const client = new Anthropic();

console.log("=== web_search ===\n");

const search = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  tools: [{ type: "web_search_20260209", name: "web_search" }],
  messages: [
    {
      role: "user",
      content: "What is the most recent Anthropic Claude model release? One sentence.",
    },
  ],
});
```

Anthropic provides server tools that run on their infrastructure. You don't execute these, Anthropic does, which means you don't need an agent loop for these calls. Claude calls the tools on their own. The result comes back inside the same response.

#### Server tools

<!-- visual at 00:15 skipped: section card "Server tools" -->

So the main ones is a web search, which searches the internet, returns results with citations, code execution, which writes and runs Python in a sandbox, and web fetch, which retrieves full content from URLs.

<!-- diagram from video at 00:29 -->
*(on screen at 00:29: terminal, window title "npx tsx src/lesson-07-builtin-tools.ts"; wrapped as on screen)*

```text
❯ npx tsx src/lesson-07-builtin-tools.ts
=== web_search ===

[tool] code_execution({"code":"results = await web_search({\"query\": \"most recent Anthrop
ic Claude model release 2025\"})\nimport json\nfor r in results[:3]:\n    print(r['title'])
\n    print(r['content'][:300])\n    print()\n"})
[tool] web_search({"query":"most recent Anthropic Claude model release 2025"})
[tool] code_execution({"code":"import json\nresults = await web_search({\"query\": \"most r
ecent Anthropic Claude model release 2025\"})\nparsed = json.loads(results) if isinstance(r
esults, str) else results\nfor r in parsed[:3]:\n    print(r['title'])\n    print(r['conten
t'][:400])\n    print()\n"})
[tool] web_search({"query":"most recent Anthropic Claude model release 2025"})
The most recent Anthropic Claude model release is **Claude Opus 4.7**, described as their m
ost capable generally available model for complex reasoning and agentic coding.


=== code_execution ===
```

<!-- diagram from video at 00:30 -->
```mermaid
flowchart LR
  subgraph S["Popular server tools"]
    direction LR
    W["Web Search<br/>Searches the internet, returns results with citations"]
    C["Code Execution<br/>Writes and runs Python in a managed sandbox"]
    F["Web Fetch<br/>Retrieves full content from URLS"]
  end
```

*(on screen at 00:30–00:40)* Under "Popular server tools" the three cards appear one by one, left to right: "Web Search", "Code Execution", "Web Fetch".

<!-- visual at 00:42 skipped: section card "Demo" -->

So let's check out some of the big ones in one file.

<!-- diagram from video at 00:44 -->
*(on screen at 00:44)* `src/lesson-07-builtin-tools.ts`:

```ts
const client = new Anthropic();

console.log("=== web_search ===\n");

const search = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 1024,
  tools: [{ type: "web_search_20260209", name: "web_search" }],
  messages: [
    {
      role: "user",
      content: "What is the most recent Anthropic Claude model release? One sentence.",
    },
  ],
});

for (const block of search.content) {
  if (block.type === "text") console.log(block.text);
  if (block.type === "server_tool_use") console.log(`[tool] ${block.name}(${JSON.stringify(block.input)})`);
}
```

Two message.create calls, one with the web search, and one with code execution. Now two things to notice. First, there's no agent loop here. We don't switch on-stop reason. We don't push tool results back.

<!-- diagram from video at 00:59 -->
*(on screen at 00:59)* Code execution call:

```ts
console.log("\n\n=== code_execution ===\n");

const calc = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 2048,
  tools: [{ type: "code_execution_20250825", name: "code_execution" }],
  messages: [
    {
      role: "user",
      content: "Compute the standard deviation of [4, 8, 15, 16, 23, 42] using Python. Show the code.",
    },
  ],
});
```

*(on screen at 00:59: further down the same file, lines 40–50, the loop over `calc.content`; lines 45–48 are selected)*

```ts
for (const block of calc.content) {
  if (block.type === "server_tool_use" && block.name === "code_execution") {
    const input = block.input as { code?: string };
    console.log(`[python]\n${input.code ?? ""}`);
  }
  if (block.type === "code_execution_tool_result") {
    const c = block.content;
    if (c && c.type === "code_execution_result") console.log(`[stdout]\n${c.stdout || c.stderr || ""}`);
  }
  if (block.type === "text") console.log(`\n${block.text}`);
}
```

Anthropic runs the tool server side, and the response already contains the result. Second, the response now has new block types, server tool use for the tool call, code execution tool result for the output, plus the regular text blocks. So let's run it. For web search, you'll see that Claude's tool call printed, then a one-sentence answer about the latest model release, with the search citations folded in. For code execution, you'll see the actual Python Claude wrote, the stdout from the sandbox running it, and a final text answer.

<!-- diagram from video at 01:29, 01:32 -->
*(on screen at 01:29, 01:32: terminal, the `code_execution` part of the output, scrolling; wrapped as on screen)*

````text
=== code_execution ===


Here's the code and a breakdown of the results:

```python
import statistics

data = [4, 8, 15, 16, 23, 42]

mean     = statistics.mean(data)
pop_std  = statistics.pstdev(data)   # Population standard deviation
sam_std  = statistics.stdev(data)    # Sample standard deviation

print(f"Data         : {data}")
print(f"Mean         : {mean}")
print(f"Population SD: {pop_std:.4f}")
print(f"Sample SD    : {sam_std:.4f}")
```

---

### 📊 Results

| Metric | Value |
|---|---|
| **Mean** | 18.0 |
| **Population SD** | 12.3153 |
| **Sample SD** | 13.4907 |

---

### 🔍 Key Difference: Population vs. Sample SD

| Type | When to Use | Divisor |
|---|---|---|
| **Population SD** (`pstdev`) | You have the **entire** dataset | **N** |
| **Sample SD** (`stdev`) | Your data is a **sample** of a larger population | **N - 1** (B
essel's correction) |

In most real-world scenarios (e.g., surveys, experiments), **Sample SD** is preferred since
 your data typically represents a *sample* of a larger population.
~/cdpcourse/projects/apps/lessons-simple                                26s  11:58:17 AM
❯
````

We didn't have to start up a search crawler. We didn't run a Python sandbox. We declared two tools and got both for free.

#### Client tools

<!-- visual at 01:38 skipped: section card "Client tools" -->

Worth knowing the other category exists.

<!-- diagram from video at 01:42 -->
*(on screen at 01:42, "Anthropic-provided tools" table from the docs)*

> Anthropic provides two kinds of tools: **server tools** that execute on Anthropic's infrastructure, and **client tools** where Anthropic defines the schema but your application handles execution. Both kinds appear in your request's `tools` array alongside any user-defined tools.

| Tool | type | Execution | Status |
|---|---|---|---|
| Web search tool | web_search_20260209, web_search_20250305 | Server | GA |
| Web fetch tool | web_fetch_20260209, web_fetch_20250910 | Server | GA |
| Code execution tool | code_execution_20260120, code_execution_20250825 | Server | GA |
| Advisor tool | advisor_20260301 | Server | Beta: advisor-tool-2026-03-01 |
| Tool search tool | tool_search_tool_regex_20251119, tool_search_tool_bm25_20251119 | Server | GA |
| MCP connector | mcp_toolset | Server | Beta: mcp-client-2025-11-20 |
| Memory tool | memory_20250818 | Client | GA |
| Bash tool | bash_20250124 | Client | GA |
| Text editor tool | text_editor_20250728, text_editor_20250124 | Client | GA |
| Computer use tool | computer_20251124, computer_20250124 | Client | Beta: computer-use-2025-11-24, computer-use-2025-01-24 |

*(on screen at 01:42)* Below: "For model compatibility, see each tool's page. Supported models vary by tool and by tool version."

Client tools run where your code runs. They're shipped in the Claude SDK, so you don't have to define the schema yourself. Two of these examples are memory, which Claude reads and writes memory across sessions, and bash, a persistent bash shell so Claude can execute commands. Same shape as a custom tool, but the SDK gives you the schema and a sensible runner.

<!-- diagram from video at 01:56 -->
*(on screen at 01:56: the client tools loop, lines 97–110, zoomed in; line 104 is selected; the cut-off line above it ends the prompt with `Then read it back and tell me what's stored.",`)*

```ts
while (true) {
  const res = await client.beta.messages.create({
    model: "claude-sonnet-4-6",
    max_tokens: 2048,
    betas: ["computer-use-2025-01-24", "context-management-2025-06-27"],
    tools: [
      { type: "bash_20250124", name: "bash" },
      { type: "memory_20250818", name: "memory" },
    ],
    messages,
  });

  console.log(`\nstop_reason=${res.stop_reason}`);
  messages.push({ role: "assistant", content: res.content });
```

#### Why this matters in production

So in a production app, this is the shortest path to features that would otherwise take weeks. Web search powers a fact check endpoint that verifies every numeric and regulatory claim in a draft against the live web. But a reminder, just because it's validated on the internet, doesn't mean that it's true.

<!-- diagram from video at 02:11 -->
*(on screen at 02:11: browser tab "Meridian Engineering Ops", `http://localhost:3001/proposals`, the "Proposals" page scrolled into a generated fact-check report (narrow column, wrapped as on screen; cut off at the bottom of the window); a "Run calc" button sits in the panel to its right)*

```text
Now I have sufficient information to write the
comprehensive fact-check report.

---

# Meridian Transit Center Proposal — Claim-by-Claim Fact
Check

---

## Claim 1: Building Area — 12,000 sf Transit Center

**Verdict: ✅ Unable to Verify (project-specific) — but
internally consistent with referenced cost models**

This is a project-specific design parameter and cannot be
independently confirmed or denied. However, it is worth
noting that

RSMeans cost data references a bus terminal building
model that assumes a 12,000 square foot building as its
baseline for cost estimating purposes

, which at minimum confirms this is a plausible and
industry-recognized size for a transit center of this
type. No independent verification of the actual site
program is possible from public sources.

---

## Claim 2: Deep Foundations Engaging Dense Glacial Till
at -38 ft

**Verdict: ⚠️ Unable to Verify — geotechnical claim
requires site-specific subsurface investigation**

The depth and soil description (dense glacial till at -38
ft) are geotechnical assertions that can only be
confirmed or refuted by a site-specific geotechnical
report (boring logs, SPT data, etc.). This is not a code
or standards-based claim and cannot be verified from
```

So always double check Claude's work.

<!-- diagram from video at 02:20 -->
*(on screen at 02:20: the terminal run from 00:29 again; wrapped as on screen)*

```text
❯ npx tsx src/lesson-07-builtin-tools.ts
=== web_search ===

[tool] code_execution({"code":"results = await web_search({\"query\": \"most recent Anthrop
ic Claude model release 2025\"})\nimport json\nfor r in results[:3]:\n    print(r['title'])
\n    print(r['content'][:300])\n    print()\n"})
[tool] web_search({"query":"most recent Anthropic Claude model release 2025"})
[tool] code_execution({"code":"import json\nresults = await web_search({\"query\": \"most r
ecent Anthropic Claude model release 2025\"})\nparsed = json.loads(results) if isinstance(r
esults, str) else results\nfor r in parsed[:3]:\n    print(r['title'])\n    print(r['conten
t'][:400])\n    print()\n"})
[tool] web_search({"query":"most recent Anthropic Claude model release 2025"})
The most recent Anthropic Claude model release is **Claude Opus 4.7**, described as their m
ost capable generally available model for complex reasoning and agentic coding.


=== code_execution ===
```

#### Recap

Server tools, web search, code execution, web fetch, are declared in your tools array.

<!-- diagram from video at 02:22 -->
```mermaid
flowchart LR
  subgraph S["Main server tools"]
    direction LR
    W["Web Search<br/>Searches the internet<br/>Return Results with Citations"]
    C["Code Execution<br/>Writes and runs Python<br/>In a managed sandbox"]
    F["Web Fetch<br/>Retrieves full content from URLS"]
  end
```

<!-- diagram from video at 02:25 -->
*(on screen at 02:25)* Code execution call:

```ts
console.log("\n\n=== code_execution ===\n");

const calc = await client.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 2048,
  tools: [{ type: "code_execution_20250825", name: "code_execution" }],
  messages: [
    {
      role: "user",
      content: "Compute the standard deviation of [4, 8, 15, 16, 23, 42] using Python. Show the code.",
    },
  ],
});
```

Anthropic runs them. You get the result in the same response, with no loop required. And that, hosted by Anthropic IDEA, scales all the way up, with managed agents, which apply it to the entire agent, not just one tool.

<!-- diagram from video at 02:31 -->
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

<!-- diagram from video at 02:36 -->
*(on screen at 02:36: Claude Console (sidebar BUILD: Dashboard, Workbench, Agents, Environments, Sessions, Memory stores, Files, Skills; ANALYTICS: Usage, Cost, Logs, Batches; CLAUDE CODE: Usage, Preferences; Documentation), a Managed Agents session transcript with one "Agent" event open on the right; the session URL and ID are left out; the "..." in event titles is on screen)*

```text
Default / Sessions / (session ID)                         [ Actions ]  [ Ask Claude ]
Kanban: Incident response: API latency spike   Running
Kanban: Incident response: API latency spike · kanban-demo-env · 3m 13s · 134k/11.4k · 3 minutes ago
[ Transcript ]  Debug   All events                                      Copy all

Error  MCP server 'slack' initialize failed: server URL not found                    0:00:03
User   ALERT: P1 — API response times spiked to 4200ms (thres...                      0:00:03
Agent  # 🚨 P1 INCIDENT RESPONSE ACTIVATED ...             7.9k / 438                 0:00:11
Tool   Bash                                    Error      4.2s                       0:00:11
Tool   Bash                                    8.3k / 244   865ms                    0:00:21
Tool   Bash                                    9.3k / 512   678ms                    0:00:31
Agent  Good — the pattern is clear: **DNS reso...          10.3k / 1.7k               0:00:59
Tool   Write                                               865ms                     0:00:59
Agent  ✅ **Phase 1 complete.** Diagnostics re...           12.0k / 1.0k               0:01:13
Tool   Bash                                                819ms                     0:01:13
Tool   Bash                                    13.0k / 1.6k  635ms                   0:01:34
Tool   Write                                   14.6k / 2.8k  561ms                   0:02:16
Tool   Bash                                    17.4k / 63    705ms                   0:02:20
Agent  Excellent — 10.9x degradation factor co...          19.3k / 2.5k               0:02:58
Tool   Write                                               894ms                     0:02:58
Agent  ✅ **Phase 2 complete.** Log analysis co...          21.8k / 656                0:03:12
Tool   Bash                                                842ms                     0:03:12
```

```text
Agent  Message
0:02:58 · 37.9s

Content
Excellent — 10.9x degradation factor confirmed. Now writing the formal log analysis report.
```

<!-- visual at 02:40, 02:43 skipped: end card "claude.com/courses" -->

### Lesson notes

### Server tools: declared by you, run by Anthropic

Anthropic provides **server tools** that run on their infrastructure. You don't execute these — Anthropic does. That means you don't need an agent loop for these calls. Claude calls the tools on its own, and the result comes back inside the same response.

The main ones are:

- **Web search** — searches the internet and returns results with citations
- **Code execution** — writes and runs Python in a sandbox
- **Web fetch** — retrieves full content from URLs

### Two server tools in one file

Let's check out some of the big ones in one file: two `messages.create` calls, one with web search and one with code execution.

```python
import anthropic

client = anthropic.Anthropic()

# Call 1: web search — Anthropic runs the search server-side
search_response = client.messages.create(
    model="claude-opus-5",
    max_tokens=1024,
    tools=[{"type": "web_search_20260209", "name": "web_search"}],
    messages=[
        {"role": "user", "content": "What is Anthropic's latest model release? Answer in one sentence."}
    ],
)

for block in search_response.content:
    if block.type == "server_tool_use":
        print(f"Tool call: {block.name} — {block.input}")
    elif block.type == "text":
        print(block.text)

# Call 2: code execution — Claude writes and runs Python in a sandbox
code_response = client.messages.create(
    model="claude-opus-5",
    max_tokens=1024,
    tools=[{"type": "code_execution_20260120", "name": "code_execution"}],
    messages=[
        {"role": "user", "content": "Calculate the mean and standard deviation of [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]"}
    ],
)

for block in code_response.content:
    if block.type == "server_tool_use":
        print(f"Tool call: {block.name} — {block.input}")
    elif block.type == "bash_code_execution_tool_result":
        print(f"stdout: {block.content.stdout}")
    elif block.type == "text":
        print(block.text)
```

Two things to notice:

1. **There's no agent loop here.** We don't switch on `stop_reason`. We don't push tool results back. Anthropic runs the tool server-side, and the response already contains the result.
2. **The response has new block types.** A `server_tool_use` block for the tool call, a code execution tool result block for the output, plus the regular `text` blocks.

### Running it

For web search, you'll see Claude's tool call printed, then a one-sentence answer about the latest model release with the search citations folded in.

For code execution, you'll see the actual Python Claude wrote, the stdout from the sandbox running it, and a final text answer.

We didn't have to spin up a search crawler. We didn't run a Python sandbox. We declared two tools and got both for free.

### The other category: client tools

Worth knowing the other category exists. **Client tools** run where your code runs. Anthropic publishes their schemas and trains Claude on them, so you don't have to define the schema yourself. Two examples:

- **Memory** — Claude reads and writes memory across sessions
- **Bash** — a persistent bash shell so Claude can execute commands

![The Anthropic docs table of built-in tools, with memory and bash listed as client tools alongside server tools like web fetch and code execution](images/e1774053aa11.png)

They have the same shape as a custom tool, but the schema is built into Claude. Your code still runs them: for memory, four of the SDKs ship a helper that handles Claude's memory calls against storage you provide, and for bash, your application runs the shell itself.

### Why this matters in production

In a production app, this is the shortest path to features that would otherwise take weeks. Web search can power a fact-check endpoint that verifies every numeric and regulatory claim in a draft against the live web.

![A proposal review app using web search to fact-check the regulatory and numeric claims in a draft proposal](images/b99c7263b4d1.png)

One reminder, though: just because something is validated on the internet doesn't mean it's true. Always double-check Claude's work.

### Recap

- **Server tools** — web search, code execution, web fetch — are declared in your `tools` array. Anthropic runs them.
- You get the result in the same response, with **no agent loop required** . Look for `server_tool_use` and tool result blocks alongside the regular text blocks.
- **Client tools** like memory and bash run where your code runs. The schema is built into Claude, four of the SDKs ship a helper for memory, and for bash, your code runs the shell.
- The "hosted by Anthropic" idea scales all the way up: **managed agents** apply it to the entire agent, not just one tool.
