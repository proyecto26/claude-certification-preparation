# Claude in a public channel

> Source: https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-public-channel · 15 min

**By the end, you'll be able to:**

- Describe how colleagues build on work in a public channel
- Explain how what Claude learns in a public channel is shared with everyone in it
- Have Claude use one connected tool and check the result

If you want Claude to use your team's tools, on work others can see, correct, and continue, ask Claude in a public channel. What Claude learns there helps everyone in the channel, so when more than one place would do, choose this one.

### What you can do in a public channel

In a public channel, Claude has access to your team's tools and can be shaped by anyone there, through that channel's instructions and corrections.

A few key things change from a DM:

Reference list: what changes when Claude works in a public channel rather than a DM, in three groups: how colleagues work with it together, which team tools and personal connectors it can use, and what it keeps in channel notes and workspace notes.

#### Collaboration: who is in the work

- In a public channel, **colleagues can work together with Claude** . Tag Claude into an ongoing discussion and steer it together, or pick up where someone left off.
- In the same channel, **several people can work with Claude in parallel** . Each new thread is its own piece of work, so many can run at once.
- And **Claude does not have to wait for an @-mention** . With [untagged replies](https://claude.com/docs/claude-tag/users/when-claude-responds) on, Claude can be assigned a job in the channel and contribute on its own (lesson 7).

#### Tool connections: what Claude can reach

- In channels, **Claude can reach your team’s tools** . On top of the channel’s history and discussions, Claude can read and work in the [tools connected to the channel](https://claude.com/docs/claude-tag/concepts/glossary#connection), so a task can finish in the thread where it was asked.
- **Claude can also use your own connectors, for your requests** . When a request you make needs a connector from your own Claude account, Claude asks for permission to use your tools, then uses them under your name, only for your request. You can also have Claude show you each response before it posts to the channel.

#### Memory: how Claude learns and improves

- In channels, **your team’s standards become Claude’s standards** . Claude keeps memory notes for each channel, called channel notes. Decisions and corrections Claude saves go there and improve Claude’s judgment in that channel’s later work.
- **What every channel should know goes in workspace notes** . From a public channel, Claude can also save a [workspace note](https://claude.com/docs/claude-tag/users/memory), such as an organization-wide naming rule. Claude can use workspace notes in every channel of the workspace, so Claude is designed to save there only what no channel would mind everyone in the workspace reading.

In the illustration below, pick a team to watch one piece of work run in its channel: the request, the tools Claude reaches, the artifacts it posts back, and the team steering it.

Film: pick a sales, marketing, or finance team and watch Claude take a request in that team's public channel, use the connected tools, post results, and take corrections and follow-up requests from colleagues, showing how a team steers shared work.

An account team gets ready for a renewal call.

#acme-renewal

Public channel · CRM and warehouse connected

A

P

T

A

**Alex** Renewal call with Acme is Thursday. Maria says their usage dipped.

P

**Priya** QBR notes are in the thread above.

The team is already discussing it here

P

**Priya** @Claude prep us for Thursday: Acme’s account state and open items from the CRM, what changed since the QBR, and three questions we should ask.

One message hands Claude the whole job

**Claude** On it.

- Read this channel’s Acme threads
- Pull the record and open items **CRM**
- Chart usage by team, last quarter **Warehouse**
- Post the brief here

It reads the channel and works in the team’s tools

**Claude** Brief posted. Renewal in 71 days; usage is down over three weeks, all in their data team; two open items. Three questions at the end.

- **Acme renewal call brief** Document · in this thread
- **Usage by team, last quarter** PNG

Back come a brief and a chart, not just a reply

A

**Alex** Add that Jae replaced Maria as our champion, and keep this current until Thursday.

A colleague steers it; no new tag needed

**Claude** Added. I’ll update the brief as this thread changes.

T

**Tomás** @Claude remember for this channel: every call brief ends with three questions to ask.

The team’s standard, saved to [the channel’s notes](https://claude.com/docs/claude-tag/users/memory) for every brief here

**Claude** Saved to this channel’s notes.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: a self-playing film with 3 tabs (Sales, Marketing, Finance) = 3 films of 5 + 6 + 6 scenes, all 17 scenes and the 3 text alternatives captured; Replay only restarts the film.)*

#### Sales (the tab selected on load): text alternative on the page

In #acme-renewal, a public channel with the CRM and the data warehouse connected, Alex says the renewal call is Thursday and usage has dipped; Priya notes the QBR thread above. Priya tags Claude: prep us for Thursday with the account state and open items from the CRM, what changed since the QBR, and three questions to ask. Claude posts its plan and works through it: reads the channel's Acme threads, pulls the record and open items from the CRM, charts usage by team from the warehouse, posts the brief. It posts a call brief as a document in the thread with a usage chart. Alex, without tagging, asks it to add the new champion and keep the brief current; Claude does. Tomás tells Claude to remember that every call brief ends with three questions; Claude saves it to the channel’s notes.

#### Sales: Scene 1

*(Alex's and Priya's messages appear, then the note "The team is already discussing it here")*

#### Sales: Scene 2

*(Priya's @Claude request appears, then the note "One message hands Claude the whole job")*

#### Sales: Scene 3

*(Claude: "On it." with its plan; the items tick off one by one while the note "It reads the channel and works in the team’s tools" shows)*

- Read this channel’s Acme threads
- Pull the record and open items · CRM
- Chart usage by team, last quarter · Warehouse
- Post the brief here

<!-- diagram from film scene 3 (Sales: Claude's plan) -->
```mermaid
flowchart TB
    A["Read this channel’s Acme threads"] ~~~ B["Pull the record and open items · CRM"]
    B ~~~ C["Chart usage by team, last quarter · Warehouse"] ~~~ D["Post the brief here"]
```

#### Sales: Scene 4

*(Claude's "Brief posted." reply with the document "Acme renewal call brief" and the chart "Usage by team, last quarter" (PNG), bars labeled:)*

Data · Ops · Finance

*(then the note "Back come a brief and a chart, not just a reply")*

#### Sales: Scene 5

*(Alex's reply and Claude's "Added." appear with the note "A colleague steers it; no new tag needed"; then Tomás's @Claude remember message and Claude's "Saved to this channel’s notes.", then the note "The team’s standard, saved to the channel’s notes for every brief here"; a Replay button restarts the film)*

#### Marketing tab

A marketing team plans the campaign for a feature launch.

#fall-campaign · Public channel · Warehouse and CRM connected

*(text alternative on the page)* In #fall-campaign, a public channel with the data warehouse and the CRM connected, Priya says the scheduling feature ships mid-October and the brief is due this week; Sam says product's decisions are in #product-launches and the tone rules in #positioning. Maya tags Claude: draft the campaign brief from this thread, using what product decided in #product-launches and the tone rules in #positioning, with beta adoption by segment. Claude reads the thread, searches the two public channels, queries adoption from the warehouse, and posts the brief as a page it keeps current, with an adoption chart. Priya, without tagging, corrects the audience; Claude updates the page. Meanwhile in a new thread Sam asks Claude to pull the mid-market beta accounts from the CRM into a send list; Claude attaches a CSV.

#### Marketing: Scene 1

Priya: Scheduling ships mid-October. We need the campaign brief this week.

Sam: Product’s calls are in #product-launches; the tone rules PMM agreed are in #positioning.

The decisions are spread across channels

#### Marketing: Scene 2

Maya: @Claude draft the campaign brief from this thread. Use what product decided in #product-launches and the tone rules in #positioning, and include beta adoption by segment.

The discussion becomes the request

#### Marketing: Scene 3

Claude: On it.

- Read this thread
- Search · #product-launches · #positioning
- Beta adoption by segment · Warehouse
- Post the brief as a page

<!-- diagram from film scene 3 (Marketing: Claude's plan) -->
```mermaid
flowchart TB
    A["Read this thread"] ~~~ B["Search · #35;product-launches · #35;positioning"]
    B ~~~ C["Beta adoption by segment · Warehouse"] ~~~ D["Post the brief as a page"]
```

Searches public channels, queries the warehouse

*(the items tick off one by one)*

#### Marketing: Scene 4

Claude: Brief is up: audience, message, channels, timeline. Adoption is strongest in mid-market. I’ll keep the page current; post corrections in this thread.

Fall campaign brief · Page · kept current *(chart bars: SMB · Mid-market · Enterprise)*

A page the whole channel can open, kept current

#### Marketing: Scene 5

Priya: Audience is workspace admins, not end users.

Corrections go in the thread

Claude: Updated the audience and the message sections.

#### Marketing: Scene 6

Meanwhile · a new thread in #fall-campaign

Sam: @Claude pull the mid-market accounts on the beta from the CRM into a send list.

A second job runs in parallel

Claude: 142 accounts, attached.

midmarket-beta-accounts.csv · CSV · from the CRM

#### Finance tab

Finance gets a spend question before budget review.

#finance · Public channel · Warehouse connected

*(text alternative on the page)* In #finance, a public channel with the data warehouse connected, Marcus says budget review is Thursday and he needs August; Jordan says the August invoice is in and compute is well above July. Marcus tags Claude: why did cloud spend jump last month, post a chart and the two biggest drivers. Claude compares July and August in the billing export and posts a chart with the two drivers. Jordan, without tagging, says the retention change was planned and asks for the trend without it; Claude updates the chart. Marcus asks Claude to turn this into a one-page note for Thursday and to post the chart on the first Monday of each month; Claude attaches the note and confirms the routine.

#### Finance: Scene 1

Marcus: Budget review is Thursday. I need August before then.

Jordan: August invoice is in. Compute is well above July.

A question is forming before Thursday’s review

#### Finance: Scene 2

Marcus: @Claude why did cloud spend jump last month? Post a chart and the two biggest drivers.

Ask for the answer and the form you want

#### Finance: Scene 3

Claude: On it.

- Compare July and August in the billing export · Warehouse
- Post the chart here

<!-- diagram from film scene 3 (Finance: Claude's plan) -->
```mermaid
flowchart TB
    A["Compare July and August in the billing export · Warehouse"] ~~~ B["Post the chart here"]
```

Claude runs the query itself

*(the items tick off one by one)*

#### Finance: Scene 4

Claude: August is up 18% on July. Two drivers: data-pipeline compute and a storage retention change.

Cloud spend by month · PNG *(chart bars: Jul · Aug)*

A chart in the thread, not a paragraph

#### Finance: Scene 5

Jordan: The retention change was planned. Show the trend without it.

Claude: Without it: up 13%, all pipeline compute. Chart updated above.

A colleague refines it, still no tag

#### Finance: Scene 6

Marcus: @Claude turn this into a one-page note for Thursday, and post this chart here on the first Monday of each month.

The thread becomes a note, and a routine (lesson 8)

Claude: Note attached. Scheduled: the spend chart, first Monday of each month, in this channel.

August cloud spend note · Document · in this thread

Monthly spend chart · Routine · first Monday

### What Claude can use in a public channel

On top of what it can do anywhere ([lesson 1](https://academy.claude.com/courses/introduction-to-claude-tag/tag-claude-and-see-what-happens)), Claude can see this channel's full history, including messages from before Claude was added, and use any tools connected to this channel. [Whoever sets Claude Tag up](https://academy.claude.com/tutorials/claude-tag-admin-guide) decides which tools each channel is connected to, and those tools work the same for everyone who asks there. By default you do not need a Claude account to tag Claude in a channel; the work is covered by the organization.

#### What connections add

A channel can be connected to tools your team already uses, like GitHub, Google Drive, your CRM, or the team calendar; [whoever manages Claude Tag for the channel](https://academy.claude.com/tutorials/claude-tag-admin-guide) sets these up. These are called [connections](https://claude.com/docs/claude-tag/concepts/glossary#connection). With them, Claude can move straight from the discussion to the work. With the right tools connected in a channel, Claude can:

- **Sales:** pull the account from the CRM before a call
- **Data:** run the warehouse query that answers the question in the thread
- **Support:** draft the reply on a support ticket
- **Engineering:** open the pull request for the fix the team just agreed on

In these tools Claude acts as itself, under its own account, with the access the channel was given. The result lands in the thread as specified in your request, or in whatever form fits: Claude can do the work in your tools, or build a page with a link the team can revisit and Claude can continue to edit. The [use-case library](https://claude.com/docs/claude-tag/users/use-cases) shows work like this for each role and tool.

#### Your own connectors, for your requests

Claude can also use the [personal connectors](https://claude.ai/customize/connectors/yours) you have set up in your own Claude account, like your calendar, inbox, or issue tracker, when a request you make in the channel needs them, where it's available to your organization. Ask `@Claude add Thursday's launch review to my calendar` in the team channel, and it can do that for you.

In those tools Claude works under your name, the same as in a DM. Claude shows you a prompt that only you can see before it uses your personal connectors in a channel:

- **Allow:** Claude posts its responses directly. It first checks each response and holds any that look sensitive for you to review. The check can miss things.
- **Allow with review:** Claude shows you every response to approve before it posts.
- **Don't allow:** Claude does not use your connectors for this request.

On the Enterprise plan, an Owner of your Claude organization can remove one of the two Allow choices. What Claude posts back is visible to everyone in the channel, like any other reply.

Film: in a public channel, the user asks Claude to book a meeting and privately lets it use their calendar connector, then everyone sees a line saying whose connectors are in use, and Claude's reply. Personal connectors serve only their owner's requests.

#event-prep

Priya’s screen

P

M

L

P

**Priya** @Claude find 20 minutes tomorrow with Marcus and Lydia for the walkthrough prep and send the invite.

👀 1

Priya’s calendar is one of her own connectors, not a team connection

**Claude** @Priya Can Claude use your connectors to work on that request?

- Claude uses them as you, including making changes
- Claude only acts on messages you post in this thread
- Allow uses auto mode: Claude checks with you before posting anything that looks sensitive. Choose Allow with review to approve every message.

Allow

Allow with review

Don’t allow

Only Priya sees this, and she decides

**Using @Priya’s connectors.** Connectors will only be used for their owner’s requests.

After she allows it, everyone sees this line

**Claude** Booked **Walkthrough prep** for tomorrow, 10:30–10:50, with Marcus and Lydia. The invite went out from your calendar. Tell me if you want a different time.

Claude books it as Priya. Everyone sees the reply.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: a self-playing film with no tabs = 1 film of 5 scenes, all captured with its text alternative; the Allow / Allow with review / Don’t allow buttons are drawn, not clickable, and Replay only restarts the film.)*

#### Film: text alternative on the page

Priya's screen in #event-prep. She asks Claude to find 20 minutes tomorrow with Marcus and Lydia for the walkthrough prep and send the invite; her calendar is a connector on her own Claude account, not a team connection. Claude reacts with eyes. In the thread, a card marked "Only visible to you" that only Priya sees: "Can Claude use your connectors to work on that request? Claude uses them as you, including making changes. Claude only acts on messages you post in this thread. Allow uses auto mode: Claude checks with you before posting anything that looks sensitive. Choose Allow with review to approve every message," with three buttons: Allow, Allow with review, Don't allow. Priya presses Allow. Then one line everyone in the channel sees: "Using @Priya's connectors. Connectors will only be used for their owner's requests." Then Claude's reply, visible to everyone: the prep is booked for tomorrow 10:30 to 10:50 and the invite went out from Priya's calendar.

#### Scene 1

*(Priya's @Claude request appears, then the note "Priya’s calendar is one of her own connectors, not a team connection")*

#### Scene 2

*(Claude reacts with 👀 1; the reaction's label reads:)* Claude reacted with eyes: it has started

#### Scene 3

*(the permission card appears in the thread, headed:)*

Only visible to you

*(then the note "Only Priya sees this, and she decides"; Priya presses Allow)*

#### Scene 4

*(the line "Using @Priya’s connectors." appears with the note "After she allows it, everyone sees this line")*

#### Scene 5

*(Claude's "Booked Walkthrough prep" reply appears, then the note "Claude books it as Priya. Everyone sees the reply."; a Replay button restarts the film)*

### Protecting your privacy and data

#### Whose access Claude is using

In a channel, Claude works with one of two kinds of access. In the team's connections it has [its own account](https://claude.com/docs/claude-tag/concepts/agent-identity) and acts as itself, so the team can see who did what. In your connectors it acts under your name, and only for you.

- **In a team connection, Claude can do only what Claude's own account in that tool allows:** your admin sets up that account, and anything Claude does there appears under Claude's account, not your name.
- **Anyone in the channel can use a team connection with the level of access Claude's account is set to:** for example, if that account can make changes in your issue tracker, anyone here can ask Claude to update a ticket; if it can only read, Claude can look tickets up but not change them. [How channel access works](https://claude.com/docs/claude-tag/concepts/agent-identity#agent-access) has more.
- **Your personal connectors serve only your requests:** Claude acts under your name in those tools, including making changes, and no one else in the thread can direct that work.
- **You can stop a task that is using your connectors:** select **Stop** under Claude's message saying it is going to use your connectors.
- **No reach into anyone else's private channels or DMs:** Claude cannot read them from here.

Check your own setup

Ask in the channel: `@Claude what can you access from here?` lists the tools connected to this channel.

Everyone in the channel sees the work, so restricted information belongs in a private channel ([lesson 4](https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-private-channel)) and work only you should see in a DM ([lesson 2](https://academy.claude.com/courses/introduction-to-claude-tag/claude-in-a-dm)).

### Try it

#### Have Claude fetch one real record

In your workspace, in the channel where your work happens · 10 minutes

1. Ask `@Claude what can you access from this channel?`
2. Pick one tool or data source from its list. If a tool you need is missing, ask whoever manages Claude Tag for the channel to connect it.
3. Have Claude fetch one real item from it. Change the underlined parts to match your channel, then copy it in:
Exercise: the learner builds a message asking Claude to pull one real record from a tool connected to the channel and link each item to its source. It teaches asking for links so the result can be checked.

@Claude using the connected CRM, pull the open opportunities and next steps for Acme Logistics. Link each item to where it lives so I can check it.

Tool in this channel

- the connected CRM
- the connected ticketing tool
- the connected data warehouse
- the connected project tracker
- the connected drive

What to pull

- the open opportunities and next steps for
- the last five activities logged on

Underlined parts are yours to change.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 2 dropdowns, Tool in this channel (5) and What to pull, whose options depend on the tool (2 + 2 + 2 + 2 + 1) = 9 messages, plus 1 free-text field whose typed text cannot be captured (its placeholder changes with the choice). All 9 messages captured in full, including the words some choices add after the editable field. Copy message changes no text.)*

#### What each tool offers to pull (the second dropdown changes with the first)

*(the field after it is editable; its placeholder is shown in braces)*

- the connected CRM: the open opportunities and next steps for {Acme Logistics} · the last five activities logged on {Acme Logistics}
- the connected ticketing tool: the open tickets for {Northwind} · tickets open longer than {48 hours}
- the connected data warehouse: yesterday’s {signups by plan} · the current record for {Northwind}
- the connected project tracker: the open issues in {Q4 launch} · the issues that changed status this week in {Q4 launch}
- the connected drive: the dates, owners and numbers stated in {Q4 launch plan}

#### The whole message for each of the 9 choices (tool · what to pull)

- the connected CRM · the open opportunities and next steps for: @Claude using the connected CRM, pull the open opportunities and next steps for {Acme Logistics}. Link each item to where it lives so I can check it.
- the connected CRM · the last five activities logged on: @Claude using the connected CRM, pull the last five activities logged on {Acme Logistics}, and who logged them. Link each item to where it lives so I can check it.
- the connected ticketing tool · the open tickets for: @Claude using the connected ticketing tool, pull the open tickets for {Northwind}, with status, age and assignee. Link each item to where it lives so I can check it.
- the connected ticketing tool · tickets open longer than: @Claude using the connected ticketing tool, pull tickets open longer than {48 hours}, and who owns each. Link each item to where it lives so I can check it.
- the connected data warehouse · yesterday’s: @Claude using the connected data warehouse, pull yesterday’s {signups by plan}, and show the query you ran. Link each item to where it lives so I can check it.
- the connected data warehouse · the current record for: @Claude using the connected data warehouse, pull the current record for {Northwind} from the accounts table. Link each item to where it lives so I can check it.
- the connected project tracker · the open issues in: @Claude using the connected project tracker, pull the open issues in {Q4 launch}, with owner and due date. Link each item to where it lives so I can check it.
- the connected project tracker · the issues that changed status this week in: @Claude using the connected project tracker, pull the issues that changed status this week in {Q4 launch}. Link each item to where it lives so I can check it.
- the connected drive · the dates, owners and numbers stated in: @Claude using the connected drive, pull the dates, owners and numbers stated in {Q4 launch plan}. Link each item to where it lives so I can check it.

4. Open that item at its source and compare: is Claude's version current, is anything missing that you can see there, and did it say where each figure came from? If something is off, say so in the thread and watch it correct itself.
5. If a colleague is around, you can also ask them to reply in the thread with one correction and watch Claude take it; that is the part a DM cannot do.

**Done when:** you've compared what Claude retrieved against the source, and told it about anything that didn't match.

The **Configure** link under any Claude reply [opens a page that lists this channel's connections](https://claude.com/docs/claude-tag/users/good-habits#configure-claude-for-a-channel) too.

### Before you move on

**Key takeaway:** in a channel the work is the team's: others steer it, the team's tools are in reach, and what Claude learns helps everyone in the channel.

**After practicing:** You will have had Claude fetch one real record from a connected tool and checked it against the source, and you will know what this channel can access.
