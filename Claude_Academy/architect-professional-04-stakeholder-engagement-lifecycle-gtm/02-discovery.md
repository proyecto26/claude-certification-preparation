# Discovery

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/stakeholder-engagement-lifecycle-gtm/486650/scorm/xdrwlkyjtpf

*Discovery*

## A discovery call is a structured elicitation, not a conversation

You know how to evaluate the pattern, the deployment platform, and the control posture. Discovery reveals whether you are solving the right problem. A stakeholder will usually describe the problem in business terms. Your job is to listen to what the business is trying to achieve, identify the constraints hidden inside that description, and leave the call with a record the design can follow.

### Discovery establishes the artifacts the design depends on

A discovery conversation functions as a three-step filter: listen, translate, and write down.

1. First, listen to the business goal in plain language and pay attention to the meaning behind the word. Stakeholders usually describe the outcome they want but not the constraint you need to design for.
2. Second, translate that into requirements, assumptions, and unresolved constraints. This allows you to see what the design must support, what still needs confirmation, and what could block the solution later.
3. Third, write those items down before the conversation moves on. The design needs a clear record to follow. Without that filter, the design inherits your assumptions. The mismatch may not be revealed until much later, when changing trajectory is slower, harder, and more expensive.

### The core move is translation: a stated preference almost always hides a constraint

The most important skill in discovery is translation. Stakeholders usually speak in preferences, but design decisions are made against constraints. Imagine a stakeholder says, "We want this to feel seamless." If you write down "seamless" as the requirement, you have not learned enough to design anything yet. You only have the stakeholder's summary of the experience they want.

The real work starts with the next question: what would make it feel not seamless? That is where the hidden constraints begin to appear. Maybe the user should never wait more than a second or two for the next step. Maybe they should not have to re-enter information that already exists upstream. Maybe exceptions should move quietly to a human reviewer instead of exposing a technical error. Maybe the workflow must stay inside one application, so the user never has to jump between tools. Each answer sharpens the design.

That exchange transforms "seamless" into requirements the architecture must support: a latency target, an integration requirement, a handoff rule, and a safe failure path. The stakeholder names the outcome in business language. You turn it into something the system can build and be measured against.

The preference sits on the top level, and the constraint sits underneath it. When a stakeholder gives you an experience word like seamless, easy, fast, simple, or intuitive, treat it as a signal that more discovery is needed. Ask what would break that experience, what the user must never notice, what has to happen behind the scenes, and what must still be true when something goes wrong. Those answers are what belong in the design record.

A testable, bounded constraint is what the design can be built against. A stakeholder preference tells you where to investigate, while the follow-up questions produce the constraint itself.

### Four questions turn discovery into requirements

Discovery works best when you force a vague stakeholder statement into the four buckets below. A statement like "we want this to feel seamless" is not yet something you can design against. It usually hides one or more specific answers. Investigate the following:

1. **What the system must do.** These are the capabilities the deployment must deliver, expressed as business outcomes rather than features. This is where you separate the work Claude owns from the work that remains with an existing system or a human.
2. **What the system must not do.** These are the boundaries, prohibited actions, and cases that must route to a human. Stakeholders rarely volunteer these, so you must ask for them explicitly.
3. **What must the system cost.** This is the budget constraint, expressed in terms the stakeholder controls. A latency target, a per-interaction cost ceiling, or a volume forecast should all be taken into account here. These become crucial design constraints.
4. **What the system must prove.** This is the evidence that the deployment must be able to produce something of value. In regulated workflows, proof obligations are part of the requirement set. Identifying them in discovery is far cheaper than during a legal review weeks later.

"Seamless" may really mean a latency budget the user should not notice, a handoff that should not interrupt the flow, or a failure state that must not expose system internals. Once you discover those answers, you have requirements the team can design for, test, and defend.

### The output of discovery is a translation table

Each item found in discovery becomes one row in a translation table. The row captures the stakeholder statement as it was said, the constraint it implies, the architectural decision that constraint forces, and any assumption you are documenting when the constraint has not yet been confirmed. One row per item keeps the reasoning intact as the work moves from discovery into design, and it keeps assumptions top of mind.

| Stakeholder statement | Implied constraint | Required architectural decision | Assumption of document |
|---|---|---|---|
| "We want this to feel seamless." | The experience must stay inside an agreed-upon latency budget. Failures must not expose system internals or break the flow. | Set a p95 latency target as a design constraint, then design a graceful, internal-safe failure state. | Assumes "seamless" refers to perceived responsiveness and continuity of flow. Confirm understanding. |
| "It just needs to read the form and route it." | Routing may be a deterministic business rule. | Keep the routing decision in the rule engine. Claude extracts, and the system routes. | Assumes the routing logic is owned and maintained outside the model. Confirm owner. |
| "Clinicians will review the output anyway." | A licensed human must authorize output before it becomes part of a record with legal, financial, or clinical consequence. | Build a human-in-the-loop authorization step as a mandatory checkpoint. | Assumes review is an architectural gate. Confirm authority and timing. |
| "We are in healthcare, so be careful with data." | The workflow likely carries a proof obligation under a health-privacy regime. | Treat audit-trail and data-handling evidence as a core requirement from day one. | Assumes a covered workflow with a formal obligation. Confirm scope with compliance. |

> **Cost · Complexity · Risk**
>
> - **Cost:** A discovery call that runs long enough to identify the real constraints is far cheaper than redesigning the solution after a hidden constraint emerges during legal or compliance review.
> - **Complexity:** Working through the four question categories adds necessary structure, and translating preferences into constraints in real time takes deliberate practice.
> - **Risk:** The expensive failure is the unstated constraint that survives the test and becomes a production review blocker, when the cost of changing the design is at its highest.

*Watch Out · Discovery · 5 min*

## The discovery call that turned into a design session

> **Setup**
>
> Discovery is where the work starts. Design is where it accelerates. A good Architect begins forming a solution partway through the call. Sketching and visualizing it feels productive, and the stakeholder seems pleased to see progress. That is exactly the moment the questions stop.

### A reconstructed discovery call, where the questions stopped early

In the exchange below, the Architect hears two stakeholder statements and begins proposing a solution. The stakeholder confirms the initial proposal because it sounds competent. The constraints that would have ruled out that architecture are never identified. They emerge two weeks later during a compliance review. This section shows exactly where the question that would have caught each constraint belonged. Use this example to learn to recognize the pattern in your own calls.

> **Reconstructed exchange**
>
> **Stakeholder:** "We run a regional hospital network. Nurses spend forever writing up patient interactions. We want Claude to draft the clinical note from their dictation."
>
> **Architect:** "Got it, that's just a clean augmented pattern. Claude takes the dictation, drafts the structured note, then writes it back. We can have a prototype next week."
>
> **Stakeholder:** "That sounds right. There's a review step in there somewhere, but it's just a quick check."
>
> **Architect:** "Sure, we'll add a review step. Let me start with the design."

### Various constraints identified too late to be an easy fix

The "quick check" was not a convenience feature. The nursing workflow required a licensed clinician to authorize any model output before it reached the patient record. This made human authorization a required architectural gate as opposed to an optional addition. The dictation contained protected health information. Protected health information moved through the context window without the handling that the workflow required. The network spanned two states with different record-retention rules, and the single-region design never accounted for either. None of these requirements were unusual or hard to find. Each would have come out of a direct question in the must-prove and must-not-do categories, had the call not moved to sketching before those questions were asked.

> **Why this broke: a competent sketch proposal ended the questions a discovery call exists to ask**
>
> The sketch was plausible, and plausibility is what makes this dangerous. A stakeholder who hears a confident architecture assumes the Architect has the information to build it. The move that protects you is boring: finish the four-category question set before proposing anything and treat every "it's just a review" as a constraint to chase down.

*Discovery · Checkpoint*

## Checkpoint: find the undocumented assumption

Try it now. Below is a discovery-call summary and the requirements document an Architect produced from it. Three items trace to something the stakeholder said; one is an assumption the Architect made without surfacing the constraint underneath it. Choose the item that is the undocumented assumption, then confirm that no stakeholder statement supports it.

<!-- diagram from the module -->

```mermaid
flowchart TB
    subgraph g1["Requirements document"]
        direction TB
        g1n1["1. Claude drafts the customer email, but a person actually sends it."]
        g1n2["2. Responses must return within a two-second perceived budget."]
        g1n3["3. Refunds above the threshold route to a human approver."]
        g1n4["4. Conversation transcripts are retained for sixty days for analytics."]
        g1n1 ~~~ g1n2 ~~~ g1n3 ~~~ g1n4
    end
    subgraph g2["What the stakeholder said"]
        direction TB
        g2n1["“Anything big requires a person’s sign off.”"]
        g2n2["“Draft the reply, but we send it ourselves.”"]
        g2n3["“It has to feel instant to the user.”"]
        g2n1 ~~~ g2n2 ~~~ g2n3
    end
    g1 ~~~ g2
```

### Part 1: Which item is the undocumented assumption?

- **A** Item 1, email drafting with human send
- **B** Item 2, two-second latency budget
- **C** Item 3, refund routing to human approver
- **D** Item 4, sixty-day transcript retention

*(correct: D)*

*(Part 2 appears once D is chosen in Part 1)*

### Part 2: Which stakeholder statement should item 4 trace back to?

- **A** "Draft the reply, but we send it ourselves."
- **B** "It has to feel instant to the user."
- **C** "Anything big requires a person's sign off."
- **D** No stakeholder statement supports this item.

*(correct: D)*

*(feedback on "Check answer" when Part 1 is A, B or C)*

> Items 1 through 3 each trace to a specific statement, so they are translated requirements, as opposed to assumptions. Look for the item that has no source in the call summary at all.

*(a "Try again" button under this message resets the checkpoint)*

*(feedback when Part 1 is D and Part 2 is A, B or C)*

> Item 4 is the assumption, but it does not trace to any stakeholder statement. An assumption with no source is the most dangerous kind, because nobody remembers deciding it. Re-read the summary to identify what was never said.

*(a "Try again" button under this message resets the checkpoint)*

*(feedback when Part 1 is D and Part 2 is D)*

> Item 4 is the assumption. The stakeholder never stated a retention period, yet retention in a customer-data workflow is a must-prove constraint with compliance implications. The move that would have caught it: ask the retention question directly in the must-prove category and record the answer or label item 4 as an assumption with an owner to confirm.

*("Skip" moves on to the next screen with no message)*
