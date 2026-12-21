# Pick the right place for the work

> Source: https://academy.claude.com/courses/introduction-to-claude-tag/pick-the-right-place-for-the-work · 10 min

**By the end, you'll be able to:**

- Decide where a piece of work goes
- Explain why public channels are the default place to work with Claude
- Place four requests where they belong

### Deciding where to ask

Because Claude sits in your workspace like any teammate, you can decide where to ask it the same way you would decide where to ask a person. If you would DM a teammate about it, DM Claude. If it is for a specific group, ask in that group's private channel. If anyone on the team could use it, ask in the public channel where that work happens.

Where you ask also changes who benefits. In a public channel, your colleagues can read Claude's answer, and a correction Claude saves improves its later replies for the whole channel. In a DM, only you see the answer and only you get the benefit of the correction.

### When more than one place fits, use the public channel

A public channel gives you a few things a DM cannot:

- **Other people can build on the work:** a colleague who sees the thread can add context you did not have, correct a detail, or carry the task on while you are away. Claude reads every one of those replies.
- **What Claude learns helps the whole channel:** a correction Claude saves in a public channel goes to the channel's notes, which Claude draws on for everyone there.
- **Setup is done once and serves everyone:** the tools connected to a channel, its instructions and its routines work for everyone in it. Each addition makes the next request shorter and the result better.

A DM and a private channel are right for work that is only yours or only a group's. Used for everything else, they keep work private that did not need to be.

### Decide where one piece of work goes

Start from who the work is for. Hover over a destination to see the path to it.

Diagram: a decision tree for where to start work with Claude. Questions about who the work is for, the team's tools, and keeping it to specific people lead to a DM, a recommended public channel, or a private channel.

Where to start a piece of work

Work you want Claude to do

#### Is this work only for you?

Yes: does it need the team’s tools? No: does it need to be kept to specific people?

#### Does it need the team’s tools?

No: a DM. Yes: does it need to be kept to specific people?

DM

Not posted to any channel

Your own tools, always

What Claude learns is used only in this DM

#### Does it need to be kept to specific people?

No: a public channel, recommended. Yes, a group: a private channel.

Public channel

Recommended

Everyone in the channel can see and continue it

The team’s tools, plus your personal connectors where available

What Claude learns helps everyone in the channel

Private channel

or a channel with only you and Claude

Only channel members see it

This channel’s tools, plus your personal connectors where available

What Claude learns is used only in this channel

Yes

No

No

Yes

No

Yes, a group

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 3 destination boxes (DM, Public channel, Private channel), one highlighted at a time or none = 4 states; the 3 path lines are all captured, and with none highlighted the diagram is as first shown.)*

#### Text alternative on the page

Where to start a piece of work: a decision tree from the work you want Claude to do, through whether it is only for you, whether it needs the team’s tools and whether it must be kept to specific people, to a DM, a public channel or a private channel

#### Hover: DM

Path: only for you, no need for the team’s tools, DM.

#### Hover: Public channel

Path: not only for you, no need to keep it to specific people, public channel.

#### Hover: Private channel

Path: kept to a specific group, private channel. Reached either way: not only for you, or only for you and needing the team’s tools.

<!-- diagram from page (decision tree, as drawn) -->
```mermaid
flowchart TB
    W["Work you want Claude to do"] --> Q1["Is this work only for you?"]
    Q1 -->|Yes| Q2["Does it need the team’s tools?"]
    Q1 -->|No| Q3["Does it need to be kept to specific people?"]
    Q2 -->|Yes| Q3
    Q2 -->|No| DM["DM<br/>Not posted to any channel<br/>Your own tools, always<br/>What Claude learns is used only in this DM"]
    Q3 -->|No| PUB["Public channel · Recommended<br/>Everyone in the channel can see and continue it<br/>The team’s tools, plus your personal connectors where available<br/>What Claude learns helps everyone in the channel"]
    Q3 -->|Yes, a group| PRIV["Private channel · or a channel with only you and Claude<br/>Only channel members see it<br/>This channel’s tools, plus your personal connectors where available<br/>What Claude learns is used only in this channel"]
```

#### To recap

- In any of the spaces (channels or DMs), Claude can do the basics from [lesson 1](https://academy.claude.com/courses/introduction-to-claude-tag/tag-claude-and-see-what-happens).
- What differs by place is who else is in the work, which tools Claude can use, and where it keeps what it learns.
- [Lesson 6](https://academy.claude.com/courses/introduction-to-claude-tag/refine-claudes-learning-through-feedback) covers that last part: memory, channel instructions, and how to shape both.
- To check what applies where you are, ask Claude: `what can you access from here?`

### Try it

Exercise: place four sample requests for Claude in a direct message, a private channel, or a public channel, and see what happens to each answer. It teaches choosing where to ask based on who the work is for.

Below are four requests for Claude. Post each one where you would ask a teammate, and see what happens next.

Y

@Claude Which accounts renew in October, and who owns each one?

Post it in

- DM with Claude
- people-ops
- #sales-team
- #analytics

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 4 cards × 4 places = 16 results, all 16 captured (each is different); "Try another place" lets a card be placed again and "Next card" moves on. One closing line appears once all four cards have been placed, whatever the places: captured.)*

#### Cards 2 to 4 (the requests)

Card 2: @Claude Help me prep for my 1:1 tomorrow: what’s on my calendar, my open threads, and what I said I’d finish.

Card 3: @Claude Draft the pay adjustment letter for J. Rivera, using the salary band we set last week.

Card 4: @Claude Summarize what changed in the Q3 pricing proposal this week, and what’s still open.

*(after a place is picked, the label "Post it in" becomes "Posted in", and buttons "Next card" and "Try another place" appear)*

#### Card 1 → DM with Claude

Works, but there’s a better place

The answer isn’t posted where the team can see it, so nobody can correct it.

What happens next

It stays with you; nobody else can correct it or build on it.

Marcus never gets to add Northwind.

#### Card 1 → #people-ops

Wrong place

Nothing here is private, and the people who own renewals can’t see it.

What happens next

Only this group can see it.

Only people-ops members can see it.

#### Card 1 → #sales-team

Right place

The people who own renewals are here to check the list.

What happens next

Colleagues can correct it or build on it.

Marcus: “Add Northwind, it moved to Oct 28.”

What Claude learns here carries to later threads in this channel.

Later, in a new thread here, Claude knows Northwind moved.

#### Card 1 → #analytics

Works, but there’s a better place

The people who own renewals are in #sales-team.

What happens next

Colleagues can correct it or build on it.

Dana: “Renewal dates live in #sales-team. Ask there?”

#### Card 2 → DM with Claude

Right place

It’s about your own work, so keep it out of channels.

What happens next

It stays with you; nobody else can correct it or build on it.

It isn’t posted to any channel.

#### Card 2 → #people-ops

Wrong place

It’s about your own work, and a private channel is shared with a group.

What happens next

Everyone in the channel reads it.

people-ops members can read your 1:1 prep.

#### Card 2 → #sales-team

Wrong place

It’s about your own work, and the whole channel can read it.

What happens next

Everyone in the channel reads it.

Everyone in #sales-team can read your 1:1 prep.

#### Card 2 → #analytics

Wrong place

It’s about your own work, and the whole channel can read it.

What happens next

Everyone in the channel reads it.

Everyone in #analytics can read your 1:1 prep.

#### Card 3 → DM with Claude

Works, but there’s a better place

It stays private, but the people who set the band can’t check the letter.

What happens next

It stays with you; nobody else can correct it or build on it.

Ana isn’t here to say the band changed on Friday.

#### Card 3 → #people-ops

Right place

It’s private, and the people who set the band are here.

What happens next

Only this group can see it.

Only people-ops members can see it.

Colleagues can correct it or build on it.

Ana: “Use the revised band, we changed it Friday.”

#### Card 3 → #sales-team

Wrong place

One person’s pay is private, and the whole channel can read it.

What happens next

Everyone in the channel reads it.

Everyone in #sales-team can read one person’s pay.

#### Card 3 → #analytics

Wrong place

One person’s pay is private, and the whole channel can read it.

What happens next

Everyone in the channel reads it.

Everyone in #analytics can read one person’s pay.

#### Card 4 → DM with Claude

Works, but there’s a better place

It isn’t posted where the team can see it, so nobody can correct it and the team can’t use it.

What happens next

It stays with you; nobody else can correct it or build on it.

Priya never sees it, so the discount stays wrong.

#### Card 4 → #people-ops

Wrong place

The people working on the proposal aren’t in this channel, and the team that needs the summary can’t see it.

What happens next

Only this group can see it.

Only people-ops members can see it.

#### Card 4 → #sales-team

Right place

The people who wrote the proposal are here to correct it, and the whole team can use it.

What happens next

Colleagues can correct it or build on it.

Priya: “The partner discount is decided, not open.”

What Claude learns here carries to later threads in this channel.

Next week, in a new thread here, Claude knows the discount is decided.

#### Card 4 → #analytics

Works, but there’s a better place

The people who wrote the proposal are in #sales-team.

What happens next

Colleagues can correct it or build on it.

Dana: “Useful, but pricing lives in #sales-team.”

#### Once all four cards have been placed

Ask where you would ask a teammate. When more than one place works, choose the public channel. More people can correct the work, and what Claude learns there helps everyone in the channel.

### Before you move on

**Key takeaway:** ask Claude where you would ask a teammate; when more than one place fits, choose the public channel.

**After practicing:** You will have placed four requests where they belong and seen what happens next in each place.
