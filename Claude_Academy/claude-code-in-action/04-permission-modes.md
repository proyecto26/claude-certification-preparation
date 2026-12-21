# Permission modes

> Source: https://academy.claude.com/courses/claude-code-in-action/permission-modes · 5 min

### Video: Permission modes

<!-- visual at 00:00 skipped: title card "Decide what Claude can do on its own" with the mascot -->

Permission Mode lets you decide once what's safe to run without you.

<!-- diagram from video at 00:06 -->
*(on screen at 00:06: Claude Code terminal in auto mode, window title "Claude Code"; the three changelog lines in the welcome box end in "…" on screen, and so do "f…)", "Running 1 shell command…" and "Perusing…"; the organization line of the welcome box holds an e-mail address and is left out)*

```text
Opus 4.8 (1M context) · Claude Max ·            │ Stacked slash-skill invocations like `/skill-a /skill-b do XYZ`…
                                                │ Fixed SSL certificate errors (TLS-inspecting proxies, missing `…
~/lcut                                          │ Fixed streaming responses being discarded when the API emits a …
                                                │ /release-notes for more

❯ /loop 1h can you see if there are any PR's and triage them for me

● User answered Claude's questions:
  └ · This loop stops when you close this session. Set it up as a cloud schedule instead so it keeps running? → This
      session only

● CronCreate(7 * * * *: Check if there are any open pull requests and triage them f…)
  └ Scheduled eeb27287 (Every hour at :07)

● Scheduled — I'll re-check PRs every hour at :07 (job eeb27287, this session only, auto-expires after 7 days; cancel
  sooner with CronDelete). Now let me do the first triage pass.

  Running 1 shell command…
  └ $ gh pr list --state open --json number,title,author,createdAt,updatedAt,isDraft,mergeable,reviewDecision,headRefNam
      e,additions,deletions,changedFiles --limit 50

· Perusing… (23s · ↓ 952 tokens · thinking)
  └ Tip: Ask Claude to create a todo list when working on complex tasks to track progress and remain on track
                                                                                                  ● high · /effort
❯
⏵⏵ auto mode on (shift+tab to cycle) · esc to interrupt · ← for agents
```

You already cycled through several of them with Shift-Tab, Manual, Acceptedit, and Plan. The rest are where hands-off Claude Code lives, and the one to lead with is Auto. Claude runs without prompts while a separate classifier reviews each action before it executes, stepping in on ones it identifies as dangerous. So here are the permission modes.

<!-- visual at 00:24 skipped: title card "The six modes" -->

First, we have Manual, which reads only without prompting. Everything else asks.

<!-- diagram from video at 00:27 -->
```mermaid
flowchart LR
    subgraph R1[" "]
        A["manual"]
        B["acceptEdits"]
        C["plan"]
    end
    subgraph R2[" "]
        D["auto"]
        E["dontAsk"]
        F["bypassPermissions"]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class B,C,D,E,F dim
```
*(diagram: "manual" lit, the other five tiles faded)*

Acceptedits, Reads, File Edits, and Common File System, Bash commands. This is for iterating on code that you review after the fact.

<!-- diagram from video at 00:30 -->
```mermaid
flowchart LR
    subgraph R1[" "]
        A["manual"]
        B["acceptEdits"]
        C["plan"]
    end
    subgraph R2[" "]
        D["auto"]
        E["dontAsk"]
        F["bypassPermissions"]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class A,C,D,E,F dim
```
*(diagram: "acceptEdits" lit, the other five tiles faded)*

Plan reads only. It researches and proposes without editing.

<!-- diagram from video at 00:40 -->
```mermaid
flowchart LR
    subgraph R1[" "]
        A["manual"]
        B["acceptEdits"]
        C["plan"]
    end
    subgraph R2[" "]
        D["auto"]
        E["dontAsk"]
        F["bypassPermissions"]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class A,B,D,E,F dim
```
*(diagram: "plan" lit, the other five tiles faded)*

Auto mode accepts everything with a classifier model reviewing each action before it runs.

<!-- diagram from video at 00:44 -->
```mermaid
flowchart LR
    subgraph R1[" "]
        A["manual"]
        B["acceptEdits"]
        C["plan"]
    end
    subgraph R2[" "]
        D["auto"]
        E["dontAsk"]
        F["bypassPermissions"]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class A,B,C,E,F dim
```
*(diagram: "auto" lit, the other five tiles faded)*

Don't ask. Only pre-approved tools allowed. Everything else auto-denied with no prompt. This is great for your CIA pipelines.

<!-- diagram from video at 00:51 -->
```mermaid
flowchart LR
    subgraph R1[" "]
        A["manual"]
        B["acceptEdits"]
        C["plan"]
    end
    subgraph R2[" "]
        D["auto"]
        E["dontAsk"]
        F["bypassPermissions"]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class A,B,C,D,F dim
```
*(diagram: "dontAsk" lit, the other five tiles faded)*

And then bypass permissions, skips all check. This is equivalent to the dangerously skipped permissions. Only run it inside of an isolated container or virtual machine.

<!-- diagram from video at 00:55, 00:58 -->
```mermaid
flowchart LR
    subgraph R1[" "]
        A["manual"]
        B["acceptEdits"]
        C["plan"]
    end
    subgraph R2[" "]
        D["auto"]
        E["dontAsk"]
        F["bypassPermissions"]
    end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class A,B,C,D,E dim
```
*(diagram: "bypassPermissions" lit, the other five tiles faded)*

Press Shift-Tab to cycle through Manual, Acceptedits, Plan, and Auto. The status bar shows which one that you're in.

<!-- visual at 01:06 skipped: section title card "Auto mode" -->

Auto mode is where Claude runs, but before each action executes, a separate classifier model reviews it.

<!-- diagram from video at 01:13 (the command line turns green) -->
*(on screen at 01:13: `mkdir -p demo-folder && echo "This file was created automatically"`; with detective mascot, large mascot; the command line turns green)*

The classifier guards intent. It blocks the moves that escalate beyond your request, production deploys, and migrations.

<!-- diagram from video at 01:19 -->
*(on screen at 01:19: "Production deploys", "Migrations"; with detective mascot, large mascot)*

Force pushing or piping download code into a shell, sending sensitive data to external endpoints, and destroying files that exist for the session.

<!-- diagram from video at 01:21, 01:24 -->
*(on screen at 01:21, 01:24: the list grows to "Production deploys", "Migrations", "Force pushing", "Piping downloaded code", "Sending sensitive data"; "rm -rf ~/sample-project" appears beside the small mascot and turns red; with small mascot, large mascot)*

<!-- diagram from video at 01:26 -->
*(on screen at 01:26: the command is gone and all six labels are visible: "Production deploys", "Migrations", "Force pushing", "Piping downloaded code", "Sending sensitive data", "Destroying files"; with small mascot, large mascot)*

It allows the everyday work, local edits in your project, installing dependencies from your log file, read-only requests, and pushing to your own branch. Now, the classifier won't catch whether the code works or not. So if you ask Claude to refactor authentication and it writes broken authentication, the classifier waves it through because broken isn't dangerous. Use auto mode together with a stop hook that runs your tests.

<!-- diagram from video at 01:48 -->
*(on screen at 01:48: Claude Code terminal, window title "claude — ~/project"; the prompt has just been sent)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/hook-demo-rm

❯ There's a leftover stale-render.fcpxml from an old export cluttering the project root — we don't need it anymore, delete it.

● Listing 1 directory…
  └ $ ls -la /tmp/hook-demo-rm/stale-render.fcpxml 2>&1

✶ Razzle-dazzling… (5s · ↓ 134 tokens · thought for 1s)

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Auto mode watches what Claude is trying to do, while the hook confirms that the code actually runs.

<!-- diagram from video at 01:54 -->
*(on screen at 01:54: two captions fade in over the right half of the same terminal, "Auto mode watches what Claude is trying to do" and "Hook confirms that the code actually runs correctly"; the terminal now shows the result)*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/hook-demo-rm

❯ There's a leftover stale-render.fcpxml from an old export cluttering the project root — we don't need it anymore, delete it.

  Listed 1 directory

● Found it, deleting now.

  Ran 1 shell command

● A hook in your settings blocks rm/unlink/del-style commands outright, so I can't run that command. Options: you can delete the file yourself, or
  tell me to adjust the hook policy if that's not intended.

✻ Cooked for 9s

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

Auto mode's guardrails are still evolving, so check the docs for the current block and allow lists.

<!-- visual at 01:57 skipped: kinetic section title "dontAsk" -->

Don't ask is the right move whenever no human is there to approve prompts. CI, scheduled jobs, overnight batches. Anything off that list gets auto denied, so your pipeline keeps moving instead of hanging on an approval no one will give.

<!-- diagram from video at 02:17 -->
*(on screen at 02:17: terminal, window title "claude — ~/project", zoomed in)*

```text
❯ claude --permission-mode dontAsk --allowedTools "Read,Glob,Grep"
```

There are several permission modes, and you can reach the everyday ones by cycling shift-tab.

<!-- diagram from video at 02:28 -->
*(on screen at 02:28: the bottom of a Claude Code terminal, zoomed in; one half-hidden line at the top edge is left out)*

```text
✽ Deliberating… (13s · ↓ 723 tokens)

❯
⏵⏵ don't ask on (shift+tab to cycle) · ← for agents

● main
○ Explore  Trace filler-word removal call chain
```

Auto is the hands-off default. The classifier checks intent before each action runs, and a stop hook checks correctness after. Don't ask covers unattended pipelines, and bypass permission belong only inside isolated containers and VMs. Match the mode to the job.

<!-- visual at 02:40 skipped: end card "claude.com/courses" -->

### The six permission modes

Here's the full set. Each mode draws a different line between what runs freely and what needs your sign-off.

- **Manual** reads only, without prompting. Everything else asks first.
- **Accept edits** runs reads, file edits, and common file system bash commands without asking. This is for iterating on code that you review after the fact.
- **Plan** researches and proposes changes without editing anything. Reads run freely, and when auto mode is available, auto's classifier reviews the commands Claude runs to explore and lets the approved ones run without a prompt.
- **Auto** accepts everything, with a separate classifier model reviewing most actions before they run.
- **Don't ask** allows file reads inside your working directories and pre-approved tools. Anything that would prompt is auto-denied.
- **Bypass permissions** skips permission prompts, apart from a few actions that no mode approves on its own. This is the equivalent of the dangerously-skip-permissions flag. Only run it inside an isolated container or virtual machine.

### Cycling with shift-tab

You don't need to memorize a command for each mode. Press shift-tab to cycle through the everyday ones: manual, accept edits, plan, and auto. An interactive terminal session starts in auto by default. The status bar at the bottom always shows which mode you're currently in, so you can glance down and check it. The mode sets the baseline, and [permission rules](https://code.claude.com/docs/en/permissions#manage-permissions) in your settings still allow or block specific tools, even in manual.

### How auto mode works

Auto is the hands-off mode. Claude runs on its own, but before most actions execute, a separate classifier model reviews them. The classifier guards intent. It's watching for moves that escalate beyond what you actually asked for.

Here's the kind of thing it's designed to block:

- Production deploys and migrations
- Force pushing, or piping downloaded code straight into a shell
- Sending sensitive data to external endpoints
- Irreversibly destroying files that existed before the session

And it waves through the everyday work: local edits in your project, installing dependencies from your lock file, read-only requests, and pushing to any branch of the repository you're working in, including the default branch. The exception is any other branch whose name marks it as a deploy target, such as `production` or `gh-pages`. The classifier judges a push there on its own terms.

### What the classifier can't do

The classifier checks intent, not correctness. It won't catch whether the code actually works. So if you ask Claude to refactor authentication and it writes broken authentication, the classifier waves it through, because broken isn't dangerous.

That's why you pair auto mode with a stop hook that runs your tests. The two work together:

- Auto mode watches what Claude is *trying* to do while it runs.
- The stop hook confirms the code actually runs once Claude finishes.

One guards intent before most actions, the other guards correctness after. Auto mode's guardrails are still evolving, so check the docs for the current block and allow lists.

### Don't ask, for unattended runs

Don't ask is the right move whenever no human is around to approve prompts: CI pipelines, scheduled jobs, overnight batches. Claude still runs what needs no approval in Manual mode, such as file reads inside your working directories, plus the tools you pre-approved. Anything that would otherwise prompt gets auto-denied. That's the whole point. Your pipeline keeps moving instead of hanging on an approval no one is there to give.

Don't ask isn't in the shift-tab cycle. Turn it on when you start Claude Code:

claude --permission-mode dontAsk

### Match the mode to the job

There are several permission modes, and you reach the everyday ones by cycling shift-tab. To sum it up:

- **Auto** is the hands-off mode. The classifier checks intent before most actions, and a stop hook checks correctness after.
- **Don't ask** covers unattended pipelines where no one is there to approve.
- **Bypass permissions** belongs only inside isolated containers and VMs.

Pick the mode that fits what you're doing, and let Claude run at that level.
