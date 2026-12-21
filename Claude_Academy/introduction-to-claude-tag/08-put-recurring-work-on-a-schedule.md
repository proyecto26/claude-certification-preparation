# Put recurring work on a schedule

> Source: https://academy.claude.com/courses/introduction-to-claude-tag/put-recurring-work-on-a-schedule · 10 min

**By the end, you'll be able to:**

- Set up a routine in one message with day, time, and format
- Shape a routine by replying to its first post
- List, change, pause, or stop the routines in a channel

Some work should happen continuously, on a schedule you choose, without you having to ask each time. This may look like a weekly report built from your team's tools, or a daily check that posts only when something needs attention.

Claude can [run recurring work as routines](https://claude.com/docs/claude-tag/users/proactivity): tell it once what the work is and when to run it, and instead of waiting for a mention it runs on that schedule and posts the results in the channel.

Types of [routines](https://claude.com/docs/claude-tag/users/proactivity):

- **Weekly or daily reports:** A status digest, a summary of decisions made, a list of what's blocked or waiting.
- **Continuous monitoring:** [Watch a channel](https://claude.com/docs/claude-tag/users/proactivity#watch-channels) or repository for specific changes. When Claude finds something, it posts an alert or summary here.
- **Regular checks:** Review what's pending, flag anything overdue or at risk, surface patterns that matter.

Instead of needing to tag Claude for the same task every week, you set it up once and it runs without you. Claude can keep watch in the channels and tools no one on the team has time to check.

### How to set one up

Write one message that says what Claude should read, what to look for, what to post, and when. A routine runs with the tools connected to the channel, so it can compare sources and post only what needs someone's attention:

@Claude every weekday at 9am, compare the onboarding tracker with what was said in this channel yesterday, and post only what needs attention: anything overdue, and anything the thread says has slipped that the tracker still shows on time. Name the owner, link the message, and suggest a next step. If nothing needs attention, post nothing.

On a quiet day this routine posts nothing, so a post from it always means there is something to look at.

When the first result arrives, tag Claude in that thread with what you want different, and ask it to apply the change to future runs. Treat that first post as a draft: a little shaping early keeps the routine useful and worth reading rather than one more message the channel scrolls past.

### Check or change what is scheduled

Routines belong to the channel. Each one posts there for everyone to see, and anyone in the channel can list or change them:

- **List:** ask `@Claude what routines do you have set up in this channel?` or send [`@Claude !scheduled`](https://claude.com/docs/claude-tag/users/commands#list-the-routines-in-a-channel).
- **Change or pause:** describe the change, such as "pause the Monday digest until I say I'm back."
- **Stop:** name the routine, such as "stop the Friday status."

A routine [keeps running even if the person who set it up leaves](https://claude.com/docs/claude-tag/users/proactivity#manage-standing-work) the channel or the organization, and anyone still in the channel can pause or stop it.

### Practice

Exercise: the learner marks which of five parts, such as when to run and what to do in edge cases, a sample scheduled-job request includes, then checks. A second step asks how to change a job that is already running.

Set up a scheduled job

Sam wrote this to set up a morning post for the team. Claude can fill gaps on its own, but a few things are worth spelling out so the job runs the team’s way rather than Claude’s best guess. Which of these does the message tell Claude, and which does it leave to Claude?

S

**Sam** @Claude every weekday at 8am, check the ticket queue and the on-call schedule, and post who should pick up what’s overdue, with links.

- Tell Claude when to run it
- Tell Claude where to look
- Tell Claude how to decide what counts
- Tell Claude what to post
- Tell Claude what to do in the edge cases

Check

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: step 1 has 5 parts × 2 answers (Included / Not included) = 32 answer sets, Check works once all five are marked; all 32 were checked. Each part's card has 2 results (✓, or ✕ with the answer you marked) before one fixed explanation = 10 card results, all captured; the summary has 6 wordings (0, 1, 2, 3, 4 of 5 and "all five"), all captured; Sam's rewritten message and Claude's first post are the same in all 32. Step 2 has 4 choices = 4 feedback states, all captured; a wrong pick can be followed by another pick, the right pick adds the thread and ends the step. Start over returns to the initial state.)*

#### After "Check": Sam's message with the missing parts written in

Sam: @Claude every weekday at 8am, check the ticket queue and the on-call schedule, and post who should pick up what’s overdue (anything open more than two days, or urgent from overnight), with links. If nothing qualifies, post nothing.

#### After "Check": feedback per part

*(each card shows ✓ when your answer matches, or "✕ You marked it included." / "✕ You marked it not included." before the same explanation)*

- Tell Claude when to run it: Included. “Every weekday at 8am.” A day and a time put the post where the team’s morning starts.
- Tell Claude where to look: Included. The ticket queue and the on-call schedule. Claude could find them, but naming them saves a guess in a channel with several tools connected.
- Tell Claude how to decide what counts: Not included; added now. “What’s overdue” leaves the threshold to Claude. The team has one (open more than two days, or urgent from overnight); giving it means the post matches how the team already triages.
- Tell Claude what to post: Included. Who should pick up what, with links: a shape the team can act on without opening anything.
- Tell Claude what to do in the edge cases: Not included; added now. Some mornings there will be nothing to report, or the ticket queue won’t load, or there will be forty items instead of four. If the message doesn’t say what to do then, Claude picks something reasonable, which may not be what the team wants. You can add these to the request up front, or as you notice them.

Your answers match ours on 3 of 5. Look at Sam’s message again: each part is underlined in the color of its card, and the two parts that were missing have been written in with a dashed underline. With those added, Claude’s first post would look like this:

*(the count changes with your answers, from "0 of 5" to "4 of 5"; with all five matching, the sentence begins as below and the rest is unchanged)*

Your answers match ours on all five.

#support-escalations · Tue 8:00 AM

Claude: Three tickets to pick up this morning:

#4821 Northwind SSO login loop · P1, opened overnight → Priya (on call today)

#4790 Acme export times out · open 52h → Marcus

#4802 Halden invoice mismatch · open 49h → Dana (Marcus already has five open)

Checked 14 open tickets against today’s on-call schedule. Nothing else is over two days.

#### Second step: Adjust a scheduled job that’s already running

After a week, the team wants the post to leave out items that are waiting on someone outside the team. What do you do?

- Set up a second scheduled job that has the new rule: Not this. Now two jobs post each morning, and the old one still includes those items.
- Reply in the job’s thread with the change you want: Yes. The job keeps its schedule and follows the change from the next run. Anyone in the channel can do this.
- Change the source data so those items stop appearing: Not this. That hides them from everyone, not just from the post, and Claude’s rule is unchanged.
- Turn the job off and ask Claude each morning instead: Not this. That works, and it puts the job back on a person.

After the right pick:

You, in the post’s thread · @Claude from now on, leave out anything that’s waiting on someone outside the team.

Claude: Updated. From tomorrow I’ll skip those. Anyone in this channel can change or stop this job.

### Try it

#### Put one small task on a schedule

In your workspace · 5 minutes

1. Pick something small you ask for every week.
2. Send it in one message: what to read, what to post, when (day and time), the [format](https://claude.com/docs/claude-tag/users/good-habits#specify-the-output-format-for-anything-recurring), and what to do when there is nothing to report.
3. Ask `@Claude what routines do you have set up in this channel?` to confirm.
4. When the first post lands, tag Claude in its thread with one change.

**Done when:** the routine list shows what you meant, and the first post's thread has your change.

### Before you move on

**Key takeaway:** work that recurs can run without anyone asking.

**After practicing:** You will have one routine listed in a channel, with its first post adjusted from the thread.
