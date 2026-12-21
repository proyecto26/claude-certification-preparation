# Steering long sessions

> Source: https://academy.claude.com/courses/claude-code-in-action/steering-long-sessions · 6 min

### Video: Steering long sessions

<!-- visual at 00:00 skipped: title card "Steering long sessions" with the mascot -->

You can prompt Claude and watch it finish a quick task, but running a long one is much harder.

<!-- diagram from video at 00:03 -->
*(on screen at 00:03: terminal, zoomed in; the prompt is being typed and reads "Actually, also rename the flag to --silent ")*

```text
  ⎿  Added 2 lines
      34  lcut D:\edits\ep12
      35  ```
      36
      37 +Pass `--quiet` to suppress the startup banner and spinner output…
      38 +
      39  1. Tell it where the footage is:
      40     *"import everything in `D:\shoots\ep12`, multi-take A-roll, t…
      41     `script.md`"*.

● Added a one-line --quiet note under the Quickstart section in README.md…
  invocation is documented).

❯ Actually, also rename the flag to --silent 

⏵⏵ accept edits on (shift+tab to cycle)
```

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: whole terminal window "claude — ~/project" showing a diff)*

```text
111
112 -/** Human duration: 23 -> "23s", 323 -> "5m23s", 3905 -> "1h05m". */
113 -export function formatDuration(t: Ticks): string {
114 -  const totalS = Math.round(t / TICK_RATE);
112 +function hms(totalS: number): { h: number; m: number; s: number } {
113    const h = Math.floor(totalS / 3600);
114    const m = Math.floor((totalS % 3600) / 60);
115    const s = totalS % 60;
116 +  return { h, m, s };
117 +}
118 +
119 +/** Human duration: 23 -> "23s", 323 -> "5m23s", 3905 -> "1h05m". */
120 +export function formatDuration(t: Ticks): string {
121 +  const { h, m, s } = hms(Math.round(t / TICK_RATE));
122    if (h > 0) return `${h}h${String(m).padStart(2, "0")}m`;
123    if (m > 0) return `${m}m${String(s).padStart(2, "0")}s`;
124    return `${s}s`;
...
126
127  /** Timecode-ish display for the ruler: "12:05" or "1:02:05". */
128  export function formatClock(t: Ticks): string {
125 -  const totalS = Math.floor(t / TICK_RATE);
126 -  const h = Math.floor(totalS / 3600);
127 -  const m = Math.floor((totalS % 3600) / 60);
128 -  const s = totalS % 60;
129 +  const { h, m, s } = hms(Math.floor(t / TICK_RATE));
130    return h > 0
131      ? `${h}:${String(m).padStart(2, "0")}:${String(s).padStart(2, "0")}`
132      : `${m}:${String(s).padStart(2, "0")}`;

· Hashing… (9s · ↑ 231 tokens)

❯ 

⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Refactoring across a dozen files or implementing a new feature can take hours, and if you are steering Claude in the right direction, it can potentially take longer.

<!-- diagram from video at 00:06 -->
*(on screen at 00:06, Claude Code status line, zoomed in, under a banner that stays the same until 00:11; the status line counts up quickly, a time-lapse whose values change several times a second, so the states below are the ones sampled from the frames, in order)*

- …prove repository for faster video drafting
- 2/3 agents done · 14m 38s · ↓ 255.5k tokens

<!-- diagram from video at 00:07 -->
*(on screen at 00:07, the same status line)*

- 3/3 agents done · 15m 31s · ↓ 259.5k tokens
- 3/4 agents done · 16m 2s · ↓ 282.2k tokens

<!-- diagram from video at 00:08 -->
*(on screen at 00:08, the same status line)*

- 4/5 agents done · 17m 28s · ↓ 319.4k tokens

<!-- diagram from video at 00:09 -->
*(on screen at 00:09, the same status line)*

- 4/5 agents done · 18m 53s · ↓ 327.8k tokens

<!-- diagram from video at 00:10 -->
*(on screen at 00:10, the same status line)*

- 5/5 agents done · 20m 10s · ↓ 336.0k tokens
- 5/6 agents done · 20m 19s · ↓ 356.4k tokens

<!-- diagram from video at 00:11 -->
*(on screen at 00:11, the same status line, final value)*

- 6/6 agents done · 20m 49s · ↓ 358.1k tokens

<!-- diagram from video at 00:11 -->
*(on screen at 00:11: terminal, zoomed in; the prompt is being typed and reads "Run verify.sh to make sure it actually passes, then give me t"; lines cut off at the right edge end in "…")*

```text
       9 echo "==> timeline tests"
      10 npx vitest run src/timeline

  Ran 1 shell command

● Verified end to end — both files exist, verify.sh runs the typecheck and passes all 7…

  Created .claude/skills/verify-timeline/:
  - SKILL.md — the manual review steps: read the ops.ts diff, check it against the refe…
  specifically, run verify.sh, and update the reference if an invariant changes on purp…
  - reference.md — the four invariants (ordering, no overlap, positive duration, frame-…
  that enforce them, plus a short list of edge cases worth a second look.
  - verify.sh — runs npm run typecheck then npx vitest run src/timeline.

✻ Brewed for 56s

❯ Run verify.sh to make sure it actually passes, then give me t

⏵⏵ accept edits on (shift+tab to cycle)
```

But there are many ways to help Claude during these long sessions.

<!-- visual at 00:17 skipped: section card "Scope and steer" -->

There are two important habits.

<!-- diagram from video at 00:19 -->
*(on screen at 00:19: the word "Scope" appears alone)*

<!-- diagram from video at 00:20 -->
*(on screen at 00:20: "Scope" and, beside it, "Steer")*

The first is to scope the work before Claude starts. So if you use plan mode, Claude will do the research in read-only mode and hand you a plan.

<!-- diagram from video at 00:23 -->
*(on screen at 00:23: terminal in plan mode, zoomed in; lines cut off at the right edge end in "…")*

```text
● Now the export route and editor export flow:

  Read 1 file (ctrl+o to expand)

● Now the frontend export flow and the segments helper:

  Read 3 files (ctrl+o to expand)

● I now have a complete picture. The transcription produces a Transcript (segments + word tim…
  analyze stage — only transcriptAvailable: boolean survives. So the core work is: persist th…
  (SRT/VTT), expose an endpoint, and add a UI control.

  Before I write the plan, two decisions genuinely change the implementation. Let me ask.

✻ Thinking… (51s · ↓ 2.0k tokens)
  ⎿  Tip: Use git worktrees to run multiple Claude sessions in parallel.

❯ 

⏸ plan mode on (shift+tab to cycle) · esc to interrupt · ← for agents
```

<!-- diagram from video at 00:25 -->
*(on screen at 00:25: question dialog in plan mode; lines cut off at the right edge end in "…"; the home directory in the "Planning:" path is left out)*

```text
Planning: …/.claude/plans/i-want-the-ability-binary-widget.md

← ☐ Caption timing  ☐ Format  ✔ Submit  →

Should the exported captions match the ORIGINAL video (full transcript, original timestamps)…
timestamps shifted to the cut timeline)?

❯ 1. Edited video (Recommended)
     Drop words inside removed cuts and shift remaining timestamps onto the cut timeline, so…
     More work (filter + retime), but the captions actually match what users export.
  2. Original video
     Serialize the full transcript with original timestamps — available the moment transcript…
     But won't sync with the trimmed export.
  3. Both options
     Offer the user a choice at export time between original-timing and edited-timing caption…
  4. Type something.

  5. Chat about this

Enter to select · Tab/Arrow keys to navigate · Esc to cancel
```

Once the plan has been provided, actually read through it.

<!-- diagram from video at 00:28 -->
*(on screen at 00:28: the finished plan, zoomed out, with the plan-approval menu below it; option 1 is selected and option 4 shows its dimmed placeholder)*

```text
- app/api/jobs/[id]/captions/route.ts — new route
- app/_editor/components/CaptionsMenu.tsx — new dropdown control
- app/_editor/components/EditorHeader.tsx — wire captions props + render CaptionsMenu
- app/_editor/components/Editor.tsx — onExportCaptions handler + state

Verification

1. npm run typecheck and npm run build (the fullest correctness gate — validates client/server
boundaries and the new route handler).
2. End-to-end: build a test clip with filler + silence (see CLAUDE.md say/ffmpeg recipe), upload
via the UI, wait for the editor. Confirm:
  - The "Captions" button is enabled (transcript present).
  - Download .srt: open it and confirm timestamps start at 00:00:00,000-relative to the edit
(not the original) and that text inside removed cuts is gone.
  - Download .txt: confirm it contains only kept text, no timecodes.
  - Cross-check sync: also "Export edit" (mp4) and load both into a player — captions should line up
with the trimmed video.
3. Negative path: simulate a failed transcription (e.g. rename/unset WHISPERMLX_PATH) so
transcriptAvailable === false; confirm the Captions button is disabled and the route returns
409 if hit directly.
4. Direct API check: POST /api/jobs/<id>/captions with
{ "keptSegments": [{"start":0,"end":5}], "format":"srt" } returns SRT text with the attachment
header.

Claude has written up a plan and is ready to execute. Would you like to proceed?

❯ 1. Yes, and use auto mode
  2. Yes, manually approve edits
  3. No, refine with Ultraplan on Claude Code on the web
  4. Tell Claude what to change
     shift+tab to approve with this feedback
```

The more thorough the plan, the less likely that you're going to have hiccups when Claude executes.

<!-- diagram from video at 00:31 -->
*(on screen at 00:31, a revision being typed into the plan, first draft, which is then deleted back to "…se there are two formats, "; the screen is zoomed in, so lines are cut off at the left edge)*

- …safeBase}-captions.txt`
- …ntrol: no-store`. Reuse the same
- …ame` → strip ext → `\W`-sanitize).
- …se there are two formats, use a sma
- …tton that opens a tiny menu with
- …dary (Preview) button in
- …with a tooltip/label when
- …ExportingCaptions: boolean`,
- …Error?: string`, and render

<!-- diagram from video at 00:35 -->
*(on screen at 00:35, the same lines after the draft was deleted and retyped)*

- …safeBase}-captions.txt`
- …ntrol: no-store`. Reuse the same
- …ame` → strip ext → `\W`-sanitize).
- …se there are two formats, just export both by def
- …tton that opens a tiny menu with
- …dary (Preview) button in
- …with a tooltip/label when
- …ExportingCaptions: boolean`,
- …Error?: string`, and render

And when it comes to revising the plan, just ask Claude to add it where you want.

<!-- diagram from video at 00:36 -->
*(on screen at 00:36, plan-approval menu with option 4 selected, still showing its dimmed placeholder; the first line is cut off at the right edge)*

- Claude has written up a plan and is ready to execute. Would you like to proce…
- 1. Yes, and use auto mode
- 2. Yes, manually approve edits
- 3. No, refine with Ultraplan on Claude Code on the web
- ❯ 4. Tell Claude what to change
- shift+tab to approve with this feedback
- ctrl+g to edit in Vim · ~/.claude/plans/can-you-create-a-jiggly-hearth.md

<!-- diagram from video at 00:38 -->
*(on screen at 00:38, the same menu while feedback is typed into option 4; the other lines are unchanged)*

- ❯ 4. To make this
- ❯ 4. To make this easier, it might be better to convert our e

It's much faster to iterate over a plan than it is to simply hope for the best. The second habit is to steer Claude in the right direction. And here are some ways that you can do that.

<!-- diagram from video at 00:43 -->
*(on screen at 00:43: terminal, zoomed in; the status "· Architecting… (1m 28s · ↓ 6.1k tokens)" is shown first and is then replaced by the last two entries; lines cut off at the right edge end in "…")*

```text
      35  ```
      36
      37 -Pass `--quiet` to suppress the startup banner and spinner output.
      37 +Pass `--silent` to suppress the startup banner and spinner output.
      38
      39  1. Tell it where the footage is:
      40     *"import everything in `D:\shoots\ep12`, multi-take A-roll, the script…

● Let's verify nothing referencing quiet/--quiet remains for this feature.

  Searched for 1 pattern

● No leftover references. Renamed --quiet → --silent across cli.tsx, App.tsx, ChatV…
  comments), and updated the README note.

✻ Churned for 1m 28s

❯ 

⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

<!-- visual at 00:48 skipped: section card "/compact" -->

Compact summarizes your conversation and uses that as a new context while deleting the old, freeing up your context window.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: terminal, zoomed in: "/" is typed; lines cut off at the right edge end in "…")*

```text
❯ Recap what we've shipped in this session so far — 3 short bulle…
  ⎿  1 agent type available
  ⎿  1 skill available

● - Added a --version flag to src/cli.tsx that reads the version …
  setup runs.
  - Verified the change's placement/logic by inspection (couldn't…
  - Documented lcut --version with a one-line note in the README …

✻ Crunched for 3s

❯ /

⏵⏵ accept edits on (shift+tab to cycle)
```

<!-- diagram from video at 00:52 -->
*(on screen at 00:52: the same terminal; typing filters the command menu. With "/c" typed)*

```text
❯ Recap what we've shipped in this session so far — 3 short bulle…
  ⎿  1 agent type available
  ⎿  1 skill available

  /cd                   Move this sessi…
  /copy                 Copy Claude's l…
  /clear                Start a new ses…
  /color                Set the prompt …
  /chrome               Open Claude in …

❯ /c

⏵⏵ accept edits on (shift+tab to cycle)
```

*(on screen at 00:52: with "/com" typed)*

```text
❯ Recap what we've shipped in this session so far — 3 short bulle…
  ⎿  1 agent type available
  ⎿  1 skill available

  /compact              Free up context…
  /update-config        Use this skill …
                        ("from now on w…
  /code-review          Review the curr…
                        the given effor…

❯ /com

⏵⏵ accept edits on (shift+tab to cycle)
```

*(on screen at 00:52: the same terminal with the command menu open and "/compact" typed)*

```text
❯ Recap what we've shipped in this session so far — 3 short bulle…
  ⎿  1 agent type available
  ⎿  1 skill available

  /compact              Free up context…
  /script-graphics      Generate on-bra…
                        cards, timeline…
  /security-review      Complete a secu…
  /workflows            Browse running …

❯ /compact

⏵⏵ accept edits on (shift+tab to cycle)
```

<!-- diagram from video at 00:56 -->
*(on screen at 00:56: mascot beside a block of grey text lines (no text above yet))*

<!-- diagram from video at 00:58 -->
*(on screen at 00:58: the text "/com" is typed above the mascot and the grey text lines, growing to "/compact")*

<!-- diagram from video at 00:59 -->
*(on screen at 00:59: the block of grey text lines shrinks to fewer, shorter lines beside the mascot)*

However, there is a risk that something important will be removed, causing Claude to drift in the wrong direction.

So when you do the compact command, add in the changes you want. And adding instructions after the command tells Claude how to summarize.

<!-- diagram from video at 01:05 -->
*(on screen at 01:05: the /compact command being typed under the earlier exchange)*

```text
❯ /compact Focus on the --version flag implementation and README change. Drop f

⏵⏵ accept edits on (shift+tab to cycle)
```

So if you were done debugging a while ago, but want to just focus on those API changes, well, here you can do that.

<!-- diagram from video at 01:08 -->
*(on screen at 01:08: the command is sent and "Compacting conversation…" shows a progress bar; lines cut off at the right edge end in "…")*

```text
● Update(README.md)
  ⎿  Added 2 lines
      34  lcut D:\edits\ep12
      35  ```
      36
      37 +Run `lcut --version` to print the installed version and exit.
      38 +
      39  1. Tell it where the footage is:
      40     *"import everything in `D:\shoots\ep12`, multi-take A-roll, the script is
      41     `script.md`"*.

● Added a one-line note under Quickstart (there's no separate "Usage" section — Quickstart is where CLI invocation is documen…

  Run `lcut --version` to print the installed version and exit.

❯ Recap what we've shipped in this session so far — 3 short bullets.
  ⎿  1 agent type available
  ⎿  1 skill available

● - Added a --version flag to src/cli.tsx that reads the version from package.json (instead of a hardcoded string) and exits …
  setup runs.
  - Verified the change's placement/logic by inspection (couldn't execute tsc/tsx — sandbox blocked npm/npx/node commands).
  - Documented lcut --version with a one-line note in the README Quickstart section.

✻ Crunched for 3s

❯ /compact Focus on the --version flag implementation and README change. Drop file exploration output.

✢ Compacting conversation… (19s)
  ▰▰▰▰▰▰▰▰▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱▱ 20%
  ⎿  Tip: Press Shift+Enter to send a multi-line message

❯ 

⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: after compaction a follow-up question is typed and answered; the last line is cut off at the right edge)*

```text
✻ Worked for 3s

❯ /compact Focus on the --version flag implementation and README change. Drop file exploration output.
  ⎿  Compacted (ctrl+o to see full summary)
  ⎿  Read README.md (108 lines)
  ⎿  Referenced file src/cli.tsx

❯ In one sentence: what did we change in src/cli.tsx?

● We changed the VERSION constant to read the version string from package.json at runtime instead of using a hardcoded "0.1.0"…

✻ Brewed for 1s

❯ 

⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

<!-- visual at 01:15 skipped: section card "/rewind" -->

When Claude goes down the wrong path, you don't have to prompt your way out of it.

<!-- diagram from video at 01:17 -->
*(on screen at 01:17: whole terminal window "claude — ~/project" after the rename; at first the last entry is an empty bullet above "✢ Architecting… (1m 28s · ↓ 6.1k tokens)", then it reads as below)*

```text
      49 +  silent = false,
      50  }: StatusBarProps) {
      51    return (
      52      <Box>
      53 -      <PhaseGlyph phase={phase} quiet={quiet} />
      53 +      <PhaseGlyph phase={phase} silent={silent} />
      54        <Text wrap="truncate-end">
      55          <Text bold> {projectName}</Text>
      56          {model !== undefined && <Text dimColor>{"  " + model}</Text>}

● Now the README:

● Update(README.md)
  ⎿  Added 1 line, removed 1 line
      34  lcut D:\edits\ep12
      35  ```
      36
      37 -Pass `--quiet` to suppress the startup banner and spinner output.
      37 +Pass `--silent` to suppress the startup banner and spinner output.
      38
      39  1. Tell it where the footage is:
      40     *"import everything in `D:\shoots\ep12`, multi-take A-roll, the script is

● Let's verify nothing referencing quiet/--quiet remains for this feature.

  Searched for 1 pattern

● No leftover references. Renamed --quiet → --silent across cli.tsx, App.tsx, ChatView.tsx, StatusBar.tsx, chatLines.ts (flag, prop names, and
  comments), and updated the README note.

✻ Churned for 1m 28s

❯ 

⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Rewind brings you to the last checkpoint. To open it, double tap escape on an empty prompt and you'll get the rewind menu.

<!-- diagram from video at 01:21 -->
*(on screen at 01:21: "/rewind" typed into the prompt, zoomed in; lines cut off at the right edge end in "…")*

```text
      39  1. Tell it where the footage is:
      40     *"import everything in `D:\shoots\ep12`, multi-take A-ro…

● Let's verify nothing referencing quiet/--quiet remains for this fea…

  /rewind                                   Restore the code an…

❯ /rewind

⏵⏵ accept edits on (shift+tab to cycle)
```

Every user prompt creates a checkpoint that you can revert back to with different options.

<!-- diagram from video at 01:26 -->
*(on screen at 01:26: the Rewind picker as it opens)*

```text
Rewind

Restore the code and/or conversation to the point before…

 ↑ 2 more above

  Actually, also rename the flag to --silent everywhere.
  6 files changed +34 -34

❯ (current)

Enter to continue · Esc to cancel
```

<!-- diagram from video at 01:29 -->
*(on screen at 01:29: the Rewind picker after moving up one entry)*

```text
Rewind

Restore the code and/or conversation to the point before…

 ↑ 1 more above

  Add a one-line note about --quiet to the README Usage section.
  ⚠ No code restore

❯ Actually, also rename the flag to --silent everywhere.
  6 files changed +34 -34

 ↓ 1 more below

Enter to continue · Esc to cancel
```

One, you can restore the code conversation or both to summarize from here will summarize everything after the checkpoint.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: the Rewind confirm dialog, option 1 selected; the first line is cut off at the right edge)*

```text
Rewind

Confirm you want to restore to the point before you sent this messa…

│ Actually, also rename the flag to --silent everywhere.
│ (1m ago)

The conversation will be forked.
The code will be restored +33 -33 in cli.tsx and 5 other files.

❯ 1. Restore code and conversation
  2. Restore conversation
  3. Restore code
  4. Summarize from here
↓ 5. Summarize up to here
```

<!-- diagram from video at 01:34 -->
*(on screen at 01:34: in the same confirm dialog "4. Summarize from here" is lit; a white timeline with 14 tick marks is drawn over the dialog with the mascot standing above its middle, then the tick marks to the right of the mascot disappear and a green marker is left under the mascot)*

Great. If you had a side conversation and just want to free up some space and summarize up to here will summarize everything before the checkpoint.

<!-- diagram from video at 01:41 -->
*(on screen at 01:41: in the same confirm dialog "5. Summarize up to here" is lit; the tick marks to the left of the green marker disappear one by one until only the plain line and the green marker remain)*

So this is great. If you want to summarize a long setup phase, but keep the implementation parts.

<!-- visual at 01:51 skipped: section card "/goal and /loop" -->

When we talk about steering, we assume that you are hands-on. If you want something a little bit more autonomous, there is the goal and loop.

<!-- diagram from video at 01:53 -->
*(on screen at 01:53: whole terminal window "claude — ~/project", the /goal command being typed)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-goal-loop

                                                                          ● high · /effort
❯ /goal Complete when every exported function in src/timeline/time.ts has a JSDoc comment d

⏵⏵ accept edits on (shift+tab to cycle)
```

Goal sets a completion condition. You describe what done looks like and Claude keeps working across turns until a fast evaluator confirms that those conditions have been met.

<!-- diagram from video at 02:04 -->
*(on screen at 02:04: the goal is set and Claude starts while a second message is typed)*

```text
❯ /goal Complete when every exported function in src/timeline/time.ts has a JSDoc comment directly above it
  ⎿  Goal set: Complete when every exported function in src/timeline/time.ts has a JSDoc comment directly above it

● Goal set: adding JSDoc comments to every exported function in src/timeline/time.ts. Let me check the file.

  Searched for 1 pattern, read 1 file

● Found the file. Several exported functions are missing JSDoc: snapToFrame, floorToFrame, ceilToFrame, ticksToSeconds, secondsToTicks,
  ticksToFrames, framesToTicks, and rationalsEqual. Adding those now.

✻ Tempering… (10s · ↓ 430 tokens · thought for 3s)
                                                                          ◎ /goal active (10s)
❯ src/timeline/time.ts is half undocumented — add a concise one-line JSDoc above each exported fun

⏵⏵ accept edits on (shift+tab to cycle)
```

Instead of just stopping for the first time it thinks it's finished. So for example, I could do slash goal.

<!-- diagram from video at 02:13 -->
*(on screen at 02:13: the diff scrolls by while the second message is still being typed)*

```text
      52    return Math.floor(t / tpf) * tpf;
      53  }
      54
      55 +/** Round ticks up to the next frame boundary at the given rate. */
      56  export function ceilToFrame(t: Ticks, fps: Rational): Ticks {
      57    const tpf = ticksPerFrame(fps);
      58    return Math.ceil(t / tpf) * tpf;
      59  }
      60
      61 +/** Convert ticks to seconds. */
      62  export function ticksToSeconds(t: Ticks): number {
      63    return t / TICK_RATE;
      64  }
      65
      66 +/** Convert seconds to the nearest tick. */
      67  export function secondsToTicks(s: number): Ticks {
      68    return Math.round(s * TICK_RATE);
      69  }
      70
      71 +/** Convert ticks to a frame count at the given rate, rounded to the nearest frame. */
      72  export function ticksToFrames(t: Ticks, fps: Rational): number {
      73    return Math.round(t / ticksPerFrame(fps));
      74  }
      75
      76 +/** Convert a frame count to ticks at the given rate. */
      77  export function framesToTicks(frames: number, fps: Rational): Ticks {
      78    return frames * ticksPerFrame(fps);
      79  }

✻ Tempering… (17s · ↑ 623 tokens)
                                                                          ◎ /goal active (18s)
❯ src/timeline/time.ts is half undocumented — add a concise one-line JSDoc above each exported function that's missing one, matching the tone of
  the existing comments. Keep the diff mi

⏵⏵ accept edits on (shift+tab to cycle)
```

All tests in source billing pass and the type checker report zero errors.

<!-- diagram from video at 02:14 -->
*(on screen at 02:14: the second message is sent)*

```text
● Update(src/timeline/time.ts)
  ⎿  Added 1 line
      138      : `${m}:${String(s).padStart(2, "0")}`;
      139  }
      140
      141 +/** Compare two frame-rate rationals for equality by cross-multiplication. */
      142  export function rationalsEqual(a: Rational, b: Rational): boolean {
      143    return a.num * b.den === b.num * a.den;
      144  }

❯ src/timeline/time.ts is half undocumented — add a concise one-line JSDoc above each exported function that's missing one, matching the tone of
  the existing comments. Keep the diff minimal.

✻ Tempering… (20s · ↑ 1.5k tokens)
                                                                          ◎ /goal active (20s)
❯ 

⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Doing slash goal clear will cancel it.

<!-- diagram from video at 02:19 -->
*(on screen at 02:19: the goal is reached)*

```text
❯ src/timeline/time.ts is half undocumented — add a concise one-line JSDoc above each exported function that's missing one, matching the tone of
  the existing comments. Keep the diff minimal.

● All exported functions in src/timeline/time.ts now have JSDoc — I already added concise one-liners above snapToFrame, floorToFrame, ceilToFrame,
  ticksToSeconds, secondsToTicks, ticksToFrames, framesToTicks, and rationalsEqual, matching the style of the existing comments. Let me verify the
  full file so nothing was missed.

  Read 1 file

● Confirmed — every exported function now has a JSDoc comment directly above it, matching the existing concise, single-line style. The diff added 8
  one-line comments and touched nothing else.

✔ Goal achieved (29s · 1 turn · 2.3k tokens)

✻ Cooked for 29s

❯ 

⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

And one constraint here is that the evaluator only reads the transcript. So the condition has to be checkable from the output that Claude produces, like the test results that it ran.

Loop runs a prompt on an interval between turns, fixed or self-paced.

<!-- diagram from video at 02:29 -->
*(on screen at 02:29: a second terminal window "✳ Claude Code", the /loop command being typed)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

❯ /loop 1h poll for new items in the sentry backlog. If it ends up coming up with a high critical
  error, create a worktree and submit a fix.
```

Use it to pull something external like a CI run or a deploy and act when the state changes.

<!-- diagram from video at 02:33 -->
*(on screen at 02:33: the /loop command is sent; the status line first reads "✻ Recombobulating…", then "Garnishing…" counting up to the value below)*

```text
❯ /loop 1h poll for new items in the sentry backlog. If it ends up coming up with a high critical
  error, create a worktree and submit a fix.

✻ Garnishing… (4s · ↓ 144 tokens · thought for 3s)

❯ 

  esc to interrupt · ← for agents
```

<!-- diagram from video at 02:38 -->
*(on screen at 02:38: the "Schedule" question)*

```text
❯ /loop 1h poll for new items in the sentry backlog. If it ends up coming up with a high critical
  error, create a worktree and submit a fix.

☐ Schedule

This loop stops when you close this session. Set it up as a cloud schedule instead so it keeps
running?

❯ 1. Cloud schedule (recommended)
     Runs in Anthropic's cloud even after you close this session
  2. This session only
     Runs in this terminal until you exit
  3. Type something.

  4. Chat about this

Enter to select · ↑/↓ to navigate · Esc to cancel
```

You can press escape to stop it.

<!-- visual at 02:39 skipped: section card "Worktrees" -->

So our steering metaphor assumes one steering wheel in one car.

<!-- diagram from video at 02:42 -->
*(on screen at 02:42: one mascot stands to the left of a code-file icon ("</>"))*

But when we're working with multiple agents on the same code base, we don't want to have two steering wheels in one car.

<!-- diagram from video at 02:45 -->
*(on screen at 02:45: a second mascot appears below the first, both left of the code-file icon)*

<!-- diagram from video at 02:46 -->
*(on screen at 02:46: three mascots surround the left side of the code-file icon (above, left and below))*

Well, that's just unsafe.

This is where worktrees come in.

<!-- diagram from video at 02:54 -->
```mermaid
flowchart LR
  B["(big code-file icon)"]
```

It prevents two or more claud sessions from fighting over files in a repository.

<!-- diagram from video at 02:57 -->
```mermaid
flowchart LR
  B["(big code-file icon)"] ~~~ F1["(small file icon)"]
  B ~~~ F2["(small file icon)"]
  B ~~~ F3["(small file icon)"]
```

This prevents conflicts by having three independent file trees.

<!-- diagram from video at 02:59 -->
```mermaid
flowchart LR
  B["(big code-file icon)"] ~~~ M1["(mascot)"] ~~~ F1["(small file icon)"]
  B ~~~ M2["(mascot)"] ~~~ F2["(small file icon)"]
  B ~~~ M3["(mascot)"] ~~~ F3["(small file icon)"]
```

On exit, a clean worktrees auto-removed.

<!-- diagram from video at 03:03 -->
```mermaid
flowchart LR
  B["(big code-file icon)"] ~~~ M1["(mascot)"] ~~~ F1["(small file icon)"]
  B ~~~ M2["(mascot)"] ~~~ F2["(small file icon)"]
```

A dot worktrey include file at the repo root lists get ignored files to copy into each worktrees, which is useful for a environment variable file or a local configuration that you need, but don't want to commit into the version control.

<!-- diagram from video at 03:05 -->
*(on screen at 03:05: VS Code, zoomed in on the file explorer with ".worktreeinclude" marked "U"; a moment later the pointer is on ".worktreeinclude" and the editor beside it is empty)*

```text
⌄ job / [id]
    page.tsx
  globals.css
  layout.tsx
  page.tsx
› lib
› node_modules
  .env.local
  .env.local.example
  .gitignore
  .worktreeinclude                U
  CLAUDE.md
  next-env.d.ts
  next.config.ts
  package-lock.json
  package.json
  postcss.config.mjs
  README.md
  tsconfig.json
  tsconfig.tsbuildinfo
```

*(on screen at 03:05: the editor beside the explorer (a page.tsx file; the right edge of line 17 is cut off))*

```text
 9  export default function JobPage({
10    params,
11  }: {
12    params: Promise<{ id: string }>;
13  }) {
14    const { id } = use(params);
15    const { job, error } = useJobPolling(id);
16
17    // Hard failure to even fetch the job (404 / network) before any job arri…
18    if (error && !job) {
19      return <ErrorView message={error} />;
20    }
21
22    // Initial load — no job yet.
23    if (!job) {
24      return (
25        <main className="flex min-h-dvh items-center justify-center px-6">
26          <div className="flex items-center gap-3 text-muted">
27            <svg
28              viewBox="0 0 24 24"
29              className="qe-spin h-5 w-5 text-ember"
30              fill="none"
31              stroke="currentColor"
32              strokeWidth="2.4"
33            >
34              <path d="M12 3a9 9 0 1 0 9 9" strokeLinecap="round" />
35            </svg>
36            <span className="font-mono text-sm">Loading job…</span>
```

<!-- diagram from video at 03:07 -->
*(on screen at 03:07: VS Code window "quick-edits", editor tab ".worktreeinclude U", one line)*

```text
.env.local
```

<!-- diagram from video at 03:18 -->
*(on screen at 03:18, the plan-approval menu again, zoomed in, with feedback being typed into option 4; lines are cut off at the right edge)*

- Claude has written up a plan and is ready to execute. Would…
- 1. Yes, and use auto mode
- 2. Yes, manually approve edits
- 3. No, refine with Ultraplan on Claude Code on the web
- ❯ 4. To make this easier, 
- shift+tab to approve with this feedback
- ctrl+g to edit in Vim · ~/.claude/plans/can-you-create-a-j…

<!-- diagram from video at 03:21 -->
*(on screen at 03:21, the /goal prompt being typed again, zoomed in)*

- ❯ /goal Complete when every exp
- ⏵⏵ accept edits on (shift+tab to cycle)

When it comes to handling long, clawed code sessions, scope your work first and then steer.

<!-- diagram from video at 03:24 -->
*(on screen at 03:24: the word "Scope")*

<!-- diagram from video at 03:25 -->
*(on screen at 03:25: "Scope" and, beside it, "Steer")*

Direct your compactions so the summary keeps what matters.

<!-- diagram from video at 03:27 -->
*(on screen at 03:27: recap: the /compact command being typed again at the bottom of the terminal, zoomed in; lines cut off at the right edge end in "…"; a half-hidden line at the top edge is left out)*

```text
      38 +
      39   1. Tell it where the footage is:
      40      *"import everything in `D:\shoots\ep12`, multi-take A-roll, the script is
      41      `script.md`"*.

● Added a one-line note under Quickstart (there's no separate "Usage" section — Quickstart is where CLI inv…

  Run `lcut --version` to print the installed version and exit.

❯ Recap what we've shipped in this session so far — 3 short bullets.
  ⎿  1 agent type available
  ⎿  1 skill available

● - Added a --version flag to src/cli.tsx that reads the version from package.json (instead of a hardcoded…
  setup runs.
  - Verified the change's placement/logic by inspection (couldn't execute tsc/tsx — sandbox blocked npm/npx…
  - Documented lcut --version with a one-line note in the README Quickstart section.

✻ Crunched for 3s

❯ /compact Focus on the --version flag implem

⏵⏵ accept edits on (shift+tab to cycle)
```

Use the rewind menu to course correct.

<!-- diagram from video at 03:31 -->
*(on screen at 03:31: recap: the Rewind picker again)*

```text
Rewind

Restore the code and/or conversation to the point before…

 ↑ 2 more above

  Actually, also rename the flag to --silent everywhere.
  6 files changed +34 -34

❯ (current)

Enter to continue · Esc to cancel
```

Set a goal when you can describe done better than you can describe the steps and run parallel work and worktrees.

<!-- diagram from video at 03:32 -->
*(on screen at 03:32: recap: the /goal command being typed again, in a window that now shows a warning line)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-goal-loop

⚠ 1 MCP server needs authentication · run /mcp

                                                                          ● high · /effort
❯ /goal Complete when every exported functio

⏵⏵ accept edits on (shift+tab to cycle)
```

<!-- diagram from video at 03:35 -->
```mermaid
flowchart LR
  B["(big code-file icon)"]
```

<!-- diagram from video at 03:38 -->
```mermaid
flowchart LR
  B["(big code-file icon)"] ~~~ F1["(small file icon)"]
  B ~~~ F2["(small file icon)"]
  B ~~~ F3["(small file icon)"]
```

<!-- diagram from video at 03:39 -->
```mermaid
flowchart LR
  B["(big code-file icon)"] ~~~ M1["(mascot)"] ~~~ F1["(small file icon)"]
  B ~~~ M2["(mascot)"] ~~~ F2["(small file icon)"]
  B ~~~ M3["(mascot)"] ~~~ F3["(small file icon)"]
```

Do that and you can trust a long run without babysitting it.

<!-- visual at 03:40 skipped: end card "claude.com/courses" -->

### Scope the work first with plan mode

Before Claude writes a single line, get it to lay out a plan. In plan mode, Claude is told to do its research without editing your source files. It reads the code, figures out what needs to change, and hands you a plan to review.

When you get that plan, actually read it. Don't skim it. The more thorough the plan, the fewer surprises you'll hit once Claude starts executing. If something's off or missing, just ask Claude to add it where you want. Iterating on a plan is much faster than letting Claude run and hoping for the best, then cleaning up the mess.

### Steer while Claude works

Once Claude is running, you have a few ways to keep it pointed in the right direction. The first is compaction.

#### Compact

Compact summarizes your conversation, uses that summary as the new context, and deletes the old messages. This frees up your context window so Claude can keep going. The risk is that something important gets dropped in the summary, and Claude drifts off course.

So don't just run `/compact` on its own. Add instructions after the command to tell Claude how to summarize. For example, if you finished debugging a while back and now you only care about some API changes, say so:

/compact Focus on the --version flag implementation

Anything you write after the command shapes what the summary keeps. That's your steering wheel for context.

#### Rewind

When Claude heads down the wrong path, you don't have to prompt your way back out. Rewind takes you to your last checkpoint. Every user prompt creates a checkpoint you can revert to. To open the menu, double tap escape on an empty prompt.

From the rewind menu you get a few options:

- **Restore code and conversation** - roll back both together.
- **Restore conversation** - roll back just the chat.
- **Restore code** - roll back just the files.
- **Summarize from here** - summarizes everything after the checkpoint. Great if you had a side conversation and just want to free up some space.
- **Summarize up to here** - summarizes everything before the checkpoint. Great when you had a long setup phase you want to compress, but you want to keep the implementation parts intact.

### Let Claude run more autonomously

Everything so far assumes you're hands-on, watching and correcting. If you want something more autonomous, there's goal and loop.

#### Goal

Goal sets a completion condition. You describe what "done" looks like, and Claude keeps working across turns until a fast evaluator confirms those conditions are met. It won't just stop the first time it thinks it's finished.

For example:

/goal all tests in src/billing pass, and the type checker reports zero errors

To cancel it, run `/goal clear`. One important constraint: the evaluator only reads the transcript. So your condition has to be checkable from the output Claude actually produces, like the results of a test run.

#### Loop

Loop runs a prompt on an interval between turns, either fixed or self-paced. Use it to poll something external, like a CI run or a deploy, and act when the state changes.

To stop a self-paced loop while it waits for its next run, press escape. A loop on a fixed interval keeps running until you ask Claude to cancel it or seven days pass.

### Run parallel work with worktrees

The steering metaphor so far assumes one steering wheel in one car. But when you're running multiple agents on the same codebase, you don't want two steering wheels in one car. That's unsafe. Two Claude sessions fighting over the same files leads to conflicts.

That's where worktrees come in. Instead of sessions stepping on each other, each one gets its own independent file tree. Start a session in a new worktree by giving the worktree a name:

claude --worktree feature-auth

Because each agent has its own tree, they can't clobber each other's changes. When a session exits, a clean worktree is removed automatically. If you named the session, Claude asks you first.

There's one helpful file to know about. A `.worktreeinclude` file at the repo root lists git-ignored files to copy into each worktree. This is useful for things like an environment variable file or a local config that you need in every worktree but don't want to commit to version control.

### Putting it together

Handling long Claude Code sessions comes down to a handful of habits:

1. Scope your work first, then steer.
2. Direct your compaction so the summary keeps what matters.
3. Use the rewind menu to course correct when Claude drifts.
4. Set a goal when you can describe "done" better than you can describe the steps.
5. Run parallel work in worktrees.

Do that, and you can trust a long run without babysitting every step of it.
