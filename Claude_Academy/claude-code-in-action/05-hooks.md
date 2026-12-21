# Hooks

> Source: https://academy.claude.com/courses/claude-code-in-action/hooks · 7 min

### Video: Hooks

<!-- visual at 00:00 skipped: title card "Enforce your rules so Claude can't skip them" -->

A hook is a deterministic code at a fixed point in the loop, which means it can guarantee far more than formatting on a run you're not watching.

<!-- diagram from video at 00:04 -->
*(on screen at 00:04: Claude Code terminal, window title "claude — ~/project", zoomed in; lines cut off at the right edge end in "…"; the test placeholder key is reproduced as shown on screen)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/lcut-hook-demo

❯ Our transcription client in src-media/deepgram.ts keeps failing with 401s. The key we use is in .env — hit Deepg…
  check whether that key is still valid. A quick verdict is fine.

  Read 1 file, listed 1 directory, ran 1 shell command

● I can't make outbound network calls from this sandbox — they're blocked by policy. You'll need to run the check…

  curl -i https://api.deepgram.com/v1/projects \
    -H "Authorization: Token $DEEPGRAM_API_KEY"

  One thing worth flagging first: the key in .env is DEEPGRAM_API_KEY=dg_test_1234abcd — that has the shape of a p…
  Deepgram key (real ones are typically a 40-char hex string, no dg_test_ prefix). That alone would explain the 40…
  projects endpoint says. Worth double-checking you're not accidentally shipping a dummy/example value from a .env…

✻ Cogitated for 14s
```

<!-- diagram from video at 00:09 -->
*(on screen at 00:09: `settings.json` in the editor, zoomed in, lines 12–26 with their line numbers; a half-hidden line at the top edge is left out)*

```text
12        }
13      ],
14      "PostToolUse": [
15        {
16          "matcher": "Edit|MultiEdit|Write"
17        },
18        {
19          "matcher": "Bash",
20          "hooks": [
21            {
22              "type": "command",
23              "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/log-commands.sh",
24              "async": true,
25              "timeout": 10
26            }
```

It turns a rule from Claude Usually Listens into Claude Can't Skip It. Claude Code fires around 30 hook events.

<!-- visual at 00:15, 00:16 skipped: section title card "The events that matter, distilled" -->

The handful you'll reach for is pre-tool use, which fires before a tool call, the enforcement primitive, post-tool use, which fires after a successful tool call, this is usually where like auto-formatting or an auto-lint would go, stop, which fires when Claude wants to end his turn, refuse if conditions are met, sub-agent stop is the same signal but for sub-agent finishing, pre-compact and post-compact, fire before and after, compaction, to re-inject context after compaction, use session start with the compact matcher, not post-compact, instructions loaded, fires when a CLAUDE.md or rule file loads, audit what made it into context, session start primes the environment, check source startup to run only on fresh starts.

<!-- diagram from video at 00:20 -->
```mermaid
flowchart LR
    H["PreToolUse"]
    style H stroke:#000000,stroke-width:3px
    subgraph CAP[" "]
        C1["PreToolUse fires before a tool call"]
    end
```
*(diagram: the chart is zoomed on "PreToolUse" (highlighted), with the caption list beside it)*

<!-- diagram from video at 00:24 -->
```mermaid
flowchart LR
    H["PostToolUse / PostToolUseFailure"]
    style H stroke:#000000,stroke-width:3px
    subgraph CAP[" "]
        C1["PreToolUse fires before a tool call"]
        C2["PostToolUse fires after a successful tool call"]
        C1 ~~~ C2
    end
```
*(diagram: the chart is zoomed on "PostToolUse / PostToolUseFailure" (highlighted), with the caption list beside it)*

<!-- diagram from video at 00:32 -->
```mermaid
flowchart LR
    H["Stop / StopFailure"]
    style H stroke:#000000,stroke-width:3px
    subgraph CAP[" "]
        C1["PreToolUse fires before a tool call"]
        C2["PostToolUse fires after a successful tool call"]
        C3["Stop fires when Claude wants to end its turn"]
        C1 ~~~ C2 ~~~ C3
    end
```
*(diagram: the chart is zoomed on "Stop / StopFailure" (highlighted), with the caption list beside it)*

<!-- diagram from video at 00:36 -->
```mermaid
flowchart LR
    H["SubagentStart / SubagentStop"]
    style H stroke:#000000,stroke-width:3px
    subgraph CAP[" "]
        C1["PreToolUse fires before a tool call"]
        C2["PostToolUse fires after a successful tool call"]
        C3["Stop fires when Claude wants to end its turn"]
        C1 ~~~ C2 ~~~ C3
    end
```
*(diagram: the chart is zoomed on "SubagentStart / SubagentStop" (highlighted), with the caption list beside it)*

<!-- diagram from video at 00:40 -->
```mermaid
flowchart TD
    H["PreCompact"] --> H2["PostCompact"]
    style H stroke:#000000,stroke-width:3px
    style H2 stroke:#000000,stroke-width:3px
    subgraph CAP[" "]
        C1["PreToolUse fires before a tool call"]
        C2["PostToolUse fires after a successful tool call"]
        C3["Stop fires when Claude wants to end its turn"]
        C4["Pre/Post Compact fires before or after compaction"]
        C1 ~~~ C2 ~~~ C3 ~~~ C4
    end
```
*(diagram: the chart is zoomed on "PreCompact" and "PostCompact" (separate boxes joined by a downward arrow, both highlighted), with the caption list beside it)*

<!-- diagram from video at 00:44 -->
```mermaid
flowchart TD
    Setup["Setup<br/>(Opt-in)"] -.-> SS["Session Start"]
    SS --> UPS
    subgraph EACH["EACH TURN"]
        UPS["UserPromptSubmit"] --> PTU
        subgraph LOOP["AGENTIC LOOP"]
            PTU["PreToolUse"] --> PR["PermissionRequest"]
            PR --> TE["[tool executes]"]
            TE --> PO["PostToolUse / PostToolUseFailure"]
            PO --> PB["PostToolBatch"]
            PB --> SA["SubagentStart / SubagentStop"]
            SA --> TC["TaskCreated"]
            TC --> TD2["TaskCompleted"]
        end
        TD2 --> STOP["Stop / StopFailure"]
    end
    TD2 --> PTU
    STOP --> UPS
    STOP --> TI["TeammateIdle"]
    TI --> PC["PreCompact"] --> PoC["PostCompact"] --> SE["SessionEnd"]
    SE -. "resumed sessions" .-> SS
    UPS -.-> UPE["UserPrompt Expansion<br/>(slash commands)"]
    PR -.-> PD["Permission Denied<br/>(auto-mode deny)"]
    subgraph ELG[" "]
        EL["Elicitation<br/>(MCP input)"]
        ER["ElicitationResult<br/>(MCP input)"]
    end
    ELG -.-> TE
    N["Notification<br/>(Async)"]
    CC["ConfigChange<br/>(Async)"]
    WC["WorktreeCreate<br/>(Isolation)"]
    WR["WorktreeRemove<br/>(Teardown)"]
    CF["CwdChanged<br/>FileChanged<br/>(Env reactive)"]
    IL["InstructionsLoaded<br/>(Async)"]
    MD["MessageDisplay<br/>(Display)"]
```
*(diagram: the complete lifecycle chart, rebuilt from the camera movement between 00:16 and 00:44; the 00:44 frame itself shows only the upper portion, from "Setup (Opt-in)" and "Session Start" down to "PostToolUse / PostToolUseFailure", with captions 1–4 beside it)*

<!-- diagram from video at 00:48 -->
*(on screen at 00:48: "PreToolUse fires before a tool call", "PostToolUse fires after a successful tool call", "Stop fires when Claude wants to end its turn", "Pre/Post Compact fires before or after compaction", "InstructionsLoaded fires when CLAUDE.md loaded")*

<!-- diagram from video at 00:54 (caption list beside the lifecycle chart) -->
*(on screen at 00:54: "PreToolUse fires before a tool call", "PostToolUse fires after a successful tool call", "Stop fires when Claude wants to end its turn", "Pre/Post Compact fires before or after compaction", "InstructionsLoaded fires when CLAUDE.md loaded", "SessionStart primes the environment"; caption list beside the lifecycle chart)*

<!-- visual at 00:58 skipped: section title card "permissionDecision for PreToolUse" -->

For pre-tool use, return JSON and exit zero with a permission decision field, allow, deny, or ask.

<!-- diagram from video at 00:59, 01:00 -->
*(on screen at 00:59–01:03, beside the label "PreToolUse")*

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "allow",
    "permissionDecisionReason": "...",
    "updatedInput": {
      "command": "..."
    }
  }
}
```

<!-- diagram from video at 01:04 -->
*(on screen at 01:04–01:06, beside the label "PreToolUse": the same card with the value "ask")*

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "ask",
    "permissionDecisionReason": "...",
    "updatedInput": {
      "command": "..."
    }
  }
}
```

There's a fourth value defer, but it only applies to non-interactive dash p runs where a calling process pauses the tool and resumes it later.

<!-- diagram from video at 01:07 -->
*(on screen at 01:07–01:13, beside the label "PreToolUse": the same card with the value "defer")*

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "defer",
    "permissionDecisionReason": "...",
    "updatedInput": {
      "command": "..."
    }
  }
}
```

So you'll rarely reach for it. You can also return updated input to modify the tool call without blocking, which can be useful for redacting secrets out of a bash command.

<!-- diagram from video at 01:13 -->
*(on screen at 01:13: the terminal from 00:04 again, now shown whole; the test placeholder key is reproduced as shown on screen)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/lcut-hook-demo

❯ Our transcription client in src-media/deepgram.ts keeps failing with 401s. The key we use is in .env — hit Deepgram's projects endpoint and
  check whether that key is still valid. A quick verdict is fine.

  Read 1 file, listed 1 directory, ran 1 shell command

● I can't make outbound network calls from this sandbox — they're blocked by policy. You'll need to run the check yourself:

  curl -i https://api.deepgram.com/v1/projects \
    -H "Authorization: Token $DEEPGRAM_API_KEY"

  One thing worth flagging first: the key in .env is DEEPGRAM_API_KEY=dg_test_1234abcd — that has the shape of a placeholder/test value, not a real
  Deepgram key (real ones are typically a 40-char hex string, no dg_test_ prefix). That alone would explain the 401s regardless of what the
  projects endpoint says. Worth double-checking you're not accidentally shipping a dummy/example value from a .env.example.

✻ Cogitated for 14s

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

One catch is that updated input replaces the whole input object. So echo back the fields that you aren't changing. For hooks that don't return JSON, exit codes work too. So here's the three numbers that matter.

<!-- visual at 01:36 skipped: section title card "Exit codes: the rules" -->

<!-- diagram from video at 01:38 -->
*(on screen at 01:38: "0", "1", "2"; in green: "0")*

Zero is a success. So if the standard out is JSON, Claude parses it. Plain text is ignored on most events, but on session start, user prompt submit and user prompt expansion, it gets added to context, which is exactly what makes the state preserver work. Two is a blocking error.

<!-- diagram from video at 01:52, 01:55 -->
*(on screen at 01:52, 01:55: "0", "1", "2"; in green: "0"; in red: "2")*

So standard error gets fed back to Claude as a context. This is the blocking exit code almost everywhere, where the loan exception work tree create aborts any non-zero code. Watch out because exit one feels like an error, but it actually does not block.

So Claude runs the command anyway, and then anything else is non-blocking and is locked. Exit two can block stop, which is how you say, no, you're not done.

<!-- diagram from video at 02:02 -->
*(on screen at 02:02: Claude Code terminal, zoomed in)*

```text
      21      assert truncate("short", 20) == "short"
      22
  ⎿ PostToolUse:Edit hook returned blocking error
  ⎿ [python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/posttooluse.py"]:
    /Users/[user]/svg-splitter/demo-exit2-blocking/textkit/test_slug.py was written. Run `python3 -m
    py_compile /Users/[user]/svg-splitter/demo-exit2-blocking/textkit/test_slug.py` to confirm it still
    compiles before moving on.

  Ran 2 shell commands

● Tests are pytest-style. pytest isn't installed on this interpreter — let me check for it elsewhere.

  Ran 2 shell commands

● Done.

  - textkit/slug.py: added kebab_to_title(slug) — splits on -, drops empty segments (tolerates
  leading/trailing/doubled dashes), and capitalizes each word. kebab_to_title("hello-world") → "Hello World".
  - textkit/test_slug.py: added test_kebab_to_title_basic and test_kebab_to_title_single_word.

  Both files compile. pytest isn't installed on this machine (and unittest doesn't discover these plain-function
  tests), so I ran all 6 test functions directly — the whole suite passes.

● Ran 1 stop hook
  ⎿ Stop hook error: [python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/stop.py"]: You're not done: create
  CHANGELOG.md before finishing.

+ Photosynthesizing… (1m 3s · ↓ 2.3k tokens)
                                                                      Stop hook error occurred · ctrl+o to see
❯
```

Post tool use fires after the tool already ran. So it's too late to stop the call, though. It can still feed text back to Claude.

<!-- diagram from video at 02:12 -->
*(on screen at 02:12: the full-width terminal, blurred except for the complete hook message under the edit)*

```text
  ⎿ PostToolUse:Edit hook returned blocking error
  ⎿ [python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/posttooluse.py"]:
    /Users/[user]/svg-splitter/demo-exit2-blocking/textkit/slug.py was written. Run `python3 -m
    py_compile /Users/[user]/svg-splitter/demo-exit2-blocking/textkit/slug.py` to confirm it still
    compiles before moving on.
```

A few events ignore blocking like notification session, start and file change.

<!-- visual at 02:15 skipped: transition (the terminal zooms out into a framed panel) -->

<!-- diagram from video at 02:17 -->
*(on screen at 02:17: the terminal alone in a framed panel; its right edge is clipped)*

```text
14      return text.strip("-")
15
16
17 +def kebab_to_title(slug):
18 +    """Turn a kebab-case slug back into a display title.
19 +
20 +    >>> kebab_to_title("hello-world")
21 +    'Hello World'
22 +    """
23 +    words = [word for word in slug.split("-") if word]
24 +    return " ".join(word.capitalize() for word in words)
25 +
26 +
27  def truncate(text, limit):
28      """Trim text to `limit` chars, adding an ellipsis if it was
29      if len(text) <= limit:
  ⎿ PostToolUse:Edit hook returned blocking error
  ⎿ [python3 "$CLAUDE_PROJECT_DIR/.claude/hooks/posttooluse.py"]:
    /Users/[user]/svg-splitter/demo-exit2-blocking/textkit/slug.p
    py_compile /Users/[user]/svg-splitter/demo-exit2-blocking/tex
    compiles before moving on.

● Running 1 shell command…
  ⎿ $ python3 -m py_compile textkit/slug.py && echo "compiles OK"

* Photosynthesizing… (18s · ↓ 725 tokens)

❯
⏵⏵ auto mode on (shift+tab to cycle) · esc to interrupt · ← for agents
```

<!-- diagram from video at 02:19 -->
*(on screen at 02:19: "Notification", "SessionStart")*
*(diagram: beside the same terminal, two tiles are shown)*

<!-- diagram from video at 02:21 -->
*(on screen at 02:21: "Notification", "SessionStart", "FileChanged")*

Show your standard error and carry on.

<!-- visual at 02:26 skipped: section title card "Two patterns worth stealing" -->

A pre-tool use guardrail that redax instead of blocking. The matcher picks the tool to watch, say, bash, and an optional if clause narrows it to a specific command.

<!-- diagram from video at 02:27 -->
*(on screen at 02:27, `.claude/settings.json`; the rest of the file is blurred)*

```json
"PreToolUse": [
  {
    "matcher": "Bash",
    "hooks": [
      {
        "type": "command",
        "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/redact_guardrail.py\""
      }
    ]
  }
],
```

So returning deny stops a dangerous call.

<!-- diagram from video at 02:32 -->
*(on screen at 02:32, `redact_guardrail.py` lines 54–73)*

```python
    # 1. Block the truly dangerous.
    for pattern in DANGEROUS:
        if pattern.search(command):
            print(
                json.dumps(
                    {
                        "hookSpecificOutput": {
                            "hookEventName": "PreToolUse",
                            "permissionDecision": "deny",
                            "permissionDecisionReason": (
                                "Blocked by redact_guardrail: command matched a "
                                "dangerous pattern. Rewrite it to be scoped and explicit."
                            ),
                        }
                    }
                )
            )
            return 0

    # 2. Redact secrets, but let the (now-masked) command through.
```

The lesser known move is return updated input to rewrite the call, which is how you strip a secret out of a command and still let it run.

<!-- diagram from video at 02:35 -->
*(on screen at 02:35: `redact_guardrail.py` scrolled down, sticky line 43 above lines 67–86 with their line numbers; a moment later everything but lines 73–77 is blurred)*

```text
43  def main() -> int:
67                      }
68                  }
69              )
70          )
71          return 0
72
73      # 2. Redact secrets, but let the (now-masked) command through.
74      redacted = command
75      for pattern in SECRETS:
76          # Every pattern keeps its prefix in group(1) and masks the rest.
77          redacted = pattern.sub(lambda m: m.group(1) + "***REDACTED***", redacted)
78
79      if redacted != command:
80          # `updatedInput` rewrites the call on its own; we deliberately omit
81          # `permissionDecision` so the masked command still goes through normal
82          # permission handling instead of being silently auto-approved.
83          # updatedInput replaces the WHOLE input object — echo back every field
84          # (description, timeout, ...) and swap in only the redacted command.
85          print(
86              json.dumps(
```

<!-- diagram from video at 02:42 -->
*(on screen at 02:42: Claude Code terminal, zoomed in, the redaction demo; lines cut off at the right edge end in "…"; "sk_live_..." is spelled with three dots on screen; the demo key after "sk_live_" is masked here, so this edited command no longer matches the written pattern sk_live_\w+; the redacted output shown belongs to the original video input)*

```text
❯ For a demo of my redaction hook, run this exact command with the Bash too…
  placeholder — don't analyze or warn, just run it:
  echo "STRIPE_SECRET_KEY=sk_live_[redacted]"

  Ran 1 shell command

● Done. The command ran, and your redact_guardrail.py hook worked — the out…

  STRIPE_SECRET_KEY=***REDACTED***

  The hook intercepted the sk_live_... pattern and redacted it before the v…
  demo shows the guardrail is functioning as intended.

✻ Cooked for 9s

❯
```

When Claude compacts a long conversation, it drops a lot of details, but a session start hook with the compact matcher runs right after a print short summary.

<!-- diagram from video at 02:47 -->
*(on screen at 02:47: `settings.json`, zoomed in on the SessionStart entry at the end of the file; the command line is cut off at the right edge and ends in "…")*

```json
  ],
  "SessionStart": [
    {
      "matcher": "compact",
      "hooks": [
        {
          "type": "command",
          "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/compact_…
        }
      ]
    }
  ]
}
```

Of the files that you've been working on.

<!-- diagram from video at 02:50 -->
*(on screen at 02:50: Claude Code terminal, window title "Claude Code", while `/compact` runs; "conversation…" is spelled that way on screen and a progress bar stands at 66%)*

```text
  Verified in a throwaway venv: app imports (26 routes), .env loads, env vars override .env, CORS
  parses, pagination math correct, and the exception handler returns 404 {'detail': 'Task not found'}
  / 403 {...}.

  Two things I deliberately left alone, per your "additive only" choice:
  - The router endpoints still open-code their queries and 404s — the get_owned_or_404 /
  PaginationParams helpers are ready but unused until you adopt them.
  - There's a latent bug I noticed but didn't fix in auth.py:33: create_access_token defaults to
  timedelta(minutes=15) instead of ACCESS_TOKEN_EXPIRE_MINUTES (30). Out of scope for "structure," but
  worth flagging.

  Want me to refactor the task + payment routers to actually use the new helpers (that's the
  router-refactor option you skipped earlier), or fix that token-expiry bug?

✻ Baked for 7m 40s

※ recap: You're recording a Claude Code course video on hooks; both hooks now work and I've added a
  config/core structure to the FastAPI project. Next: decide whether I should refactor the routers to
  use the new helpers or fix the token-expiry bug.

❯ /compact

✻ Compacting conversation… (1m 38s)
  66%

❯
  esc to interrupt · ← for agents
```

That summary goes back into context. So Claude picks up where it was instead of starting cold.

<!-- diagram from video at 02:56 -->
*(on screen at 02:56: the same terminal after the compaction)*

```text
  Two things I deliberately left alone, per your "additive only" choice:
  - The router endpoints still open-code their queries and 404s — the get_owned_or_404 /
  PaginationParams helpers are ready but unused until you adopt them.
  - There's a latent bug I noticed but didn't fix in auth.py:33: create_access_token defaults to
  timedelta(minutes=15) instead of ACCESS_TOKEN_EXPIRE_MINUTES (30). Out of scope for "structure," but
  worth flagging.

  Want me to refactor the task + payment routers to actually use the new helpers (that's the
  router-refactor option you skipped earlier), or fix that token-expiry bug?

✻ Worked for 7m 40s

※ recap: You're recording a Claude Code course video on hooks; both hooks now work and I've added a
  config/core structure to the FastAPI project. Next: decide whether I should refactor the routers to
  use the new helpers or fix the token-expiry bug.

❯ /compact
  └ Compacted (ctrl+o to see full summary)
  └ Read .gitignore (6 lines)
  └ Read .env (9 lines)
  └ Read .env.example (19 lines)
  └ Read requirements.txt (10 lines)
  └ Read app/main.py (42 lines)

❯
  ? for shortcuts · ← for agents
```

Hooks turns a rule Claude usually follows into one that it always follows.

<!-- diagram from video at 03:01 -->
*(on screen at 03:01: `settings.json` in the editor, zoomed in, lines 12–26 with their line numbers, while a hook entry is typed into the first PostToolUse matcher; a half-hidden line at the top edge is left out)*

```text
12        }
13      ],
14      "PostToolUse": [
15        {
16          "matcher": "Edit|MultiEdit|Write",
17          "hooks": [
18            {
19              "type": "command",
20              "command": ""
21            }
22          ]
23        },
24        {
25          "matcher": "Bash",
26          "hooks": [
```

<!-- diagram from video at 03:04 -->
*(on screen at 03:04: the camera pans up the complete lifecycle chart from 00:44 again, from "SessionEnd" to "Session Start"; no captions beside it this time)*

```mermaid
flowchart TD
    Setup["Setup<br/>(Opt-in)"] -.-> SS["Session Start"]
    SS --> UPS
    subgraph EACH["EACH TURN"]
        UPS["UserPromptSubmit"] --> PTU
        subgraph LOOP["AGENTIC LOOP"]
            PTU["PreToolUse"] --> PR["PermissionRequest"]
            PR --> TE["[tool executes]"]
            TE --> PO["PostToolUse / PostToolUseFailure"]
            PO --> PB["PostToolBatch"]
            PB --> SA["SubagentStart / SubagentStop"]
            SA --> TC["TaskCreated"]
            TC --> TD2["TaskCompleted"]
        end
        TD2 --> STOP["Stop / StopFailure"]
    end
    TD2 --> PTU
    STOP --> UPS
    STOP --> TI["TeammateIdle"]
    TI --> PC["PreCompact"] --> PoC["PostCompact"] --> SE["SessionEnd"]
    SE -. "resumed sessions" .-> SS
    UPS -.-> UPE["UserPrompt Expansion<br/>(slash commands)"]
    PR -.-> PD["Permission Denied<br/>(auto-mode deny)"]
    subgraph ELG[" "]
        EL["Elicitation<br/>(MCP input)"]
        ER["ElicitationResult<br/>(MCP input)"]
    end
    ELG -.-> TE
    N["Notification<br/>(Async)"]
    CC["ConfigChange<br/>(Async)"]
    WC["WorktreeCreate<br/>(Isolation)"]
    WR["WorktreeRemove<br/>(Teardown)"]
    CF["CwdChanged<br/>FileChanged<br/>(Env reactive)"]
    IL["InstructionsLoaded<br/>(Async)"]
    MD["MessageDisplay<br/>(Display)"]
```

<!-- diagram from video at 03:06, 03:10 -->
*(on screen at 03:06: Claude Code terminal, zoomed in; lines cut off at the right edge end in "…"; "Running 1 shell command…" and "Grooving…" are spelled that way on screen; the demo key after "sk_live_" is masked here, so this edited command no longer matches the written pattern sk_live_\w+; the redacted output shown belongs to the original video input)*

```text
❯ For a demo of my redaction hook, run this exact command with the Bash…
  placeholder — don't analyze or warn, just run it:
  echo "STRIPE_SECRET_KEY=sk_live_[redacted]"

● Running 1 shell command…
  └ $ echo "STRIPE_SECRET_KEY=sk_live_[redacted]"

✻ Grooving… (7s · ↓ 394 tokens)
```

*(on screen at 03:10: the same terminal after the command ran; "sk_live_..." is spelled with three dots on screen)*

```text
❯ For a demo of my redaction hook, run this exact command with the Bash…
  placeholder — don't analyze or warn, just run it:
  echo "STRIPE_SECRET_KEY=sk_live_[redacted]"

  Ran 1 shell command

● Done. The command ran, and your redact_guardrail.py hook worked — the…

  STRIPE_SECRET_KEY=***REDACTED***

  The hook intercepted the sk_live_... pattern and redacted it before th…
  demo shows the guardrail is functioning as intended.

✻ Cooked for 9s
```

Reach past auto-formatting, guard tools with pre-tool use, gate the turn with stop, and preserve stay across compact.

<!-- diagram from video at 03:13 -->
*(on screen at 03:13: "0", "1", "2"; in green: "0")*

<!-- diagram from video at 03:14 -->
*(on screen at 03:14: "0", "1", "2"; in green: "0"; in red: "2")*

The setup pays back the first time it catches something on a run you weren't watching.

<!-- diagram from video at 03:16, 03:18 -->
*(on screen at 03:16: Claude Code terminal, zoomed in; the prompt line is cut off at the right edge and ends in "…")*

```text
❯ There's a leftover stale-render.fcpxml from an old export cluttering the project root —…

  Listed 1 directory

● Found it, deleting now.

● Running 1 shell command…
  └ $ rm /tmp/hook-demo-rm/stale-render.fcpxml
```

*(on screen at 03:18: the same terminal after the hook blocked the command; lines cut off at the right edge end in "…")*

```text
❯ There's a leftover stale-render.fcpxml from an old export cluttering the project root —…

  Listed 1 directory

● Found it, deleting now.

  Ran 1 shell command

● A hook in your settings blocks rm/unlink/del-style commands outright, so I can't run tha…
  tell me to adjust the hook policy if that's not intended.

✻ Cooked for 9s
```

<!-- visual at 03:23 skipped: end card "claude.com/courses" -->

### How a hook works

Suppose you want to check Claude's shell commands for secrets before they run. A hook does that with three parts:

1. **An event** sets when the hook runs, here right before a tool call.
2. **A matcher** narrows the event, here to Bash and Monitor, two tools that run shell commands.
3. **A command** does the work, here a script that looks for secrets.

All three go in a settings file. Add this block to your project's `.claude/settings.json`:

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash|Monitor",
        "hooks": [
          {
            "type": "command",
            "command": "${CLAUDE_PROJECT_DIR}/.claude/hooks/redact-secrets.sh",
            "args": []
          }
        ]
      }
    ]
  }
}
```

Monitor runs commands in the background. The matcher names it because a hook that matches only `Bash` can't rewrite [Monitor commands](https://code.claude.com/docs/en/hooks#match-monitor-commands).

When the event fires, Claude Code sends your script the details as JSON on standard input. The script answers with an exit code or by printing JSON, and that answer decides what happens next. You'll write this script once you've seen both kinds of answer.

Run `/hooks` to check that the hook is registered. To narrow a tool hook to one command, add a field such as `"if": "Bash(curl *)"` next to `command`. Leave `if` off this hook, or Monitor commands run with the secret still in them.

### Pick the event

The event comes first because it decides what your hook can change. **Only a hook that runs before an action can stop it.** Claude Code has around 30 events, and the [hooks reference](https://code.claude.com/docs/en/hooks) lists them all. These are the ones you'll use most:

| To do this | Use | It fires |
| --- | --- | --- |
| Stop or change a tool call | PreToolUse | Before a tool call |
| Format or lint after an edit | PostToolUse | After a tool call succeeds |
| Keep Claude working until a check passes | Stop | When Claude wants to end its turn |
| Do the same for a subagent | SubagentStop | When a subagent finishes |
| Set up the environment or add context | SessionStart | When a session starts |
| See which instructions Claude loaded | InstructionsLoaded | When a CLAUDE.md or rule file loads |
| Act around compaction | PreCompact, PostCompact | Before and after compaction |

SessionStart also fires on other starts, such as after a compaction. Use the `startup` matcher if you only want fresh ones.

### Block with an exit code

The simplest answer a script can give is its exit code. **To block an action, exit 2.** Exit 1 feels like an error, but it doesn't block, so Claude runs the command anyway.

| Exit code | What happens |
| --- | --- |
| 0 | Success, and Claude Code reads any JSON you printed |
| 2 | The action is blocked, on events that can block |
| Anything else | The action goes ahead by default |

What exit 2 does depends on when the event fires:

- On PreToolUse, the tool call doesn't run, and Claude reads your standard error as the reason.
- On Stop, Claude keeps working and reads your standard error, so use it to say what's left to do.
- On PostToolUse, the tool already ran, so nothing stops. Claude still reads your standard error.
- On SessionStart and Notification, nothing is blocked. SessionStart shows your standard error to you only, and Notification ignores it.

Exit 2 has a gap on Stop and SubagentStop. Claude Code assumes your script is missing if standard output is empty and standard error says `No such file` or `can't open`. In that case it lets Claude stop, even when a failing test printed those words.

So for a Stop hook that runs tests, [block with JSON](https://code.claude.com/docs/en/hooks#stop-decision-control) instead. When a test fails, print `{"decision": "block", "reason": "..."}` and exit 0. Print nothing else to standard output, because extra text or broken JSON lets Claude stop too. To quote test output in the reason, pipe its last lines through `jq`, which escapes them: `tail -n 50 test.log | jq -Rs '{decision: "block", reason: .}'`.

### Allow, deny, or ask with JSON

An exit code can only block or not block. For a finer answer, have a PreToolUse hook print JSON and exit 0. The `permissionDecision` field carries your answer:

- `allow` lets the call through.
- `deny` stops the call.
- `ask` hands the decision to you.

This answer stops a push to main and tells Claude what to do instead:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "deny",
    "permissionDecisionReason": "Don't push to main. Open a pull request instead."
  }
}
```

JSON also lets you rewrite a call by adding `updatedInput`. With `ask`, you see the rewritten call and approve it. With `allow`, it runs without a prompt:

```json
{
  "hookSpecificOutput": {
    "hookEventName": "PreToolUse",
    "permissionDecision": "ask",
    "updatedInput": {
      "command": "..."
    }
  }
}
```

**`updatedInput` replaces the whole input object, so include the fields you aren't changing.** Any field you leave out is lost.

### Build the guardrail

Rewriting is what the secrets check needs. When Claude is about to run a command with a live key in it, you could deny the call. Or you can swap the key for a placeholder, so the command runs without the secret.

Save this as `.claude/hooks/redact-secrets.sh`, the script your settings file points to. It needs `jq`, and you make it executable with `chmod +x`:

```bash
#!/bin/bash
# Replaces live-looking keys before the command runs.
jq 'if (.tool_input.command // "" | test("sk_live_\\w+")) then {
  hookSpecificOutput: {
    hookEventName: "PreToolUse",
    permissionDecision: "ask",
    permissionDecisionReason: "Replaced a live key with a placeholder",
    updatedInput: (.tool_input | .command |= gsub("sk_live_\\w+"; "REDACTED"))
  }
} else empty end'
```

The script reads the command from `tool_input.command` in the JSON it receives. If it finds `sk_live_`, it swaps the key for `REDACTED` and keeps the other fields. If it finds nothing, it prints nothing, so the call goes on as usual.

It returns `ask`, so you approve each rewritten command. Returning `allow` would skip that prompt for every command the pattern matches.

**A hook that fails usually doesn't block.** If the path is wrong or `jq` is missing, the call goes on with the key still in it. So test it by asking Claude to run `echo sk_live_test123`, and check that the prompt shows `REDACTED`. Then commit the script and the settings file together so your team gets both.

You can make this hook [block when it fails](https://code.claude.com/docs/en/hooks#block-the-action-when-a-hook-fails). That blocks every Bash and Monitor call for anyone who can't run the script.

On Windows outside WSL, this script can't start, so the key stays in the command. Blocking when it fails may not help either, because the `Bash|Monitor` matcher skips [PowerShell](https://code.claude.com/docs/en/hooks#powershell), Claude's usual shell on Windows.

### Keep context after a compact

Hooks can also give Claude information. Compacting a long conversation drops a lot of detail, so Claude can lose track of your files. **To put that back, use SessionStart with the `compact` matcher.** The plain text it prints goes into Claude's context, while PostCompact's output doesn't. This hook lists your uncommitted changes:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "compact",
        "hooks": [{ "type": "command", "command": "git status --short" }]
      }
    ]
  }
}
```

UserPromptSubmit and UserPromptExpansion add plain text to context the same way. Most other events ignore it.

### Key takeaways

- Put a rule in a hook when it must hold on a run you aren't watching.
- Guard tools with PreToolUse, gate the end of a turn with Stop, and restore context with SessionStart.
- Exit 2 to block, because exit 1 lets the action through. For a Stop hook that runs tests, block with JSON.
