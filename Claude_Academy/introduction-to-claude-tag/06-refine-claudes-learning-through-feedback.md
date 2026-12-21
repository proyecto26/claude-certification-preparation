# Refine Claude's work through memory and instructions

> Source: https://academy.claude.com/courses/introduction-to-claude-tag/refine-claudes-learning-through-feedback · 10 min

**By the end, you'll be able to:**

- Save corrections so Claude learns what matters to your team
- Choose between memory and instructions by how firmly a rule should hold
- Check and correct a channel's notes over time

### How Claude learns, and how to give feedback

When you correct Claude or tell it how your team works, you usually want that to apply next time too, not only in the thread you are in. Claude Tag has two places for things that should last:

- **Memory:** notes Claude writes down about the channel and your work. You can also add to them by telling Claude in a message.
- **Channel instructions:** rules a person types into the channel's settings page. Claude follows them in every thread.

|  | Memory | Channel instructions |
| --- | --- | --- |
| **What it is** | Notes Claude keeps about the channel | Rules a person writes for the channel |
| **How you change it** | Tell Claude in a message | Edit the channel’s settings page (Configure, under any Claude reply) |
| **Use it for** | Things Claude picks up as it works: corrections, preferences, who owns what | Rules for every thread: the channel’s purpose, tone, when to reply, what never to do |

If a note and an instruction disagree, Claude follows the instruction.

*For a deeper dive on what Claude learns, see [what Claude remembers](https://claude.com/docs/claude-tag/users/memory).*

#### Memory

Memory is Claude's notes about your channel. When you tell Claude something that should apply next time too, like a correction, a preference, or who owns what, it saves a note. It also saves notes on its own as it works. In later threads, Claude reads these notes before it answers. Anyone in the channel can ask Claude to add, change, or delete a note. Each note is scoped either to one channel or to the whole workspace:

- **To add a note:** `@Claude remember for this channel: …`
- **Channel notes** apply in that channel only. Claude keeps a separate set of notes for each channel. In your DM, Claude also keeps notes, and those stay with that DM and are not used in any channel.
- **Workspace notes** apply in every channel. Claude saves one only from a public channel, and only for things everyone should know, like a company-wide naming rule. See [what Claude remembers](https://claude.com/docs/claude-tag/users/memory).

Diagram: a DM, a private channel and a public channel each have their own memory notes, which Claude uses only there. From a public channel Claude can also add workspace notes, which it can use in both channels but not in the DM.

Used only in this DM

Used only in this channel

Used only in this channel. Claude can add workspace notes from here.

available in

saves to

available in

Workspace notes

Used only in this DM

Used only in this channel

Used only in this channel. Claude can add workspace notes from here.

available in

saves to

available in

Workspace notes

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: a static diagram with no controls = 1 state, captured.)*

#### Text alternative on the page

A DM's notes are used only in that DM, and a private channel's only in that channel. A public channel keeps its notes for that channel, and Claude can also add workspace notes from it. Workspace notes are available in the public channel and in the private channel. Nothing connects the DM and workspace notes.

#### Labels as drawn

DM · Notes · Used only in this DM

Private channel · Notes · Used only in this channel

Public channel · Notes · Used only in this channel. Claude can add workspace notes from here.

<!-- diagram from page (memory notes, as drawn) -->
```mermaid
flowchart LR
    DM["DM<br/>Notes<br/>Used only in this DM"]
    PRIV["Private channel<br/>Notes<br/>Used only in this channel"]
    PUB["Public channel<br/>Notes<br/>Used only in this channel. Claude can add workspace notes from here."]
    WS["Workspace notes"]
    PUB -->|saves to| WS
    WS -->|available in| PUB
    WS -->|available in| PRIV
```

#### How to keep memory useful over time

Claude keeps adding notes as it works, so notes can go out of date as your organization changes. At any time, you can ask Claude to show, correct, or update them:

- To [see what it has picked up](https://claude.com/docs/claude-tag/users/memory#check-and-correct-what-claude-tag-remembers): `@Claude what do you remember about this channel?`
- If something is wrong, correct it: `@Claude remember for this channel: [corrected version]`
- If something is stale, remove it: `@Claude that’s outdated, forget the entry about [topic].`

Owners of your Claude organization can also [view, edit, and delete](https://claude.com/docs/claude-tag/users/memory#check-and-correct-what-claude-tag-remembers) a channel's notes and the workspace notes in Claude Tag's admin settings on claude.ai.

Film: in a public channel, a correction given in a thread fixes that thread, and asking Claude to remember it for the channel saves it to channel notes, which Claude reuses in a later thread.

#analytics

Public channel

S

P

D

S

**Sam** @Claude how many active customers did we have last week?

**Claude** 412 active customers, counting any account with a login last week.

P

**Priya** Active means at least one paid seat used that week, not a login. That makes it 287.

**Claude** Corrected: 287 active customers.

A correction in the thread fixes this thread

P

**Priya** @Claude remember for this channel: an active customer has used at least one paid seat that week.

**Claude** Saved to this channel’s notes.

Channel notes · #analytics

- Active customer: at least one paid seat used that week.

Saved for the channel, for everyone here

Two weeks later · #analytics, a new thread

D

**Dana** @Claude active customers this month, by region?

**Claude** Using the definition saved for #analytics (at least one paid seat used): 301 this month.

EMEA 118 · AMER 142 · APAC 41

Reused here: channel notes carry to every later thread

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: a self-playing film with no tabs = 1 film of 3 scenes, all captured with its text alternative; Replay only restarts the film.)*

#### Film: text alternative on the page

In #analytics, a public channel, Sam asks Claude for last week's active customers and Claude answers 412, counting logins. Priya corrects the definition in the thread and Claude revises to 287: a correction in the thread fixes that thread. Priya then asks Claude to remember the definition for the channel, and Claude saves it to the channel’s notes, where anyone in the channel can read and update them. Two weeks later, in a new thread in #analytics, Dana asks for active customers by region and Claude reuses the saved definition: the channel’s notes carry to every later thread in the channel.

#### Scene 1

*(Sam's question and Claude's answer "412 active customers" appear; then Priya's correction and Claude's "Corrected: 287 active customers.", then the note "A correction in the thread fixes this thread")*

#### Scene 2

*(Priya's @Claude remember message and Claude's "Saved to this channel’s notes." appear; the card "Channel notes · #analytics" fills in with the saved line, then the note "Saved for the channel, for everyone here")*

#### Scene 3

*(the divider "Two weeks later · #analytics, a new thread" and Dana's question appear; Claude answers with the saved definition and the regional split, then the note "Reused here: channel notes carry to every later thread"; a Replay button restarts the film)*

#### Channel instructions

Channel instructions are rules someone on your team types into the channel's settings page, for example: "This channel handles billing questions. Keep replies short. Never contact customers directly." Claude reads them at the start of every thread. They are guidance Claude follows closely, not a hard lock: for anything that must never happen, use a setting or an access control rather than a sentence.

- **Good uses:** the channel's purpose, what to reply to without being tagged, tone and length, which sources to answer from, where to file things.
- **Where to edit them:** click [Configure](https://claude.com/docs/claude-tag/users/good-habits#configure-claude-for-a-channel) under any Claude reply. Usually anyone in the channel with a Claude account at your organization can edit them; an admin can [lock the page](https://academy.claude.com/tutorials/claude-tag-admin-guide#configure-page). If it is locked, ask whoever manages Claude Tag for your channel.
- **Also on that page:** the [**How Claude participates**](https://claude.com/docs/claude-tag/users/when-claude-responds#turn-automatic-replies-on-or-off) setting, which controls whether Claude replies without being tagged ([lesson 7](https://academy.claude.com/courses/introduction-to-claude-tag/proactivity-let-claude-reply-without-being-tagged)), and the list of connected tools, which only admins and [channel managers](https://academy.claude.com/tutorials/claude-tag-admin-guide#who-can-do-what) can change.
- Changes apply to new threads, so test in a fresh one.
- **For more:** see [how to set channel instructions](https://claude.com/docs/claude-tag/users/good-habits#configure-claude-for-a-channel).

You will see the whole page, with what sits beside the instructions, in [lesson 10](https://academy.claude.com/courses/introduction-to-claude-tag/expand-what-claude-owns).

Example channel instructions for a bug triaging channel:

```
This channel triages customer bug reports for the billing service.
When a new message contains an error ID, start a thread:
- look the error up in the monitoring tool
- link the dashboard
- propose an owner
Otherwise stay quiet unless tagged.
Keep replies under six lines; link to logs rather than pasting them.
File confirmed bugs in the tracker with the label from-chat.
Investigation is read-only; never touch production.
```

**Memory can hold a rule too; it just [holds it more loosely](https://claude.com/docs/claude-tag/users/memory#make-an-instruction-stick) than instructions do.** Some feedback, like formatting and voice rules, can live in either place. To try a rule out quickly, tell Claude "remember for this channel: keep replies under six lines" in the channel: it saves it to memory and follows it.

#### To recap

**Memory** holds what Claude learns as it goes and the rules you are trying out. **Channel instructions** hold the rules that have proven themselves and must apply in every thread. When a rule you tried in memory has settled, move it to the channel's instructions. If you don't have edit access to the instructions, ask whoever manages Claude Tag for the channel to promote it.

Check your own setup

Asking `@Claude what do you remember here?` in the channel shows the memory. Opening the channel's settings shows whether you can edit the instructions.

### Improving Claude's results

Now that you know how memory and instructions work, when Claude's results are not what you expected you can usually spot the cause, and each cause has a fix:

| If you notice | Likely cause | What to do |
| --- | --- | --- |
| Replies feel thin or generic | Claude lacks access to the tools your work lives in | Ask whoever manages Claude Tag for the channel to [connect them to this channel](https://academy.claude.com/tutorials/claude-tag-admin-guide#access-editor). Your own connectors can cover your requests, where it’s available to your organization. |
| Claude answers things it should leave alone | Claude lacks clarity on its job or role in this channel | Give Claude a job in [channel instructions](https://claude.com/docs/claude-tag/users/good-habits#configure-claude-for-a-channel) |
| The same correction keeps coming up | It was said once in a thread, without saying it was for the channel going forward | Say “[remember for this channel](https://claude.com/docs/claude-tag/users/memory)” |
| Claude doesn’t respond in this channel | It is not turned on for this channel | Ask whoever manages Claude Tag to turn it on here ([when Claude responds](https://claude.com/docs/claude-tag/users/when-claude-responds)) |

### Practice

Simulation: after Claude writes a call brief in a mock Slack channel, tell it what to do differently, then see the next morning what it saved to the channel's notes and what applied once. You can add the saved reply style to channel instructions.

Practice tailoring Claude’s response to a request by responding in the thread, and see how Claude uses memory to apply the improvements next time.

#call-prep

Today

M

**Marcus** 1:10 PM

@Claude prep me for the Acme renewal call at 2

**Claude** 1:11 PM

Here’s your prep for the Acme renewal call at 2:00.

Account.

People.

Usage.

History.

…5 more lines · talking points, history, open items (the blocker is last)

Channel notes

- Nothing saved yet

What Claude saved for #call-prep. To see it in Slack, ask “what do you remember here?” To remove one, say “forget …”.

Pick something to tell Claude

- @Claude shorter, please
- @Claude remember for responses in this channel, keep replies in a casual tone, under six lines, as bullets with the blocker in bold
- @Claude when you prep a brief here, also check #legal-review for open redlines
- @Claude no need to reply when someone just says thanks in here

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 4 messages to pick, each usable once and in any order = 4 + 12 + 24 + 24 = 64 sequences, all 64 stepped through. Each pick always gets the same reply and the same channel note whatever was picked before (4 replies and 3 notes, all captured; notes are listed in a fixed order). With no note removed, "Next morning" depends only on which picks were made = 15 sets, all 15 captured: 4 versions of the brief, 2 replies to "thanks!", 4 captions and the closing note. "Add it to channel instructions" is offered in the 8 sets that include the reply style and always adds the same panel, captured. "Tell Claude something else" returns to the thread with the unused picks; Start over resets. Checked again live on 2026-12-11 for the remove button of each saved note: "Next morning" also depends on which notes were removed and on whether the reply style was added to channel instructions first. Every set of picks × every set of its notes removed × with and without adding to channel instructions, removing in the Today thread and on the next morning = 155 scripted runs, all 155 stepped through; in 18 of them the style note was removed before the next morning, so nothing could be added. They show 20 different next mornings, all 20 captured: 15 are described under the picks (11 without and 4 with the Channel instructions panel), 5 are new and listed under "Next morning after a note was removed". Script, run list and results: fix19/tag/drv.js, runs.json and results.json in the session scratchpad.)*

#### Claude's first brief, in full

@Claude prep me for the Acme renewal call at 2

Here’s your prep for the Acme renewal call at 2:00.

Account. Acme Logistics, customer since 2023, $84k ARR, renewal closes Sep 30. They expanded from 40 to 65 seats in March.

People. Rosa Ortiz (RevOps) is the champion; a new CFO, Martin Hale, joined in July and has not met us.

Usage. Up 22% quarter over quarter, strongest in the routing module. Two support escalations in August, both resolved within SLA.

History. In June they floated a 2-year term for a discount; we sent pricing on the 18th and have not heard back.

*(each pick posts your message in the thread and Claude's reply; the label "Pick something to tell Claude" becomes "Tell Claude something else", a "Start over" button appears, and "Next morning" becomes clickable)*

#### Pick: "@Claude shorter, please"

Claude: Here’s the short version.

Acme renewal call at 2:00. $84k ARR, closes Sep 30.

Champion: Rosa Ortiz (RevOps). New CFO, Martin Hale, joined in July.

Usage up 22% QoQ. Two support escalations, both resolved.

Ask: confirm the 2-year term they floated in June.

Open: legal redlines on the MSA. Priya owns.

*(Channel notes: still "Nothing saved yet")*

#### Pick: "@Claude remember for responses in this channel, keep replies in a casual tone, under six lines, as bullets with the blocker in bold"

Claude: Saved to this channel’s notes. I’ll keep replies here casual, under six lines, as bullets with the blocker in bold. Here’s the brief again:

Acme renewal call at 2, quick version:

Blocker: MSA redlines still with legal (Priya’s on it)

$84k ARR, closes Sep 30 · Rosa is your champion, new CFO hasn’t met us

Usage up 22% this quarter; both August escalations sorted

Worth confirming the 2-year term they floated in June

Channel notes: Replies: casual, under six lines, bullets, blocker in bold

#### Pick: "@Claude when you prep a brief here, also check #legal-review for open redlines"

Claude: Will do. When I prep a brief here, I’ll check #legal-review for open redlines. Saved to this channel’s notes.

Channel notes: Briefs: check #legal-review for open redlines

#### Pick: "@Claude no need to reply when someone just says thanks in here"

Claude: Understood. I won’t reply to thank-you messages in #call-prep. Saved to this channel’s notes.

Channel notes: Don’t reply to thank-you messages

#### Next morning (the same for every pick; Claude's reply depends on what was saved)

Dana 9:02 AM: @Claude brief for the Northwind check-in at 11?

Dana 9:05 AM: thanks!

#### Next morning, nothing saved (only "shorter, please" picked)

Claude 9:03 AM: Here’s your prep for the Northwind check-in at 11:00.

Account. Northwind Foods, $31k ARR, renewal in November. Sponsor changed in August when their previous IT lead left.

People. Marco Peña (IT) is the day-to-day contact; procurement is new to us.

Usage. Flat quarter over quarter; one open feature request for SSO groups.

…4 more lines, same shape as yesterday (the blocker is last)

Claude 9:05 AM: You’re welcome! Want me to set a reminder to follow up before the check-in?

“Shorter, please” fixed yesterday’s brief only. Today’s is long again because Claude wasn’t asked to keep doing it.

#### Next morning, reply style saved

Claude 9:03 AM: Northwind check-in at 11, quick version:

Blocker: their security review still isn’t signed, and they can’t countersign the renewal until it is

Northwind Foods, $31k ARR, renews in November · Marco Peña (IT) is your contact

Usage flat; one open ask for SSO groups

Worth agreeing on a sign-off date today

Casual and under six lines. Claude followed what it saved to memory yesterday.

The team wants this style in every thread.

Add it to channel instructions

#### Next morning, #legal-review rule saved

Checked #legal-review first: one open redline on the data residency clause.

*(this line is added to the top of the long brief; with the reply style also saved, the quick version instead gets the line below as its second line, in place of "Usage flat; one open ask for SSO groups")*

Checked #legal-review: one open redline (data residency)

Claude checked #legal-review because you told it where to look.

#### Next morning, thank-you rule saved

Claude saw this and didn’t reply.

Claude didn’t reply to Dana’s thanks. You can tell Claude when to stay quiet, not only what to write.

#### Next morning: what each of the 15 sets of picks shows

*(editor: the picks are numbered 1 "shorter, please", 2 reply style, 3 #legal-review, 4 thank-you; the wording of every part is given in full above)*

| Picks made | Claude's 9:03 brief | Reply to "thanks!" | Captions under the thread |
| --- | --- | --- | --- |
| 1 | long | You’re welcome! | “Shorter, please” |
| 2 | quick version | You’re welcome! | Casual and under six lines |
| 3 | long, with the #legal-review line first | You’re welcome! | Claude checked #legal-review |
| 4 | long | Claude saw this and didn’t reply. | Claude didn’t reply to Dana’s thanks |
| 1 + 2 | quick version | You’re welcome! | Casual and under six lines |
| 1 + 3 | long, with the #legal-review line first | You’re welcome! | “Shorter, please” · Claude checked #legal-review |
| 1 + 4 | long | Claude saw this and didn’t reply. | “Shorter, please” · Claude didn’t reply to Dana’s thanks |
| 2 + 3 | quick version, with the #legal-review line second | You’re welcome! | Casual and under six lines · Claude checked #legal-review |
| 2 + 4 | quick version | Claude saw this and didn’t reply. | Casual and under six lines · Claude didn’t reply to Dana’s thanks |
| 3 + 4 | long, with the #legal-review line first | Claude saw this and didn’t reply. | Claude checked #legal-review · Claude didn’t reply to Dana’s thanks |
| 1 + 2 + 3 | quick version, with the #legal-review line second | You’re welcome! | Casual and under six lines · Claude checked #legal-review |
| 1 + 2 + 4 | quick version | Claude saw this and didn’t reply. | Casual and under six lines · Claude didn’t reply to Dana’s thanks |
| 1 + 3 + 4 | long, with the #legal-review line first | Claude saw this and didn’t reply. | “Shorter, please” · Claude checked #legal-review · Claude didn’t reply to Dana’s thanks |
| 2 + 3 + 4 | quick version, with the #legal-review line second | Claude saw this and didn’t reply. | Casual and under six lines · Claude checked #legal-review · Claude didn’t reply to Dana’s thanks |
| 1 + 2 + 3 + 4 | quick version, with the #legal-review line second | Claude saw this and didn’t reply. | Casual and under six lines · Claude checked #legal-review · Claude didn’t reply to Dana’s thanks |

#### Closing note (shown once at least one rule was saved)

To change how Claude works, tell it. Say it as a standing rule, or “remember for this channel”, when you want it to keep doing something. When a rule must apply in every thread, add it to the channel instructions.

#### After "Add it to channel instructions"

Channel instructions

Keep replies casual, under six lines, as bullets with the blocker in bold.

Claude reads channel instructions in every new thread, and they outrank memory. The memory note stays until someone asks Claude to forget it.

#### Removing a saved note

*(editor: every note listed under "Channel notes" has its own remove button, an × with the accessible names below. It works in the Today thread and on the next morning. The note leaves the list, and "Nothing saved yet" returns when none is left. The thread keeps your message and Claude's reply, and that message stays used: it cannot be picked again until Start over.)*

Forget: Replies: casual, under six lines, bullets, blocker in bold

Forget: Briefs: check #legal-review for open redlines

Forget: Don’t reply to thank-you messages

#### Next morning after a note was removed

*(editor: a removed note stops applying, whether it was removed in the Today thread or on the next morning itself; no new wording appears, the parts are the ones given in full above)*

| Note removed | What changes on the next morning |
| --- | --- |
| Reply style, not added to channel instructions | The 9:03 brief is the long one again. The caption “Casual and under six lines” and the offer “Add it to channel instructions” are gone. If “shorter, please” was picked, its caption “Shorter, please” now shows. |
| Reply style, after “Add it to channel instructions” | The 9:03 brief stays the quick version and the Channel instructions panel stays. The caption “Casual and under six lines” is gone and the caption “Shorter, please” does not show. |
| #legal-review rule | The “Checked #legal-review” line is gone from the brief; the quick version gets “Usage flat; one open ask for SSO groups” back. The caption “Claude checked #legal-review” is gone. |
| Thank-you rule | Claude answers “thanks!” with “You’re welcome!” again. The caption “Claude didn’t reply to Dana’s thanks” is gone. |
| The last note left, with nothing added to channel instructions | The closing note is gone as well. |

*(editor: with the style note removed before the next morning, “Add it to channel instructions” is not offered. Otherwise the next morning is the row of the 15-set table for the picks whose notes are still listed, pick 1 included if it was made. The five results that the 15-set table does not have are listed here.)*

| Notes still listed | Reply style added to channel instructions before its note was removed | Claude's 9:03 brief | Reply to "thanks!" | Captions under the thread | Closing note |
| --- | --- | --- | --- | --- | --- |
| none, and “shorter, please” was not picked | no | long | You’re welcome! | none | no |
| none | yes | quick version | You’re welcome! | none | yes |
| Briefs: check #legal-review for open redlines | yes | quick version, with the #legal-review line second | You’re welcome! | Claude checked #legal-review | yes |
| Don’t reply to thank-you messages | yes | quick version | Claude saw this and didn’t reply. | Claude didn’t reply to Dana’s thanks | yes |
| both of these | yes | quick version, with the #legal-review line second | Claude saw this and didn’t reply. | Claude checked #legal-review · Claude didn’t reply to Dana’s thanks | yes |

*(editor: the four rows with "yes" are the same with or without “shorter, please”; in all four the Channel instructions panel stays and “Add it to channel instructions” is not offered again.)*

### Try it

#### Save a pattern and see how it shapes Claude's work

In your workspace · 5 minutes

1. Ask `@Claude what do you remember about this channel?` to see what it has already learned.
2. Pick one task your team does regularly. Work with Claude on it and notice where its approach doesn't match how your team actually thinks.
3. Name the principle it missed: "We always check what we shipped before recommending something new." "We prioritize by impact to retention, not just effort."
4. Save it to memory: `@Claude remember for this channel: [pattern]`.
5. Give Claude similar work again in a new thread. If the change doesn't land right, update the memory or try a different way of stating it.

**Done when:** you've added something to memory and watched how Claude's next answers shift.

### Before you move on

**Key takeaway:** say it in the channel; promote what must hold every time into instructions.

**After practicing:** You will have saved one correction to the channel's notes and seen it show up in Claude's next answer, and you will know whether you can edit this channel's instructions.
