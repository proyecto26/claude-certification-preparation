# One organization or many

> Source: https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/one-organization-or-many · 7 min

**By the end, you'll be able to:**

- Explain what a Claude organization is and what lives inside its boundary
- Decide how many organizations your company runs
- Weigh what it would cost to split or merge organizations once members are working
- Explain how members arrive in the organization you land on, through just-in-time provisioning or directory sync

This is the first of the five decisions, Structure & Identity. You’ve confirmed your prerequisites. Now you are ready to make that decision, the one every other decision sits inside: how many Claude organizations you run. First you’ll pin down what an organization is in Claude Enterprise, then you’ll actually make the call, then you’ll set up provisioning, which is how members actually arrive in the organization you land on.

### What an organization is

In Claude Enterprise, an organization is the boundary around your members, groups, settings, and data, and each contract with Anthropic creates at least one. Organizations don’t share content: projects, conversations, artifacts, and custom skills made in one aren’t reachable from another, and organization settings in one don’t apply in another. Organizations can share sign-in, though: several can link under one parent organization and share its identity provider, domain verification, single sign-on, and provisioning, while billing and usage tracking stay with each organization. See [the parent organization note](https://support.claude.com/en/articles/10276682-important-considerations-before-enabling-single-sign-on-sso-and-jit-scim-provisioning) for more.

From here on, “organization” refers to that boundary in Claude. The company you work for is “your company.”

### Pluto’s topology

Pluto has five business units but one Anthropic contract, one identity provider, and no need to keep any unit, even the regulated Payments & Trust, from the others’ data, so it runs one organization. Payments & Trust needs tighter controls than the rest, and Pluto meets that with groups and permissions inside the one organization rather than splitting it into an organization of its own.

The interactive widget below lets you set the three inputs to your company’s answers and shows how changing any one of them moves the recommendation between one organization and several.

Exercise: the learner names company parts that hit three organization-split triggers—separate contract, non-federating identity provider, or required data wall—while a tally and copyable summary update, teaching that only these triggers justify multiple organizations.

One organization is the default. **Name any part of your company that hits a trigger** — each one becomes its own organization.

a separate legal agreement, not a cost center

a separate tenant that won’t federate

a regulator or contract demands a wall, not tighter settings

Primary organization

Your organization

everything that doesn’t need its own wall

1

Copy for your companion

*(interactive: all states captured from the page)*

#### Trigger labels and tally (initial state, as rendered)

- Must sign its own contract with Anthropic (input placeholder: Parts that sign their own contract)
- Identity provider can’t join your main sign-in (input placeholder: Parts on a separate identity provider)
- Must be provably walled off from the rest (input placeholder: Parts that must be provably isolated)

1 organization

#### After naming parts (free-text input; example names typed: Subsidiary A under the contract and isolation triggers, Unit B under identity provider, Unit C under isolation)

*(editor: each named part appears as a removable chip (×) under its trigger, and as a card beside the primary organization)*

Separate organization

Subsidiary A

own contract and regulatory wall

Separate organization

Unit B

separate identity provider

Separate organization

Unit C

regulatory wall

4 organizations

*(editor: with only Subsidiary A under the contract trigger, its card reads "own contract" and the tally reads "2 organizations")*

#### Copy for your companion — after the click

*(editor: inventory. copy buttons on this page: 1; outcomes per click: 2, the clipboard write succeeds or it fails; captured: 2 of 2 on the live page, success by a normal click and failure by making `navigator.clipboard.writeText` reject. The button is enabled from the start.)*

Clipboard write succeeds: the button label changes, for about 1.8 seconds, to:

Copied

*(editor: clipboard write fails, or the browser has no clipboard: no message appears and the button keeps its label "Copy for your companion"; a read-only text box labelled "Your answer, ready to copy" opens under the widget, holding the same text that would have been copied, focused and selected. The text box stays open after a later successful copy.)*

#### Copy for your companion — copied text (example above)

```text
How many organizations: 4
Where the wall goes: Subsidiary A (own contract); Unit B (separate identity provider); Unit C (regulatory wall)
Own contract: Subsidiary A
Separate identity provider: Unit B
Regulatory wall: Unit C
```

#### Copy for your companion — copied text (no part named)

```text
How many organizations: 1
Where the wall goes: nowhere — no part hits a trigger
Own contract: none
Separate identity provider: none
Regulatory wall: none
```

### 1 · Your decision

How many Claude organizations does your company run: one, or more than one?

### 2 · The choices you can make

| **The choice** | **When you’d choose it** | **What it means and the impact it has** |
| --- | --- | --- |
| **One Claude Enterprise organization** | If none of the three situations below is true of your company. | Your controls live in one place, your groups do the internal separation, and every later decision gets made once instead of once per organization.<br/>Separate spend caps, connector settings, or a stricter posture for one unit are group-and-role work inside the one organization — not reasons to split. |
| **Several organizations, split along contract lines** | Business units need separate contracts with Anthropic, not just separate cost centers on one bill. | Run one organization per separate contract, and treat each as its own rollout: the five decisions repeat per organization. |
| **Several organizations, split along identity lines** | You run distinct identity providers (e.g., one unit on Okta and another on Microsoft Entra ID) that can’t be joined into one shared sign-in. | Same as above: one organization per identity boundary, each configured on its own. |
| **Several organizations, split along a data-isolation line** | One part of the company must be walled off from another’s data, by regulation or contract. | Same as above, with the boundary drawn where the isolation requirement is, once your compliance owner confirms an organization boundary satisfies it. |

### 3 · If you change this later

Merging or splitting two organizations requires a full rebuild. Because nothing crosses the organization boundary, splitting one organization into two means standing up a second organization, sorting out domain verification across both, and re-provisioning the members who move. Merging two organizations into one runs into the same wall from the other side. Both are disruptive for the people affected, so weigh this before you commit to the change.

Adding a separate second organization later is cheaper than pulling apart one organization you consolidated too much.

### Set up resources

With your organization boundary set, you determine the preferred way to provision members at your organization. Both paths run through the identity provider you set up as a prerequisite. Just-in-time (JIT) provisioning creates a member the first time they sign in. Directory sync (SCIM) pushes members, and their group memberships, from your directory ahead of time. With JIT alone, groups don’t sync; you create and maintain them by hand, and the group decision in Lesson 5 reads the same either way.

Directory sync automates the group structure and provisioning, so when people change teams in the directory, Claude follows. That matters for everything after this lesson: a control is only as accurate as the membership list underneath it. If your directory is already accurate, sync keeps your Claude groups matched to it with no manual upkeep.

- **[Important considerations before enabling SSO and JIT/SCIM provisioning](https://support.claude.com/en/articles/10276682-important-considerations-before-enabling-single-sign-on-sso-and-jit-scim-provisioning)** : what to check before you turn provisioning on, including the parent organization note.
- **[How SCIM sync works for Enterprise organizations](https://support.claude.com/en/articles/14499648-how-scim-sync-works-for-enterprise-organizations)** : how directory sync carries members and their group memberships into the organization.
- **[Set up JIT or SCIM provisioning](https://support.claude.com/en/articles/13133195-set-up-jit-or-scim-provisioning)** : the steps for both provisioning paths.
- **[Set up single sign-on (SSO)](https://support.claude.com/en/articles/13132885-set-up-single-sign-on-sso)** : the SSO configuration each organization needs in place before provisioning turns on.

### Lesson activity

Use the interactive above as your workspace: set each of the three inputs to your company’s answer and read the recommendation. Then decide your count: one organization or many, and, if many, which input draws each wall and where it goes.

If the decision isn’t yours alone (a subsidiary’s counsel, a data-residency ruling, an identity team that owns your directory), the companion section doubles as the brief you hand the owner: the three inputs above, plus where you landed, and why.

→ Record this in the work-along companion, section Lesson 4.

### Downloads

- Work-along companion (Word)The editable Word version of the rollout plan you fill in lesson by lesson.[Download](https://academy.claude.com/assets/v1/work-along-companion-bk4suxux.docx)
- Work-along companion (PDF)The same rollout plan as a fillable PDF.[Download](https://academy.claude.com/assets/v1/work-along-companion-c5lkvz0n.pdf)
