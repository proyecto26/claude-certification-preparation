# Decomposition

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/claude-platform-solution-design/486647/scorm/2gvs1pi0tq0sq

## Decomposition

*Teaching · 9 min · Decomposition*

### Where Claude fits (Claude / systems / humans)

When you're architecting a solution for a partner, you're already making three kinds of decisions: what the ask is, which systems you have available to address it, and where human judgment needs to be involved. This module adds a fourth decision: determining where Claude can help.

That fourth decision is one architects get wrong because they lack deep understanding of Claude's predictable strengths and failure modes. The goal of this module is to give you a concrete decision framework to determine where "Claude can help" with specificity.

#### Who does what? Every solution has three owners: assigning them early sets you up for success

Every solution you architect with Claude lands in one of three buckets:

| Owner | What belongs here |
|---|---|
| What Claude does | The work that benefits from language understanding, summarization, planning, drafting, or tool-mediated action. |
| What existing systems do | Anything your partner has already paid to make reliable: the order-status service, the policy engine, the rules table, the database of record. |
| What humans do | The judgment calls, the exception paths, the approvals, the moments where being right matters more than being fast. |

Architects sometimes collapse all three into "what Claude does", but over-assigning tasks to Claude almost always makes the process more expensive, slower, and harder. The key is knowing what Claude does best and what it should be responsible for in your solution.

#### Delegation: deciding what Claude is trusted to own

Decomposition produces a delegation map. For each part of the request you decide not just whether Claude can do it, but whether Claude should own it: AI-appropriate work, human-retained work, or collaborative work where Claude drafts and a person decides. Justify each assignment through:

- **Reversibility:** Can a wrong call be undone?
- **Stakes:** What does a wrong call cost?
- **Accountability:** Who must answer for it?

This screen will teach you the discipline of delegation, the first of the four AI Fluency competencies. The four behavior properties that tell you what Claude can be trusted with were taught in the foundations section; here you will apply them.

> **Scenario: Decomposing a partner request, assigning each step to the right owner**
>
> A partner asks for a "claims triage assistant that reads a claim, decides priority, looks up policy coverage, and emails the adjuster." An architect's first instinct might be to put all four steps in the "What Claude does" bucket, but the four-properties lens stops this from happening:
>
> - **"Read the claim."** This is squarely in Claude's capability zone. Reading and interpreting a claim is pattern-rich language work, and if the output schema is constrained, both next-token prediction and steerability are working in your favor. This is work that Claude does.
> - **"Decide priority."** This step may appear like a language task, but it isn't. Priority is a deterministic rule your partner already defines and maintains. What counts as priority in the partner's organization lives in a rule engine, not in Claude's training data. Routing this to Claude introduces an unnecessary knowledge limitation. Instead, Claude calls the rule engine and the existing system does the work to decide priority.
> - **"Look up policy coverage."** This runs into the same problem as priority, but with higher stakes. Policies change and coverage tables get updated, and the model has no reliable way to know when the version it learned during training stopped being current. The answer must come from the system that holds the live coverage data, retrieved through tool use or an MCP server.
> - **"Email the adjuster."** This step needs to be split up. Drafting the message is language work and is something for Claude to do. Sending the message belongs to the email system. A human should review and approve anything above a value threshold, because if Claude decides on its own, its working-memory and steerability limitations both become risks.
>
> Decomposition should be driven by answering the question "where do the four properties argue for Claude over the system that already does this right?" rather than "Where can Claude help?" Pay close attention to this shift in framing, it the key concept this module is building towards.

> **Cost · Complexity · Risk**
>
> **Cost:** Every lookup that a simple deterministic system could have handled gets sent to Claude instead. You end up paying for the model to do work that a database query or a rules table could have done for a fraction of the cost, and across thousands of requests that can add up fast.
>
> **Complexity:** When you move logic out of a table-driven system and into the model, errors stop being traceable. A deterministic rule fails in a predictable, debuggable way. A model handling the same job produces variable outputs that are much harder to observe and diagnose.
>
> **Risk:** The model has no reliable way to know when its information is out of date, and it will not flag the gap. When the model becomes the source of truth instead of the partner's actual system, authoritative answers can drift quietly, with no error thrown and no warning raised.

## Watch Out: Deterministic Drift

*Watch Out · 4 min · Decomposition*

### When the deterministic check quietly drifted

> **Setup hook**
>
> When the team is excited about Claude, putting a deterministic check inside the model provides a cleaner design: one component, fewer integrations, and easier to demo. It is the type of move a senior Architect makes when a team is moving fast and the rule looks "easy enough" for the model.

#### A scoping call, transcribed

The conversation below is a real scoping exchange. Two people make a reasonable call to simplify a design, and in the moment it looks like a clean win. What they've actually done is hand a deterministic business rule, one that has to be right every time, to the model, a probabilistic system, which is right most of the time but not all of the time. That gap didn't surface during development, instead it surfaced three months later, in an audit.

This section explores a failure mode where the goal is to show you what went wrong so you can recognize the pattern early and make a different decision.

> **Partner:** "We have a rule that any claim over £5,000 needs a senior adjuster. Today we're doing an SQL check against the claims table. Can Claude handle that instead?"
>
> **Architect:** "We can prompt Claude to extract the amount and route accordingly if it's over 5K. That keeps it in one step instead of reaching out to a separate system to check, so it's way simpler."
>
> **Partner:** "Perfect, that works for me."

*[Three months later, in production]*

> **Of 14,000 claims processed, 41 routed incorrectly**
>
> All 41 shared the same problem. The amount was not written as a clean number. It was tucked inside a sentence, like 'damages estimated around five thousand pounds.' The model treated 'around five thousand' as a loose estimate rather than a figure that should trigger senior review, so those claims went to standard handling. The rule was precise. The information it had to work with was not, and the model followed the letter of the rule instead of its intent.

#### What broke: a deterministic rule handed to a probabilistic system

The threshold didn't change, but what enforced the rule did. A deterministic rule that needs to be correct every time was folded into Claude, which is right most of the time. The gap between them is where the 41 misroutes lived.

The team never built a set of test cases to check the routing, because they had treated routing as something the model would just handle rather than a rule the business was counting on. That difference is the crux of the problem. A rule the business is counting on must be tested, watched, and owned by a human. Something you assume the model will handle is left alone until it breaks.

The misroutes were caught by an audit, not by the system's own monitoring. The kind of logging that would have caught a broken SQL check does not record the choices a model makes inside a single request, so nothing flagged the drift. The failure remained invisible until someone went looking for it.

> **Why this broke**
>
> A rule that needs to be right every time was handed to a system that is right most of the time. That tradeoff is easy to miss during scoping because the model handles the clean cases correctly, and clean cases are what you see in demos and early testing. The cost of "most of the time" doesn't reveal itself until you audit and by then the partner is calling.

## Checkpoint: Sort Capabilities

*Checkpoint · 4 min · Decomposition*

### Sort the field-service capabilities

A field-service partner has handed you a request list for a knowledge assistant their engineers will use on-site. Click a capability to select it, then click the right owner bucket to place it. All 8 items must be placed before submitting.

*(Buckets)* Claude · Existing Systems · Human

| *(Item)* | *(Correct bucket)* |
|---|---|
| Summarize the engineer's case notes into a one-page handover | Claude |
| Return the current stock level of part SKU 78-A at the closest warehouse | Existing Systems |
| Approve a refund above £2,000 if the engineer requests one | Human |
| Extract the part number from a photo of the unit label | Claude |
| Calculate the total billable time across three job tickets | Existing Systems |
| Draft a follow-up email to the customer explaining the delay | Claude |
| Tell the engineer whether the warranty applies to this serial number | Existing Systems |
| Decide whether to escalate a safety incident to the field manager | Human |

*(Feedback)*

- *(All correct)* **Cleanly decomposed.** Everything in the What Claude does bucket is a task where next-token prediction is in its capability zone; every authoritative or consequential item went elsewhere. That's the lens at work.
- *(6–7 correct)* **N of 8 correct.** You got most of them. The misses are usually items that look like language tasks but are authoritative data (warranty, stock, billing) or consequential calls (the £2,000 approval, the safety escalation). Re-read those and adjust.
- *(5 or fewer correct)* **N of 8 correct.** Work one item at a time and name the property in play before you drop it: is this language work, authoritative or live data, or a high-stakes human call? Then re-sort.
- *(Skip for now)* **Skipped.** You can skip for now, but the cumulative assembly leans on this. Come back before the end of the module.

## Checkpoint: Decompose Request

*Checkpoint · 4 min · Decomposition*

### Decompose the request

A partner brief is below. For each step, select the right owner: what Claude does, what existing systems do, or what humans do. The previous checkpoint tested whether you could recognize the four properties; this one tests whether you can decompose the split.

> **The brief**
>
> A regional logistics partner wants an assistant that, for each inbound shipping exception: reads the carrier's free-text exception note, decides whether the shipment qualifies for an automatic refund under the partner's published policy, looks up the customer's contract tier, drafts a notification to the customer, and issues the refund.

*(Options for each step)* Claude · Existing System · Human

| *(Step)* | *(Correct owner)* |
|---|---|
| Read the carrier's free-text exception note | Claude |
| Decide whether the shipment qualifies for an automatic refund under the partner's published policy | Existing System |
| Look up the customer's contract tier | Existing System |
| Draft the customer notification | Claude |
| Issue the refund | Human |

*(Feedback)*

- *(All correct)* **Cleanly decomposed.** Every step you assigned away from Claude went away for a property reason, a deterministic threshold, live state, or stakes, not because Claude could not attempt it.
- *(3–4 correct)* **N of 5 correct.** The misses cluster on eligibility and the tier lookup. Both look like language tasks and are not: eligibility is a deterministic rule the partner already owns, and the tier is live state in a system of record. Reassign those two.
- *(2 or fewer correct)* **N of 5 correct.** Re-read the decomposition lesson, then work step by step: is this language work (Claude), authoritative or live data and fixed rules (existing systems), or a high-stakes, hard-to-reverse action (humans)?
- *(Skip for now)* **Skipped.** Skipping is allowed, but the cumulative assembly asks you to decompose a harder brief, so come back to this first.
