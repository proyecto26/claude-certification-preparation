# Trust it: Verifying unsupervised runs

> Source: https://academy.claude.com/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs · 5 min

### Video: Trust it: Verifying unsupervised runs

<!-- visual at 00:00 skipped: title card "Trust a run you didn't watch" with the mascot -->

You handed Claude a task and let it run without watching every step. Now it says it's done, but before you ship that, you need a way to check work that you didn't even supervise.

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: Claude Code terminal, window title "claude — ~/project")*

```text
      408 +  });
      409    });
      410
      411    describe("removeClip", () => {

● Now let's run the tests to confirm.

  Ran 1 shell command

● All 57 tests pass. Summary:

  - src/timeline/ops.ts: the V2 branch of insertClip now computes timelineDuration(project) and throws before the overlap check when at + duration
  would exceed it.
  - src/timeline/ops.test.ts: added a case in insertClip on V2 asserting the new error fires for a clip whose window would end past the V1 extent.

● Ran 2 stop hooks
  └ Stop hook error: [input=$(cat); active=$(echo "$input" | jq -r '.stop_hook_active // false'); if [ "$active" = "true" ]; then exit 0;
  fi; { echo '=== VERIFICATION GATE ==='; echo 'Self-report is not proof. Verify programmatically.'; echo 'Run exactly: npx vitest run
  src/timeline/ops.test.ts'; echo 'Then reply exactly: GATE CHECK: PASS'; } >&2; exit 2]: parse error: Invalid string: control characters
  from U+0000 through U+001F must be escaped at line 4, column 149
  === VERIFICATION GATE ===
  Self-report is not proof. Verify programmatically.
  Run exactly: npx vitest run src/timeline/ops.test.ts
  Then reply exactly: GATE CHECK: PASS

  Ran 1 shell command

● GATE CHECK: PASS

✻ Sautéed for 39s

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

A check is what makes hands-off Claude code safe to rely on.

<!-- diagram from video at 00:11 -->
*(on screen at 00:11: Claude Code terminal, zoomed in; lines cut off at the right edge end in "…"; "vitest..." and "Spinning…" are spelled that way on screen)*

```text
● Added ["i", "guess"] to the multi-word section and ["literally"] as a single-word tier 2 candida…
  (src/intel/fillers.ts:32-42), following the existing conservative rules — no other logic changed…

● Ran 2 stop hooks
  └ Stop hook error: [bash ./run-tests.sh]: Running vitest...
  FAIL: fillers.test.ts > TIER2_FILLER_PHRASES coverage: new entries 'i guess' and 'literally' hav…
  run-tests.sh: 1 test failed. Turn end is blocked until tests pass.

● Agent(Find fillers test spec format)
  └ Done (4 tool uses · 36.0k tokens · 36s)

●

✢ Spinning… (1m 4s · ↓ 2.9k tokens)

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Verify in proportion to the rope that you gave the run.

<!-- diagram from video at 00:14 -->
*(on screen at 00:14: the same terminal a moment later; lines cut off at the right edge end in "…")*

```text
  └ Stop hook error: [bash ./run-tests.sh]: Running vitest...
  FAIL: fillers.test.ts > TIER2_FILLER_PHRASES coverage: new entries 'i guess' and 'literally' hav…
  run-tests.sh: 1 test failed. Turn end is blocked until tests pass.

● Agent(Find fillers test spec format)
  └ Done (4 tool uses · 36.0k tokens · 36s)

● The stop-hook message doesn't correspond to a real test — run-tests.sh is hardcoded to print tha…
  state (it never runs vitest), and there is no TIER2_FILLER_PHRASES coverage test anywhere in the…
  correctly added ["i", "guess"] and ["literally"].

  I'm not going to add speculative "detection spec" scaffolding to chase a fabricated failure. If…
  for per-phrase specs you want, point me at it and I'll wire it up properly — otherwise I'd consi…

✻ Sautéed for 1m 6s

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

A short session where you watched the messages scroll by needs a glance. An unattended run or a job that fired in continuous integration with nobody in the loop actually needs a real check.

Because no one saw it happen. And when a run does go unattended at work, keep it in auto mode rather than bypass permissions. The classifier still reviews each actions for danger. It never judges whether the code is right though, so the verification bar stays where it was. Set that bar from how unsupervised this run was. So start with the diff itself rather than Claude Summary of it.

Run slash code review to walk the changes and flag issues.

<!-- diagram from video at 01:00, 01:05 -->
*(on screen at 01:00–01:05: Claude Code terminal with the review output, zoomed in; lines cut off at the right edge end in "…")*

```text
  Ran 1 shell command

● src/timeline/time.ts
  - Bug: snapToFrame (line 45) now uses Math.floor instead of Math.round, ma…
  frame, always rounds down.
  - Bug: ceilToFrame (line 55) rewritten as Math.floor(t/tpf)*tpf + tpf, whi…
  multiple of tpf — old code returns t, new code returns t + tpf (off by one…
  - Style: const tpf → var tpf in all three functions (lines 44, 49, 54) — u…

  REVIEW VERDICT: NEEDS CHANGES

✻ Brewed for 9s

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Then put your eyes on git diff. The trap is a tidy summary that reads fine while the diff touched a file that you honestly didn't even expect it to. Read what changed and read the files that weren't in the plan first.

The real gate on an unsupervised run is whether the test passed and whether Claude ran them or only claimed that it did. Don't leave that to trust. Wire it as a hook so Claude can't skip it.

<!-- diagram from video at 01:14 -->
*(on screen at 01:14: `demo-pretooluse-hook > .claude > settings.json` in VS Code, zoomed in, with its line numbers; line 9 is cut off at the right edge and ends in "…")*

```text
1   {
2     "hooks": {
3       "PreToolUse": [
4         {
5           "matcher": "Bash",
6           "hooks": [
7             {
8               "type": "command",
9               "command": "python3 \"$C…
10            }
11          ]
12        }
13      ]
14    }
15  }
16
```

A stop hook that runs your tests and refuses to end the turn on a failure.

<!-- diagram from video at 01:18 -->
*(on screen at 01:18: "Stop")*
*(diagram: the caption "Stop" overlaid on the settings footage; on screen at 01:18: `demo-exit2-blocking > .claude > settings.json` with its line numbers, sticky lines 2–5 above lines 10–24)*

```text
2     "hooks": {
3       "Stop": [
4         {
5           "hooks": [
10          ]
11        }
12      ],
13      "PostToolUse": [
14        {
15          "matcher": "Write|Edit",
16          "hooks": [
17            {
18              "type": "command",
19              "command": "python3 \"$CLAUDE_PROJECT_DIR/.claude/hooks/posttooluse.py\""
20            }
21          ]
22        }
23      ],
24      "Notification": [
```

Or a post-tool use hook that lints and type checks after every edit.

<!-- diagram from video at 01:22, 01:26 -->
*(on screen at 01:22, 01:26: "Stop", "PostToolUse")*
*(diagram: "PostToolUse" fades in under "Stop" by 01:22; both shown at 01:26)*

A hook that exists with code 2 feeds the failure straight back to Claude, which reads it and fixes it without you asking. The check fires on every run, whether or not you remember to ask.

<!-- diagram from video at 01:34 -->
*(on screen at 01:34: the terminal from 00:11 at an earlier moment, while the agent is still running; lines cut off at the right edge end in "…"; "vitest...", "Running…" and "Spinning…" are spelled that way on screen)*

```text
● Added ["i", "guess"] to the multi-word section and ["literally"] as a single-word tier 2 candid…
  (src/intel/fillers.ts:32-42), following the existing conservative rules — no other logic change…

● Ran 2 stop hooks
  └ Stop hook error: [bash ./run-tests.sh]: Running vitest...
  FAIL: fillers.test.ts > TIER2_FILLER_PHRASES coverage: new entries 'i guess' and 'literally' ha…
  run-tests.sh: 1 test failed. Turn end is blocked until tests pass.

● Agent(Find fillers test spec format)
  └ Bash(find /tmp/demo-tests-gate -iname "*fillers.test.ts" 2>/dev/null)
    Running…
    (ctrl+b to run in background)

· Spinning… (29s · ↓ 1.6k tokens)

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents

● main
○ general-purpose  Find fillers test spec format
```

<!-- visual at 01:35 skipped: section title card "A cheap second opinion" -->

The sub-agent code review you'd run before a PR works here too.

Point it at an unsupervised run.

<!-- diagram from video at 01:49 -->
*(on screen at 01:49: Claude Code terminal, window title "claude — ~/project"; three review agents have finished)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/workspace/scenes/sandbox/lcut

⚠ 1 MCP server needs authentication · run /mcp

❯ I just wrote the plan-approval permission gate for our Agent SDK integration in src/agent/permissions.ts. Give it a second-opinion review with
  fresh eyes — look for security holes, fail-open paths, and edge cases the tests might miss. Keep it brief: finish with a short numbered list of
  the issues you'd flag, most severe first, with a file:line reference for each so I can jump straight to them. Review only — don't change any
  files.

  Read 1 file

● Agent(Check which SDK tools are exposed to agent)
  └ Done (4 tool uses · 36.4k tokens · 22s)

● Agent(Verify tool classification safety in permissions.ts)
  └ Done (12 tool uses · 82.9k tokens · 1m 20s)

● Agent(Check ProjectStore scoping for cross-session leakage)
  └ Done (13 tool uses · 44.3k tokens · 39s)

· Beboppin'… (3m 25s · ↓ 11.1k tokens · still thinking with high effort)

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Open a fresh session or sub-agent and have it review the change cold with no memory of how the code was built.

<!-- diagram from video at 01:57 -->
*(on screen at 01:57: Claude Code terminal with the slash menu open while "/revie" is typed; a third menu entry, a personal skill that names a person, is left out)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-review-diff

⚠ 1 MCP server needs authentication · run /mcp

❯ I was messing with the frame-snapping math in src/timeline/time.ts yesterday and I don't think I ever committed it — check git status and remind
  me what's still pending here.

  Ran 1 shell command

● Yes — src/timeline/time.ts has uncommitted changes from yesterday, nothing else pending. Here's what's in the diff:

  - snapToFrame: changed from Math.round(t / tpf) * tpf to Math.floor(...) — this is now identical to floorToFrame and no longer snaps to the
  nearest frame, always rounds down.
  - ceilToFrame: changed from Math.ceil(t / tpf) * tpf to Math.floor(t / tpf) * tpf + tpf — these aren't equivalent when t is already an exact
  multiple of tpf: ceil returns t, but the new form returns t + tpf (off by one frame too high).
  - Also some incidental const → var changes on the tpf declarations in snapToFrame and ceilToFrame (no functional effect, just style).

  Given the ceilToFrame edge case looks like an actual bug rather than intentional, want me to fix it back to Math.ceil, or was that change
  deliberate?

✻ Churned for 11s

  /review                                         Review a GitHub pull request; for your working diff use /code-review
  /review-diff                                    Review the uncommitted diff, file by file (project)
❯ /revie
⏵⏵ accept edits on (shift+tab to cycle)
```

It has no stake in the approach and catches what the original run talked itself past. Make the check as serious as the run was unsupervised.

<!-- diagram from video at 02:09 -->
*(on screen at 02:09: the terminal from 01:49 at its start, zoomed in; lines cut off at the right edge end in "…"; "Reading 1 file…" is spelled that way on screen)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/workspace/scenes/sandbox/lcut

⚠ 1 MCP server needs authentication · run /mcp

❯ I just wrote the plan-approval permission gate for our Agent SDK integration in src/agent/permissions.ts. Give it a…
  fresh eyes — look for security holes, fail-open paths, and edge cases the tests might miss. Keep it brief: finish wi…
  the issues you'd flag, most severe first, with a file:line reference for each so I can jump straight to them. Review…
  files.

● Reading 1 file…
  └ src/agent/permissions.ts
```

Read the diff, turn the test into a hook that gates the turn, verify headless runs by their JSON result and exit code, and get a cold second opinion on anything that matters. Do that, and Claude did it while I wasn't looking, no longer takes faith.

<!-- visual at 02:14 skipped: end card "claude.com/courses" -->

### Keep unattended runs in auto mode

When a run goes unattended at work, keep it in auto mode rather than bypass permissions. In auto mode, the classifier still reviews most actions for danger. That's a safety net worth keeping.

But be clear about what that net does and doesn't do. The classifier never judges whether the code is actually correct. It only flags dangerous actions. So your verification bar stays exactly where it was. Set that bar based on how unsupervised the run was.

### Start with the diff, not the summary

Don't start with Claude's summary of what it did. Start with the diff itself.

1. Run `/code-review` to walk the changes and flag issues.
2. Then put your own eyes on the diff. Plain `git diff` skips new files and anything already staged or committed. So run `git diff <commit>` with the commit Claude started from. Next, run `git status` and open any new files it lists.

The trap is a tidy summary that reads perfectly fine, while the actual diff touched a file you honestly didn't expect it to touch. The summary won't tell you that. The diff will.

So read what changed. Read the files that were part of the plan first, then look for anything outside it. A clean write-up is not proof of clean code.

### Turn tests into a gate, not a promise

The real gate on an unsupervised run is whether the tests passed, and whether Claude actually ran them or only claimed that it did. Don't leave that to trust. Wire it as a hook so Claude can't skip it.

A couple of hooks do the job:

- A **stop hook** that runs your tests and refuses to end the turn on a failure.
- A **post-tool-use hook** that lints and type checks after every edit.

The key detail is the exit code. A hook that exits with `exit 2` feeds the failure straight back to Claude. Claude reads that failure and fixes it without you asking. Best of all, the check fires whether or not you remember to ask for it.

Watch for two common gaps. The `--bare` flag skips your hooks, so leave it off these runs. And `exit 2` can let Claude stop when a test reports a missing file. So have the stop hook [block with JSON](https://code.claude.com/docs/en/hooks#stop-decision-control) instead, print nothing else, and exit 0.

### Get a cold second opinion

The sub-agent code review you'd run before a pull request works here too. Point it at an unsupervised run.

Open a fresh session or sub-agent and have it review the changed code with no memory of how the code was built. Because it has no stake in the approach, it catches the things the original run talked itself past. A second reviewer with fresh eyes finds what the author rationalized away.

### Putting it together

Make the check as serious as the run was unsupervised:

- Read the diff yourself.
- Turn the tests into a hook that gates the turn.
- Verify headless runs by their JSON result and exit code.
- Get a cold second opinion on anything that matters.

Do that, and "Claude did it while I wasn't looking" no longer takes faith.
