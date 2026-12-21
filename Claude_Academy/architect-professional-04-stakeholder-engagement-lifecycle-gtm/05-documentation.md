# Documentation

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/stakeholder-engagement-lifecycle-gtm/486650/scorm/xdrwlkyjtpf

*Documentation*

## Documentation that survives your absence serves the handoff recipient, the auditor, and the returning Architect

The feedback loop keeps the system healthy while you are running it. Documentation is what keeps it functioning after you are gone. This topic turns the full design into documentation that outlives a handoff and satisfies a compliance reviewer. Either the design carries its own reasoning into that handoff, or that reasoning disappears the moment you leave. In lifecycle terms, documentation is the handoff stage of the deployment lifecycle.

### One document serves three readers, and serving only one of them makes it incomplete

Architecture documentation serves three readers. The inheriting engineer takes over a deployment they had no part in building. The auditor arrives later, looking for evidence that a specific control is live and accounted for. The returning architect, often you, comes back months later with no memory of the design sessions. A document built for one of these readers and not the others is incomplete even when it is detailed.

### For the handoff recipient: the rejected alternatives matter just as much as the decisions made

For whoever inherits the system, the document must carry the decisions that were made, the alternatives that were rejected, and the reason each rejection happened. A design delivered without its rejected alternatives cannot be understood by someone who was not in the room. They will reverse the right decision for the wrong reason or defend the wrong decision because they cannot tell which tradeoff it was resolving. The rejected options explain why the design is shaped the way it is.

### For the compliance reviewer: evidence matters more than assertions

For the compliance reviewer, the document must carry each regulatory obligation, the technical control that satisfies it, the owner of that control, and the evidence artifact that demonstrates the control is operating. This is the regulated deployment control register, carried forward into the living document that governs the deployment's production life. The reviewer does not accept mere assertions. They require evidence, which means that a statement that control exists is not enough on its own.

### For the returning Architect: navigable without a briefing

For the Architect who returns months later, the document must stand on its own. Decisions are dated. Assumptions are explicitly labeled as assumptions rather than embedded as facts. Open items have owners and resolution criteria. The test is practical: after reading the document, can a competent Architect who was not present at the design sessions make a safe change to the system? If the answer is no, the document is not complete.

### The documentation completeness checklist:

**Documentation completeness checklist** *(expandable table)*

| Field | What it captures | Reader it primarily serves |
|---|---|---|
| Decision | The architectural choice that was made, including the date. | All three readers. |
| Rejected alternatives | The options that were considered but not chosen. | Handoff recipient. |
| Tradeoff named | The tradeoff the decision resolved, expressed in terms of gains, costs, and reversal implications | Handoff recipient and returning Architect. |
| Owner | The person or team responsible for the decision or the control going forward. | Compliance reviewer and handoff recipient. |
| Evidence artifact | The artifact that demonstrates a control is actually operating. | Compliance reviewer. |
| Audit-ready status | Whether the available evidence is current and sufficient for review. | Compliance reviewer. |

> **Cost · Complexity · Risk**
>
> - **Cost:** Writing the rationale and evidence at design takes time. Reconstructing it later from email threads, or failing to, costs a wrong reversal in production.
> - **Complexity:** The discipline is recording why, not just what, and labeling assumptions as assumptions, which is easy to skip when the reasoning feels obvious to the person who lived it.
> - **Risk:** The costly failure is a successor who reverses a load-bearing decision because the rationale was never documented, reintroducing a constraint violation the original design had solved.

*Watch Out · Documentation · 5 min*

## The design rationale that lived in the Architect's head

> **Setup**
>
> An Architect who was present at every design decision holds the rationale for all of them. Writing it down feels redundant when you already know it, and there is always something more urgent than documentation. That is exactly how the rationale leaves with the person.

### A postmortem: a financial-services handoff where the rationale never made it to the page

In this case, the original Architect left a mid-sized financial-services engagement twelve weeks after launch. Their replacement inherited a thorough architecture diagram with no rationale attached. A performance issue prompted a proposal to switch context strategies, the replacement made the switch, and it reintroduced a data-handling pattern that violated the deployment's data-residency constraint. The postmortem traces the failure to the one row that was missing. This is what that looks like in the record.

| Stage | What happened | What the document carried |
|---|---|---|
| Launch | Original Architect designs a context strategy specifically to keep regulated data in-region. | An architecture diagram showing the final design. |
| Handoff | Original Architect leaves in week twelve. No design sessions are recorded. | The diagram, with no rejected alternatives and no rationale. |
| Change | Replacement hits a performance issue and switches context strategies to fix it. | Nothing explains why the original strategy was chosen. |
| Failure | The switch reintroduces a data-handling pattern that breaks the data-residency rule. | The reason the original design avoided that pattern existed only in the departed Architect's head. |

### What broke: the diagram showed what and lost the why

The replacement was competent and acted reasonably on the information they had. The diagram told them what the system was, not why it was that way. The original context strategy was a deliberate choice to satisfy a residency constraint, and that reasoning was never written as a decision with a named tradeoff and a rejected alternative. With no rationale documented, the replacement could not tell that the strategy they were changing was load-bearing for compliance, so they reversed the right decision for an understandable wrong reason.

> **Why this broke: a design without its rationale is a design that cannot be safely changed**
>
> The completeness test is whether a competent Architect who was not in the room can make a safe change after reading the document. Here the answer was no, and nobody knew it until production broke. Record the decision, the rejected alternatives, and the tradeoff each resolved. Remember if it is never written, then it leaves with you.

*Documentation · Checkpoint*

## Checkpoint: place the documentation artifacts

Try it now. The plane has two axes: one runs from "serves the handoff recipient" to "serves the compliance reviewer," the other from "documents intention" to "documents evidence." Drag each of the six artifact cards into the zone that best describes its primary function.

- Architecture diagram
- Decision log with rationale
- Control register with evidence links
- Deployment runbook
- Test-result summary
- Assumption register

*(the plane: a two-by-two grid of drop zones; the axis labels as written on the page are below the diagram)*

<!-- diagram from the module -->

```mermaid
quadrantChart
    x-axis "Handoff recipient" --> "Compliance reviewer"
    y-axis "Documents evidence" --> "Documents intention"
    quadrant-1 "Compliance · Intention"
    quadrant-2 "Handoff · Intention"
    quadrant-3 "Handoff · Evidence"
    quadrant-4 "Compliance · Evidence"
```

- ← Handoff recipient
- Compliance reviewer →

↑ Documents intention / Documents evidence ↓

*(answer key from the page script: Handoff · Intention: Architecture diagram, Decision log with rationale, Assumption register; Compliance · Intention: none; Handoff · Evidence: Deployment runbook; Compliance · Evidence: Control register with evidence links, Test-result summary)*

*(feedback on "Check placements" when five or six are placed correctly)*

> Placed well. The diagram and the decision log both document intention and serve the successor, while the control register documents evidence for the reviewer. Each artifact has a primary reader.

*(feedback when four are placed correctly)*

> Almost. The usual confusion is the diagram: it feels authoritative but documents intention, not evidence; a reviewer can't accept it as proof. Re-place the ones that crossed the intention/evidence line.

*(feedback when fewer than four are placed correctly)*

> Work one card at a time: ask who relies on it most, then whether it shows what you meant to build or proves what you did. Then place it.

*(feedback on "Skip")*

> Move on if you need to, but the intention-versus-evidence distinction is the one a reviewer cares about most.
