# Surfaces each group gets

> Source: https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/surfaces-each-group-gets · 10 min

**By the end, you'll be able to:**

- Set the model defaults and the effort caps, organization-wide and per role
- Grant a surface to a group through its roles
- Decide which surfaces each group gets, and when to phase them in

This is the second of the five decisions, Access. You’ve created your groups. Now you grant them access to different Claude surfaces. A surface is a place your members use Claude, and your Claude Enterprise contract can include several (e.g., Claude chat, Claude Cowork, Claude Code, Claude for Microsoft 365).

Under most Claude Enterprise contracts, every surface the contract covers is available for your organization to switch on. Who can then use it depends on their role: members on the built-in roles get every surface that is on; a Custom-role member gets a surface only when their role includes it. The work is deciding who gets which, and when, so that a surface reaches a group when your rollout strategy calls for it, rather than switching everything on at once. Two mechanics come before that decision: how a grant reaches a group, and the models these surfaces run on.

### How access is granted

Two layers decide whether a group can use a surface, and both must allow it. When you turn on unified Claude, you'll also need to check which roles are selected in the list that opens.

- **The organization-wide toggle is the ceiling:** each surface has an on/off switch for the whole organization. Off means nobody has it, regardless of what their role allows. The unified Claude experience has its own switch, `Chat and Cowork unified`, separate from Cowork.
- **The role grant decides who has access under that ceiling:** once a surface is on organization-wide, you grant it to the roles attached to the groups that should have it. Attach the surface to a group’s role, and every Custom-role member of the group gets it (Lesson 5); leave it off the role, and that group doesn’t gain access to the surface.
- **Turning on unified Claude reaches your custom roles:** a list opens with every eligible custom role selected, even roles where you had turned it off. Clear any role that shouldn't have it, then confirm. Built-in roles and roles on `All capabilities` or `All generally available` can't be cleared, so move anyone who shouldn't have it, except Owners and Admins, to a custom role with it off first.

The interactive widget below shows the chain end to end: members land in a group, and the role applied to the group is what turns their access on.

Exercise: toggle a role on or off for a sample group of Custom-role members and watch their surface access change, showing that a group alone confers nothing until a role with surface permissions is applied to it.

#### Members

People join a group two ways: synced from your identity provider (SCIM), or added by an admin.

join

Group

### Platform

M

Maya

via SCIM sync

P

Priya

added by an admin

5 more, via SCIM sync

They can use

nothing yet

not applied yet

#### Role

Carries the permissions:
**Chat · Cowork · Claude Code**

**Platform’s seven members are all on the Custom role** , so without a role grant the group just holds people: none of them can use anything yet. Flip the role on.

*(interactive: all states captured from the page)*

#### After Apply to Platform

They can use

Chat

Cowork

Claude Code

applied to the group

The role is what gives the group its power. All seven members — Maya, Priya, everyone — can now use Chat, Cowork, and Claude Code. Nobody was set up individually.

Claude Code takes the same grant as any other surface: on for the organization, then attached to the roles of the groups that use it. Because it runs inside your engineering environment, it also carries a boundary configuration the other surfaces don’t have.

Those boundaries live in Claude Code’s managed settings, usually written by the platform or engineering lead who knows each team’s repositories, not by you. So when you grant Claude Code to a group, you decide which groups get it, and your platform lead configures which files, commands, and network destinations it can reach for each. Those managed settings can also pin Claude Code’s default model, though the models available to it stay governed on the Models page in your organization settings.

### Models: what a group’s conversations run on

Every new conversation starts on a default model, on every surface that supports it, and you control that default. Out of the box it adheres to Anthropic’s default, which updates as models are released and retired. Where your chosen model isn’t available in a product, that product falls back to the recommendation.

To set the default yourself, choose an organization default:

- It holds through model releases until you change it. An Owner, Primary Owner, or a custom role with the Identity & Access permission can set it.
- Members can still switch models in their own conversations. That choice carries to their next one until you change the organization default, which resets those selections.
- A custom role can carry its own default model, overriding the organization default for its members.
- Alongside a default model, for the organization or for a role, you can set a default effort level, and turning on “Always start with the default model and effort level” starts new conversations on those defaults. Custom roles with their own default model have a separate switch.

You can also limit which models members can reach and how much effort they can pick. Effort is how much work the model puts into a response; higher effort costs more tokens. Both limits work at two levels. Organization-wide, you turn each model on or off for everyone and set an effort cap on each model that applies to every member; no custom role can allow more than that model’s cap. Per role, you can narrow further: give a custom role a subset of models and its members see only those in the picker (Haiku models are always available and can’t be turned off), and cap the highest effort level they can pick on each model. Role-level limits apply only to Custom roles (Lesson 5). You can find resources on [choosing between models](https://academy.claude.com/tutorials/choosing-a-claude-model-for-work) and [model effort](https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat) on Claude Academy.

There are two main reasons to update the model default or restrict models for your organization:

- **Spend:** Models use tokens differently, so they cost different amounts to run. The most capable model is usually the most expensive place for routine work to happen. The help center’s article on [how usage and length limits work](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work) covers how those limits differ by plan and model. Because most members run the model they see when they start a new task, the default steers most of your spend, and a model restriction caps what a group can spend per interaction. Lesson 10 goes into more detail on both as spend levers.
- **Task fit:** Coding teams, for example, may get more out of the most capable model as their starting point, while a team doing routine drafting may not need that level of capability. The default is set by role, so each group starts on the model that fits its work, and a restriction keeps a costly model out of the picker for a group that won’t gain significant benefit from it.

### Pluto’s surfaces

Pluto gives Claude chat and Claude Cowork to every group, because its objective is broad daily use. Claude Code goes to Engineering and Platform, whose daily work is writing code. Payments-eng waits for Claude Code until Pluto’s visibility reporting is in place, which keeps Pluto’s constraint — no security escalation from Payments & Trust — intact. The remaining surfaces phase in group by group as the work calls for them.

The interactive widget below fills Pluto’s grid step by step (broad surfaces first, then the specialized ones) and stops at the one grant that can’t turn on yet, with the reason.

Walkthrough: a grid of groups and surfaces steps through a phased rollout, turning on broad surfaces first, then specialized ones, until one cell stays blocked. A toggle reveals that hold depends on a separate visibility decision, not an access rule.

**Step through Pluto’s plan** and watch which surfaces switch on for which groups.

| Group | Chat | Claude Cowork | Claude Code | Claude for Microsoft 365 |
| --- | --- | --- | --- | --- |
| Retail<br/>business unit | off | off | off | off |
| B2B<br/>business unit | off | off | off | off |
| Payments & Trust<br/>regulated business unit | off | off | off | off |
| Platform<br/>business unit | off | off | off | off |
| Ops<br/>business unit | off | off | off | off |
| Engineering<br/>cross-unit group | off | off | off | off |
| payments-eng<br/>Engineering carve-out | off | off | off | off |

Everything starts off.

Back

Next

*(interactive: all states captured from the page)*

#### Pluto’s plan — legend

On · Off · Blocked — hover for why

#### Pluto’s plan — step 1 (Next)

Broad surfaces first: Chat and Claude Cowork, every group.

| Group | Chat | Claude Cowork | Claude Code | Claude for Microsoft 365 |
| --- | --- | --- | --- | --- |
| Retail | on | on | off | off |
| B2B | on | on | off | off |
| Payments & Trust | on | on | off | off |
| Platform | on | on | off | off |
| Ops | on | on | off | off |
| Engineering | on | on | off | off |
| payments-eng | on | on | off | off |

#### Pluto’s plan — step 2

Specialized surfaces only where the work calls for them.

| Group | Chat | Claude Cowork | Claude Code | Claude for Microsoft 365 |
| --- | --- | --- | --- | --- |
| Retail | on | on | off | on |
| B2B | on | on | off | on |
| Payments & Trust | on | on | off | off |
| Platform | on | on | on | off |
| Ops | on | on | off | off |
| Engineering | on | on | on | off |
| payments-eng | on | on | off | off |

#### Pluto’s plan — step 3 (Next is disabled after this step)

One won’t turn on. Hover the lock to see why.

payments-eng · Claude Code: blocked (lock). On hover: Not an Access setting. Pluto wants regulated code sessions recorded first — a Visibility decision made in Lesson 11.

Switch: Visibility reporting in place (Lesson 11)

#### Pluto’s plan — step 3, switch turned on

Now it turns on — the block lived in a different decision.

payments-eng · Claude Code: on

### 1 · Your decision

Which surfaces does each group get, and when do you phase them in?

### 2 · The choices you can make

This decision is a judgment call rather than a mechanical rule. There are two main considerations:

- **Whether the surface changes the group’s daily work:** grant on what the group needs and will use, not on what your contract happens to cover.
- **Whether your rollout objective calls for holding a surface back:** piloting Claude with one team before giving members access, or waiting on a review before a group gets a surface.

| **The choice** | **When you’d choose it** | **What it means and the impact it has** |
| --- | --- | --- |
| **Broad first, specialized where needed** | Your rollout objective doesn’t call for holding a surface back, and only some groups’ daily work calls for the specialized surfaces. | Grant every group the general-purpose surfaces, which are where most members get their first value; holding specialized ones back keeps you from configuring boundaries for groups that would never use them. |
| **Pilot, then widen** | Your rollout objective calls for testing Claude with one team before giving members access. | Grant the surfaces to the pilot group alone and widen from there. What you learn from the pilot shapes the broad rollout; the other groups wait until your objective says widen. |
| **Phased in behind a review** | A constraint (the second half of your rollout objective) means a group must wait for a surface until a review clears. | The grant simply phases in after the review clears; the group gets the surface then — the constraint stays intact while the group waits. |

### 3 · If you change this later

Granting a surface later is cheap: it’s a role setting you can add any time. The expensive direction is taking one away: a group that has built its workflows on a surface loses a tool it relies on, mid-work, and revoking it is a change you’ll have to manage with those members.

### Set up resources

When you’ve made the call, you’ll grant each surface through your organization’s roles. For any group getting Claude Code, loop in your platform lead at the same time, so the boundary configuration is ready when access is.

- **[Set up role-based permissions on Enterprise plans](https://support.claude.com/en/articles/13930458-set-up-role-based-permissions-on-enterprise-plans)** : granting a surface to a group through its role.
- **[Manage model access for your organization](https://support.claude.com/en/articles/15694740-manage-model-access-for-your-organization)** : organization-wide model access and effort caps, the per-role version of each, and which products those settings cover.
- **[Set a default model for your organization](https://support.claude.com/en/articles/15330088-set-a-default-model-for-your-organization)** : the organization default model and default effort level, per-role default models, and how the same default can resolve to different models by surface.
- **[Choosing between models](https://academy.claude.com/tutorials/choosing-a-claude-model-for-work)** : guidance on model selection, from Claude Academy.
- **[Model effort](https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat)** : guidance on effort levels, from Claude Academy.
- **[How usage and length limits work](https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work)** : how limits differ by plan and model.
- **[Claude Code managed settings](https://code.claude.com/docs/en/managed-settings)** : the boundary configuration your platform lead owns.

### Lesson activity

For each of your groups, mark the surfaces it gets on day one and the ones you’ll phase in later, and why. List separately every group getting Claude Code: that grant travels with a boundary-configuration task for your platform lead.

**What to bring your platform lead and budget owner:** for your platform lead, the list of groups getting Claude Code and what each group’s code touches; for the budget owner, a heads-up if you’re setting per-role default models, since that’s where the spend settings (Lesson 10) begin.

→ Record this in the work-along companion, section Lesson 6.

### Downloads

- Work-along companion (Word)The editable Word version of the rollout plan you fill in lesson by lesson.[Download](https://academy.claude.com/assets/v1/work-along-companion-bk4suxux.docx)
- Work-along companion (PDF)The same rollout plan as a fillable PDF.[Download](https://academy.claude.com/assets/v1/work-along-companion-c5lkvz0n.pdf)
