# Wrap-up

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/stakeholder-engagement-lifecycle-gtm/486650/scorm/xdrwlkyjtpf

*Module · Cumulative*

## Cumulative: architect a regulated multi-platform deployment end to end

Here is a self-contained brief. A regional healthcare network with a health-privacy obligation is deploying a clinical documentation assistant across two cloud platforms. The original Architect is rotating off, and the customer's CFO is asking for evidence of business value. Work through the seven decisions in order. Each one builds on the last.

> **The brief**
>
> The network runs across two states. Nurses dictate patient interactions, and the assistant drafts the structured clinical note. A licensed clinician must authorize every note before it reaches the patient record. The deployment carries a health-privacy obligation with an audit-trail requirement and a data-residency rule. The partner is standardized on AWS but runs some non-regulated back-end work on the direct API. You are four weeks into the deployment, and the CFO wants to know what the deployment is worth.

**Decision 1 · Discovery: From the brief, name the must-prove constraint that most shapes the architecture, and write the one requirement row it forces. (Applies the discovery translation framework.)**

*(text box: "Name the must-prove constraint and the requirement row it forces…")*

*(model answer, shown by "Reveal model answer")*

> **Must-prove constraint:** The health-privacy obligation with audit-trail requirement. **Requirement row:** The deployment must produce an auditable record of every model-generated note reviewed by a licensed clinician, traceable to the specific interaction, because the workflow carries a formal proof obligation under a health-privacy regime. Assumption to document: scope confirmed with compliance before design.

**Decision 2 · Tradeoff framing: The network asks for the lowest-latency design. Frame the tradeoff between trimming logging for latency and keeping the audit trail, in three elements including the reversal cost. (Applies the tradeoff translation map.)**

*(text box: "Name the gain, the give-up, and the reversal cost…")*

*(model answer, shown by "Reveal model answer")*

> **Gain (trim logging):** Faster perceived response; smoother clinician workflow. **Give up:** Per-interaction audit detail required to satisfy the health-privacy obligation. **Reversal cost:** Once the system is built around the latency gain, restoring logging requires a redesign of the interaction layer, and any gap period creates a compliance exposure that must be disclosed and remediated.

**Decision 3 · Feedback loop: Define one governance-table row that maps the required output audit to a stakeholder-review trigger on schedule, independent of any metric. (Applies the feedback-loop governance table.)**

*(text box: "Name the signal, trigger, owner, and action…")*

*(model answer, shown by "Reveal model answer")*

> **Signal:** Periodic output audit against health-privacy documentation standard. **Trigger:** Calendar-based (quarterly, per regulatory obligation), fires regardless of eval scores or error rates. **Owner:** Compliance lead. **Action:** Stakeholder review with audit record submitted to compliance officer.

**Decision 4 · Documentation: Name the one decision-log row whose absence would let your successor reverse a compliance-load-bearing choice and state the rejected alternative it must carry. (Applies to the documentation completeness checklist.)**

*(text box: "Name the decision row and the rejected alternative it must carry…")*

*(model answer, shown by "Reveal model answer")*

> **Decision row:** Context strategy, explicit in-region execution via Bedrock, not a global endpoint. **Rejected alternative:** Global Bedrock endpoint for simpler configuration. **Tradeoff named:** Simpler setup versus data-residency compliance. **Why load-bearing:** A successor who doesn't see this rationale will revert to global configuration to solve a performance issue and break residency, exactly as in the financial-services postmortem.

**Decision 5 · Entry point selection: Pick the primary and secondary entry points given AWS standardization, a strict obligation, and a residency rule, and name the configuration step that prevents the common residency failure. (Applies the Entry-point decision matrix.)**

*(text box: "Name the primary and secondary entry points and the configuration step…")*

*(model answer, shown by "Reveal model answer")*

> **Primary:** AWS Bedrock, configured for explicit in-region execution (not global endpoint), because the partner is AWS-standardized and the residency rule governs. Verify the specific compliance requirement (HIPAA BAA or data sovereignty) is satisfied by the Bedrock configuration in use. **Secondary:** Direct API for non-regulated back-end tasks where newest features matter and no residency rule applies. **Configuration step:** Set the region parameter explicitly in the Bedrock client, do not rely on default endpoint resolution.

**Decision 6 · Outcome document: Name the before-and-after business metric and the auditable control that make the document usable for the CFO's expansion case. (Applies the customer outcome documentation template.)**

*(text box: "Name the before/after metric and the auditable control…")*

*(model answer, shown by "Reveal model answer")*

> **Before metric:** Average time from nurse dictation to completed, clinician-authorized clinical note (baseline measured before deployment). **After metric:** Same metric post-deployment, using the same measurement definition. **Auditable control:** The clinician-authorization log, every note has a timestamped authorization record tying the clinician, note, and interaction, making the before-and-after comparison auditable rather than asserted.

**Decision 7 · Phase transition: Name the artifact that gates the next phase transition for this brief and judge whether that gate is satisfied. (Applies lifecycle-phase gating.)**

*(text box: "Name the gate artifact and judge whether it is satisfied…")*

*(model answer, shown by "Reveal model answer")*

> **Gate artifact:** The outcome document with before-and-after metric, auditable control, and measurement owner named, this gates the transition from the current deployment phase to the expansion decision the CFO is being asked to make. **Judgment:** The gate is not yet satisfied at week four, the before metric exists from baseline, but the after metric requires enough post-deployment runtime to measure. The outcome document cannot be completed until sufficient data has accumulated. The correct action: name the measurement owner, confirm the control is logging, and schedule the outcome document completion at a defined post-launch milestone.

*(feedback on "Mark all decisions complete", enabled once all seven boxes are filled)*

> All seven decisions complete. Feedback accumulates across the seven decisions. The human-authorization gate named in decision one constrains the latency tradeoff in decision two. The audit obligation in the feedback-loop row in decision three is the same one the documentation row in decision four must preserve and the outcome control in decision seven must be made auditable. The residency rule that decides the platform in decision five is the must-prove constraint surfaced in decision one. A learner who treats the seven as independent will produce a design whose pieces contradict each other, and the compounding feedback names exactly where.

*Module · Recap · 3 min*

## Recap: five things that hold across everything here

### Key takeaways

01. **Structured discovery**

    Run discovery as a four-category process, translate every preference into a constraint, and write each item as a requirement row with its assumption labeled, so the design traces to the business case.

02. **Communicating tradeoffs and GTM**

    Present every tradeoff in three elements including the reversal cost. **Partner Track** [Partner-Track Relevant, not tested by the Architect exam] Design the demo against the buyer's real scenario with limitations identified first, and walk into joint scoping with requirements, candidate patterns, and open questions in hand.

03. **Feedback loops and SLA management**

    Build the decision layer that maps signals to trigger actions to owners, set SLA thresholds from their real sources, and wire regulated checkpoints to run on a schedule.

04. **Documentation for handoff and audit**

    Write the decision, the rejected alternatives, and the tradeoff each resolved while you still hold the reasoning, and carry the control register forward as evidence a reviewer will accept.

05. **Entry point selection and outcomes**

    Choose the route on latency, compliance, and cost with an entry-point-responsibility map for multi-entry-point designs, and capture the before metric, the auditable control, and the reuse note so the outcome document justifies expansion.

### Sources

- Building with the Claude API (Skilljar): stateless request lifecycle, system prompts, evals and graders, tool use, RAG, prompt caching, code execution.
- Claude 101 (Skilljar): general Claude capabilities and everyday-use framing. (Claude 101 does not carry model-family or context-window teaching per the live catalog; those concepts trace to platform documentation; verify the current model lineup at publish time.)
- AI Capabilities and Limitations (Skilljar): the four-properties decision lens carried forward from earlier modules.
- [platform.claude.com/docs](https://platform.claude.com/docs): model names, platform capabilities, route availability, residency configuration. Re-verify at build.
- [anthropic.com](https://anthropic.com) partner program documentation: partner GTM stage definitions, IP-contribution protocols.
- Anthropic Applied AI team documentation: joint-scoping engagement structure and preparation inputs.

*Wrap-up · Reference*

## Glossary

The key terms used across this module, in alphabetical order. Click a term to expand its definition.

*(each term expands to its definition; all are written out)*

#### Control register

The table carried forward from the regulated-deployment work that maps each regulatory obligation to a technical control, an accountable owner, and an evidence artifact a reviewer can inspect. In documentation it becomes the living record that governs the deployment's production life.

#### Decision log (with rationale)

A record of each architectural choice that captures not just the decision but the alternatives rejected and the tradeoff each resolved, so a successor does not reverse a load-bearing choice for an understandable wrong reason.

#### Deployment lifecycle

The phases a deployment runs through: discovery → design → handoff → monitoring → iteration. Discovery and tradeoff framing do the discovery-and-design work, the feedback loop is monitoring-and-iteration, documentation is handoff, and entry-point selection with the outcome document closes the loop. Identifying the phase a decision belongs to is what lets you judge when one phase is ready to move to the next.

#### Discovery

A structured elicitation, not a conversation: a three-step filter of listen, translate, and write down that turns a stakeholder's business goal into requirements, assumptions, and constraints the design can be built and measured against.

#### Documentation completeness

The test of whether a competent Architect who was not in the room can make a safe change after reading the document. It requires the decision, the rejected alternatives, the tradeoff each resolved, the owner, and the evidence artifact, and assumptions labeled as assumptions.

#### Entry-point-responsibility map

A documented record of which Claude entry point (direct API, Claude Code, Bedrock, Vertex, Microsoft Foundry) owns which task and why, written before integration begins. It prevents the common multi-platform failure of an entry point chosen for one task quietly taking on another because the routing was never documented.

#### Evidence artifact

Concrete proof that a control is operating, a signed agreement, a configuration screen, an authorization record, or a returned log query. A control asserted in a design document with no artifact is a claim, not proof.

#### Feedback loop

The decision layer that sits above the observability stack and answers Signals → Triage → Decide → Act → Review, mapping each signal to a trigger, an owner, and an action. Monitoring collects signals; the feedback loop decides which ones change behavior and whose.

#### Governance table

The pre-launch table that maps each production signal to its review trigger, the Architect's action, and any scheduled regulated checkpoint. It is the mechanism that turns policy into an operating routine and must exist before launch.

#### Joint scoping

A working session with the Anthropic Applied AI team to refine choices and resolve specialist questions. You arrive with a documented view of requirements and constraints, a proposed pattern or candidate set with tradeoffs named, and a short list of open questions only the Applied AI team can answer.

#### Limit placement

Deciding in advance which one or two limitations a demo will name, and framing them as intentional scope boundaries. In regulated settings an upfront, clearly scoped boundary signals rigor, while a discovered or deflected limitation erodes confidence.

#### Outcome document

The artifact that makes a deployment's value legible to a sponsor who was not on the build. Six fields: the use case with scope boundary, the metric before, the metric after, the auditable control, the measurement owner, and the reuse potential. The before-and-after business outcome and the reuse notes are what make it reusable IP rather than a technical record.

#### Requirement vs assumption

A requirement traces to something the stakeholder actually said; an assumption is something the design takes for granted that was never stated. An unsourced assumption is the most dangerous kind, because nobody remembers deciding it.

#### Reversal cost

What it costs to undo a decision after the system has been built around it, the third element of a tradeoff presentation. It is the element most presentations omit and the one that most often changes the meeting, turning "what is the better technical answer?" into "what is the better business choice?"

#### Scenario-specific demo

A demo built against the buyer's own workflow, data shapes, and constraints, it answers "what does this do with my problem?" rather than a capabilities demo's "what can this system do?" Only the scenario-specific demo creates confidence rather than mere interest.

#### SLA (Service Level Agreement)

A commitment that names what is measured, what counts as a breach, and what happens when a breach occurs. The thresholds trace to a tangible source, the user-experience expectation, the deployment's business criticality, or the eval acceptance criteria, rather than an arbitrary target.

#### Tradeoff framing

Presenting an architectural decision in terms a stakeholder can act on: what the choice gains, what it gives up, and what a reversal costs once the system is built around it (plus, in regulated settings, what it does to the compliance posture). The goal is to make an informed decision possible, not to deliver a verdict.

#### Translation (discovery)

The core discovery move: converting a stakeholder preference ("seamless," "fast," "simple") into a testable, bounded constraint by asking what would break the experience, what the user must never notice, and what must still be true when something goes wrong.

#### Translation table

The output of discovery: one row per item capturing the stakeholder statement as said, the implied constraint, the required architectural decision, and any assumption being documented until it is confirmed. One row per item keeps the reasoning intact as work moves from discovery into design.
