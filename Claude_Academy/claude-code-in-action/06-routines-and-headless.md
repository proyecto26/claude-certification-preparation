# Scheduled tasks and headless

> Source: https://academy.claude.com/courses/claude-code-in-action/routines-and-headless · 7 min

### Video: Scheduled tasks and headless

<!-- visual at 00:00 skipped: title card "Hand work to Claude on a schedule" with the mascot -->

Once you trust Claude to do a task, the next move is to stop doing it by hand. The most direct way needs no script or a server, a routine, which is a saved prompt plus repositories and connectors that runs on Anthropic's managed infrastructure whenever it's triggered.

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: the bottom of a Claude Code terminal, zoomed in, while "/schedule" is typed; the slash menu that opens above it for a moment lists unrelated personal commands and is left out)*

```text
❯ /sched
⏵⏵ accept edits on (shift+tab to cycle)
```

<!-- diagram from video at 00:13 -->
*(on screen at 00:13: the bottom of a Claude Code terminal, zoomed in; the command is still being typed)*

```text
❯ /schedule daily lcut filler-
⏵⏵ accept edits on (shift+tab to cycle)
```

When you need full control instead, headless mode and the agent SDK run Claude code from your own scripts and applications. Start with a path where you build nothing.

<!-- diagram from video at 00:28 -->
*(on screen at 00:28–00:54, under the kinetic title "Routines": the new-routine form on the web; the instructions are still being typed when the form fades out, and "GitHub event" is greyed out)*

```text
Name *
Priority Backlog Scan

Instructions
Look at the sentry tickets that are currently there and determine what is the most pressing thing needed to be

Fable 5
Select a repository                                                  Cloud

Select a trigger
Schedule
Run on a recurring cron schedule or once at a future time
GitHub event                                                         Select a repository first
Run when a GitHub webhook event fires
API
Trigger from your own code by sending a POST request
```

<!-- visual at 00:29 skipped: section title card "Routines: nothing to write, nothing to host" -->

A routine bundles a prompt, the repository it works on and any connectors it needs, then runs that bundle in the cloud on a trigger, a cron schedule, an HTTP post to its API endpoint, or a GitHub event like a new pull request. The infrastructure is Anthropic, so there's no machine of yours staying on overnight and no workflow file to maintain.

You create one from the web at Claude.ai slash code slash routines or from inside Claude code where you can run slash schedule daily dependency audit at 9am.

<!-- diagram from video at 00:36 -->
*(on screen at 00:36: "/schedule"; with terminal / command-bar icon, code window with check mark icon, calendar grid icon)*

<!-- diagram from video at 00:38 -->
*(on screen at 00:38: "/schedule"; with terminal / command-bar icon, code window with check mark icon, calendar grid icon, stopwatch icon)*

<!-- diagram from video at 00:39 -->
*(on screen at 00:39: "/schedule"; with terminal / command-bar icon, code window with check mark icon, calendar grid icon, stopwatch icon, globe icon)*

<!-- diagram from video at 00:41, 00:43 (the six icons have no text) -->
*(on screen at 00:41, 00:43: "/schedule"; with terminal / command-bar icon, code window with check mark icon, calendar grid icon, stopwatch icon, globe icon, lightning bolt icon; the six icons have no text)*

A morning dependency audit or a PR triage that fires when a new pull request lands. Anything that's the same prompt on a recurring trigger fits. Three things to know before you rely on it though.

<!-- diagram from video at 01:06 -->
*(on screen at 01:06: Claude Code terminal, window title "claude — ~/project")*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-routines-slash

❯ /schedule daily lcut filler-suite audit at 9am

● Routine created: daily lcut filler-suite audit (cron 0 9 * * *, every day at 9:00 AM).

✻ Cogitated for 3s

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Routines are a research preview, so behavior and limits will just keep on moving.

<!-- diagram from video at 01:08 -->
*(on screen at 01:08: "Routines are in research preview")*

A recurring schedule runs at most hourly, and each run starts from a fresh clone of your default branch and can only push to Claude slash prefix branches unless you loosen that per repo, which is the guardrail that keeps an autonomous run from rewriting main.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: "Routines are in research preview", "Routines are maxed at 1 hourly")*

<!-- diagram from video at 01:15 -->
*(on screen at 01:15: "Routines are in research preview", "Routines are maxed at 1 hourly", "Can only push to branches with the claude/ prefix")*

<!-- visual at 01:24 skipped: section title card "When you need full control: headless mode" -->

When the job needs your environment or logic around that run, drop to headless mode. The dash p flag, alias print, runs Claude code as a one-shot command with no interactive 2e.

It reads standard in and write standard out, so it pipes like any other shell tool.

<!-- diagram from video at 01:37 -->
*(on screen at 01:37: terminal, window title "claude — ~/project"; the command is typed over the preceding seconds and its output arrives at the end of the shot)*

```text
❯ claude -p "Which filler words does src/intel/fillers.ts detect, and are any common ones (like 'basically' or 'literally') missing? Keep it brief"
⚠ claude.ai connectors are disabled because ANTHROPIC_API_KEY or another auth source is set and takes precedence over your claude.ai login · Unset
it to load your organization's connectors
**Tier 1** (auto-removable, gap-bounded): `uh`, `um`, `erm`, `mmm`

**Tier 2** (contextual, needs script-alignment to confirm unscripted): `you know`, `i mean`, `kind of`, `sort of`, `like`, `so`, `right`, `basicall
y`, `actually`

`basically` is already covered (tier 2). Missing: `literally`, and similarly common ones like `honestly`, `just`, `obviously`.
❯
```

<!-- visual at 01:41 skipped: section title card "--bare: deterministic mode for CI" -->

Bear skips auto-discovery of hooks, skills, plugins, MCP servers, and the Claude MD file.

<!-- diagram from video at 01:44 -->
*(on screen at 01:44: a shell in `~/fastapi-project` while the command is being typed; it is sent before more than "claude -" can be read)*

```text
~/fastapi-project  master !6 ?5                                         01:05:59 PM
❯ claude -
```

You get Claude, plus the tools that you allow explicitly, and nothing the local environment happens to load.

<!-- diagram from video at 01:48 -->
*(on screen at 01:48: Claude Code, window title "Claude Code", with the slash menu open while "/s" is typed)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · API Usage Billing
~/fastapi-project

  /status                       Show Claude Code status including version, model, account, API
                                connectivity, and tool statuses
  /skills                       List available skills
  /sandbox                      ○ sandbox disabled (⏎ to configure)
❯ /s
```

<!-- diagram from video at 01:51 -->
*(on screen at 01:51: the Skills panel of the same session)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · API Usage Billing
~/fastapi-project

Skills

No skills found
Create skills in .claude/skills/ or ~/.claude/skills/

Esc to close
```

Startup is much faster this way.

<!-- visual at 01:54 skipped: section title card "--json-schema: constrained output" -->

Now, you can pair the JSON schema with output format JSON, and Claude constraints the structure output to match your schema. The schema matching object lands in the structured output field of the JSON response. So, you can pull it with a jq command and pipe it into a database or another script.

<!-- diagram from video at 02:09 -->
*(on screen at 02:09)*

```
claude -p "Extract the exported function names from src/core/style.js" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}' \
  | jq '.structured_output.functions'
[
  "compute",
  "parseInline",
  "parseSheet",
  "parseLength",
  "parseDashArray"
]
```

<!-- visual at 02:10 skipped: section title card "Resume by session ID" -->

For multi-step automation, capture the session's ID from a JSON output and resume.

<!-- diagram from video at 02:13 -->
*(on screen at 02:13: terminal, window title "claude — ~/project", zoomed in on the end of the first command; lines cut off at the left and right edges start or end in "…")*

```text
…ts and propose one concrete way to reduce false positives in filler-word detection. Outline the chang…
…format json | tee /tmp/lcut-plan.json | jq -r .result
…because ANTHROPIC_API_KEY or another auth source is set and takes precedence over your claude.ai logi…
…ctors
```

<!-- diagram from video at 02:19 -->
*(on screen at 02:19: terminal, zoomed in on the plan printed by the first run; lines cut off at the right edge end in "…", a half-hidden line at the top edge is left out; the shot cuts while the command is being typed, before its closing quote)*

```text
**The problem:** `like`, `right`, `so`, `actually`, `basically` are matched by surface text alone (`findFillerCandidate…
ILLER_PHRASES`, lines 30-41). But these words are extremely common as real content:
- "I **like** turtles" (verb) / "it looks **like** this" (preposition)
- "turn **right**" / "you're **right**" (not discourse "right?")
- "**so** good" (intensifier, not conjunction filler)

Today, if such a usage happens to be ad-libbed (not present in the aligned script's tokens for that line), `evaluateCan…
aight to `"unscripted per alignment"` and marks it removable — even though it's semantically load-bearing, not a filler…
his scripted," not "is this word functioning as a filler here," so this gap survives even with good alignment coverage.

**Proposed fix:** Add a lightweight collocation guard before a tier-2 candidate is emitted (or before it's allowed to b…
l per-word list of adjacent-token patterns that indicate ordinary content usage, e.g.:
- `like` → skip if preceded by `feel(s)/felt/look(s)/looked/sound(s)/seem(s)` (verb complement), or followed by a deter…
/them/him/her`) (preposition object).
- `right` → skip if preceded by `turn/all/that's/you're/alright-context`, or followed by a direction/noun.
- `so` → skip if followed immediately by an adjective/adverb with no clause-final pause (intensifier use, e.g. "so good…

Implementation: a small `CONTENT_USAGE_GUARDS: Record<string, (prev, next) => boolean>` map, checked in `findFillerCand…
 phrase matches (around line 163) — if the guard fires, don't emit the candidate at all (or emit it but force `removabl…
e `"likely content usage (verb/preposition), not filler"`).

This keeps the change scoped and testable (pure function, easy unit tests per word), doesn't touch the alignment/gap ma…
s the highest-frequency false-positive words instead of trying to solve general disambiguation.

Want me to implement this?
❯ claude --resume "$(jq -r .session_id /tmp/lcut-plan.json)" -p "Go ahead and implement the approach you just proposed
```

One script kicks off the work. Another resumes it later with full context.

<!-- visual at 02:20 skipped: section title card "The Agent SDK" -->

The agent SDK gets you a library that embeds Claude code inside of your own TypeScript or Python applications.

<!-- diagram from video at 02:24 -->
*(on screen at 02:24: VS Code, window title "review_file.py — agent-sdk-example", two editors side by side; left `review_file.py` (sticky line 27 above lines 33–48, soft-wrapped lines joined))*

```python
async def main():
        permission_mode="default",                # ask before anything not allowlisted
        max_turns=3,
    )

    # Iterate the messages Claude streams back.
    async for message in query(
        prompt=f"Read {target} and give me a 3-bullet summary of what it does.",
        options=options,
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text, end="", flush=True)
        elif isinstance(message, ResultMessage):
            print("\n\n---")
            print(f"done: {message.subtype}  cost: ${message.total_cost_usd or 0:.4f}")
```

*(on screen at 02:24: right editor, `review-file.ts` lines 13–30 (soft-wrapped lines joined))*

```typescript
 */
import { query } from "@anthropic-ai/claude-agent-sdk";

const target = process.argv[2] ?? "package.json";

// A prompt plus options — the same primitives you'd pass on the CLI.
for await (const message of query({
  prompt: `Read ${target} and give me a 3-bullet summary of what it does.`,
  options: {
    systemPrompt: "You are a terse senior engineer. No preamble.",
    allowedTools: ["Read", "Grep", "Glob"], // read-only: no edits, no shell
    permissionMode: "default",              // ask before anything not allowlisted
    maxTurns: 3,
  },
})) {
  // Iterate the messages Claude streams back.
  if (message.type === "assistant") {
    for (const block of message.message.content) {
```

Both expose a query function and the same primitives as the CLI.

<!-- diagram from video at 02:30 -->
*(on screen at 02:30: both editors scrolled down; left `review_file.py` (sticky line 27 above lines 38–51))*

```python
async def main():
    async for message in query(
        prompt=f"Read {target} and give me a 3-bullet summary of what it does.",
        options=options,
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text, end="", flush=True)
        elif isinstance(message, ResultMessage):
            print("\n\n---")
            print(f"done: {message.subtype}  cost: ${message.total_cost_usd or 0:.4f}")


anyio.run(main)
```

*(on screen at 02:30: right editor, `review-file.ts` (sticky line 21 above lines 24–37))*

```typescript
  options: {
    permissionMode: "default",              // ask before anything not allowlisted
    maxTurns: 3,
  },
})) {
  // Iterate the messages Claude streams back.
  if (message.type === "assistant") {
    for (const block of message.message.content) {
      if (block.type === "text") process.stdout.write(block.text);
    }
  } else if (message.type === "result") {
    console.log("\n\n---");
    console.log(`done: ${message.subtype}  cost: $${message.total_cost_usd?.toFixed(4)}`);
  }
}
```

You pass a prompt, plus options like allow tools, a system prompt, and a permission mode. Then iterate the messages that Claude streams back.

<!-- diagram from video at 02:33 -->
*(on screen at 02:33–02:41: terminal, window title "npm run start"; the output streams in and ends as below)*

```text
❯ ls
.
├── node_modules
├── package-lock.json
├── package.json
├── review-file.ts
└── tsconfig.json
❯ npm run start

> agent-sdk-example@1.0.0 start
> tsx --env-file=.env review-file.ts

I'll read the package.json file.- **Claude Agent SDK demo** (`agent-sdk-example` v1.0.0) — an ESM/Type
Script example project built around `@anthropic-ai/claude-agent-sdk`, described as "Claude Code 201 Le
sson 6 — Agent SDK example".
- **Entry point** is `review-file.ts`, run via `npm start` → `tsx --env-file=.env review-file.ts` (loa
ds env vars from `.env`, likely your API key).
- **Tooling**: `tsx`, `typescript`, and `@types/node` as dev deps; runs TypeScript directly without a
separate build step.

---
done: success  cost: $0.1717
```

Routines are the default for repeat work.

<!-- diagram from video at 02:42 -->
*(on screen at 02:42: the /schedule command from 00:13 being typed again)*

```text
❯ /schedule daily lcut filler-
⏵⏵ accept edits on (shift+tab to cycle)
```

<!-- diagram from video at 02:44 -->
*(on screen at 02:44: "/schedule"; with terminal / command-bar icon, code window with check mark icon, calendar grid icon, stopwatch icon, globe icon)*
*(diagram: the "/schedule" icon graphic again, five icons shown mid-animation)*

It runs on Anthropic's infrastructure and nothing for you to host.

Drop to headless when the job needs your pipeline. Dash P to pipe data through a script.

<!-- diagram from video at 02:53 -->
*(on screen at 02:53: terminal, window title "claude — ~/project"; the command is still being typed when the shot cuts)*

```text
❯ claude -p "Which filler words does src/intel/fillers.ts detect, and are any common ones (like 'bas
```

Bear when CI needs the same results every single run.

<!-- diagram from video at 02:57, 02:58 -->
*(on screen at 02:57: the shell from 01:44 again)*

```text
~/fastapi-project  master !6 ?5                                         01:05:59 PM
❯ claude -
```

*(on screen at 02:58: Claude Code starts, window title "Claude Code")*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · API Usage Billing
~/fastapi-project

                                                              ● high · /effort
❯ Try "how does payments.py work?"
  ? for shortcuts · ← for agents                              In redact_guardrail.py
```

<!-- diagram from video at 02:59 -->
*(on screen at 02:59: the two editors again, as at 02:24; left `review_file.py` (sticky line 27 above lines 33–48, soft-wrapped lines joined))*

```python
async def main():
        permission_mode="default",                # ask before anything not allowlisted
        max_turns=3,
    )

    # Iterate the messages Claude streams back.
    async for message in query(
        prompt=f"Read {target} and give me a 3-bullet summary of what it does.",
        options=options,
    ):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text, end="", flush=True)
        elif isinstance(message, ResultMessage):
            print("\n\n---")
            print(f"done: {message.subtype}  cost: ${message.total_cost_usd or 0:.4f}")
```

*(on screen at 02:59: right editor, `review-file.ts` lines 13–30 (soft-wrapped lines joined))*

```typescript
 */
import { query } from "@anthropic-ai/claude-agent-sdk";

const target = process.argv[2] ?? "package.json";

// A prompt plus options — the same primitives you'd pass on the CLI.
for await (const message of query({
  prompt: `Read ${target} and give me a 3-bullet summary of what it does.`,
  options: {
    systemPrompt: "You are a terse senior engineer. No preamble.",
    allowedTools: ["Read", "Grep", "Glob"], // read-only: no edits, no shell
    permissionMode: "default",              // ask before anything not allowlisted
    maxTurns: 3,
  },
})) {
  // Iterate the messages Claude streams back.
  if (message.type === "assistant") {
    for (const block of message.message.content) {
```

And the agent SDK when the work belongs inside of your own product.

<!-- visual at 03:07 skipped: end card "claude.com/courses" -->

### Scheduled tasks: a saved prompt that runs in the cloud

A cloud scheduled task is the most direct way to automate repeat work. There's no script and no server. It bundles three things: a prompt, the repository it works on, and any connectors it needs. Then it runs that bundle in the cloud whenever it's triggered.

The key part is that the infrastructure is Anthropic's. There's no machine of yours staying on overnight, and there's no workflow file for you to maintain. You describe the job once and it just runs.

A scheduled task doesn't need a schedule. It can fire on a few kinds of triggers:

- A cron schedule, like every morning at 9am.
- An HTTP POST to its API endpoint, so your own code can kick it off.
- A GitHub event, like a new pull request landing.

Anything that's the same prompt on a recurring trigger is a good fit. A morning dependency audit. A PR triager that fires when a new pull request comes in. A daily scan of your Sentry tickets to figure out what's most urgent.

Here's the mental model for what a scheduled task ties together: a prompt, the repo, connectors, and a trigger.

### Two ways to create one

You can create a scheduled task from the web at `claude.ai/code/routines`. You give it a name, write the instructions describing what Claude should do in each session, pick a repository, and choose a trigger.

You can also create one from inside Claude Code without leaving your terminal. Just run the `/schedule` command and describe what you want in plain language, for example:

/schedule daily dependency audit at 9am

Same idea, either entry point. Pick whichever fits your flow.

### Three things to know before you rely on cloud scheduled tasks

Before you lean on cloud scheduled tasks for anything important, keep these three limits in mind.

- **Cloud scheduled tasks are a research preview.** Behavior and limits will keep moving, so don't be surprised if things change.
- **A recurring schedule runs at most hourly.** If you need something more frequent, a cloud scheduled task isn't the tool.
- **Runs start from a fresh clone of your default branch and push to a `claude/` branch, unless your prompt names another branch.** When a GitHub pull request event triggers the run, the pull request's repository starts from the pull request's head commit instead, as long as it's the first repository in the scheduled task. To control which branches a run can push to, use branch protection rules or rulesets on GitHub. GitHub applies them to the GitHub access you connected, so a rule your access can bypass won't block the push.

### Headless mode: when you need your own environment

Cloud scheduled tasks are great when the work can run on Anthropic's infrastructure. But sometimes the job needs your environment, or logic wrapped around the run. That's when you drop to headless mode, which the docs now call non-interactive mode.

The core of headless mode is the `-p` flag (short for `--print`). It runs Claude Code as a one-shot command with no interactive UI. It reads standard in and writes standard out, so it pipes like any other shell tool:

git diff | claude -p "summarize the changes in this diff"

One thing worth knowing: on its own, `-p` loads the same context an interactive session would, including hooks, skills, plugins, MCP servers, and the CLAUDE.md file. To skip all of that, add `--bare`, covered below.

### Getting structured output back

Because headless mode pipes like any shell tool, you'll often want structured data back instead of prose. You can pair a JSON schema with the JSON output format, and Claude will constrain its output to match your schema.

The object that matches your schema lands in the `structured_output` field of the JSON response. So you can pull it out with a `jq` command and pipe it into a database or another script:

```bash
claude -p "Extract the exported function names from src/core/style.js" \
  --output-format json \
  --json-schema '{"type":"object","properties":{"functions":{"type":"array","items":{"type":"string"}}},"required":["functions"]}' \
  | jq '.structured_output.functions'
```

That gives you a clean array you can hand to whatever comes next.

### Multi-step automation with sessions

For work that happens across multiple steps, you don't have to cram everything into one command. Save the JSON output, then resume the session by its ID:

```bash
claude -p "Plan how to add input validation to the signup form" \
  --output-format json > /tmp/plan.json

claude -p "Carry out the plan" \
  --resume "$(jq -r .session_id /tmp/plan.json)" \
  --permission-mode acceptEdits
```

One script kicks off the work. Another resumes it later with full context. This is handy when the first pass produces a plan and a second pass carries it out.

### Consistent runs for CI

When you want CI runs to depend less on each machine's setup, there's a mode built for that.

The `--bare` flag skips auto-discovery of hooks, skills, plugins, MCP servers, and the CLAUDE.md file. You get Claude with the Bash, file read, and file edit tools, plus what you pass in with a flag like `--settings` or `--mcp-config`. Hooks passed with `--settings` still don't run. Startup is faster, and less depends on the machine, but Claude Code still reads settings files such as `~/.claude/settings.json` for things like permission rules. Bare mode doesn't use your subscription login, so set `ANTHROPIC_API_KEY` first.

### The Agent SDK: Claude Code inside your own app

The last step on the spectrum is the Agent SDK. This gets you a library that embeds Claude Code inside your own TypeScript or Python applications.

Both languages expose a `query` function and the same primitives as the CLI. You pass a prompt plus options, like:

- `allowedTools` to list the tools Claude can use without asking,
- a system prompt,
- and a permission mode.

Then you iterate over the messages Claude streams back and handle them however your app needs. It's the same engine as the CLI, just callable from inside your product.

### Which one should you reach for?

Here's the quick decision guide:

- **Cloud scheduled tasks** are the default for repeat work. They run on Anthropic's infrastructure with nothing for you to host.
- **Headless mode with `-p`** is for when the job needs your pipeline and you want to pipe data through a script.
- **`--bare`** is for when you want CI runs to depend less on each machine's setup.
- **The Agent SDK** is for when the work belongs inside your own product.

Start with cloud scheduled tasks. Drop down the spectrum only when the job needs the extra control.
