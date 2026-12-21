# Write a request Claude can work with

> Source: https://academy.claude.com/courses/introduction-to-claude-tag/write-a-request-claude-can-work-with · 15 min

**By the end, you'll be able to:**

- Set Claude up for success before you send a request
- Write a request Claude can succeed with
- Verify Claude's output and give feedback that improves its future work

You have now seen Claude reply on its own, run work on a schedule, and keep going while you are away, which means you can hand it larger jobs than a single question. That kind of work benefits from a different kind of instruction than a one-off ask.

When you hand Claude a task or a responsibility rather than a question, think about what Claude would need to understand the work well enough to know when to step in, when it is done, and how to decide something when you are not around. This lesson walks through choosing the work, writing that request, and what to expect while Claude carries it out.

### Step 1: Pick the work

Before you write, think through what you want, what Claude can access, and how you'll know if it worked.

- **Shift from step-by-step thinking to outcome thinking:** Picture delegating to someone who understands your workspace completely. What would you ask them to pull together or figure out?
- **Consider the inputs your task needs and make sure Claude can reach them:** Does it have access to the tools, files, and threads the work depends on? If unsure, ask `@Claude what can you access from this channel?` If Claude doesn't have what it needs, either move the task to a channel that does or ask your admin to connect the tool ([lesson 5](https://academy.claude.com/courses/introduction-to-claude-tag/pick-the-right-place-for-the-work)).
- **Think about who can see the work:** Check if the channel is appropriate. Sensitive work belongs in a private channel ([lesson 4](https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-private-channel)).

### Step 2: Write the request

- **State the goal, then the process that matters:** Say what you're trying to accomplish and why, and what a good result looks like and where it will go. Add the steps or constraints you care about; for the rest, knowing the intent lets Claude make good calls on the details you didn't spell out.
- **Point to the inputs you want Claude to use in the task:** It can read the channel, search the workspace, and use that channel's connections or attached files. If you have an example of a good result, link or paste it, or tell Claude where to find it.
- **Build in a way to check Claude's work:** Once you've thought about what success looks like, how will you be able to tell if Claude got it right? Think about ways you can ask Claude to verify the work, like giving it a rubric for what a good result looks like, linking its sources, or separating what it verified from what it inferred.
- **Tell Claude what to prioritize:** State what you care about in a good response. Consider things like the audience, the level of polish, what to avoid, or which decisions to bring back to you. When Claude faces a choice you didn't expect, these help steer its judgment.
- **Say what form the result should take:** A short answer belongs in the thread or channel. If people will open it, revisit it, or pass it on, ask for a page. Claude publishes the dashboard, report, or prototype on claude.ai and posts the link; the whole channel can open it, and later requests in the thread update that same link.

For some tasks, you may want to write the request differently:

- **For big, complex tasks that need planning,** ask Claude to propose an outline of its plan so you can align on an approach before it starts.
- **When the work is exploratory or ambiguous,** say so. Give Claude the question and why it matters, then leave room for it to propose a few directions before deciding how to execute.
- **For proactive or scheduled work,** tell Claude what it owns and where you decide. One way to do this is to [set a north star](https://claude.com/blog/building-effective-human-agent-teams): a person posts one ambitious, measurable goal in a channel Claude reads and pins it there. Claude in that channel can then propose work toward the goal on its own.

To learn how to set up and run a human-agent team, see the [Building Effective Human-Agent Teams](https://academy.claude.com/courses/building-effective-human-agent-teams) course. For examples, see [use cases of what Claude can do](https://claude.com/docs/claude-tag/users/use-cases).

Exercise: across three workplace cases, the learner reviews a request to Claude, its reply, and where the result fell short, then picks which missing part of the brief would have fixed it.

What did the request leave out?

Each case shows a request, Claude’s reply, and where the result fell short. Pick the part of the brief that would have changed it.

Case 1 of 3

Y

@Claude compare the three status-page vendors in this thread. Use the pricing PDFs Sam posted and lay it out like last year’s CDN comparison. Link every figure to its source, and post it here for me to take into the review.

**Claude** Here’s the comparison in last year’s layout, every figure linked to its source. All three are solid options depending on your priorities.

**Where Claude fell short** The table is accurate and well laid out, but it doesn’t recommend one. The team still has to work out which vendor to pick before Friday.

Missing:

What it’s for

Where to look, and an example

A way to check it

What comes back to you

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 3 cases × 4 choices = 12 feedback states, all 12 captured; in each case 1 choice is right, a wrong pick can be followed by another pick, and the right pick shows "Add to the request" and enables "Next case". The closing line after case 3 has 4 wordings (0, 1, 2 of 3 and "Three for three"), all 4 captured, checked on all 8 right-first-time / wrong-first combinations. Start over returns to case 1.)*

#### Case 1: attachment in Claude's reply

status-page-vendors · comparison table

#### Case 1: the choices

- What it’s for: Yes. Claude didn’t know a decision depended on this, so it described the options instead of recommending one.
  Add to the request: We pick one at Friday’s review, and I need a recommendation I can defend to finance.
- Where to look, and an example: Not this. The request already covers “where to look, and an example”. Read where Claude fell short again.
- A way to check it: Not this. The request already covers “a way to check it”. Read where Claude fell short again.
- What comes back to you: Not this. The request already covers “what comes back to you”. Read where Claude fell short again.

#### Case 2 of 3

@Claude draft this week’s update for the steering group so they can approve the new timeline. Flag anything you’re unsure of, and leave the send to me.

Claude: Draft below, built from the tracker: timeline moves two weeks, three workstreams on track, one at risk. I wasn’t sure about the vendor date, flagged inline. Ready for you to send.

steering-update-draft

Where Claude fell short: It left out two things the channel discussed on Tuesday, and it doesn’t follow the format the steering group is used to.

- What it’s for: Not this. The request already covers “what it’s for”. Read where Claude fell short again.
- Where to look, and an example: Yes. The request didn’t say to use this channel’s threads as well as the tracker, or point to an earlier update as the format to follow.
  Add to the request: Work from this channel’s threads since Monday and the tracker; use last week’s update (pinned) as the template.
- A way to check it: Not this. The request already covers “a way to check it”. Read where Claude fell short again.
- What comes back to you: Not this. The request already covers “what comes back to you”. Read where Claude fell short again.

#### Case 3 of 3

@Claude so we can plan Q4 coverage, pull every account renewing next quarter from the CRM with owner and ARR, in the same sheet format as last quarter’s list, and post it here so I can assign owners.

Claude: 46 accounts renewing next quarter, with owner and ARR, in last quarter’s format.

q4-renewals.xlsx · 46 rows

Where Claude fell short: Three large renewals were missing because their close dates were blank in the CRM. Nothing in the reply said anything had been skipped, so nobody noticed for a week.

- What it’s for: Not this. The request already covers “what it’s for”. Read where Claude fell short again.
- Where to look, and an example: Not this. The request already covers “where to look, and an example”. Read where Claude fell short again.
- A way to check it: Yes. The request gave no way to check completeness, such as a count by segment or a list of records Claude left out and why.
  Add to the request: Include the total by segment and list any accounts you excluded or couldn’t classify, with the reason.
- What comes back to you: Not this. The request already covers “what comes back to you”. Read where Claude fell short again.

Three for three on the first try.

*(shown after the third case when every case was answered right on the first pick; a "Start over" button follows. Otherwise the line counts the cases answered right on the first pick:)*

- 2 of 3 on the first try.
- 1 of 3 on the first try.
- 0 of 3 on the first try.

### Step 3: Let Claude work

Claude reacts to your message and posts a short note that it's started. It keeps working without you, and if you're working in a channel, anyone in it can jump in to add context, adjust Claude's plan, or pick up where you left off. The exception is a task that uses your personal connectors: Claude is designed to take direction on it only from you ([lesson 3](https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-public-channel)).

You'll see:

- **A progress checklist, edited in place:** A longer task gets [one message that Claude updates as it works](https://claude.com/docs/claude-tag/concepts/how-it-works#how-the-checklist-updates). Those edits send no notification, so look for items ticked off since you last checked, or say in your request that you want a message at the bigger decision points and Claude will post one in the thread.
- **A new reply when Claude needs you or has a result:** A question, a problem it cannot solve alone, or the finished work. Answer its questions in the thread.
- **Quiet usually means working:** If the work gets blocked, Claude usually says so in a reply rather than going silent.

Editing a message you already sent may not change what Claude does; send a [new reply instead](https://claude.com/docs/claude-tag/concepts/how-it-works#reply-in-the-thread-to-steer). Each top-level message starts a new task for Claude. Keep separate tasks in different threads, but remember that Claude's channel notes apply to every thread in the channel.

Exercise: in a mock Slack channel, Claude is partway through a task and shows its checklist in the thread. The learner picks one of three ways to change the request, then sees whether that choice reaches the running task.

Claude is partway through the prep and you would rather get it as a linked doc than a long message. Pick where you would tell it.

#call-prep

Y

**You** 9:12

@Claude prep me for the Acme renewal call at 2pm: open items, the last three calls, and support history. Post it in this thread.

**Claude** 9:13

- Pulled open items from the CRM
- Summarized the last three calls
- Adding support history
- Post the prep in this thread

Reply in the task’s thread

under Claude’s checklist

Edit your original message

change “in this thread” to “as a linked doc”

Post a new message in the channel

@Claude make that a doc instead

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 1 question × 3 choices = 3 result states, all 3 captured; each pick replaces the previous result, and there are no other controls.)*

#### Claude's checklist as shown

- ✓ Pulled open items from the CRM
- ✓ Summarized the last three calls
- ✱ Adding support history
- ○ Post the prep in this thread

#### Pick: Reply in the task’s thread

- ✓ Adding support history
- ✱ Put the prep in a doc and link it here

You 9:21: Actually, put it in a doc and link it here instead of posting a long message.

Claude 9:21: Got it, moving it into a doc. I’ll link it here when it’s ready.

Claude 9:24: Here’s the prep as a doc. Open items first, then the last three calls and support history.

Acme renewal prep, 2pm

Yes. You replied in the task’s thread, no @mention needed. Claude read it while working and moved the prep to a doc. A colleague’s reply there works the same way.

To change a running task, reply in its thread. Anyone in the channel can.

#### Pick: Edit your original message

You 9:12 · edited: @Claude prep me for the Acme renewal call at 2pm: open items, the last three calls, and support history. Post it here as a linked doc.

Not quite. Claude can see the edit, but a task that is already running may keep working from the version it read. Reply in the thread to change it.

#### Pick: Post a new message in the channel

You 9:21: @Claude make that a doc instead.

Claude 9:22: That prep is running in its own thread above, and this message didn’t reach it. I can pass the note along, but replying in that thread is the sure way to change it. I’ve left the prep as is.

Not quite. A new channel message goes to Claude separately from the thread already doing the prep, so the prep kept running unchanged. Claude may pass the note along, but replying in that thread is the reliable way to change work in progress.

### Step 4: Review the result

Review Claude's work before you use it, and look more closely when more is at stake. A result in a thread arrives without the dashboards or documents you would usually check it against. Because you built verification into the request, you can follow the links, files, or queries it cited to see how it reached its answer.

If a result needs adjusting, see what Claude actually did by reading its checklist. If you spot something that needs fixing:

- If Claude looked in the wrong place or couldn't reach the right one, move the task to a channel with that tool or ask your admin to connect it.
- If Claude's work is incomplete, ask which sources or channels it searched. It may have been blocked from some of the sources you would have wanted it to use, or stopped the task early.
- If your request wasn't clear, reply and rewrite it. Include what you want, the form, what to prioritize, and where to look.
- If Claude missed a pattern your team follows, including how you check work, save it to memory so everyone in the channel benefits going forward ([lesson 6](https://academy.claude.com/courses/introduction-to-claude-tag/refine-claudes-learning-through-feedback)).

If you run into other errors, visit the [troubleshooting page](https://claude.com/docs/claude-tag/users/troubleshooting) or contact your admin. [`@Claude !help`](https://claude.com/docs/claude-tag/users/commands#see-the-commands-available-to-you) lists the commands you can send in a thread.

### Try it

#### Run one real task through all four steps

In your workspace · 15 minutes

1. Pick a task and confirm Claude can reach what it needs: `@Claude what can you access from this channel?`
2. Write the request with the goal, where to look, a way to check, and what to prioritize, then send it in the channel where the material is.
3. While it runs, reply in the thread to add one thing.
4. Review the result against its links, then save one correction with `remember for this channel`.

**Done when:** you have checked the result, and the channel's notes hold your correction.

### Before you move on

**Key takeaway:** hand over a whole task with a goal, its inputs, and a way to check it; steer in the thread; check the result before you use it.

**After practicing:** You will have run one real task from request to reviewed result, and saved the correction it needed for next time.
