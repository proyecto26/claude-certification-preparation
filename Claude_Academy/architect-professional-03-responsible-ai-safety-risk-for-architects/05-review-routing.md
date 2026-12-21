# Review routing

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/responsible-ai-safety-risk-for-architects/486649/scorm/2djkkvsc65iuq

*Teaching · Review routing · 10 min*

## Routing decisions to people by stakes, not by volume

Decision logging gave you a record of what each automated decision was based on: the inputs it saw, the path it took, and the output it produced. A logged decision can be explained after the fact, but a log alone does not decide which decisions a person should weigh in on before they take effect. A log explains decisions after the fact. A routing rule stops the wrong ones from taking effect at all. You will work out which decisions warrant a human review step and what that reviewer must see on the screen to make the call quickly. The log you have already built is the raw material for that view, so this is a matter of deciding what to surface from it and when, rather than instrumenting the system again from the start.

### What sets the stakes of a decision

Think of human review as a budget: you have a finite amount of reviewer attention, and you must focus it on the highest-stakes items. The following variables work together to set the stakes of a decision.

- **Reversibility** is how easily a wrong decision can be undone.
- **The cost of a wrong decision** is what the mistake causes if it goes through uncorrected. These two set the stakes of the decision: a choice that is hard to reverse and expensive when wrong is high stakes, regardless of how the system arrives at it.
- **Confidence** is the third variable that sits on top of the other two. It is the score the system produces about its own output, and it is useful only to the degree it is calibrated, because a model can be confidently wrong. Confidence does not change the stakes of a decision; it estimates how likely this output is to be wrong, which tells you how much of your volume should be routed to a person for review.

Combine these variables into one rule: route decisions to a person when they are low-confidence and either irreversible or high-cost; let confident, reversible, low-cost decisions through. A confident, easily reversed, low-cost decision can usually run without a human. A low-confidence, irreversible, high-cost decision almost always needs human review.

The decisions that consume your review budget are the ones where these variables disagree. A case can be high cost but easily reversed, or low confidence on something trivial to undo. When they conflict, give greater weight to cost and reversibility, because they determine the consequences of a mistake. Let confidence decide how much of that high-stakes volume you can safely let through unreviewed. Routing on confidence carries one assumption worth identifying: the confidence signal must be calibrated for the rule to hold, and confirming that calibration is a task of its own.

### Where the human sits is a tradeoff between safety and speed

Once a decision is routed to a person, you choose where they sit in the flow. Involving a human earlier is safer and slower.

| Placement | What it gives you | What it costs |
|---|---|---|
| **Pre-action approval** | The action cannot take effect until a person approves it, so nothing irreversible happens unreviewed. | It adds latency to every routed decision and a person must be available, so it does not scale to high volume. |
| **Post-action audit** | The action runs immediately and a person reviews it afterward, so throughput stays high. | A wrong action has already taken effect by the time it is caught, so it only suits reversible, lower-cost decisions. |
| **Sampled review** | A fraction of decisions are reviewed to monitor quality without slowing the overall process. | A bad decision can slip through unsampled, it monitors the system rather than guarding individual outcomes. |

### What the reviewer sees decides whether review is accurate

A reviewer who cannot see why a decision landed in their queue may approve without reviewing with the judgement it needed. Ensure your reviewers have three things: the inputs that drove the decision, the model's output, and the reason it was flagged. Without this reason, they cannot tell the difference between an edge case and routine traffic. Without the inputs, they cannot tell if the output is correct. What you put in front of the reviewer determines whether the review is accurate.

Anthropic's research on agent autonomy found that requiring sign-off on every action adds friction without meaningful safety gain. A better approach is to have a person monitor what is happening and step in when needed. One Anthropic pattern in agent workflows is to reduce per-step approvals and move review to higher-value checkpoints such as plan review or exception handling, to avoid consent fatigue; the exact review design depends on the risk of the workflow. Without this discernment, consent fatigue can happen. Consent fatigue is when a system asks for approval dozens of times in a row, and reviewers start clicking through and approving items without reading or providing the quality of review needed. That pattern is what led to plan-level review in Claude Code, where a person approves the plan rather than each step. Verify current framing against anthropic.com/research/measuring-agent-autonomy and anthropic.com/research/trustworthy-agents at publish time.

### Diligence: the competency behind human review

Diligence is one of the four AI Fluency competencies: ensuring responsible AI collaboration. Applied to deployment, it means maintaining explicit human accountability checkpoints, recognizing when automation pressure is eroding oversight, and auditing workflows for gaps where AI acts without review, especially as automation scales.

For agent workflows, the routing rule becomes a checkpoint pattern: a gate that pauses execution for human review based on that task's risk and reversibility. Place a gate before any irreversible or high-stakes action an agent would otherwise take autonomously, and sample lower-stakes actions instead of gating each one. This is the same gate vocabulary that multi-agent design depends on.

> **Cost · Complexity · Risk**
>
> **Cost:** Pre-action review adds latency to every routed decision and needs reviewer time, which is a recurring operating cost.
>
> **Complexity:** Routing logic, a reviewer interface that shows inputs and flag reasons, and three placement paths are more complex to build than a single review queue.
>
> **Risk:** Routing by volume rather than stakes either overwhelms reviewers and risks review quality degradation, or allows a high-stakes, irreversible action with no gate at all.

*Watch Out · Review routing · 3 min*

## When routing everything to review makes review meaningless

> **Setup hook**
>
> Deciding which decisions count as high stakes takes judgment, and sending everything to review removes that crucial step. It might feel like the conservative default: it is easy to defend to a compliance reviewer or an auditor, and it requires no call about where the stakes sit. Routing everything feels like the safe answer precisely because it spares you from drawing the line.

### A short transcript of a handoff that was sloppily reviewed

A reviewer's queue is rarely seen until it fails. The pattern below shows what happens when a system routes every output to a person and gives that person nothing to review against. Two separate things go wrong at once, and the dialogue surfaces both: the volume is more than anyone can read, and each item arrives stripped of the context that would let the reviewer judge it.

> **Reviewer:** *There are four hundred items in my queue today. Same as yesterday.*
>
> **Lead:** *Are you reading the inputs on each one?*
>
> **Reviewer:** *There's no way. I get the output and an approve button, that's it. I don't even see the inputs, or why this one landed with me. After the first hour I have to just hit approve to keep up with the pace.*

The design sent all outputs for review and gave the reviewer the output alone, with no inputs and no flag reason. The volume made careful review impossible, and the missing context made it pointless, so review collapsed into approval. A high-stakes decision in that queue got the same routine approval as a trivial one.

> **Why this broke**
>
> Two independent failures stacked here, and either one alone is enough to cause review to become sloppy.
>
> **The first is volume.** When the number of items routed to a person exceeds what they can read in the time they have, oversight that covers everything reviews nothing, because the reviewer disengages to keep up. The fix is the routing rule: send decisions to a person by stakes, using confidence, reversibility, and cost, so the queue holds only the decisions that warrant attention rather than all of them.
>
> **The second is missing context.** A reviewer who sees only the output and an approve button has nothing to check the output against, so even a short queue is hard to accurately judge. The fix is to shift what sits in the reviewer's view: surface the inputs the decision was based on and the reason the item was flagged, so the reviewer can see what they are being asked to weigh.
>
> If you only fix one of these failures, it's still possible for the review to fail. A small queue with no context and a well-built reviewer view drowning under volume both fail.

*Checkpoint · Review routing · 3 min*

## Build the review-routing rule

**Try it now.** A routing rule has three controls: a confidence threshold, the cost of a wrong answer, and a reversibility setting. The goal is to route high-stakes, low-confidence decisions to a person before they take effect, while keeping the review queue under the reviewer ceiling. Choose the rule that meets both targets at once.

- **A.** Route everything below a high confidence threshold to review, regardless of stakes.
  - **Not quite.** Overflows the queue and recreates the rubber-stamp problem; it routes by volume, not stakes. Let stakes drive routing and confidence set the volume. Try again.
- **B.** Route decisions that are low-confidence AND either irreversible or high-cost to pre-action review; let confident, reversible, low-cost decisions through.
  - **Correct.** Both targets met. The rule routes by stakes, catching the decisions that warrant a person, while keeping the queue small enough that review stays meaningful. Stakes (cost and reversibility) drive routing; confidence decides how much of that stake-weighted volume you can safely let through.
- **C.** Route by confidence alone, set low enough to keep the queue small.
  - **Not quite.** Lets an irreversible, high-cost decision through unreviewed; meets the load target but breaches safety. Let stakes drive routing and confidence set the volume. Try again.
- **D.** Send every decision to review to be safe.
  - **Not quite.** The queue overflows and review stops being meaningful. Let stakes drive routing and confidence set the volume. Try again.

**Now complete this step: In 1–2 sentences, name the single deciding control, what makes a low-confidence case still route to a person even when confidence is within tolerance?**

*(answer box hint)* Type your answer…

> **Model answer**
>
> Reversibility and the cost of a wrong answer are the deciding controls, not confidence. Confidence filters the volume you route, but it does not change the stakes of the decision. A case can be confident and still route to a human if it is irreversible or high-cost enough to warrant it.

*(Feedback on "Skip for now")*

> **Skipped** Move on if you need to, but come back before the cumulative task.
