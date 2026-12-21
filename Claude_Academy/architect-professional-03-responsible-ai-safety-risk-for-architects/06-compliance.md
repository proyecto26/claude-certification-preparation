# Compliance

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/responsible-ai-safety-risk-for-architects/486649/scorm/2djkkvsc65iuq

*Teaching · Compliance · 10 min*

## Turning each compliance obligation into a control with evidence

The compliance layer of the integration model used the governing obligation as a pre-filter: HIPAA, GDPR, FedRAMP, attorney-client privilege, or a data-residency policy each ruled delivery routes and entry points in or out before cost or engineering preference entered the conversation. That work gets you to an entry point and a route that survives the obligation, but the next step is narrower and harder. Each surviving obligation must now become a control with a named owner. A reviewer does not treat a compliant entry point alone as proof that the rule is being followed. They also ask who owns the control and what evidence shows its holding in practice.

### A regulation states an outcome, but you supply the control and the proof it is operating

Frameworks such as GDPR, HIPAA, and FedRAMP state outcomes, not implementations. They say what must be true: that protected data must be handled a certain way, that access must be controlled, and that processing must happen in an authorized environment, but they leave the technical control to you. Each obligation becomes three things you own: a specific technical control that achieves the outcome, an owner accountable for it, and an evidence artifact that shows it is live. Always remember to include the evidence artifact; this is what the reviewer will check and is the most often missed.

### Mapping obligations to controls, owners, and evidence

**Mapping obligations to controls, owners, and evidence**

| Obligation (framework) | Technical control | Evidence a reviewer accepts | Owner |
|---|---|---|---|
| **Protected health data handled under an agreement (HIPAA)** | Use only a HIPAA-ready Enterprise plan or first-party API configuration covered by a signed Business Associate Agreement, with HIPAA compliance enabled and only eligible features in scope. | The signed BAA and the admin setting showing HIPAA compliance enabled, plus the eligible-feature list. | Security lead |
| **US government workload at the required impact level (FedRAMP)** | Deliver through an Anthropic-documented authorized route that meets the required impact level, not a non-authorized entry point. | The authorization record for the chosen route and confirmation that the workload runs exclusively on it. | Platform owner |
| **Data handled and stored in an approved region (data residency)** | Configure supported regional processing and storage for the approved region, and validate whether logs, caches, monitoring, and retention paths remain within the approved boundary. | The residency configuration and a data-flow record showing where every copy lives. | Data owner |
| **Decisions reconstructable on demand (transparency, cross-framework)** | The decision logging built in the fairness cluster, retained and queryable for the required period. | A sample reconstruction of one decision from the live log. | Architect |

> **Training use vs retention, two distinct claims**
>
> Do not collapse training use and retention into the same claim: data may be excluded from model training by default while still being retained or monitored for logging, abuse prevention, legal compliance, or configured audit purposes.

### The evidence artifact is what makes the handoff effective

The constraint-elimination reasoning from the integration work carries forward here. Back then you eliminated delivery routes that could not survive a constraint. Now you record, for each obligation, the control that satisfies it and the artifact that proves it.

A security and legal reviewer accepts proof that a control is live: a signed agreement, a configuration screen, an authorization record, or a returned log query. What they do not accept is a design document that identifies a control with no owner and no evidence; a control no one can demonstrate is indistinguishable from one that is not running.

> **Cost · Complexity · Risk**
>
> **Cost:** Producing and maintaining evidence for every obligation is ongoing work. Configurations drift and artifacts go stale, so the register is revalidated on a regular cadence.
>
> **Complexity:** A control, an owner, and a living evidence artifact per obligation is more governance than an entry point choice, and it spans security, legal, and platform owners who each must agree on who holds what.
>
> **Risk:** A control specified with no owner and no evidence is invisible at the audit. It can stop operating with no one accountable, and the gap surfaces in review rather than in design, which is the most expensive place to find it.

*Watch Out · Compliance · 3 min*

## When passing entry point selection feels like finishing compliance

> **Setup hook**
>
> Passing the constraint pre-filter and being able to prove compliance are two different things. The pre-filter gives you a clean signal. Choosing a delivery route that survives HIPAA, GDPR, or FedRAMP produces an immediate, visible result: the route is allowed, the entry point is cleared, the design can move. Proving that each obligation is being met produces nothing visible at design time, because the proof is an artifact you must build, attach to an owner, and keep alive as configurations change. That gap is easy to miss, because the moment that feels like a finish line and the moment a reviewer checks are often months apart.

### A deployment that chose the right route but produces no proof

A team selected a compliant delivery route for a regulated workload and treated compliance as settled. They had mapped obligations to controls once, at design time, in a document. No owner was attached to the controls, and no logging was wired to show any control was operating.

The data residency obligation is where the failure concentrated. The control was correct on paper: processing pinned to the approved region. However, months later a logging configuration changed and started writing request metadata to a store in a second region. Nothing identified the change, because no one owned residency control and no artifact tracked where data was landing. The gap surfaced at the audit, not at design, when a reviewer asked for evidence that data stayed in-region and the team had a design document instead of a data-flow record.

> **Why this broke**
>
> Surviving the pre-filter was mistaken for establishing compliance. A compliant route is a prerequisite, not proof. Each obligation needs a control, a named owner, and a living evidence artifact that is revalidated as the deployment changes. The residency control in this story was real at design time and silently false in production, and nothing caught the difference because no artifact was watching it.

*Checkpoint · Compliance · 3 min*

## Justify the control choice

**Try it now.** You are given one compliance obligation for a regulated deployment. Pick the technical control that evidences it, then select the single load-bearing reason a security and legal reviewer would accept that control as proof. You pass only when both land: the control must fit the obligation, and you must name why it counts as evidence a reviewer can inspect.

**Obligation:** Protected health data must be handled under a formal agreement (HIPAA).

- **A.** A HIPAA-ready plan or first-party API under a signed BAA, because the signed agreement plus the enabled configuration is the artifact a reviewer can inspect as proof.
  - **Correct.** You matched the control to the obligation and named the evidence that makes it count. Control plus inspectable artifact is what a reviewer signs off on.
- **B.** A HIPAA-ready plan under a signed BAA, because the model is instructed to handle health data carefully.
  - **Right control, weak rationale.** The control fits, but the reason you picked isn't what survives an audit. Name the artifact the reviewer can inspect: the signed BAA plus the enabled configuration, not the intent behind the control. Then choose again.
- **C.** A model-based content filter on health terms, because it catches sensitive data at runtime.
  - **Not quite.** Either the control doesn't evidence this obligation, or the reason isn't what a reviewer accepts. A control with no inspectable artifact is a claim, not proof. Re-check what the reviewer can verify. Try again.

*(Feedback on "Skip for now")*

> **Skipped** You can skip, but the cumulative assembly asks you to defend control choices across a full deployment, so working this one now pays off there.
