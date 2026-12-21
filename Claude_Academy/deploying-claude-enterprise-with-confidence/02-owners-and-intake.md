# Owners and intake

> Source: https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/owners-and-intake · 6 min

**By the end, you'll be able to:**

- Name the two decisions that usually escalate beyond the Owner
- Identify the right owner for each decision at your company
- Read your intake results to see which decisions need extra attention at your company

You know the five decisions and the frame. Before you make any of them, you’ll name who owns each decision, then run an intake that flags the ones needing extra attention at your company. A decision with no owner is one of the quickest ways a rollout stalls.

### Who owns a decision

Depending on your company’s size and rollout strategy, one person may own several of these decisions, or each may have a different owner. Titles vary too much across companies to be the guide, and some of these roles have never had to exist before: your company may not have had a “Claude spend owner” role before. Instead, look for the characteristics of what the role requires — what the owner is accountable for and can commit.

| **Decision** | **Who decides: look for** | **What they need from you** |
| --- | --- | --- |
| **Structure & Identity (organizations and groups)** | • Owner (you)<br/>• Those who run your identity provider (IdP), such as Okta, Microsoft Entra ID, or Google Workspace<br/>• Those who know what your directory can express, such as IT operations | Your proposed group structure and the directory groups it relies on. |
| **Access (surfaces and connectors)** | • Owner (you)<br/>• Those who lead or champion the teams using Claude and can speak to their daily work and tooling<br/>• Those who answer for data risk and can sign off on connector access | Which groups get which surfaces and connectors, the phase order, and the workflow behind each write grant. |
| **Governance (customization)** | • Owner (you)<br/>• Those who own change management and enablement, such as an AI Center of Excellence, plus your security lead if the posture isn’t yours alone to set | The governance posture options and what each asks of members. |
| **Spend (caps and escalation)** | • Owner (you)<br/>• Those who can commit budget for this rollout, such as a finance partner or the executive whose line item this is | Your proposed caps and the usage story behind them. |
| **Visibility (measurement and retention)** | • Owner (you)<br/>• Those who answer for data risk, such as security, legal, or compliance, wherever that lives in your company | The options, your recommendation, and what each costs to change. |

The table above is a guide for who should be involved in these decisions, not a rule. If a decision has no obvious owner, take the characteristics column to whoever runs the function nearest to it and ask who should grow into the responsibility. Two of the five usually land with someone other than you: Spend, with whoever commits the budget, and Visibility, with whoever answers for data risk.

### Pluto’s owners

| **Decision** | **Owner at Pluto** | **Why they were selected** |
| --- | --- | --- |
| **Structure & Identity** | IT lead (holds Pluto’s Owner role) | Runs Pluto’s identity provider and knows what the directory can express |
| **Access** | IT lead, with the risk lead for Payments & Trust signing off on any connector grant that writes | Same owner as the directory and sign-in; a write-capable connector adds data risk, so the risk lead co-signs those grants |
| **Governance** | AI Center of Excellence (CoE) lead, with the IT lead holding the settings behind it | The CoE owns change management and enablement — how customizations spread is their function |
| **Spend** | CFO’s delegate | Holds the budget line the rollout draws on |
| **Visibility** | Risk lead for Payments & Trust | Answers for data risk under Pluto’s financial regulation |

### Lesson activity

The interactive widget below is the intake questionnaire: it asks about your company’s shape, your directory, your regulated work, and your mandate, and flags the decisions that need extra attention at your company, with the reason for each flag. The decisions are already in the order they have to be made, and you can copy the result into your companion.

Exercise: the learner answers intake questions about their own organization's functions, identity setup, regulated work, and budget owner, which flag which of five deployment decisions need extra attention and why, with a copyable summary.

**Answer about your organization.** Each answer lands on the five decisions below; the ones your answers raise the stakes on get flagged, with the reason.

Which functions are in your first wave?

Pick every one that applies. Add any the list is missing.

Engineering

Product

Design

Data / Analytics

IT / Security

Operations

Sales

Marketing

Customer Support

Finance

Legal

HR / People

Executive

Add

Is there a named person who answers for data risk (security, compliance, or legal)?

Yes

No

Not sure

Who runs your identity provider and provisioning?

Me or my team

Another team

Nobody named yet

Does any function handle regulated data or work?

Anything a mandate like HIPAA or SOC 2 covers.

Yes

No

Is there a named budget owner who can commit spend for this rollout?

Yes

No

One enterprise contract and one identity provider, or more than one?

One of each

More than one

Your five decisions

Answer to see them resolve

Structure & Identity

Answer above

Access (surfaces and connectors)

Answer above

Governance (customization)

Answer above

Spend

Answer above

Visibility

Answer above

Copy for your companion

*(interactive: all states captured from the page)*

*(editor: inventory. controls × values = 6,048 states; captured: 6,048 of 6,048, each set on the live page by script and read back. The six controls: functions picked from the list, counted 0 to 13 (14 values); data-risk owner, unanswered or one of 3 answers (4); identity provider, unanswered or one of 3 (4); regulated function, unanswered or one of 2 (3); budget owner (3); contracts (3); 14 × 4 × 4 × 3 × 3 × 3 = 6,048. Clicking a chosen answer again clears it, so the unanswered states can be reached again at any time. A further 212 states with other sets of functions, each of the 13 alone and 160 random sets, gave the same results, so only the number of functions picked matters, with the threshold at four. Every rule below reproduced all 6,048 + 212 states with no exception. The copy button is enabled in 936 of the 6,048 states, the ones with every question answered and at least one function picked; the copied text was read in all 936 and in the 212, and the building rule below reproduced each one. Not captured in full: functions typed into "Add a function" are free text; the behaviour was checked with a few typed names and is described at the end.)*

#### Summary line — every wording

| State | Summary line | States, of 6,048 |
|---|---|---|
| No decision resolved yet | Answer to see them resolve | 28 |
| A question still open, 1 decision resolved | 1 of 5 resolved so far | 224 |
| A question still open, 2 decisions resolved | 2 of 5 resolved so far | 644 |
| A question still open, 3 decisions resolved | 3 of 5 resolved so far | 1192 |
| A question still open, 4 decisions resolved | 4 of 5 resolved so far | 2088 |
| A question still open, all 5 decisions already resolved | 5 of 5 resolved so far | 936 |
| Every question answered, no decision flagged | 0 of your five need extra attention | 6 |
| Every question answered, 1 flagged | 1 of your five need extra attention | 38 |
| Every question answered, 2 flagged | 2 of your five need extra attention | 84 |
| Every question answered, 3 flagged | 3 of your five need extra attention | 194 |
| Every question answered, 4 flagged | 4 of your five need extra attention | 378 |
| Every question answered, 5 flagged | 5 of your five need extra attention | 236 |

*(editor: "resolved" counts the decisions that no longer show "Answer above". The wording does not change for one: the page says "1 of your five need extra attention". A decision can resolve before all its questions are answered, which is why "5 of 5 resolved so far" exists: for example, with no function picked, Regulated function: Yes, data-risk owner: No and budget owner: No, all five decisions are already flagged.)*

#### When each decision resolves — every case

| Decision | Shows | When (first matching row wins) |
|---|---|---|
| Structure & Identity | Extra attention: Several contracts, or identity providers that can’t be joined, … | Contracts: More than one |
| Structure & Identity | Extra attention: Nobody is named on identity and provisioning yet, … | Identity provider: Nobody named yet |
| Structure & Identity | Extra attention: Regulated work needs a boundary narrower than a department, … | Regulated function: Yes |
| Structure & Identity | Nothing in your answers complicates this one. | Identity provider, regulated function and contracts all answered, and none of the rows above applies |
| Structure & Identity | Answer above | otherwise |
| Access (surfaces and connectors) | Extra attention: The regulated function’s connector grants, … | Regulated function: Yes |
| Access (surfaces and connectors) | Extra attention: Four or more functions with different daily work in one wave, … | Four or more functions picked |
| Access (surfaces and connectors) | Nothing in your answers complicates this one. | One to three functions picked and Regulated function: No |
| Access (surfaces and connectors) | Answer above | otherwise |
| Governance (customization) | Extra attention: No one is named for data risk yet, so the customization posture … | Data-risk owner: No or Not sure |
| Governance (customization) | Nothing in your answers complicates this one. | Data-risk owner: Yes |
| Governance (customization) | Answer above | data-risk owner not answered |
| Spend | Extra attention: No one is named who can commit budget yet, … | Budget owner: No |
| Spend | Nothing in your answers complicates this one. | Budget owner: Yes |
| Spend | Answer above | budget owner not answered |
| Visibility | Extra attention: No one is named for data risk yet, so retention and audit … | Data-risk owner: No or Not sure |
| Visibility | Extra attention: Regulated data may set the retention window and audit posture for you, … | Regulated function: Yes |
| Visibility | Nothing in your answers complicates this one. | Data-risk owner: Yes and Regulated function: No |
| Visibility | Answer above | otherwise |

*(editor: the flag sentences are shortened with "…" in this table; the full sentences are in the sections below.)*

#### A decision with no flag (any decision)

Nothing in your answers complicates this one.

#### Structure & Identity — flagged

Extra attention

- More than one (contract or identity provider): Several contracts, or identity providers that can’t be joined, mean more than one organization, and that wall shapes every group inside it.
- Nobody named yet (identity provider and provisioning), with one of each: Nobody is named on identity and provisioning yet, and the group structure gets built with that person.
- Regulated function: Yes, with one of each and a named identity owner: Regulated work needs a boundary narrower than a department, so the structure can’t just mirror the org chart.

#### Access (surfaces and connectors) — flagged

Extra attention

- Regulated function: Yes: The regulated function’s connector grants, especially anything that writes back, take a sign-off the others don’t.
- Four or more functions picked, no regulated function: Four or more functions with different daily work in one wave, so surfaces and connectors get set per group, not once for everyone.

#### Governance (customization) — flagged (data-risk owner: No or Not sure)

Extra attention

No one is named for data risk yet, so the customization posture has no security voice to consult.

#### Spend — flagged (budget owner: No)

Extra attention

No one is named who can commit budget yet, so the spend ceiling has no owner to defend it.

#### Visibility — flagged

Extra attention

- Data-risk owner: No or Not sure: No one is named for data risk yet, so retention and audit have no owner to sign off.
- Data-risk owner: Yes, regulated function: Yes: Regulated data may set the retention window and audit posture for you, so confirm the mandate before choosing.

#### Copy for your companion — copied text (example: Engineering · Yes · Me or my team · Yes · Yes · One of each)

```text
LESSON 2 · INTAKE: WHICH DECISIONS NEED EXTRA ATTENTION

Your answers
  Functions in the first wave: Engineering
  Named data-risk owner: Yes
  Identity and provisioning: Me or my team
  Regulated function: Yes
  Named budget owner: Yes
  Contracts and identity providers: One of each

Extra attention
  Structure & Identity: Regulated work needs a boundary narrower than a department, so the structure can’t just mirror the org chart.
  Access (surfaces and connectors): The regulated function’s connector grants, especially anything that writes back, take a sign-off the others don’t.
  Visibility: Regulated data may set the retention window and audit posture for you, so confirm the mandate before choosing.

Not flagged: Governance (customization), Spend
```

#### Copy for your companion — how the copied text is built

*(editor: the button is disabled until every question is answered and at least one function is picked. The copied text was read in 1,148 states and is always built the same way; the two examples below are the extremes.)*

| Line of the copied text | Built from |
|---|---|
| LESSON 2 · INTAKE: WHICH DECISIONS NEED EXTRA ATTENTION | fixed |
| Your answers | fixed |
| Functions in the first wave: | the functions picked from the list first, in the order they were picked (not the order of the list), then the functions typed into "Add a function", in the order they were added; all joined with ", ". Checked on the page: typing Research first and picking Engineering second gives "Engineering, Research" |
| Named data-risk owner: | the answer chosen: Yes, No or Not sure |
| Identity and provisioning: | the answer chosen: Me or my team, Another team or Nobody named yet |
| Regulated function: | the answer chosen: Yes or No |
| Named budget owner: | the answer chosen: Yes or No |
| Contracts and identity providers: | the answer chosen: One of each or More than one |
| Extra attention | fixed; then one line per flagged decision, in the order of the five decisions, as the decision name, ": " and its flag sentence; if nothing is flagged, the single line "None flagged by your answers." |
| Not flagged: | the names of the decisions without a flag, joined with ", "; "none" if all five are flagged |

*(editor: inventory. copy buttons on this page: 1; outcomes per click: 2, the clipboard write succeeds or it fails; captured: 2 of 2 on the live page, success by a normal click and failure by making `navigator.clipboard.writeText` reject. The button label stays "Copy for your companion" in both.)*

Clipboard write succeeds: the status line next to the button reads:

Copied — paste into your companion, Lesson 2.

Clipboard write fails, or the browser has no clipboard: the status line next to the button reads:

Press Ctrl+C (Cmd+C on Mac) to copy

*(editor: in the failure case a read-only text box labelled "Your attention list, ready to copy" also opens under the button, holding the same text that would have been copied, focused and selected. Either status line stays until the button is disabled again; a later successful copy removes the text box.)*

#### Copy for your companion — nothing flagged (Engineering · Yes · Me or my team · No · Yes · One of each)

```text
LESSON 2 · INTAKE: WHICH DECISIONS NEED EXTRA ATTENTION

Your answers
  Functions in the first wave: Engineering
  Named data-risk owner: Yes
  Identity and provisioning: Me or my team
  Regulated function: No
  Named budget owner: Yes
  Contracts and identity providers: One of each

Extra attention
  None flagged by your answers.

Not flagged: Structure & Identity, Access (surfaces and connectors), Governance (customization), Spend, Visibility
```

#### Copy for your companion — all five flagged (Engineering, Product, Design, Data / Analytics · No · Nobody named yet · No · No · More than one)

```text
LESSON 2 · INTAKE: WHICH DECISIONS NEED EXTRA ATTENTION

Your answers
  Functions in the first wave: Engineering, Product, Design, Data / Analytics
  Named data-risk owner: No
  Identity and provisioning: Nobody named yet
  Regulated function: No
  Named budget owner: No
  Contracts and identity providers: More than one

Extra attention
  Structure & Identity: Several contracts, or identity providers that can’t be joined, mean more than one organization, and that wall shapes every group inside it.
  Access (surfaces and connectors): Four or more functions with different daily work in one wave, so surfaces and connectors get set per group, not once for everyone.
  Governance (customization): No one is named for data risk yet, so the customization posture has no security voice to consult.
  Spend: No one is named who can commit budget yet, so the spend ceiling has no owner to defend it.
  Visibility: No one is named for data risk yet, so retention and audit have no owner to sign off.

Not flagged: none
```

#### Add a function — typed names

*(editor: free text, so not captured exhaustively. Checked on the page with "Research", "Field Ops", "research", "Engineering" and "Clinical": a typed name is added, already picked, as a chip with an × after the list, by the Add button or the Enter key; a name that is already among the typed chips is not added again, whatever its capitals; clicking the chip removes it; typed functions count toward the four-function threshold like the listed ones; the copied text lists them by the text as typed, in the order added, after all the functions picked from the list, whichever was chosen first.)*

→ Record this in the work-along companion, section Lesson 2.

### Downloads

- Work-along companion (Word)The editable Word version of the rollout plan you fill in lesson by lesson.[Download](https://academy.claude.com/assets/v1/work-along-companion-bk4suxux.docx)
- Work-along companion (PDF)The same rollout plan as a fillable PDF.[Download](https://academy.claude.com/assets/v1/work-along-companion-c5lkvz0n.pdf)
