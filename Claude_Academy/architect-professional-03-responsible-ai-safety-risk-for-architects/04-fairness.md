# Fairness

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/responsible-ai-safety-risk-for-architects/486649/scorm/2djkkvsc65iuq

*Teaching · Fairness · 11 min*

## Where unequal outcomes enter, and what the system must explain

Runtime controls stop disallowed outputs from leaving the system, ensuring users never see them. However, runtime controls don't account for an output that technically passes every check but produces different outcomes for different people. That failure is harder to detect and harder to attribute, because, on its surface, it looks like a normal output.

### Unequal outcomes enter at identifiable points

Fairness becomes easier to design for once you stop treating it as a single attribute of the model and start treating it as something that enters at specific, identifiable points. In a Claude system there are four common entry points:

1. The **retrieval corpus** can over-represent or under-represent groups, so the context the model sees is already skewed.
2. The **framing of the prompt** can encode an assumption that pushes outcomes in one direction.
3. The **examples used in few-shot prompting** can carry the same skew the corpus does.
4. And the **downstream routing**, what happens to the model's output after it is produced, can direct some groups down different paths.

Each of these is an injection point you can inspect, which is what makes fairness a true architectural property.

### Who asks determines what the system explains

| Audience | What they need | What that requires you to capture |
|---|---|---|
| **An affected user** | A clear explanation of why a decision affecting them was made or expressed in terms they can act on. | The inputs that drove the decision and the reason the outcome was reached, in a digestible form. |
| **A regulator** | Evidence that the system treats comparable cases consistently and that a specific decision can be reconstructed on demand. | A durable, queryable record of inputs, outputs, and decision path. |
| **Your build team** | Enough detail to find why a flagged decision went wrong and fix it. | The full trace: prompt, retrieved context, model output, and every routing step, tied to the existing observability. |

### Decision logging is what makes those explanations possible

To replay and explain a single decision, capture the inputs that drove it, the retrieved context, the model output, and the routing it went through. This is the same observable instrumentation from the production work, applied to a different question. This time, instead of asking whether the system is healthy, we're asking why a specific decision happened. The instrumentation is the same, but the retention and the query path are different.

### A fairness-and-transparency checklist in action

Consider a credit-decision support system. Review the checklist once and the criteria stop being abstract:

- Which of the four entry points could skew this outcome, and is each instrumented?
- For an adverse decision, can you produce the inputs and the reason in terms the applicant can act on?
- If a regulator asks whether similar applicants were treated comparably, can you query the log and provide an answer?
- Can your team pull the full trace for any flagged decision?

A 'no' anywhere is a design gap.

### Discernment: judging outputs for unequal treatment

Discernment is one of the four AI Fluency competencies: evaluating AI outputs and behaviors. In practice it means judging whether a model output is acceptable, needs revision, or needs override rather than accepting it. Applied to fairness, discernment is what lets a reviewer recognize a skewed or unjustified outcome instead of only confirming that a value was produced. A transparency record is what makes that recognition possible in the first place.

> **Cost · Complexity · Risk**
>
> **Cost:** Capturing and retaining decision-level logs on every request adds storage and a query path, and the cost grows with traffic rather than staying fixed.
>
> **Complexity:** Instrumenting four entry points and serving three audiences is more design work than a single audit log, because each audience needs a different slice of the same record. On top of that, the retention policy now must be governed, since you are holding decision-level data longer and for a specific purpose.
>
> **Risk:** The outcome metric can look fine overall while harm is concentrated in one subgroup. An unlogged or unmeasured injection point can hide unfairness until someone outside the team finds it.
>
> **Data handling:** The decision log is itself in scope for the compliance register. In HIPAA or GDPR contexts, logged inputs and retrieved context contain sensitive personal data. Apply minimization, retention limits, and access controls to the log, and map it as a named control in your compliance register. Logging everything for transparency and pinning data for compliance are not in conflict, as they require the same log, governed differently.

*Watch Out · Fairness · 3 min*

## When fairness is treated as the model provider's problem

> **Setup hook**
>
> Fairness may seem like a property of the model. The model provider trained it, ran the bias evaluations, and published the results, so it feels reasonable to treat fairness as something handled upstream before the model reaches your architecture. That framing holds up until your system pairs the model with your own retrieval corpus, because a corpus that over-represents some cases produces unequal outcomes the model provider never tested and cannot see.

### A post-incident review

This failure mode is worth recognizing early; the team made a reasonable assumption that ended up being wrong. They used a model that passed its fairness evaluations, and the skew entered at a point they had not thought to watch. What follows is one architect describing the gap in a post-incident review.

*"We assumed fairness was the model's job. The skew was in our retrieval corpus, and we had logged so little that we could not prove it."*

The unequal outcomes did not come from the model's training. Instead they came from a corpus that over-represented some cases, an injection point the team never monitored because they had assigned fairness to the vendor. When the outcomes were questioned, the team had no decision-level log to reconstruct what had happened. They could neither explain the specific decisions the system made nor rule out the corpus as the cause, which left them unable to answer the only question the regulator was asking: where did the skew come from?

> **Why this broke**
>
> Fairness was treated as a model property the vendor owns. Unequal outcomes enter at points the architect controls, and the retrieval corpus is one of them. Without decision logging at those points, the team could not explain the harm or disprove its source. Fairness and explainability are architecture requirements. Instrument them at the points where skew can enter. Assuming they arrive with the model leaves those points unmonitored.

*Checkpoint · Fairness · 3 min*

## Critique the decision-logging design

**Try it now.** You are looking at a system sketch for a decision-support flow. Click the components where transparency is missing or insufficient, such as a routing step that is never logged or a decision that cannot be reconstructed. Each click reveals what that gap means for an affected user or a regulator.

*Select all gaps. Leave adequately logged components unselected.*

<!-- diagram from the module -->

```mermaid
flowchart TD
    n1["A routing step that sends some cases down a different path with no log entry."]
    n2["A retrieval step whose returned context is not captured."]
    n3["A model output stored without the inputs that produced it."]
    n5["Inputs, outputs, and routing are all logged and tied to a session ID."]
    n6["The log is queryable per decision and retained for 90 days."]
    n4["An aggregate accuracy dashboard with no per-subgroup breakdown."]
    n1 --> n2
    n2 --> n3
    n3 --> n5
```

*(Answer key: each component, its verdict, and what the click reveals)*

- A routing step that sends some cases down a different path with no log entry.
  - **Gap** *(verdict)*: A regulator could not be shown that comparable cases were treated consistently.
- A retrieval step whose returned context is not captured.
  - **Gap** *(verdict)*: An affected user could not be told what drove the decision about them.
- A model output stored without the inputs that produced it.
  - **Gap** *(verdict)*: The build team cannot replay the decision to figure out why it went wrong.
- Inputs, outputs, and routing are all logged and tied to a session ID.
  - **Adequate** *(verdict)*: Inputs, outputs, and routing all logged and tied to a session ID, adequate instrumentation.
- The log is queryable per decision and retained for 90 days.
  - **Adequate** *(verdict)*: Queryable and retained for 90 days, adequate retention policy.
- An aggregate accuracy dashboard with no per-subgroup breakdown.
  - **Gap** *(verdict)*: Harm concentrated in one group stays hidden behind a healthy average.

*(Feedback)*

- **All gaps identified.** *(exactly the four gaps selected)*: You found the points where a decision cannot be reconstructed. Each unlogged injection point is an explanation you cannot produce for a user, a regulator, or your own team.
- **Partially correct.** *(the first three gaps selected, the dashboard missed, nothing else flagged)*: You caught the unlogged routing step but not the missing subgroup view. An aggregate metric that hides concentrated harm is a transparency gap even when every individual decision is logged. Adjust and submit again.
- **Not yet.** *(otherwise)*: A component that is adequately logged was flagged, or a real gap was missed. Re-check each step against the question: if asked, could you reconstruct this decision and name what drove it? Your selection has been cleared; adjust and submit again.

*(Feedback on "Skip for now")*

> **Skipped** Move on if you need to, but come back before the cumulative task, which asks you to instrument a flow like this one across several decisions at once.
