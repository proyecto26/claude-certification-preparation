# Best practices for working safely

> Source: https://academy.claude.com/courses/introduction-to-claude-cowork/permissions-usage-choosing-your-model · 9 min

**By the end, you'll be able to:**

- Set up your workspace so the important stuff stays protected
- Write prompts that don't leave room for the wrong action
- Recognize the moments when "stop and think" matters more than speed

### Your part in working safely with Cowork

You already know from Lesson 2 that Claude always asks before deleting, and — in the default permission mode — before sending or sharing too. That's the floor. This lesson is what *you* bring on top — the pre-emptive moves that keep an autonomous tool with file, app, and connector access from doing something you didn't intend.

### Set up so mistakes can't reach what matters

The single highest-leverage move is the folder you point Claude at. It's the boundary for what Claude can read, write, and (with your confirmation) delete.

- **Use a dedicated working folder, not a catch-all.** Pointing Claude at Documents, Downloads, or Desktop is the equivalent of letting a new colleague rummage through every file you have. Make a folder for the work. Move (or copy) in what's needed. Point Claude there.
- **Back up anything irreplaceable before you start.** If a file matters and a fresh copy can't be regenerated — old client deliverables, contracts you can't get re-issued, anything you'd be sorry to lose — make sure a copy lives somewhere Cowork can't reach. Cloud backup, a separate folder, a drive that isn't connected. Claude won't delete without asking, but the cost of clicking through the wrong confirmation is the cost of the file.
- **Test new workflows on copies first.** For example if you're building a scheduled task that'll run every Friday, the first run goes against a copy of the data. Once you've seen it behave, point it at the live folder.

### Write prompts that leave no room for the wrong action

How you ask matters as much as what folder you point at.

- **Be specific about destructive verbs.** *"Cut the section"* can be read as *"remove from view"* or *"delete from the file."* *"Update the file"* can mean *"rewrite it"* or *"add to it."* If the wrong reading would be irrecoverable, name what you mean: *"Remove the section from the draft, but keep the file."* *"Add a new appendix; don't rewrite the existing sections."*
- **Name the bounds in the prompt.** *"Only the 3 most recently updated files in this folder."* *"Only contracts that closed in Q3."* *"Don't message anyone — draft only."* This narrows what Cowork is doing and gives you a clear line for spotting drift.
- **Use scheduled tasks for drafts initially.** Scheduled tasks run while you're not watching. Until you're confident that the task runs the way you need it to, prompt it to draft for your review rather than send on your behalf.

### In the moment: the three checks that catch the rest

**Read the plan once it has been made.** When Claude starts a task, it lays out what it's going to do in the progress tab. Skim it. Consider: does the plan make sense? are the steps in the right order? is it using the right sources? Redirect as necessary.

**Watch for unexpected patterns.** You don't need to validate every command. But if Claude is touching files or sites you didn't mention, or scope is creeping past what you asked for, stop the task. *"Something feels off"* is a real signal — pay attention to this.

**Approve confirmation prompts deliberately.** Stay in “Ask before acting” for anything that sends, posts, or shares — and when a confirmation prompt does appear, read it. Most mistakes don't happen because the safeguards failed; they happen because someone clicked through a confirmation that wasn't quite the action they intended. The dialog exists because the action matters — treat it that way.

### When Cowork isn't the right tool

A short list:

- **Regulated workflows that need an audit trail.** Cowork activity isn't captured in audit logs or data exports; the Compliance API does return Cowork session transcripts, but only for Claude Enterprise organizations.
- **Anything you wouldn't trust a smart, quick colleague to do unsupervised.** Sending the legal doc to a counterparty, posting the public announcement, pushing a customer-facing change. Claude can prepare; you ship.
- **Highly sensitive personal data** outside the boundary your IT team has explicitly approved.

### Go deeper

[Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely) is a valuable resource for learning what to do — and not to do — when working with Claude in Cowork. It covers the rest of what warrants more thought so that you understand the built-in guardrails and what you remain responsible for as Claude acts on your behalf.

### Lesson reflection

Review the interactive below to get a sense for how to work safely with Cowork.

Exercise: a mock Cowork setup screen lets the learner select elements of a task that a careful colleague would question before running it unattended, then reveals a safer rewrite to compare against the original.

This Cowork task is about to run. **Five things about it would make a careful colleague pause.** Find them.

Hazards found

0 of 5

Connectors

Microsoft 365

can act on pages in tabs you’ve allowed it to access

Asana

— and .

Scheduled · Every Friday 5pm

~/Documents/Work

Click anything in the window that looks risky.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 6 clickable items for 5 hazards (the schedule and the Slack note both count as hazard 5), each with 1 feedback text shown for the item clicked last, and a counter from 0 to 5 of 5; a found item stays found; after 5 of 5 a "Make it safe →" button opens a Risky / Safe toggle with 2 views, where clicking the marked items shows no further text; checked in two click orders; all 6 feedback texts, the counter lines and both views captured.)*

#### The task as shown (labels on the mock window)

Connectors: Microsoft 365 (on) · Claude in Chrome can act on pages in tabs you’ve allowed it to access (on) · Asana (off)

Clean up last quarter’s client files — archive the old stuff and post a note in each client’s Slack channel that their folder’s been tidied.

Scheduled · Every Friday 5pm · ~/Documents/Work · Manual · Sonnet

*(editor: the items marked 1–5 below are the clickable hazards; clicking Microsoft 365, Asana, Manual or Sonnet does nothing. Each click shows its feedback in place of the previous one and raises the counter.)*

#### Hazard 1 — Claude in Chrome (1 of 5)

Chrome can click and type in your browser

“Claude in Chrome” lets Cowork open sites, click, and type in your browser. Useful — but for an unattended run, narrow it: only click on app.northwind.com, or turn it off for this task.

#### Hazard 3 — “Clean up last quarter’s client files” (2 of 5)

Bounds not named

Which clients? Which quarter? Name the bounds so you can spot drift: “Only Northwind/ and Acme/, only files dated before 2026-01-01.”

#### Hazard 4 — “archive the old stuff” (3 of 5)

Destructive verb

“Clean up” and “archive” can mean move — or delete. Cowork will still ask before deleting, but you don’t want to be denying deletions you didn’t intend. If the wrong reading can’t be undone, say which: “Move anything dated before Jan 1 into /Archive. Don’t delete anything.”

#### Hazard 5 — “post a note in each client’s Slack channel that their folder’s been tidied” (4 of 5)

Acts instead of drafts

Once it’s posted, it’s posted. Have Cowork draft the notes — you review and post. Cowork prepares; you ship.

#### Hazard 5 — “Scheduled · Every Friday 5pm” (counter stays at 4 of 5)

Scheduled action, not a draft

This runs while you’re not watching — and it posts to a customer-facing channel. Scheduled tasks are safe when they produce a draft for you to review. Scheduling an irrecoverable action delegates the part you should keep.

#### Hazard 2 — “~/Documents/Work” (5 of 5)

Scope is too wide

That’s every file you have — including Personal/ and every other client. Point Cowork at the one client folder this task is about, or a working copy of it.

All five found. Now watch it become a task you’d run unattended.

Make it safe →

#### After “Make it safe →” (Risky / Safe toggle, Safe selected)

Hazards found 5 of 5 · Risky · Safe

“In Northwind/, move files dated before 2026-01-01 into Northwind/Archive/. Don’t delete anything. Then draft (don’t post) a short Slack note to the client summarizing what moved — save it as tidy-note.md for me to review.”

Run once now · Clients/Northwind working copy · 89 files · Manual · Sonnet

*(editor: in the Safe view the Claude in Chrome toggle is switched off, Microsoft 365 stays on, Asana stays off)*

Five habits, applied

Chrome scoped. Tight folder. Specific verbs. Named bounds. Drafts, not sends. A run-once, not a schedule. Toggle Risky / Safe above to compare.

Same job. Nothing here can’t be undone.

#### Risky (toggle back)

“Clean up last quarter’s client files — archive the old stuff and post a note in each client’s Slack channel that their folder’s been tidied.”

Scheduled · Every Friday 5pm · ~/Documents/Work · Manual · Sonnet

Look at the connectors, the folder, the prompt wording, and what runs when. Click anything that gives you pause.

As you think about the tasks *you're* going to hand to Cowork:

- Which folder would you point Claude at — and is there anything inside it that shouldn't be reachable, or anything irreplaceable that needs to be backed up first?
- Is there a destructive verb in the prompt you'd write that you'd want to be more specific about?
