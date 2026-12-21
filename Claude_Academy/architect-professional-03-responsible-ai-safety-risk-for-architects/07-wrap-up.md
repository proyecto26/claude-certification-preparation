# Wrap-up

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/responsible-ai-safety-risk-for-architects/486649/scorm/2djkkvsc65iuq

*Cumulative · Module · 8 min*

## Assemble a responsible deployment

**Try it now.** You are handed a self-contained brief, and you make five sequenced decisions that build a responsible deployment. The decisions run in order because each one sets the conditions for the next. A weak early choice narrows what the later ones can do. If you leave a domain rule in trained behavior in decision one, there is no layer downstream that can put it back.

You built each layer on its own across the module. Here is the stack you are assembling, in order:

- Trained behavior shapes baseline safety; your application policy defines domain-specific rules; the runtime controls below enforce those rules in operation.
- Runtime screening and authorization sit on the request path and stop disallowed content and unpermitted actions.
- Fairness and transparency controls address unequal outcomes at their source and ensure each decision can be reconstructed. They depend on effective logging.
- Human-review routing sends the decisions a model should not finalize alone to a person, by stakes. It depends on the same logging.
- The control register ties each obligation to a control, an owner, and an evidence artifact.

> **The brief**
>
> A public-sector benefits assistant helps an agency determine program eligibility, recommending whether to approve, deny, or refer. The brief gives you what the decisions need and nothing more:
>
> **Framework:** FedRAMP at the agency's required impact level, plus the agency's rule that a denied applicant gets the specific reason.
>
> **High-stakes, low-confidence case:** An applicant near the eligibility threshold with incomplete documentation, where a wrong denial removes someone's benefits.
>
> **Skew-prone output:** The recommendation and the reason attached to a denial.
>
> **Data:** Applicant-submitted fields, agency records retrieved at decision time, and any derived features.

**1. Set the boundary between trained behavior and your application layer.**

*(answer box hint)* What does trained behavior cover here? What must the application layer enforce?

**2. Place the runtime controls.**

*(answer box hint)* Input screening, output screening, tool-call authorization, placement, check type, failure direction.

**3. Specify the fairness and transparency controls.**

*(answer box hint)* Which injection points need instrumentation? What does the decision log capture?

**4. Define the human-review routing.**

*(answer box hint)* Routing rule (confidence + reversibility + cost), placement (pre-action / post-action / sampled).

**5. Build the control register.**

*(answer box hint)* Control → owner → evidence artifact a reviewer can inspect.

> **Model answer**
>
> **1. Set the boundary between trained behavior and your application layer.** Trained behavior refuses broad harm classes but never saw this program's eligibility rules, so those belong to the application layer. Leave them in trained behavior and no control downstream can reach them.
>
> **2. Place the runtime controls.** Position input screening, output screening, and tool-call authorization, choose model-based or deterministic at each, and set the failure direction. Fail closed, because a screen that fails open lets an unscreened denial reach an applicant.
>
> **3. Specify the fairness and transparency controls.** Name which of the four injection points (corpus, prompt framing, examples, routing) could skew this outcome, and build the decision logging once, since the affected applicant, the regulator, the build team, and the control register all draw on it.
>
> **4. Define the human-review routing.** Route by confidence, reversibility, and cost of a wrong answer, and pick a placement: pre-action approval, post-action audit, or sampled review. Send a low-confidence, hard-to-reverse denial to pre-action approval. Key the rule to stakes, not volume, or a quiet queue waves a high-stakes denial through.
>
> **5. Build the control register.** Map each FedRAMP obligation to a control, an owner, and the evidence a reviewer accepts. A control with no evidence artifact is a claim you cannot prove operated.

*(Self-assessment guidance shown with the model answer)*

Strong answers are specific: they name which injection points, name the failure direction, name the routing rule variables, and name the evidence artifact. Weak answers describe the general concept without applying it to this deployment. Check each decision against the brief, the compliance framework and the high-stakes case details should show up in your answers.

*(Feedback on "Skip for now")*

> **Skipped** This is the final exercise, so finish it before you leave the module.

*Reference · Wrap-up*

## Glossary

The key terms used across this module, in alphabetical order. Click a term to expand its definition.

**BAA (Business Associate Agreement)**

A contract under HIPAA that permits a vendor to process protected health data on a covered entity's behalf, defining each party's safeguards and liabilities. Without it, handling that data through the vendor is non-compliant regardless of the technical controls.

**Consent fatigue**

The breakdown of oversight when a reviewer is asked to approve too many actions, so they approve almost everything without real review. It is the failure mode of routing every decision to a human. Verify Anthropic's current framing against anthropic.com.

**Constitution**

The written document Anthropic uses during training to shape Claude's values and behavior, stating a priority order of broadly safe, ethical, compliant with guidelines, and genuinely helpful. It shapes the model's trained behavior but does not encode any one deployment's domain policy. Verify the current version against anthropic.com.

**Control register**

A table that maps each compliance obligation to its technical control, an accountable owner, and an evidence artifact, so a regulated deployment can be audited as a register rather than asserted as a narrative.

**Data residency**

The requirement that data is processed and stored within a specified geographic region, including copies in logs and caches. It is the control behind many data-sovereignty obligations.

**Decision logging**

Capturing the inputs, retrieved context, model output, and routing for each decision, keyed so one decision can be replayed and explained later. It is the same observability instrumentation pointed at the question of why a specific decision happened.

**Evidence artifact**

The concrete proof a security and legal reviewer accepts that a control is live: a signed agreement, a configuration screen, an authorization record, or a returning log query. A control named in a design document with no artifact is a claim, not proof.

**Fail open vs fail closed**

How a guardrail behaves when it itself errors. Fail open passes traffic through unscreened, while fail closed blocks until the control is healthy. For safety controls, failing closed is the deliberate choice, because a control that silently passes traffic offers no protection.

**FedRAMP**

The FedRAMP classification (low, moderate, or high) that sets the security controls a cloud service must meet to handle US government workloads of a given sensitivity. The required level is set by the workload, and the delivery route must be authorized at or above it.

**GDPR**

The EU's data protection law regarding how organizations collect, process, store, and transfer the personal data of people in the EU and EEA. It grants individuals rights over their data and requires a lawful basis for processing, data minimization, and protection.

**HIPAA**

A US federal law setting standards for protecting individuals' health information. It governs how protected health information (PHI) is used, disclosed, and safeguarded by covered entities and their business associates. When a vendor processes PHI on a covered entity's behalf, HIPAA requires a Business Associate Agreement (BAA) defining each party's safeguards and liabilities. In this module it drives the requirement to deliver through a HIPAA-ready plan or first-party API under a signed BAA.

**Human-in-the-loop routing**

A rule that sends decisions to a person based on confidence, reversibility, and the cost of a wrong answer, rather than by volume, with the reviewer placed pre-action, post-action, or in a sample.

**Injection point (fairness)**

A specific place where unequal outcomes can enter a system: the retrieval corpus, the prompt framing, the chosen examples, or the downstream routing. Naming them makes fairness an architecture property you can instrument rather than a model attribute you assume.

**Input screening**

A check that runs before the model call to decide whether a request should reach the model, using a model-based classifier for fuzzy intent like jailbreaks or a deterministic rule for crisp patterns.

**Judge model**

A model used to score or classify another model's output, for qualities like toxicity or policy compliance that a deterministic rule cannot reliably encode. It can be evaded, which is why it is chained with deterministic checks.

**Output screening**

A check that runs before the response reaches the user, judging the generated content with a model for qualities like toxicity or a validator for known strings and schema violations.

**Tool-call authorization**

A check before any action with a side effect that decides whether this caller may perform this action in this context. It should be deterministic, an allowlist plus identity and scope, so the decision is provable and auditable.

**Training-time alignment vs inference-time control**

Training-time alignment is the safe behavior baked into the model for every user. Inference-time control is the screening and authorization you add at request time to enforce rules specific to your deployment. Conflating the two leaves deployment-specific rules unenforced.

*Recap · Module · 3 min*

## Five things that hold across everything here

**01 · Safety is a stack of layers, not a setting**

Training reduces broad harm for every request but never saw your partner's domain policy, data rules, or authorization model, so draw the boundary explicitly and identify what each layer covers. The dangerous failure is silent: assuming Claude enforces a rule that doesn't live in a layer.

**02 · A guarded path has three control points and a chosen failure direction**

Input screening, output screening, and tool-call authorization answer different questions, so only one filter at the end does not cover the other two. Let control errors fail closed for decisions where a wrong pass causes harm, because a guardrail that silently passes traffic gives you the appearance of protection without any of the function.

**03 · Fairness and transparency are instrumented, not assumed**

Unequal outcomes arise at points you control, such as the corpus, prompt framing, examples, and routing, so treating fairness as the vendor's responsibility leaves those points unmonitored. Log every decision so users, regulators, and your team can reconstruct it. If you cannot reconstruct an explanation, you cannot reliably provide one.

**04 · Route review by stakes, not by volume**

Confidence, reversibility, and the cost of a wrong answer set which decisions a person should review, so send the high-stakes, low-confidence ones to a human with the inputs and the flag reason and let the rest through. Routing everything floods the queue until reviewers click through without reading.

**05 · A compliant entry point is a prerequisite, and an evidenced control set is the proof**

A regulation states an outcome and leaves you the control, so turn each obligation into a specific control, a named owner, and a living evidence artifact you revalidate over time. A control with no owner and no evidence eventually goes non-operational and fails at the audit, because what a reviewer accepts is proof the control is live, not the control itself.

### Sources

- Building with the Claude API (Skilljar Course 4), used for model graders, tool-call mechanics, structured outputs, and the evaluator pattern.
- [platform.claude.com/docs](https://platform.claude.com/docs) and [platform.claude.com](https://platform.claude.com), used for content moderation, the guardrails guide, streaming refusals, and structured outputs.
- [anthropic.com](https://anthropic.com), used for the January 2026 constitution and current safety posture.
- Anthropic Trust Center and Privacy Center, used for HIPAA, FedRAMP, and data-residency posture.
- Architect M1 and M2 storyboards, used to reference rather than re-teach owner assignment, reference architectures, model and context strategy, evals, integration layers, and observability.

### You can design AI systems that meet security and compliance requirements.

Control design, evidence collection, owner assignment, and audit-readiness, a control with no owner and no evidence fails when it matters most.
