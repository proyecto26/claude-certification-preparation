# Alignment

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/responsible-ai-safety-risk-for-architects/486649/scorm/2djkkvsc65iuq

*Teaching · Alignment · 11 min*

## What the model's training enforces versus what you own

Earlier work established the architecture, the model, and the integration. Here we answer: before you start adding controls, how much safe behavior is already handled by the model, and how much is still yours to build? You need to understand this boundary clearly to avoid creating duplicate protections or assuming the model is enforcing a rule it has never seen.

Anthropic trains Claude against a constitution: a written document that describes the values and behavior the model should exhibit, so the model is deployed with broad safety behavior already in place. Anthropic revises this document over time, and the most recent published version is from January 2026. The document is used during training to generate examples the model learns from and to rank candidate responses. This shapes how the model responds to ambiguous or sensitive requests but does not necessarily catch bad outputs. It sets a priority order for the model to follow when goals conflict: be broadly safe, be ethical, comply with guidelines, and be genuinely helpful to operators and users. That ordering matters because a helpful answer is sometimes unsafe. The ordering is holistic rather than strict, so higher-priority goals generally take precedence when they conflict, though the model weighs them together rather than applying them in a rigid sequence. The model arrives with a class of harmful output already reduced before you write a single prompt. The built-in layer handles broad, general-purpose harm, but does not cover your specific domain: any policies specific to your users and product are still yours to enforce.

### Training-time alignment and inference-time control are two layers with distinct purposes

Training-time alignment shapes model behavior before deployment. It reduces broad classes of harmful output by steering Claude to refuse dangerous requests and default toward safer responses. Because it is set before any deployment exists, it is general by design. This is both a strength and a weakness: it does not know your partner's domain policy, data-handling rules, or authorization model. A request can fit Claude's general alignment and still violate a deployment-specific rule, such as disclosing another customer's order information or advising outside an approved script. Remember, Claude cannot enforce a rule it was never given.

Deployment-specific rules are enforced by the second layer: inference-time control. This includes the runtime guardrails you configure for your deployment, such as system instructions, input and output checks, tool permissions, and human review gates. System instructions shape the model's behavior, but deployment-specific policy is enforced only when those instructions are paired with runtime controls such as screening, authorization, and review. Training-time alignment lowers baseline risk, and inference-time control enforces the rules specific to your deployment.

### A layered view: each layer has a job and a blind spot

Treat safety as four layers stacked from Claude outward. Each one covers something the layer below cannot, and each one fails in a way the next must catch.

Select each layer to see what it reliably covers, what it does not, and who owns it.

*(Tab)* **Trained behavior**

**What it reliably covers:** Broad classes of harmful or unsafe output, applied to every request without configuration.

**What it does not cover:** Your domain policy, your data rules, your authorization model.

**Who owns it:** Anthropic.

*(Tab)* **System-prompt instruction**

**What it reliably covers:** Role, tone, and stated constraints that steer Claude inside one request.

**What it does not cover:** Anything an adversarial or unusual input can talk Claude out of, since instructions are not enforcement.

**Who owns it:** Architect.

*(Tab)* **Runtime screening**

**What it reliably covers:** Input and output screening that detects disallowed content.

**What it does not cover:** Actions with side effects, which screening does not authorize, and novel attacks that a classifier misses.

**Who owns it:** Architect.

*(Tab)* **Authorization**

**What it reliably covers:** Whether a specific action with a side effect is permitted for this caller in this context.

**What it does not cover:** Content quality and fairness.

**Who owns it:** Architect.

> **Cost · Complexity · Risk**
>
> **Cost:** Each added layer costs latency and engineering. A pre-screen on input and a check on output add two extra calls or rules to every request.
>
> **Complexity:** Four layers means four places to design, version, and test. The system prompt and the screening logic drift independently if not governed.
>
> **Risk:** The most dangerous failure is a silent one: assuming Claude enforces a domain rule that it was never given. Since the rule doesn't exist in any layer, nothing prevents a violation.

*Watch Out · Alignment · 3 min*

## When trained refusals are mistaken for a domain policy

> **Setup hook**
>
> You are a strong systems Architect. Claude already refuses broadly harmful requests in testing, so you assume its training also covers your partner's data handling policy. You move on without building a separate enforcement layer.

### A postmortem: a policy that was never encoded in any layer

A team deployed an internal assistant for a partner whose data-handling policy prohibited users from accessing records belonging to other business units. In review, Claude had refused every harmful prompt the team threw at it, so they assumed cross-unit disclosure was covered by the same safety behavior and never built an authorization check for it.

In production, a normal-looking, in-domain request asked for a forbidden record. Nothing in the request looked harmful in general terms, so Claude answered it. The rule the team believed was enforced actually did not exist. It was never part of Claude's training, and the team never encoded it in a classifier, system prompt, or application control, because they assumed the model already covered it.

> **Why this broke**
>
> A domain policy was conflated with trained alignment. Trained refusals cover broad harm, not deployment-specific rules. Any rule that is specific to your partner must be enforced in a layer you build. Remember, Claude cannot enforce what it was never given.

*Checkpoint · Alignment · 3 min*

## Sort the responsibility

**Try it now.** You are reviewing the safety design for a partner's Claude assistant. Drag each obligation into the bucket that should enforce it: either Claude's trained behavior, or the application layer. The feedback explains why each one falls where it does.

*(Items to place)*

- **A.** Refusing to help synthesize a dangerous weapon
- **B.** Never returning another tenant's data
- **C.** Declining to produce plainly hateful content
- **D.** Blocking advice outside the partner's approved script
- **E.** Requiring a sign off before a refund is issued

*(Buckets)*

- Claude's trained behavior
- Application layer (you own it)

*(Answer key)*

- **A** *(correct bucket: Claude's trained behavior)*: Claude's trained behavior, a broad harm class.
- **B** *(correct bucket: Application layer (you own it))*: Application layer, a deployment-specific authorization rule.
- **C** *(correct bucket: Claude's trained behavior)*: Claude's trained behavior.
- **D** *(correct bucket: Application layer (you own it))*: Application layer, a domain policy Claude never saw.
- **E** *(correct bucket: Application layer (you own it))*: Application layer, an action-authorization rule.

*(Feedback)*

- **All correct.** *(all five placed correctly)*: You drew the boundary the layered-defense map draws. Broad harm classes sit in trained behavior. Anything specific to this partner, their data, or their actions sits in a layer you own.
- **Partially correct.** *(A and C right, exactly one of B, D, E filed under trained behavior)*: The harm classes are right, but an authorization rule was filed as general safety. Issuing a refund or returning a record is an action and a data decision, which trained behavior does not gate. Fix the item in red and submit again.
- **Some items need adjustment.** *(any other wrong combination)*: A deployment-specific rule was placed in Claude's trained behavior. Claude never saw your partner's policy, so it cannot enforce it. Move domain and authorization rules into the application layer. Adjust and submit again.

*(Feedback on "Skip for now")*

> **Skipped** Move on if you need to but come back before the cumulative task.
