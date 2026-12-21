# Choosing the right effort level in Claude Code

> Source: https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code · 15 min

Match the effort in Claude Code to each task, so you can spend just the tokens the work needs.

Claude Code

Developers working with Claude Code will eventually run into a cost or usage constraint. Still, developers want to work on the frontiers of model intelligence and often default to the most capable model available.

No matter which model you are using, another important dial for cost and token usage is the effort level. Match the effort to the complexity of the task; cost is what happens when you do not, in either direction.

### Effort does not change what the model knows

Effort tells your model how many resources to spend on the task in your prompt. If you set effort to the lowest level, the model will try to achieve the objectives of the prompt with as few resources as possible: fewer tool calls, fewer tokens, and less work overall. If you set effort to the maximum, you are signaling to the model that it can and should use as many resources as it needs to complete the objectives in the prompt.

Effort sets how hard the model works, not how much it knows. The model you choose determines the level of capability you are working with. Effort is a signal of how hard you want that model to work.

Explorer: a five-stop scale from low to max effort in Claude Code; selecting a level shows what that level tends to look like and illustrative meters for reading, thinking, turns, and double-checking, teaching how effort trades resource use for thoroughness.

The effort scale

Select a level to see how the model’s work changes.

the default is usually one of these, depending on the model

low

medium

high

xhigh

max

use as little as possible

use whatever it takes

What changes in each direction

Toward low

- Less reading, fewer tool calls
- Less thinking, fewer tokens
- Fewer turns before it hands back
- Little double-checking

Toward max

- More reading, more tool calls
- More thinking, more tokens
- More turns before it hands back
- More double-checking of its own work

*(interactive: all states captured from the page)*

#### The effort scale — state inventory

Control: level (low, medium, high, xhigh, max). 5 levels = 5 states, all captured; no level is selected when the page loads. Each level sets the heading and the description below it, and the lengths of the four meter bars, which carry no numbers.

#### The effort scale — low

What low tends to look like

Answers from what is at hand: skips extra reading, keeps the response short, and hands back quickly.

Reading and tool calls · Thinking and tokens used · Turns before it hands back · Double-checking its own work

Illustrative, not measured

#### The effort scale — medium

What medium tends to look like

Reads only what the task points at: does what was asked, then stops.

#### The effort scale — high

What high tends to look like

Reads around the task: takes in the surrounding code and checks the result before it hands back.

#### The effort scale — xhigh

What xhigh tends to look like

Tests its own work: reads widely, runs what it can, and revises what does not hold up.

#### The effort scale — max

What max tends to look like

Keeps going until it is confident: explores alternatives, re-verifies, and does not scale down for a small task.

Same model at every level. You choose the model with `/model` and the effort with `/effort`.

### When to change the effort

When the effort is too low for the task, the model will likely stop early and come back to you with unfinished work. That is a signal that what you asked is more complex than the effort you allowed for. Then you have to figure out where it left off and prompt again to get it to continue. In the end that can cost more than if you had set the effort level correctly.

When the effort is too high, you may not notice it on every prompt or every task: the model will use more tokens than necessary, the response times will be longer, and you will notice a pattern of overthinking, or of identifying more tasks than you actually assigned. You are sending the signal "what I am describing to you is really complex and difficult," and the model will match that signal and treat the work as that complex.

Explorer: three tabs compare effort set too low, about right, and too high against what a task needs, with a track showing the gap between them and what you'd notice in each case.

Signs of a mismatch

Too low shows in a single reply. Too high shows only as a pattern.

Too low

About right

Too high

Effort set to what the task needs

What you notice

- It finishes what you asked, and only that, in one go
- The wait fits the size of the change
- One level lower and it tends to stop short

*(interactive: all states captured from the page)*

#### Signs of a mismatch — state inventory

Control: tab (Too low, About right, Too high). 3 tabs = 3 states, all captured; About right is selected when the page loads and is the text above.

#### Signs of a mismatch — Too low

Effort set lower than the task needs

What you notice

- It stops short and hands back with part of the task undone
- It does less reading and checking than the task called for
- You spend the next prompt getting it to finish

#### Signs of a mismatch — Too high

Effort set higher than the task needs

What you notice

- It finishes, so no single reply looks wrong
- Small changes come back slower and use more tokens
- It takes on work you did not ask for

what the task needs

what you set

low

max

The default sits in the middle, and it is not arbitrary: it is tuned for each model to the level where most tasks finish without overspending. That is why it is the right place to start.

You adjust down for tasks that you know are simple and should not require a big spend of resources: time, turns, tool calls, or document reads. If you have already run this type of task at the default level, try running it one level lower and see if you notice any difference in quality. If not, keep going down one level at a time until you do.

You go up from the default when you know you are describing something that should take a long time and require a lot of turns and double-checking. The other time to turn the effort up is when the task is something you cannot quickly check yourself, and you want more self-checking from the model as it works. The same rule applies in this direction: go up one level, rerun, and stop when it starts finishing the things you think it should.

Quiz: for each of three sample coding tasks, pick whether to turn effort down, leave it at the default, or raise it, then choose a reason, and check your answer for an explanation of the likely outcome.

Three tasks · same model, each in a fresh session at the default effort

Before you press Enter: which way would you move the effort, and why?

The task1 of 3

claude · ~/work/your-project

✻

Claude Code

~/work/your-project

default effort

❯

1Effortrelative to the default

Turn it down

Leave it at the default

Turn it up

2Reason

You can describe it exactly and check the result in one read.

A docstring needs the whole module read first, so give it more effort.

It is quick, so the setting does not matter either way.

Pick an effort setting and a reason first.

*(interactive: all states captured from the page)*

#### Three tasks — state inventory

Controls: task (1 of 3, 2 of 3, 3 of 3) × Effort (Turn it down, Leave it at the default, Turn it up) × Reason (three per task), then Check my answer. 3 × 3 × 3 = 27 checked answers, all walked on the page. The session header follows the Effort choice on every task: your model · lower effort, your model · default effort, your model · higher effort. After Check my answer the page shows the explanation under the right reason and under the reason you picked, a verdict, and What happens for the Effort choice. A wrong Effort choice ends with Change my answer; a right one ends with Next task.

#### Task 1 of 3

❯ Write a docstring for this function.

Session header by effort choice: your model · lower effort (Turn it down) · your model · default effort (Leave it at the default) · your model · higher effort (Turn it up)

Reason explanations, shown under the reason you picked:

- You can describe it exactly and check the result in one read. Nothing about it needs a big spend of reading or checking.
- A docstring needs the whole module read first, so give it more effort. It does not; the function is in front of it. Reading the whole module is the extra work you would be paying for.
- It is quick, so the setting does not matter either way. Quick for you is not the same as cheap for the model; the setting still shapes how much it reads and re-checks before handing back one line.

Turn it down, with the first reason: Right setting, right reason.

Turn it down, with another reason: Right setting. Have another look at the reason.

What happens: Set lower, it should still read the function, write the line, and hand back, only sooner.

❯ /effort — Opens the effort slider. Move it one level down, then check that the quality holds. — Next task

Leave it at the default (any reason): Not quite. Here is what that setting would do.

What happens: It finishes either way. At the default you may pay for reading and re-checking that a one-line docstring never needed. — Change my answer

Turn it up (any reason): Not quite. Here is what that setting would do.

What happens: You signal that a docstring is a big job, and it will likely treat it like one: more reading, more checking, a longer wait for the same line. — Change my answer

#### Task 2 of 3

❯ These three tests are failing. Find out why, propose a fix, and explain why it is a good fix.

Reasons, each with the explanation shown when you pick it:

- Several failures at once is a lot to untangle, so give it more. More items is not more complexity. Each one is a read, a fix, and a test run you can verify, which is everyday debugging.
- Some reading and reasoning, verifiable by running the tests; not extreme in either direction. And running the tests tells you whether the fix worked, so there is no extra self-checking to buy.
- Debugging is open-ended, so more effort is the safe choice. More is not free: likely the same fix after a longer wait and a bigger bill. Start at the default and turn up only if it comes back unfinished.

Turn it down (any reason): Not quite. Here is what that setting would do.

What happens: Reading the tests and running them are part of the job. Set lower, it is likely to stop after the first plausible fix and hand the rest back. — Change my answer

Leave it at the default, with the second reason: Right setting, right reason.

Leave it at the default, with another reason: Right setting. Have another look at the reason.

What happens: A read, a fix, a test run to verify. That is the everyday case the default is tuned for; nothing to change. — Next task

Turn it up (any reason): Not quite. Here is what that setting would do.

What happens: It would likely land the same fix after more reading and re-checking, with a longer explanation and a longer wait for it. — Change my answer

#### Task 3 of 3

❯ Find every commit that touched this piece of functionality in the last six months, summarize them, and rank them from largest impact to smallest.

Reasons, each with the explanation shown when you pick it:

- Git history is structured, so this is mostly lookup. Finding the commits is lookup. Summarizing and ranking them by impact is reading and judgment, and that is where the effort goes.
- It is one prompt with a clear deliverable, so the default should cover it. Clear is not the same as small. Reading that much history and judging impact is more work than the default tends to spend.
- Lots to read, ranking takes judgment, and you cannot check the answer at a glance. All three point the same way: up.

Turn it down (any reason): Not quite. Here is what that setting would do.

What happens: It has months of history to read and a ranking to justify. Set lower, it is likely to read less of it and hand back a thinner list with a ranking it did not re-check. — Change my answer

Leave it at the default (any reason): Not quite. Here is what that setting would do.

What happens: It may finish, and it may look fine, which is the catch: at the default it tends to read and re-check an everyday amount, and you would not spot a thin ranking by eye. This is the case turning up is for. — Change my answer

Turn it up, with the third reason: Right setting, right reason.

Turn it up, with another reason: Right setting. Have another look at the reason.

What happens: Turned up, it tends to read the history widely, weigh the commits against each other, and re-check the ranking before it hands back. Slower and costlier, and worth it here.

❯ /effort — Opens the effort slider. Move it one level up, then check whether the ranking comes back thin. — Next task

### Which dial to turn: effort or model?

Change the model only if more effort did not fix the problem. Did the model not know enough, or did it not try hard enough? If it knew enough but did not try hard enough, change effort. If it knew enough but worked too hard, that is also an effort problem. If changing the effort is not fixing it and you are not on the most capable model, that is a sign the model you picked does not have the knowledge, or is not capable enough, for the task.

Exercise: given a scenario describing what Claude Code returned, turn an effort dial or a model dial in the right direction, then get feedback on whether you diagnosed an effort problem versus a knowledge problem.

The two dials

Read what came back, then turn the dial you would reach for first.

What came back · 1 of 3

Fixed most of the failing tests you pointed it at, then stopped and handed back a summary of the ones still failing.

low

medium

high

xhigh

max

auto ↺

Effort dial

/effort

how hard it works

less capable

more capable

Model dial

/model

how much it knows

Tap a level on either dial, or use the buttons under it. Your first turn counts as your answer.

*(interactive: all states captured from the page)*

#### The two dials — state inventory

Controls: Effort dial (low, medium, high, xhigh, max; starts at high) and Model dial (less capable, more capable; starts at less capable), turned by tapping a level or with Turn effort down, Turn effort up, Less capable model, More capable model. 3 results × 3 first turns (effort down, effort up, more capable model) = 9 states, all captured. Less capable model changes nothing, because the dial starts there. Tapping low gives the same text as Turn effort down and tapping max the same text as Turn effort up, with the dial on the level tapped. A right turn ends with Next result · Put the dials back. A wrong turn ends with Put it back and try again · Show the answer; Show the answer moves the dials to the right turn and shows its text.

#### The two dials — What came back · 1 of 3

Fixed most of the failing tests you pointed it at, then stopped and handed back a summary of the ones still failing.

Turn effort up (Effort dial high → xhigh, Model dial less capable): Right dial, right direction. It knew how to fix them; it stopped before it got through them all. Turn effort up one level and rerun the same prompt. — Next result · Put the dials back

Turn effort down (Effort dial high → medium, Model dial less capable): Right dial, wrong direction. Right dial, wrong way. It already stopped short; less effort only makes that more likely. Turn it up a level instead and rerun. — Put it back and try again · Show the answer

More capable model (Effort dial high, Model dial less capable → more capable): Wrong dial. Nothing it did was wrong, only incomplete. A more capable model at the same effort can stop at the same place. Turn effort up first; it is the cheaper test. — Put it back and try again · Show the answer

#### The two dials — What came back · 2 of 3

Wrote a confident fix built on a wrong idea of how your retry queue works. You already turned effort up a level and got the same idea with a longer explanation.

More capable model (Effort dial high, Model dial less capable → more capable): Right dial, right direction. More effort already failed to fix it, so this looks like a knowledge problem. Switch to a more capable model, put effort back to the default, and rerun. — Next result · Put the dials back

Turn effort up (Effort dial high → xhigh, Model dial less capable): Wrong dial. You have already seen this: more effort produced a longer version of the same mistake. That is the sign to change what it knows, not how hard it works. — Put it back and try again · Show the answer

Turn effort down (Effort dial high → medium, Model dial less capable): Wrong dial. Less effort would most likely hand back a shorter version of the same wrong idea. The idea is the problem, and that lives on the other dial. — Put it back and try again · Show the answer

#### The two dials — What came back · 3 of 3

Fixed every failing test, then also refactored files you never mentioned and wrote a migration note.

Turn effort down (Effort dial high → medium, Model dial less capable): Right dial, right direction. It knew how, and did more than you asked. The effort you set signaled a big job, and it matched that signal. Turn it down a level for this kind of task. — Next result · Put the dials back

Turn effort up (Effort dial high → xhigh, Model dial less capable): Right dial, wrong direction. Right dial, wrong way. It already did more than you asked; more effort only invites more of that. Turn it down a level instead and rerun. — Put it back and try again · Show the answer

More capable model (Effort dial high, Model dial less capable → more capable): Wrong dial. The work was correct, so knowledge was not the problem. The extras point at the effort signal; turn that down instead. — Put it back and try again · Show the answer

#### When you change models, start again at the default

The level names are the same on every model, but the same level does not mean the same amount of work on a different model.

Diagram: three rows show the same dial of effort levels for a less capable, more capable, and most capable model, with one fixed task line crossing each at a different point, teaching that effort levels mean different amounts of work per model.

The same levels on three models

Hold one task still and see where each model finishes it.

The level names match across models, but each scale is tuned to its own model, so the level where this task gets done moves: a more capable model may finish it lower on the dial. Change models, and you find your level again from the default.

One task, fixed

same prompt, same bar for done, on every row

A less capable model

might not finish it until the top of its dial

low

medium

high

xhigh

max

A more capable model

might finish it partway up its dial

low

medium

high

xhigh

max

The most capable model

might finish it low on its dial, with levels to spare

low

medium

high

xhigh

max

← likelier to stop short · likelier to do more than asked →

Illustrative, not measured

Whenever you choose a model, start the effort at the default and adjust up and down as you need to. Say you try a difficult task with the least capable model available, to see if it can do the job for less. After you dial the effort up as high as possible, the model is still not completing the task at the quality level you need, so you go up a model. Do not leave the effort on max; try again at the default. The more capable model may still complete the task with less effort.

Explorer: pick a model and an effort level for one debugging task and see what comes back. It shows that effort sets how hard a model works, while the model sets what it knows.

One task, four runs

Change the model or change the effort, and see what comes back.

TaskA failing test in code that uses an uncommon date-and-time library. The right fix depends on that library’s time zone rules.

Model

Less capable

More capable

Effort

Default

Max

Not fixed: it did not know the library

What came back

- Read the test and the code under it
- A fix built on a guess at the rules
- The test still fails

Tokens used

Turns before it handed back

Relative across runs, not measured. Bars compare work, not price.

Takeaway: It did the work but guessed at time zone rules it did not know: a knowledge miss, not an effort miss. More effort might cover the gap by reading the library itself, at the price of a lot of reading.

*(interactive: all states captured from the page)*

#### One task, four runs — state inventory

Controls: Model (Less capable, More capable) × Effort (Default, Max). 2 × 2 = 4 states, all captured; Less capable · Default is selected when the page loads and is the text above. The Tokens used and Turns before it handed back bars change length with each state and carry no numbers.

#### One task, four runs — Less capable · Max

Fixed, after a lot of reading

What came back

- A working fix
- Tests pass
- Read deep into the library source, several attempts, a long wait

Takeaway: This time it finished, and you paid for everything it read to get there. It also took more tokens and turns than the more capable model does at its default; when that happens, going up a model can be the cheaper move.

#### One task, four runs — More capable · Default

Fixed with little work

What came back

- A working fix
- Tests pass

Takeaway: It already knew the library’s rules, so the default was enough. Knowledge it already has does not need extra effort.

#### One task, four runs — More capable · Max

Fixed, plus work you did not ask for

What came back

- A working fix
- Tests pass
- Refactored the date helpers around the fix
- A write-up on time zone handling

Takeaway: Spare budget on a model that did not need it is how you end up with work you never asked for.

Whenever there is a new model, including a newer version of the one you already use, revisit the tasks you have been doing. See if you can get the same results with the more capable model at a lower effort, which might make those tasks cheaper.

### Setting the effort level

You can change effort through any of the following:

**For this session only:**

- **`--effort` flag:** pass a level name when launching Claude Code

**For this and future sessions:**

- **`/effort`:** run `/effort` with no arguments to open an interactive slider, `/effort` followed by a level name to set it directly, or `/effort auto` to reset to the model default
- **In `/model`:** while selecting a model, use the left/right arrow keys to adjust the effort slider
- **Settings:** set `effortLevel` to `low`, `medium`, `high`, or `xhigh` in your settings file
- **Environment variable:** set `CLAUDE_CODE_EFFORT_LEVEL` to a level name or `auto`

**For one skill or subagent:**

- **Skill and subagent frontmatter:** set `effort` in a skill or subagent markdown file to override the effort level while it runs

A level you set with `/effort` persists into your next session, so use the `--effort` flag when you want a level for one run only. Max uses enough resources that Claude Code makes it session-only unless you set it through the environment variable, so you cannot leave it on by accident.

Ultracode is not an effort level. It is a Claude Code setting that, for substantive tasks, has Claude orchestrate [dynamic workflows](https://code.claude.com/docs/en/workflows), fanning work out to multiple agents. It works at whichever effort level the session runs at.

Diagram: two static terminal mockups show the /effort picker, where arrow keys choose a level and Enter confirms, and the session header confirming the active level next to the model name.

The /effort picker and the session header

Set the level with /effort, then confirm it in the session header.

claude · ~/work/your-project

❯

Effort

how hard the model works on each turn

low

medium

high

xhigh

max

Fewer tokens and tool calls. Hands back sooner.

← → to adjust · Enter to confirm · Esc to cancel

1

The picker. The level you are on is highlighted, and the dim line under the scale describes it. That line changes as you move along the scale; Enter keeps the level you stop on.

claude · ~/work/your-project

✻

Welcome to Claude Code!

/help for help, /status for your current setup

*(interactive: all states captured from the page)*

#### The /effort picker and the session header — session header line

your model with low effort

cwd: ~/work/your-project

❯

? for shortcuts

effort: low

2

The session header. After you confirm, the level appears next to the model name at the top of the session, and the footer shows it briefly at startup and again whenever it changes.

Simplified. “your model” and the folder are placeholders; the levels offered and exact wording depend on your model and Claude Code version.

When more than one method sets the effort, the one nearest the top of the order below wins.

Simulation: toggle four ways of setting Claude Code's effort level on or off and pick a level for each to see which one wins. Teaches that the setting nearest the top of a fixed order governs, overriding the rest.

Which setting wins

Turn layers on and pick a level for each to see which one takes effect.

1

Environment variable

Not set

low

medium

high

xhigh

max

off

Wins over everything below, even a running skill or subagent that sets its own.

2

Skill or subagent frontmatter

Not set

low

medium

high

xhigh

max

off

Only while that skill or subagent is running.

3

Set during this session

low

medium

high

xhigh

max

/effort high

What you last set in the session you are in. /effort and /model also save low through xhigh for next time; --effort and max end with the session.

4

effortLevel in settings

Not set

low

medium

high

xhigh

off

The level a new session starts at. Takes low through xhigh, not max.

5

Model default

Overridden by layer 3

`/effort auto`

What you get when nothing above is set. /effort auto resets you to it.

always on

Effort in effect right now

highresolved from layer 3, set during this session

3

An organization cap, if you have one, trims the levels available at every layer. The order stays the same.

*(interactive: all states captured from the page)*

#### Which setting wins — state inventory

Controls: layer 1 Environment variable (off, low, medium, high, xhigh, max) × layer 2 Skill or subagent frontmatter (off, low, medium, high, xhigh, max) × layer 3 Set during this session (off, low, medium, high, xhigh, max) × layer 4 effortLevel in settings (off, low, medium, high, xhigh); layer 5 Model default is always on. 6 × 6 × 6 × 5 = 1,080 states, all walked on the page: in every one, the highest layer that is on is the one In effect. The page loads with layer 3 on at high and layers 1, 2 and 4 off. The tables below record every value of every control with the text it produces.

#### Which setting wins — each layer's row, by its own value

| Layer | Value picked | Row shows when no layer above it is on |
|---|---|---|
| 1 Environment variable | off | Not set · off |
| 1 Environment variable | low | In effect · CLAUDE_CODE_EFFORT_LEVEL=low |
| 1 Environment variable | medium | In effect · CLAUDE_CODE_EFFORT_LEVEL=medium |
| 1 Environment variable | high | In effect · CLAUDE_CODE_EFFORT_LEVEL=high |
| 1 Environment variable | xhigh | In effect · CLAUDE_CODE_EFFORT_LEVEL=xhigh |
| 1 Environment variable | max | In effect · CLAUDE_CODE_EFFORT_LEVEL=max |
| 2 Skill or subagent frontmatter | off | Not set · off |
| 2 Skill or subagent frontmatter | low | In effect · effort: low |
| 2 Skill or subagent frontmatter | medium | In effect · effort: medium |
| 2 Skill or subagent frontmatter | high | In effect · effort: high |
| 2 Skill or subagent frontmatter | xhigh | In effect · effort: xhigh |
| 2 Skill or subagent frontmatter | max | In effect · effort: max |
| 3 Set during this session | off | Not set · off |
| 3 Set during this session | low | In effect · /effort low |
| 3 Set during this session | medium | In effect · /effort medium |
| 3 Set during this session | high | In effect · /effort high |
| 3 Set during this session | xhigh | In effect · /effort xhigh |
| 3 Set during this session | max | In effect · /effort max |
| 4 effortLevel in settings | off | Not set · off |
| 4 effortLevel in settings | low | In effect · "effortLevel": "low" |
| 4 effortLevel in settings | medium | In effect · "effortLevel": "medium" |
| 4 effortLevel in settings | high | In effect · "effortLevel": "high" |
| 4 effortLevel in settings | xhigh | In effect · "effortLevel": "xhigh" |
| 5 Model default | always on | In effect · /effort auto (layers 1 to 4 all off) |

A layer that is on while a layer above it is also on shows Overridden by layer N in place of In effect, where N is the layer in effect, and keeps its own code text. Model default shows Overridden by layer N whenever any of layers 1 to 4 is on.

#### Which setting wins — Effort in effect right now, by the layer in effect and its value

| Layer in effect | Its value | Effort in effect right now (layers below it off) | Badge |
|---|---|---|---|
| 1 Environment variable | low | low · resolved from layer 1, environment variable | 1 |
| 1 Environment variable | medium | medium · resolved from layer 1, environment variable | 1 |
| 1 Environment variable | high | high · resolved from layer 1, environment variable | 1 |
| 1 Environment variable | xhigh | xhigh · resolved from layer 1, environment variable | 1 |
| 1 Environment variable | max | max · resolved from layer 1, environment variable | 1 |
| 2 Skill or subagent frontmatter | low | low · resolved from layer 2, skill or subagent frontmatter | 2 |
| 2 Skill or subagent frontmatter | medium | medium · resolved from layer 2, skill or subagent frontmatter | 2 |
| 2 Skill or subagent frontmatter | high | high · resolved from layer 2, skill or subagent frontmatter | 2 |
| 2 Skill or subagent frontmatter | xhigh | xhigh · resolved from layer 2, skill or subagent frontmatter | 2 |
| 2 Skill or subagent frontmatter | max | max · resolved from layer 2, skill or subagent frontmatter | 2 |
| 3 Set during this session | low | low · resolved from layer 3, set during this session | 3 |
| 3 Set during this session | medium | medium · resolved from layer 3, set during this session | 3 |
| 3 Set during this session | high | high · resolved from layer 3, set during this session | 3 |
| 3 Set during this session | xhigh | xhigh · resolved from layer 3, set during this session | 3 |
| 3 Set during this session | max | max · resolved from layer 3, set during this session | 3 |
| 4 effortLevel in settings | low | low · resolved from layer 4, effortLevel in settings | 4 |
| 4 effortLevel in settings | medium | medium · resolved from layer 4, effortLevel in settings | 4 |
| 4 effortLevel in settings | high | high · resolved from layer 4, effortLevel in settings | 4 |
| 4 effortLevel in settings | xhigh | xhigh · resolved from layer 4, effortLevel in settings | 4 |
| 5 Model default | always on, layers 1 to 4 all off | model default · resolved from layer 5, nothing set above | 5 |

#### Which setting wins — layers below the one in effect

Each lower layer that is on is added after the result as ignored; lower layers that are off are not listed.

- One lower layer on (layer 3 medium, layer 4 xhigh): medium · resolved from layer 3, set during this session · xhigh from layer 4 · ignored
- Two lower layers on (layer 2 high, layer 3 medium, layer 4 xhigh): high · resolved from layer 2, skill or subagent frontmatter · medium from layer 3 and xhigh from layer 4 · ignored
- No lower layer on (layer 3 low only): low · resolved from layer 3, set during this session
- A lower layer on with one off between (layer 2 max, layer 4 low): max · resolved from layer 2, skill or subagent frontmatter · low from layer 4 · ignored

#### Which setting wins — layer 1 at each value, with layer 2 at max, layer 3 at medium and layer 4 at xhigh

| Environment variable value | Environment variable row | Effort in effect right now |
|---|---|---|
| low | In effect · CLAUDE_CODE_EFFORT_LEVEL=low | low · resolved from layer 1, environment variable · max from layer 2, medium from layer 3, and xhigh from layer 4 · ignored |
| medium | In effect · CLAUDE_CODE_EFFORT_LEVEL=medium | medium · resolved from layer 1, environment variable · max from layer 2, medium from layer 3, and xhigh from layer 4 · ignored |
| high | In effect · CLAUDE_CODE_EFFORT_LEVEL=high | high · resolved from layer 1, environment variable · max from layer 2, medium from layer 3, and xhigh from layer 4 · ignored |
| xhigh | In effect · CLAUDE_CODE_EFFORT_LEVEL=xhigh | xhigh · resolved from layer 1, environment variable · max from layer 2, medium from layer 3, and xhigh from layer 4 · ignored |
| max | In effect · CLAUDE_CODE_EFFORT_LEVEL=max | max · resolved from layer 1, environment variable · max from layer 2, medium from layer 3, and xhigh from layer 4 · ignored |

In all five: Skill or subagent frontmatter · Overridden by layer 1 · effort: max — Set during this session · Overridden by layer 1 · /effort medium — effortLevel in settings · Overridden by layer 1 · "effortLevel": "xhigh" — Model default · Overridden by layer 1

Whatever wins above, your organization may cap it. On Enterprise plans an admin can set a [maximum effort level per model](https://code.claude.com/docs/en/model-config#organization-effort-limits). Levels above the cap do not appear in the `/effort` picker, and if you ask for one with `/effort` or `--effort`, Claude Code runs at the cap and tells you so.

### Worked example

The same prompt run three times on one model, at low, the default, and max: play each level and watch how much work goes into the same result. The prompt asks for a small CSV-to-JSON script tested on a sample file, boring on purpose so the effort levels have room to differ.

Simulation: replay the same coding prompt at low, default, and max effort, watching a simulated terminal transcript, tool calls, and lines written accumulate. Counters and a comparison panel show that every level finishes the task, differing only in how much work goes into it.

One prompt at three levels

“Write a script that converts a CSV file to JSON. …”

low

writes it, stops

default

writes it, runs it

max

builds a whole tool

claude

> Write a script that converts a CSV file to JSON. …

Press Play this level to watch a simulated session. The 8× speed or Skip to end shortens the long one.

Elapsed (simulated)

0:00

Tool calls

0

Lines written

0

Modeled on a real session at each level; illustrative, not a benchmark, and your runs will differ. Bars scale to the max run.

Session timeline · each tick is a tool call

0:00 / 0:27

1×

8×

playback speed

Runs so far

Play each level to fill this in. Every level ends with a working converter.

Tool calls

low

not played

default

not played

max

not played

Lines written

low

not played

default

not played

max

not played

Elapsed

low

not played

default

not played

max

not played

*(interactive: all states captured from the page)*

#### One prompt at three levels — label above the prompt

Simulated replay

#### One prompt at three levels — state inventory

Controls: level tab (low, default, max), Play this level (then Pause, Skip to end, Play again) and playback speed (1×, 8×). 3 levels × 2 (not played, played to the end) = 6 states, all captured. Not played is the text above, with default selected and the timeline at 0:00 / 0:27; the low tab shows claude --effort low and 0:00 / 0:21, and the max tab shows claude --effort max and 0:00 / 5:11. While a level plays, its tab reads playing…. While a level plays, the last terminal line reads ✻ Working… (Ns · simulated), where N counts the simulated seconds; that line is gone when the run ends. Playback speed and Skip to end change only how fast the transcript arrives, not its text: the max level was played through to the end at 8× and also ended with Skip to end, and both give the same rows. The terminal pane scrolls; every row it holds is reproduced below. In the max replay the page itself prints the row … more edit-and-rerun rounds, collapsed here in place of the later tool calls: 7 tool-call rows are shown for the 13 tool calls counted, and the row is plain text with nothing to expand.

#### One prompt at three levels — low (played to the end)

```
claude --effort low
> Write a script that converts a CSV file to JSON. …

⏺ Write(sample.csv)
⏺ Write(csv_to_json.py)
  ⎿  Wrote 32 lines to csv_to_json.py
⏺ Done. Run it with python csv_to_json.py sample.csv
```

Elapsed (simulated) 0:21 · Tool calls 2 · Lines written 36

Wrote the script and stopped. You run it yourself.

#### One prompt at three levels — default (played to the end)

```
claude
> Write a script that converts a CSV file to JSON. …

⏺ Write(sample.csv)
⏺ Write(csv_to_json.py)
  ⎿  Wrote 50 lines to csv_to_json.py
⏺ Bash(python csv_to_json.py sample.csv)
  ⎿  Wrote sample.json (3 records)
⏺ Converted. Output is in sample.json; handles quoted fields and empty cells.
```

Elapsed (simulated) 0:27 · Tool calls 3 · Lines written 54

Wrote it, ran it once on the sample, reported back.

#### One prompt at three levels — max (played to the end)

```
claude --effort max
> Write a script that converts a CSV file to JSON. …

⏺ Write(sample.csv)
⏺ Write(csv_to_json.py)
  ⎿  Wrote 219 lines to csv_to_json.py
⏺ Bash(python csv_to_json.py sample.csv -o sample.json)
⏺ Write(test_csv_to_json.py)
⏺ Bash(python -m pytest -q)
  ⎿  all passed
⏺ Edit(csv_to_json.py)
  ⎿  Added type inference for numbers, booleans, dates
⏺ Bash(python csv_to_json.py sample.csv --pretty)
 … more edit-and-rerun rounds, collapsed here
⏺ Done: CLI flags, type inference, streaming for large files, and a passing test suite.
```

*(editor: the row "… more edit-and-rerun rounds, collapsed here" is the page's own text, shown in grey in the simulated terminal; it is not a control and nothing expands it. Checked on the live page by recording every change of the terminal during a full playback of the max level and again with Skip to end: no other row ever appears. The page's widget script holds that sentence as its own copy string and gives the six later tool calls no command text, so 7 of the 13 counted tool calls have a row and the other 6 are shown only as ticks on the session timeline.)*

Elapsed (simulated) 5:11 · Tool calls 13 · Lines written 398

Built a small CLI tool with a test suite. Nobody asked for one.

Runs so far: Same working converter every time. Only the amount of work differs.

| | low | default | max |
|---|---|---|---|
| Tool calls | 2 | 3 | 13 |
| Lines written | 36 | 54 | 398 |
| Elapsed | 0:21 | 0:27 | 5:11 |

### Try it in your own environment

Three separate sessions. Do the same four steps in each one. You assemble the comparison yourself, because `/usage` reports only the session you are in. Check it at the end of each run, write down the token count it reports for the session, then exit and start the next run fresh.

#### 1. Launch a fresh session in its own empty folder, at that run's level

```bash
# from an empty folder outside any repo
# run 1 · low
mkdir effort-low && cd effort-low && claude --effort low

# run 2 · default
cd .. && mkdir effort-default && cd effort-default && claude
# then run /effort auto

# run 3 · max
cd .. && mkdir effort-max && cd effort-max && claude --effort max
```

The flag (or `/effort auto`) makes each run start at its own level, because `low` through `xhigh` persist into your next session once set with `/effort`.

#### 2. Paste the same prompt

Write a script that converts a CSV file to JSON. Save it as csv_to_json.py in this folder. Test it on this CSV, saved as sample.csv:

```
name,team,start_date
Priya,Payments,2024-03-18
Marcus,Platform,2023-11-02
Lena,Support,2025-01-27
```

#### 3. When Claude hands the work back, check what this session used

/usage

Look for the session's token total; the rest of the screen varies by plan.

#### 4. Exit, then go back to step 1 for the next level

/exit

The three token counts should climb from low to max, and all three folders should hold a working converter. Open the three scripts side by side: the difference in how much got built is the difference you paid for.

### The habit to keep

Managing effort comes down to one habit: start at the default, watch what comes back, and adjust one level at a time. Keep that loop running and you will know what level a task needs, and be able to explain to a coworker or an admin why.

### Learn more

- [**Choosing a Claude model and effort level in Claude Code**](https://claude.com/blog/claude-model-and-effort-level-in-claude-code): the concepts behind model choice and effort, from the Claude Code team.
- [**Model configuration**](https://code.claude.com/docs/en/model-config): the full reference for `/effort`, settings, precedence, and organization limits.
- [**Maximizing value from Claude Code**](https://www.anthropic.com/webinars/claude-code-maximizing-value): a recorded webinar on where a session's tokens go, how to pick the right model and effort level, and what CLAUDE.md and MCP servers add to every turn, from the Claude Code team.
- [**Optimizing for cost and intelligence**](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence): measured results for effort, prompt caching, and model choice, compared on cost per task, from the Claude Platform docs.
- [**Cost Optimization on the Claude API**](https://platform.claude.com/cookbook/cost-optimization-cost-optimization): cost levers applied one at a time to a working agent, for Platform builders, from the Claude Cookbook.
