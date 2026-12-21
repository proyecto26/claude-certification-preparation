# Feedback Loops

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/stakeholder-engagement-lifecycle-gtm/486650/scorm/xdrwlkyjtpf

*Feedback Loops*

## The feedback loop decides which signals reach a stakeholder, and the SLA names what you owe when one breaks

Production observability and the audit trail record what a live deployment is doing. This topic covers filtering those signals, deciding when to escalate beyond the team, and defining what the SLA requires when performance falls below standard. The system is live; keeping it trustworthy over time what takes effort. In lifecycle terms, the feedback loop is the monitoring-and-iteration stage of the deployment lifecycle.

### A live deployment drifts without active monitoring

Imagine a customer support assistant that is launched in solid shape. It answers quickly, stays in a tone, and handles the most common questions well. First, everything looks stable. But over time, usage patterns change, new prompt styles appear, and customer issues become more complex. Some responses merely slow down, and some answers start missing the mark entirely.

Nothing breaks dramatically, which is what makes drift hard to catch. Quality erodes gradually rather than all at once. A team without a feedback loop may not see the decline until users already feel it.

### The feedback loop is a decision layer that sits above the observability stack

Observability gives you the raw material: latency, error rates, eval scores, usage patterns, and other signals from the system. But a signal by itself is not yet a decision. One spike may be noise. Another may point to a real problem. A third may be important only if it keeps happening.

The feedback loop sits on top of observability to answer five questions:

**Signals → Triage → Decide → Act → Review**

1. **Signals:** What is the system showing us?
2. **Triage:** What needs attention now, and what can wait?
3. **Decide:** Does the issue need a team fix, a stakeholder review, or no action?
4. **Act:** What correction, guardrail update, or escalation is required?
5. **Review:** Did the response work and does the rule need to change?

Think of it like a control room in a train station. The sensors can tell you where the trains are late, but someone still must decide whether a delay is minor, whether passengers need to be informed, and whether the schedule needs to change. That judgment layer is what makes the system manageable instead of just measurable.

### An SLA names three things, and the thresholds come from somewhere tangible.

Once the feedback loop decides that something matters, the SLA defines what happens when it crosses the line. An SLA is a commitment that makes three things clear:

1. What are we measuring?
2. What counts as a breach?
3. What happens when a breach occurs?

The threshold should never be arbitrary. It should trace back to something tangible:

1. Latency should reflect the user experience expectation identified earlier
2. Availability should reflect how critical the deployment is to the business
3. Quality should reflect the eval results and acceptance criteria already established

That traceability matters because it keeps the SLA defensible. If the number cannot be tied to one of those sources, it is probably just a target someone chose because it sounded reasonable.

**Cost is the expectation that breaks most often after launch.** Production volume routinely runs one to two orders of magnitude above the pilot, so a cost that looked trivial in the proof of concept becomes a five-figure monthly line at scale. Pre-empt it: give the stakeholder a consumption forecast at expected production volume, name the spend-control posture (caching, model tiering, budget alerts), and frame the model-tiering narrative before the first invoice rather than after it.

### Regulated deployments add review checkpoints that run on a schedule

Observability records what happened; the feedback loop determines what to do about it. In regulated deployments, some reviews must happen even when nothing has gone wrong. A healthcare workflow with a documentation obligation may require periodic output audits on a defined schedule. A data-residency deployment may need scheduled confirmation that the environment still meets residency rules. These are design-time obligations rather than tasks to be added later. If they are not built early, they become far more expensive to establish when someone asks for proof.

Build a governance table that maps each signal to its trigger, the Architect's response, and any regulatory checkpoint. The table should exist before launch. It is the mechanism that turns policy into an operating routine.

**Production-signal governance table** *(expandable table)*

| Signal type | Review trigger | Architect action | Regulated-industry checkpoint |
|---|---|---|---|
| Output quality (eval score) | Score crosses the threshold drawn from the eval suite. | Diagnose whether the cause is prompt, data, or model drift, then decide to iterate versus re-architect. | Periodic output audit against the documentation standard, on an established schedule, regardless of score. |
| Latency p95 | Crosses the budget set from user-experience requirements. | Investigate the bottleneck, then tune or escalate to a stakeholder review if the budget itself is wrong. | Usually none, unless latency is masking a logging or traceability gap. |
| Cost per interaction | Crosses the budget envelope agreed in discovery. | Identify the driver, then bring a tradeoff to the stakeholder if the budget needs revisiting. | Usually none, unless cost controls are part of a regulated operating constraint. |
| Data-residency configuration | Scheduled confirmation. | Confirm and record residency posture and flag any drift immediately. | Residency confirmation on the established schedule. |

> **Cost · Complexity · Risk**
>
> - **Cost:** The loop creates an ongoing architect effort. Note that this is cheaper than discovering decline in a quarterly review after every dashboard looked good.
> - **Complexity:** The hardest part is the deciding which signals deserve attention, and which are noise, because observability tooling cannot make that judgment for you.
> - **Risk:** The biggest failure mode is a compliance checkpoint that was never wired to a trigger, allowing a documented-standard violation to run for weeks before a routine review catches it.

*Watch Out · Feedback Loops · 5 min*

## The observability stack that replaced the feedback loop

> **Setup**
>
> An Architect who has built a rigorous observability stack has done the harder technical work. The dashboards are live, the alerts are configured, and the data is flowing. It is easy, and reasonable, to conclude that stakeholder feedback is covered.

### A reconstructed trace: ninety days of alert log against the stakeholder review calendar

The excerpt below places a deployment alert log next to its stakeholder review calendar over a ninety-day window. The alert log shows a sustained drift in output quality across weeks four through seven. The review calendar shows no review that happened in that window. A single row in a feedback-loop governance table would have connected the two. This shows what the gap looks like in the record.

| Window | Observability stack recorded | Stakeholder review calendar | What the loop should have done |
|---|---|---|---|
| Weeks 1-3 | Eval score steady at baseline, with latency and cost nominal. | Launch review held in week 1. | Nominal. No escalation needed. |
| Weeks 4-7 | Eval score drifting down week over week, with error rate flat, so no hard alert is fired. | No review scheduled or held. | A quality-drift trigger should have escalated to an Architect review by week 5, and onward to a stakeholder review once diagnosis confirmed the drift. |
| Weeks 8-12 | Score is still declining, and the stakeholder reports the output is "less useful lately." | Quarterly review finally surfaces it in week 12. | By design, the loop would have caught this seven weeks earlier. |

### The issue: the signals existed, but nothing decided they mattered

Every metric the deployment needed was already being collected. The eval score was visibly drifting downward since week four. What was missing was the decision layer: no governance rule mapped a slow quality drift to a review trigger. The drift never crossed an error-rate threshold, so no alert fired. A drift with no trigger is invisible until a human happens to notice. The stack was measuring the right thing and telling no one it mattered.

> **Why this broke: monitoring is not a feedback loop**
>
> A dashboard collects and displays signals. A feedback loop maps each signal to a trigger, an owner, and a required action. The observability stack collected the signals but had no governance rule mapping any signal to a trigger or owner. Build the governance table that maps each signal to a trigger, an action, and an owner. Include both the slow drifts and the hard failures.

*Feedback Loops · Checkpoint*

## Checkpoint: triage the production signals

Try it now. Here are nine signals from a production deployment. Drag each into the bucket where it belongs: Internal monitoring, Architect review, Stakeholder review, or Noise.

- 1 · Latency p99 ticked up 40ms, still inside budget.
- 2 · Eval score down three weeks running, trend is clear.
- 3 · Scheduled data-residency confirmation is due.
- 4 · One malformed request from a known bad client.
- 5 · Cost per interaction crossed the agreed budget threshold.
- 6 · A 2 a.m. batch job logged a retry that then succeeded.
- 7 · Quarterly output audit against the documentation standard is due.
- 8 · Token usage rose with a known seasonal traffic bump.
- 9 · A new prompt template shipped, and error rate is flat.

*(the four buckets)*

- Internal monitoring
- Architect review
- Stakeholder review
- Noise

*(answer key from the page script: Internal monitoring: 1, 8; Architect review: 2; Stakeholder review: 3, 5, 7; Noise: 4, 6, 9)*

*(feedback on "Check placements" when eight or nine are placed correctly)*

> You triaged the cases well. The two regulated checkpoints went to stakeholder review on schedule, and the in-budget and self-resolving items stayed out of everyone's queue. That filtering is the loop doing its job.
>
> For each of your Stakeholder review placements, name the governance principle that drove it. Write 1–2 sentences per placement, then check against the principles below.

*(shown by "Click to reveal")*

> Signal 3 (scheduled data-residency confirmation): A regulated checkpoint fires on a fixed schedule regardless of any metric. The trigger is the calendar, not a threshold. Signal 5 (cost over threshold): A budget breach changes a decision the stakeholder owns: it crosses a line they agreed to, so it escalates. Signal 7 (quarterly output audit): A required regulated audit fires on schedule and is independent of any technical metric. These three share the same governance principle: the escalation trigger is pre-defined, not reactive.

*(feedback when five to seven are placed correctly)*

> You separated the clear cases. The misses concentrate on the difference between a tracked signal and an escalated one. Recheck whether each item changes a decision someone owns; if not, it's monitoring or noise.

*(feedback when fewer than five are placed correctly)*

> Work one signal at a time: does it cross a threshold someone agreed to, and if so, whose decision does it change? Then place it.

*(feedback on "Skip")*

> Move on if you need to, but triage is the skill the cumulative leans on; come back to it.
