# When a new product arrives

> Source: https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/when-a-new-product-arrives · 7 min

**By the end, you'll be able to:**

- Explain which parts of your configuration carry over to a new product automatically
- Walk the three questions you re-run for the arrival of any new Claude surface
- Answer the three questions on a surface you don’t use yet

New products arrive regularly, and you may find yourself facing these decisions once again. This lesson walks through the process for a new arrival: what carries over on its own, and the three questions you re-run per product.

### What carries over

Most of your structure carries over unchanged, because it reflects your objectives, not the state of the products. That covers:

- Your organization boundary (Lesson 4)
- Your groups and roles (Lesson 5)
- Your governance posture (Lesson 8)
- Your caps (Lesson 9)
- Your visibility pieces (Lesson 11)

Re-check those settings against anything new about the surface: the carry-over is the typical outcome, not a guarantee.

The edge case is a genuinely new kind of product, one that works somewhere your controls do not currently look; it can add a question of its own, the way agent surfaces added task-scoping to spend guidance. The three questions below cover everything else.

### The three questions

- **Who gets it?** This is the Lesson 6 decision, replayed: consider which groups’ daily work calls for it, and in what phase.
- **What does it carry?** Does it bring settings or connectors of its own, so those earlier lessons re-run for it, or will it require more specific grants?
- **Does it move risk?** Does it give Claude a new kind of reach: into a new class of data, or with a new degree of autonomy, or in front of new people? If it does, the risk owner should be consulted.

### Pluto’s latest arrival: Claude Tag

Pluto is considering a rollout of Claude Tag, a way for teams to work with Claude inside Slack, available on the Team and Enterprise plans.

- **Setup and use** : a Primary Owner or Owner sets it up, adds it to a first set of channels, and connects it to the tools, data, and codebases they choose; members can then add Claude to other channels and tag Claude there to delegate tasks while they focus on other work, and Claude builds context from the channels it’s in.
- **In a channel** : Claude Tag works under its own identity rather than as the person who tagged it, with the access attached to that channel’s scope, so everyone in the channel gets the same capability; a member can also let it use their own connectors for their own tasks, and the results post where the whole channel can see them.
- **In direct messages and the assistant panel** : Claude carries the member’s own account capabilities, and the usage counts against the member’s own seat and its limits rather than the Claude Tag balance; group DMs, and by default one-to-one DMs from members without a Claude account (other than Slack guests), for a limited time per member, bill to the organization like a channel.

Pluto is four months into its Claude Enterprise rollout and ran Claude Tag through the three questions:

| **Question** | **What Pluto decided** | **How it relates to Pluto’s objectives** |
| --- | --- | --- |
| **Who gets it?** | By default anyone in the Slack workspace can use Claude Tag, even without a Claude account, so Pluto turned on the role restriction to grant it by role, like any other surface (Lesson 6; every built-in role includes it, so only a custom role without it keeps a member group out), and switched Claude on only in the channels of the units whose work already runs in Slack threads | The surface goes where the groups’ daily work already happens, rather than to every channel |
| **What does it carry?** | Configured fresh for the channels that got it, because it is channel-scoped and little carries over from the per-member setup (your organization’s model access still applies); channel usage is billed to the organization rather than to individual seats, with its own limits and no upper bound until one is set, so the spend owner set those alongside the existing caps | Channel-scoped access is new, so the earlier per-member grants can’t cover it; organization-level billing keeps it on the spend owner’s review rather than under member caps |
| **Does it move risk?** | Yes: Claude carries the channel’s access no matter who is talking to it, so Pluto kept the default that blocks Claude in channels with a guest present, which also keeps it out of channels shared with other companies through Slack Connect, and kept Claude Tag off for Payments & Trust, its regulated group, the same tighter posture it holds elsewhere; the risk owner signed the choice | Guest and Slack Connect channels put people outside the organization in front of Claude’s channel-scoped access — the kind of new reach that goes to the risk owner |

The interactive widget below runs Claude Tag through the three questions at Pluto and shows which of Pluto’s existing decisions reopen while the rest carry over.

Exercise: toggling three answers about a new product surface's access, settings, and risk updates which of five existing deployment decisions reopen versus carry over, with a live summary count.

Claude Tag arrives at Pluto: Claude inside Slack, scoped to a channel rather than a member. **Change any of the three answers** and watch which of the five decisions reopen.

The three questions

The role decision, once you turn on role restriction

Some groups first

Every group

Settings that mostly start fresh rather than carrying over from the per-member setup: only your organization’s model access and, once access is restricted to roles, the “Claude Tag in Slack” role capability carry over

Yes, its own

No, on/off only

New reach: new data, new autonomy, new people

Yes, for a group

No

Pluto’s five decisions

1

Structure & Identity

Carries over

Claude Tag lives inside the organization and groups already defined; nothing here reopens for a new surface.

2

Access

Reopens

A role grant, group by group: the units already working in Slack threads first, the rest phased. The group whose risk moved gets its connector answers rechecked for this surface.

3

Governance

Reopens

Payments & Trust stays off Claude Tag entirely — the same tighter posture it holds elsewhere — and Pluto kept the default that blocks Claude in channels with a guest present or shared with another company (the “How should Claude work in channels with guests” setting, default “Restrict”); the risk owner signed the choice.

4

Spend

Reopens

Most channel-scoped settings don’t carry over from the per-member setup; Claude Tag carries its own limits, with no cap on the invoice until a limit is set, so the spend owner set those.

5

Visibility

Carries over

Its events flow to the destinations already configured. Confirm this new surface is inside their scope, once.

Claude Tag at Pluto: **3** reopen, 2 carry over. One admin session, not a rebuild.

Carries-over is the common case, not a promise: a genuinely new kind of surface can still add a question of its own.

*(interactive: all states captured from the page)*

#### Access, when Who gets it = Every group

Reopens

A role grant to every group’s role. The group whose risk moved gets its connector answers rechecked for this surface.

*(editor: the second sentence shows only while New reach = Yes, for a group; the same holds for the matching sentence with Some groups first)*

#### Governance, when New reach = No

Carries over

No group’s risk moved, so how freely members build and share stays as set.

#### Spend, when Settings of its own = No, on/off only

Carries over

It rides existing caps and defaults; nothing new to configure for spend.

#### Visibility, when Settings = No, on/off only and New reach = No

Carries over

Its events flow to the destinations already configured.

#### Summary line for each combination of answers

| Who gets it | Settings of its own | New reach | Summary |
| --- | --- | --- | --- |
| Some groups first | Yes, its own | Yes, for a group | Claude Tag at Pluto: 3 reopen, 2 carry over. One admin session, not a rebuild. |
| Some groups first | Yes, its own | No | With those answers: 2 reopen, 3 carry over. |
| Some groups first | No, on/off only | Yes, for a group | With those answers: 2 reopen, 3 carry over. |
| Some groups first | No, on/off only | No | With those answers: 1 reopens, 4 carry over. |
| Every group | Yes, its own | Yes, for a group | With those answers: 3 reopen, 2 carry over. |
| Every group | Yes, its own | No | With those answers: 2 reopen, 3 carry over. |
| Every group | No, on/off only | Yes, for a group | With those answers: 2 reopen, 3 carry over. |
| Every group | No, on/off only | No | With those answers: 1 reopens, 4 carry over. |

### Set up resources

To learn more about Claude Tag and where to go when a new surface rolls out, you can start with the resources below.

- **[What is Claude Tag?](https://support.claude.com/en/articles/15594475-what-is-claude-tag)** : what the surface does and the admin controls it ships with.
- **[Work with Claude Tag](https://claude.com/docs/claude-tag/overview)** : the product overview in the docs: what the surface does, how admin-governed access works, and the entry point to the rest of the Claude Tag documentation.
- **[Set up Claude Tag](https://claude.com/docs/claude-tag/admins/setup-overview)** : the admin setup overview and the entry point to the full Claude Tag admin set: per-channel access, restrictions, spend limits, and migration.
- **[Manage model access for your organization](https://support.claude.com/en/articles/15694740-manage-model-access-for-your-organization)** : the organization-wide and per-role model settings. Claude Tag channels follow the organization-wide settings, not any member’s own model access.
- **[Capabilities (Team and Enterprise plans)](https://support.claude.com/en/collections/9811414-capabilities)** : the collection where a new product’s article lands when it arrives.

### Lesson activity

Pick one Claude surface your organization does not use today, and run the three questions in your companion. If your organization already uses every surface, review the interactive above for what the next one will ask of you.

→ Record this in the work-along companion, section Lesson 14.

### Downloads

- Work-along companion (Word)The editable Word version of the rollout plan you fill in lesson by lesson.[Download](https://academy.claude.com/assets/v1/work-along-companion-bk4suxux.docx)
- Work-along companion (PDF)The same rollout plan as a fillable PDF.[Download](https://academy.claude.com/assets/v1/work-along-companion-c5lkvz0n.pdf)
