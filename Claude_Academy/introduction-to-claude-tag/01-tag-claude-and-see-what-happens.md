# Tag Claude to see what you can do

> Source: https://academy.claude.com/courses/introduction-to-claude-tag/tag-claude-and-see-what-happens · 10 min

**By the end, you'll be able to:**

- Explain what Claude Tag is and how it differs from Claude in a chat
- Describe what Claude can do with and without tools, and where you can work with it
- Add Claude to a channel and confirm it replies

Keep your workspace open next to this course, with Claude in a channel, for hands-on practice at the end of each lesson.

### What Claude Tag is and how it works

Claude Tag is Claude in your team's Slack workspace. In a channel, write `@Claude` and say what you need, and Claude replies in a thread under your message. It reads what is already in the channel first, so you do not have to explain the background. If your team has connected tools to that channel, such as Google Drive, a calendar, or a ticketing system, Claude can look things up and make changes in them too. Everyone in the channel can see the thread and reply in it to add detail or change what Claude is doing.

This is also what makes Claude Tag more than a chatbot you ask questions. Because it lives in the channel, it can keep working when no one has tagged it:

- **[Untagged replies](https://academy.claude.com/courses/introduction-to-claude-tag/proactivity-let-claude-reply-without-being-tagged):** in a channel where people post requests or problems, such as an IT help channel or a bug-report channel, you tell Claude once which messages to handle. From then on it can reply to new ones on its own: answering the question, asking for missing details, or tagging the right owner.
- **[A standing responsibility](https://academy.claude.com/courses/introduction-to-claude-tag/proactivity-let-claude-reply-without-being-tagged):** Claude looks after something over days or weeks, for example keeping a launch checklist up to date and telling you when something slips.
- **[Routines](https://academy.claude.com/courses/introduction-to-claude-tag/put-recurring-work-on-a-schedule):** you describe a task once, for example "post a summary of this channel every Monday at 9am," and Claude repeats it on that schedule.

### What is different from Claude in a chat

Because Claude is a member of the channel, a few things are different from a chat with Claude on your own:

Diagram: three rows show how Claude as a Slack channel member differs from a chat with Claude on your own: it starts briefed on the team's context, the whole team can steer one thread, and it keeps working after you sign off.

#### Claude can access your team’s context to start as a specialist in your work.

- Claude reads the channel history, files, and connected tools, so you don’t have to brief it with as much information.
- Claude learns from your context and feedback over time to get better at the job.

- every thread
- decisions
- files
- your team’s tools

Claude starts briefed from prior context

#### Claude becomes multiplayer, with the whole team able to collaborate.

- Since Claude is working directly in the channel, anyone in the channel can add context or [redirect the work](https://claude.com/docs/claude-tag/concepts/how-it-works#reply-in-the-thread-to-steer).
- Anyone can pick up work where you left off, and new colleagues can start working with Claude immediately.

Y

D

S

D

S

your team works with Claude across the workspace, in parallel

#### Claude keeps working after you close your laptop and asks in the thread when it needs you.

- It [runs remotely](https://claude.com/docs/claude-tag/concepts/agent-identity#channel-sessions), not on your device, so a task continues while you are away and you pick it up from any device.
- It posts progress in the thread and asks there when it needs a decision. That is what makes long tasks (lesson 9), scheduled work (lesson 8) and untagged replies (lesson 7) possible.

you

Claude

teammate

task

away

you sign off

asks a teammate

back

Claude keeps working on a task even when you’re offline

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: a static three-row diagram with no controls = 1 state, captured.)*

#### Text alternatives of the three rows

- Threads, decisions, files and your team’s tools all flow into Claude
- You and two colleagues write into one thread; Claude works there, and each person’s reply steers what it does next
- A timeline: you hand Claude a task and log off; Claude keeps working, asks in the thread when it needs a decision, a colleague answers, and you pick it back up later

### What it looks like

Film: an animated Slack-style channel shows the user tagging Claude once with a multi-step job; Claude reacts, replies in the thread, posts a live-updating plan, then a result, and picks up a follow-up reply without a new tag.

#launch-readiness

D

S

P

D

**Dana** Vendor pushed the SSO cutover to the 18th.

S

**Sam** That puts QA into launch week. The plan, the tickets and the status page all need to move.

Context Claude has already read

Y

You

@Claude rework the launch plan around the new SSO date: shift every milestone that depends on it, update the QA tickets in the tracker, and post the new plan here with who is affected.

👀

1

One message hands it the whole job

means Claude has started

**Claude** Plan, updated as it works.

Replies in the thread; everyone here sees it

○

Read the launch plan and this channel’s threads

○

Shift the four milestones that depend on SSO

○

Update the QA tickets in the tracker

○

Post the new plan here

todos as of 10:14

Its plan, which it updates as it works

**Claude** New plan attached. Four milestones move; launch holds on the 25th if QA starts the 19th. Six QA tickets updated with the new dates. Docs and Support are affected: their reviews now overlap, flagged in the plan.

Launch plan, SSO on the 18th

in this thread

6 QA tickets updated

Tracker · linked to this thread

The result: a document and the updated tickets

Y

You

Support confirmed they can hold their original date. Keep theirs.

👀

1

[Reply in the thread](https://claude.com/docs/claude-tag/concepts/how-it-works#reply-in-the-thread-to-steer) to add context or change course

**Claude** Done. Support stays on the 20th; the plan and their ticket are updated.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: a self-playing film with no tabs = 1 film of 10 scenes, all captured with its text alternative; the Copy buttons on the two attachments are drawn, not reachable, and Replay only restarts the film.)*

#### Film: text alternative on the page

A discussion in #launch-readiness that Claude has already read: the vendor moved the SSO cutover and QA now runs into launch week. Your message tagging Claude hands it the whole job: rework the launch plan around the new date, update the QA tickets in the tracker, and post the new plan with who is affected. Claude's eyes reaction shows it has started. It replies in the thread, which everyone in the channel sees, and posts its plan, which it updates as it works: read the plan and this channel's threads, shift the dependent milestones, update the QA tickets in the tracker, post the new plan. The result is a document attached in the thread and six updated tickets. Your follow-up reply in the same thread changes course (keep Support's original date), and Claude updates the plan and the ticket without a new tag.

#### Scene 1

*(Dana's and Sam's messages appear in #launch-readiness, then the note "Context Claude has already read")*

#### Scene 2

*(your @Claude message appears, then the note "One message hands it the whole job")*

#### Scene 3

*(the 👀 1 reaction appears under your message, then the note "👀 means Claude has started")*

#### Scene 4

*(Claude replies in the thread: "Plan, updated as it works." with the note "Replies in the thread; everyone here sees it"; its plan starts)*

- ✱ Read the launch plan and this channel’s threads
- ○ Shift the four milestones that depend on SSO
- todos as of 10:14

#### Scene 5

*(the note "Its plan, which it updates as it works" appears)*

- ✓ Read the launch plan and this channel’s threads
- ✱ Shift the four milestones that depend on SSO
- ○ Update the QA tickets in the tracker
- ○ Post the new plan here
- todos as of 10:14

#### Scene 6

- ✓ Read the launch plan and this channel’s threads
- ✓ Shift the four milestones that depend on SSO
- ✱ Update the QA tickets in the tracker
- ○ Post the new plan here
- todos as of 10:17

#### Scene 7

- ✓ Update the QA tickets in the tracker
- ✱ Post the new plan here
- todos as of 10:17

#### Scene 8

- ✓ Read the launch plan and this channel’s threads
- ✓ Shift the four milestones that depend on SSO
- ✓ Update the QA tickets in the tracker
- ✓ Post the new plan here
- todos as of 10:21

<!-- diagram from film scene 8 (Claude's plan, all items done) -->
```mermaid
flowchart TB
    A["✓ Read the launch plan and this channel’s threads"] ~~~ B["✓ Shift the four milestones that depend on SSO"]
    B ~~~ C["✓ Update the QA tickets in the tracker"] ~~~ D["✓ Post the new plan here"]
    D ~~~ E["todos as of 10:21"]
```

#### Scene 9

*(Claude's result message appears with the two attachments "Launch plan, SSO on the 18th" (in this thread) and "6 QA tickets updated" (Tracker · linked to this thread), then the note "The result: a document and the updated tickets")*

#### Scene 10

*(your reply "Support confirmed they can hold their original date. Keep theirs." appears with the note "Reply in the thread to add context or change course", then Claude's "Done." reply; a Replay button restarts the film)*

[Reply in the thread](https://claude.com/docs/claude-tag/concepts/how-it-works#reply-in-the-thread-to-steer) to add context or change course; Claude reads every reply there, with no new tag. [Configure](https://claude.com/docs/claude-tag/users/good-habits#configure-claude-for-a-channel), under each of Claude's replies, opens the channel's settings.

### What Claude Tag can do, with and without tools

Claude Tag does more than reply in the thread. It can take action directly in [your team's tools](https://claude.com/docs/claude-tag/concepts/glossary#connection) and in [your own](https://claude.ai/customize/connectors/yours) (lessons [2](https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-dm) and [3](https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-public-channel)). And even with no tools connected, Claude can already do useful work wherever it has been added:

Reference list: what Claude can already do wherever it is added, before tools are connected. It reads the channel and shared files, searches the workspace's other public channels and the web, and builds charts, documents, and pages that the channel can open at one link.

#### Reads what is in front of it

- [Reads the channel](https://claude.com/docs/claude-tag/users/getting-started#which-messages-claude-reads): everything posted there, including from before it joined, so you do not have to re-explain the background.
- [Reads files people share, and links it can open](https://claude.com/docs/claude-tag/users/troubleshooting#claude-says-it-has-no-internet-access-or-can%E2%80%99t-open-a-link): documents and images dropped into the conversation, and pages it can open, become part of what it works from.

#### Finds information beyond the channel

- [Searches your workspace’s public channels](https://claude.com/docs/claude-tag/users/getting-started#what-claude-can-see): decisions and context from other teams, when you point it at them.
- [Searches the web](https://claude.com/docs/claude-tag/concepts/agent-identity#web-search-vs-network-requests): for anything the workspace does not hold.

#### Makes outputs beyond text

- [Builds artifacts, like charts, documents, and pages](https://claude.com/docs/claude-tag/concepts/how-it-works#what-claude-posts-back): when an answer outgrows a message, Claude publishes it as a page, like a dashboard, report, or deck, and replies with the link. Anyone in the channel can open it, and Claude updates the same link when you ask.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: a static reference list with no controls = 1 state, captured.)*

#### Text alternative on the page

What Claude can do anywhere it is added, before any tools are connected

### Where you can work with Claude Tag

You can work with Claude across your workspace:

- **A DM:** between you and Claude ([lesson 2](https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-dm)).
- **A public channel:** open to anyone on the team ([lesson 3](https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-public-channel)).
- **A private channel:** for a specific group ([lesson 4](https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-private-channel)).

Claude itself is the same in all three. What changes between them is who can join the work, what Claude can reach, and where it keeps what it learns. The next three lessons go over each, and [lesson 5](https://academy.claude.com/courses/introduction-to-claude-tag/pick-the-right-place-for-the-work) helps you choose between them.

### Try it

#### Add Claude to one channel and check that it replies

In your workspace · 5 minutes

1. In a channel you already work in, type `/invite @Claude` in the message box.
2. Tag Claude with any short question about the channel's recent work.
3. If no reply comes, ask whoever manages Claude Tag for the channel to turn Claude on for it, then try again.

**Done when:** Claude has replied in the channel, and its answer draws on something already posted there.
