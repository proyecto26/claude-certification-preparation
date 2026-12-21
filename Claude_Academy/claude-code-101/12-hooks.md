# Hooks

> Source: https://academy.claude.com/courses/claude-code-101/hooks · 6 min

### Video: Hooks

Correction: The video says a hook runs after every file edit with no exceptions. It runs whenever its event happens, and edits made with shell commands like sed don't trigger an edit hook. The words in brackets, at 0:30, correct what the video says.

Hooks let you run commands at different points in Claude Code's life cycle.

<!-- diagram from video at 00:06 -->
*(on screen at 00:06: terminal, a stop hook running; right edge cut off)*

```
  and the editor for any typing-related animation.

  Searched for 2 patterns (ctrl+o to expand)

● Could you clarify which animation you're referring to? There are a few candidat

  1. Streaming evaluation text - the model results appearing in the evaluation pa
  2. Editor caret/cursor blink - the typing cursor in the Tiptap editor
  3. Page/component transitions - fade-ins when switching views

  Which one feels "blunt" to you?

✻ Evaporating… (running stop hook · 35s · ↑ 384 tokens · thought for 4s)

❯
  esc to interrupt
```

The key difference between hooks and everything else we've covered is that hooks are deterministic. They always run. So put it this way: you can tell Claude in your CLAUDE.md file to run Prettier after every file edit, and most of the time it will do that, but sometimes it won't. It's not perfect. But a hook makes it happen [whenever the event it's set up for happens].

Use cases could include auto-formatting after file edits, logging all executed commands for compliance, blocking dangerous operations like modifying production files, and sending yourself notifications when Claude finishes a task.

<!-- diagram from video at 00:33 -->
*(on screen at 00:33: .claude/settings.json with editor line numbers; line 5 is covered by the grey blame text)*

```
2     "hooks": {
3       "PreToolUse": [
4         {      You, 1 minute ago • Uncommitted changes
6           "hooks": [
7             {
8               "type": "command",
9               "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-commands.sh"
10            }
11          ]
12        }
13      ],
14      "PostToolUse": [
15        {
16          "matcher": "Edit|Write",
17          "hooks": [
18            {
19              "type": "command",
20              "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/auto-format.sh",
21              "timeout": 30
22            }
23          ]
24        },
25        {
26          "matcher": "Bash",
```

<!-- diagram from video at 00:41 -->
*(on screen at 00:41: .claude/hooks/command-log.jsonl, wrapped as on screen)*

```
1   {"timestamp":"2026-03-24T15:34:13Z","command":"grep -i \"mcp__claude-in-chrome\\|screenshot\\|navigate\\|
    read_console\" \"C:\\Users\\[user]\\.
    claude\\projects\\C--Users-[user]-scripter\\d917fb29-2eac-4e67-8a40-e34fc069e685.jsonl\" | head -20\n"}
2   {"timestamp":"2026-03-24T16:09:56Z","command":"mkdir -p C:/Users/[user]/scripter/.claude/hooks\n"}
3   {"timestamp":"2026-03-24T16:10:58Z","command":"grep -E \"mcp__claude-in-chrome\\|\\.tsx\\|\\.css\\|Edit\\|Write\"
    \"C:\\Users\\[user]\\.claude\\projects\\C--Users-[user]-scripter\\d917fb29-2eac-4e67-8a40-e34fc069e685.
    jsonl\" | head -50\n"}
4   {"timestamp":"2026-03-24T16:11:03Z","command":"grep -o \"mcp__claude-in-chrome__[a-z_]*\"
    \"C:\\Users\\[user]\\.claude\\projects\\C--Users-[user]-scripter\\d917fb29-2eac-4e67-8a40-e34fc069e685.
    jsonl\" | sort | uniq -c\n"}
5   {"timestamp":"2026-03-24T16:22:14Z","command":"find /c/Users/[user]/scripter/src/components/ui -type f
    -name \"*.tsx\" -o -name \"*.ts\" | head -20\n"}
6   {"timestamp":"2026-03-24T16:22:31Z","command":"find /c/Users/[user]/scripter/src/components/ui -name \"*.
    tsx\" | wc -l\n"}
7   {"timestamp":"2026-03-24T16:22:33Z","command":"ls -la /c/Users/[user]/scripter/src/components/ui/ | grep -E
    \"combobox|combo|autocomplete|search\" || echo \"No combobox/autocomplete components found\"\n"}
8   {"timestamp":"2026-03-24T16:25:33Z","command":"npx tsc --noEmit 2>&1 | head -20\n"}
9   {"timestamp":"2026-03-24T16:25:55Z","command":"ls -la \"C:\\Users\\[user]\\scripter\\.claude\\hooks\\\"\n"}
10  {"timestamp":"2026-03-24T16:26:25Z","command":"grep -i \"\\.tsx\\|\\.css\\|component\\|
    mcp__claude-in-chrome\" \"C:\\Users\\[user]\\.
```

Hooks are configured in your settings.json file.

<!-- diagram from video at 01:00 -->
*(on screen at 01:00: .claude/settings.json)*

```
1   {
2     "hooks": {
3       "PreToolUse": [
4         {      You, 1 minute ago • Uncommitted changes
5           "matcher": "Bash",
6           "hooks": [
7             {
8               "type": "command",
9               "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-commands.sh"
10            }
11          ]
12        }
13      ],
14      "PostToolUse": [
15        {
16          "matcher": "Edit|Write",
```

You pick an event, optionally set a matcher for which tools it applies to, and provide a command to run.

<!-- diagram from video at 01:04 -->
*(on screen at 01:04: "UserPromptSubmit", "PreToolUse", "PostToolUse", "Notification", "Stop"; with Claude mascot)*

User prompt submit runs when you submit a prompt before Claude processes it.

<!-- diagram from video at 01:06 -->
*(on screen at 01:06: "UserPromptSubmit", "PreToolUse", "PostToolUse", "Notification", "Stop"; highlighted: "UserPromptSubmit"; dimmed: "PreToolUse", "PostToolUse", "Notification", "Stop"; with Claude Code terminal screenshot, Claude mascot)*

Pre-tool use runs before a tool call.

<!-- diagram from video at 01:08, 01:09, 01:10 -->
*(on screen at 01:08, 01:09, 01:10: "UserPromptSubmit", "PreToolUse", "PostToolUse", "Notification", "Stop"; highlighted: "PreToolUse"; dimmed: "UserPromptSubmit", "PostToolUse", "Notification", "Stop"; with Claude Code terminal screenshot, Claude mascot)*

Post-tool use runs after a tool call completes.

<!-- diagram from video at 01:11, 01:12, 01:14 -->
*(on screen at 01:11, 01:12, 01:14: "UserPromptSubmit", "PreToolUse", "PostToolUse", "Notification", "Stop"; highlighted: "PostToolUse"; dimmed: "UserPromptSubmit", "PreToolUse", "Notification", "Stop"; with Claude Code terminal screenshot, Claude mascot)*

Notification runs when Claude sends a notification.

<!-- diagram from video at 01:15, 01:16, 01:17 -->
*(on screen at 01:15, 01:16, 01:17: "UserPromptSubmit", "PreToolUse", "PostToolUse", "Notification", "Stop"; highlighted: "Notification"; dimmed: "UserPromptSubmit", "PreToolUse", "PostToolUse", "Stop"; with Claude Code terminal screenshot, Claude mascot)*

And stop runs when Claude finishes responding.

<!-- diagram from video at 01:18 -->
*(on screen at 01:18: "UserPromptSubmit", "PreToolUse", "PostToolUse", "Notification", "Stop"; highlighted: "Stop"; dimmed: "UserPromptSubmit", "PreToolUse", "PostToolUse", "Notification"; with Claude Code terminal screenshot, Claude mascot)*

<!-- visual at 01:22 skipped: section title card "A practical example" -->

The most common hook: auto-formatting after edits. You set a post-tool use hook with a matcher of edit or multi-edit, right? So it fires whenever Claude modifies a file. The command checks the file extension and runs the appropriate formatter. This could be Prettier for TypeScript, go format for Go, Ruff for Python, whatever your project uses.

<!-- diagram from video at 01:39 -->
*(on screen at 01:39: .claude/settings.json, scrolled down)*

```
12        }
13      ],
14      "PostToolUse": [
15        {
16          "matcher": "Edit|MultiEdit|Write",
17          "hooks": [
18            {
19              "type": "command",
20              "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/auto-format.sh",
21              "timeout": 20
22            }
23          ]
24        },
25        {
26          "matcher": "Bash",
```

Pre-tool use hooks can block tool calls before they execute. So your hook receives a tool name and input as JSON on STDIN.

<!-- diagram from video at 01:53 -->
*(on screen at 01:53: .claude/hooks/block-dangerous-commands.sh)*

```
1   #!/bin/bash
2   # PreToolUse hook: Block dangerous bash commands
3   # Exit 2 = block (stderr feeds back to Claude), Exit 0 = allow
4
5   COMMAND=$(jq -r '.tool_input.command')
6
7   if echo "$COMMAND" | grep -qE 'rm\s+(-[a-zA-Z]*f[a-zA-Z]*\s+|.*-rf\s+)(/|\.|~)'; then
8     echo "Blocked: destructive rm command" >&2
9     exit 2
10  fi
11
12  if echo "$COMMAND" | grep -qE 'git\s+push\s+.*--force[^-]'; then
13    echo "Blocked: force push — use --force-with-lease instead" >&2
14    exit 2
15  fi
16
17  exit 0
```

If it exits with code 2, the action is blocked, and the STDERR message gets fed back to Claude as feedback, so Claude knows why it was blocked and can adjust. Exit code 0 means proceed, exit code 2 means block. This is how you enforce hard rules. Block writes to a production config directory, block bash commands that contain rm -rf, block commits to main, whatever your team needs to be guaranteed, not suggested.

<!-- diagram from video at 02:21 -->
*(on screen at 02:21: the same script, with a new block added; right edge cut off)*

```
30      exit 0
31    fi
32
33    # Block DROP TABLE (use migrations instead)
34    if echo "$COMMAND" | grep -qiE 'DROP\s+TABLE'; then
35      echo "X Blocked: DROP TABLE (use a migration instead)"
36      jq -n '{
37        hookSpecificOutput: {
38          hookEventName: "PreToolUse",
39          permissionDecision: "deny",
40          permissionDecisionReason: "DROP TABLE blocked by hook. Use a
41        }
42      }'
```

Hooks configured in .claude/settings.json are project level and can be checked into your repo. This means that your entire team gets the same hooks automatically. Use the CLAUDE_PROJECT_DIR environment variable in your commands to reference scripts stored in your project so they work regardless of Claude's current working directory.

Hooks give you deterministic control over Claude Code behavior.

<!-- diagram from video at 02:44 -->
*(on screen at 02:44: the stop-hook terminal from 00:06 again)*

```
  and the editor for any typing-related animation.

  Searched for 2 patterns (ctrl+o to expand)

● Could you clarify which animation you're referring to? There are a few candidat

  1. Streaming evaluation text - the model results appearing in the evaluation pa
  2. Editor caret/cursor blink - the typing cursor in the Tiptap editor
  3. Page/component transitions - fade-ins when switching views

  Which one feels "blunt" to you?

✻ Evaporating… (running stop hook · 35s · ↑ 384 tokens · thought for 4s)

❯
  esc to interrupt
```

Use post-tool use for auto-formatting and logging. Use pre-tool use to block dangerous operations. Configure them in /hooks or in settings.json and check them into your repository so your team gets them too.

<!-- diagram from video at 02:52 -->
*(on screen at 02:52: terminal, typing /h; right edge cut off)*

```
[user]  …\scripter  master !?  v24.5.0  12:14  claude
      Claude Code v2.1.81
      Opus 4.6 (1M context) · Claude Max
      ~\scripter

❯ /h

/help                           Show help and available commands
/hooks                          View hook configurations for tool events
/figma-code-connect-components  (figma) Connects Figma design components to code components using
/update-config                  Use this skill to configure the Claude Code harness via settings.j
/find-skills                    Helps users discover and install agent skills when they ask questi
/frontend-design                (frontend-design) Create distinctive, production-grade frontend in
```

<!-- diagram from video at 03:06 -->
*(on screen at 03:06: .claude/settings.json again)*

```
2     "hooks": {
3       "PreToolUse": [
4         {      You, 1 minute ago • Uncommitted changes
6           "hooks": [
7             {
8               "type": "command",
9               "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/block-dangerous-commands.sh"
10            }
11          ]
12        }
13      ],
14      "PostToolUse": [
15        {
16          "matcher": "Edit|Write",
17          "hooks": [
18            {
19              "type": "command",
20              "command": "\"$CLAUDE_PROJECT_DIR\"/.claude/hooks/auto-format.sh",
```

If something needs to happen every time without fail, don't put it in a prompt. Put it in a hook.

<!-- visual at 03:20 skipped: end card "claude.com/courses" -->

**Summary:** Hooks let you run commands at specific points in Claude Code's lifecycle. The key difference between hooks and everything else covered in this course is that hooks are deterministic — they always run.

### Why Use Hooks

You can tell Claude in your CLAUDE.md to run Prettier after every file edit. Most of the time it will. But sometimes it won't. A hook doesn't rely on Claude remembering: Claude Code runs it whenever the event it's set up for happens.

Common use cases include:

- Auto-formatting after file edits
- Logging all executed commands for compliance
- Blocking dangerous operations like modifying production files
- Sending yourself notifications when Claude finishes a task

### How They Work

Hooks are configured in your `settings.json`. You pick an event, optionally set a matcher for which tools it applies to, and provide a command to run. Some of the most common events are:

- **PreToolUse** — runs before a tool call
- **PostToolUse** — runs after a tool call completes
- **UserPromptSubmit** — runs when you submit a prompt, before Claude processes it
- **Stop** — runs when Claude finishes responding
- **Notification** — runs when Claude sends a notification

These are just a few of the events you can hook into — Claude Code supports many more. See the [hooks reference](https://code.claude.com/docs/en/hooks) for the full list.

You configure them by editing `settings.json` directly. The `/hooks` command inside Claude Code opens a read-only list of your configured hooks, so you can check that a new one shows up.

![The settings.json file inside the .claude directory with hooks configuration](images/de2ac2dab9f2.jpg)

### A Practical Example

The most common hook: auto-formatting after edits. Set a **PostToolUse** hook with a matcher of `"Edit|Write"` so it fires after Claude uses the Edit or Write tool. The command runs whichever formatter your project uses. For Prettier, add this to `.claude/settings.json` (it needs `jq`):

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write",
        "hooks": [
          {
            "type": "command",
            "command": "file=$(jq -r '.tool_input.file_path') && npx prettier --write --ignore-unknown -- \"$file\""
          }
        ]
      }
    ]
  }
}
```

To test it, ask Claude to edit a file, then check that the file was reformatted. Claude can also change files with shell commands like `sed`, and those edits don't trigger this hook.

### Blocking with PreToolUse

PreToolUse hooks can **block tool calls** before they execute. Your hook receives the tool name and input as JSON on stdin. The exit code determines the behavior:

- **Exit code 0** — proceed normally.
- **Exit code 2** — block the action. The stderr message gets fed back to Claude as feedback so it knows why it was blocked and can adjust.
- **Any other exit code** — a non-blocking error that gets shown to you but doesn't stop anything.

This is how you enforce hard rules. Block writes to a production config directory. Block bash commands that contain `rm -rf`. Block commits to main. Whatever your team needs to be *guaranteed* , not suggested.

![A settings.json file showing PreToolUse and PostToolUse hooks with matchers and commands](images/6749d1e1eb63.jpg)

### Sharing Hooks with Your Team

Hooks configured in `.claude/settings.json` are project-level and can be checked into your repo. This means your entire team gets the same hooks automatically. Use the `CLAUDE_PROJECT_DIR` environment variable in your commands to reference scripts stored in your project, so they work regardless of Claude's current working directory.

### Recap

Hooks give you deterministic control over Claude Code's behavior. Use PostToolUse for auto-formatting and logging. Use PreToolUse to block dangerous operations. Configure them in `settings.json` and view them with `/hooks`. And check them into your repo so your team gets them too.

If something needs to happen every time without fail, don't put it in a prompt. Put it in a hook.
