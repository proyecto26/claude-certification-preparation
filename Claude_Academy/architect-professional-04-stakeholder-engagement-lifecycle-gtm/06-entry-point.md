# Entry Point

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/stakeholder-engagement-lifecycle-gtm/486650/scorm/xdrwlkyjtpf

*Entry Point & Outcomes*

## Entry point selection returns with the full production picture, and the outcome document turns the work into reusable IP

This topic covers how the deployment was routed and what it produced, turning the work into partner IP that survives the engagement. Entry point selection returns here with the full production picture in view.

### The entry point question changes once the deployment is live across more than one platform

The earlier module introduced route selection as an entry-point-and-compliance pre-filter: the direct Anthropic API, AWS Bedrock, GCP Vertex AI, and Microsoft Foundry each serve different partner procurement postures and regional compliance requirements. This topic returns to that decision with the full production context. The question is no longer which route survives the compliance pre-filter. It is which route performs best across the latency, cost, and compliance dimensions of a live multi-platform deployment. Because entry-point capabilities change, every specific claim in this section is re-verified against platform.claude.com/docs and anthropic.com at build time.

### Cross-platform deployments expose problems a single entry point never shows

A deployment that spans more than one entry point exposes a class of problems a single-entry-point system does not. Model identifier strings differ across routes. Feature availability can lag on a route mediated by a cloud service provider relative to the direct API. Regional availability on Bedrock and Vertex requires explicit configuration, and defaulting to a global endpoint is the common pattern that breaks a data-residency requirement. An Architect designing across entry points needs a documented entry-point-responsibility map before writing the first line of integration code.

### A multi-entry-point app has to say which entry-point owns which task, and why

An app that integrates multiple Claude entry-points in one workflow requires you to specify which entry-point handles which task and the reason. A workflow that uses the API for back-end inference, Claude Code for an engineering sub-task, and a Bedrock endpoint for a regulated data path is not unusual at enterprise scale. Each entry-point boundary is an integration point with its own authentication, logging, and failure-mode profile. The entry-point-responsibility map makes those boundaries explicit and prevents the most common multi-entry-point failure: an entry-point chosen for one task gradually taking on another because the routing logic was never documented.

### The outcome document makes the value legible beyond the team that built it

Customer outcome documentation is the artifact that makes the deployment's value understandable to people who were not on the build. A well-structured outcome document covers six fields: the use case and its scope boundary, the metric before deployment, the metric after deployment, the control that makes the result auditable, the owner responsible for ongoing measurement, and the potential to reuse the pattern for other customers or engagements. The technical metrics alone do not make this document. The before-and-after business outcomes and the reuse notes are what turn it into a reusable asset.

### The deployment-entry-point decision matrix:

**Deployment entry-point decision matrix** *(expandable table)*

| Platform | Latency profile | Compliance posture | When to pick it |
|---|---|---|---|
| Direct Anthropic API | Newest features first, with the fewest additional hops. | Strong default but confirm coverage by configuration. | Use by default unless a procurement or residency rule points elsewhere. |
| AWS Bedrock | Region-configurable, with possible feature lag versus direct. | Fits AWS-centric procurement and region rules when configured explicitly. | Partner standardized on AWS and needs in-region execution. |
| GCP Vertex AI | Region-configurable, with possible feature lag versus direct. | Fits GCP-centric procurement and region rules when configured explicitly. | Partner standardized on GCP with a Vertex procurement path. |
| Microsoft Foundry (Azure) route | Varies by hosting form: Hosted-on-Azure models run inference in the partner's Azure environment (GA); hosted-on-Anthropic models route to Anthropic infrastructure. | Verify residency and coverage per route, and do not assume from the platform name. | Partner procurement or residency posture requires that specific route. |

> **Partner Track**
> The "reuse the pattern for other customers or engagements" framing and the Reuse-potential field in the template below are Partner-Track relevant content; the rest of the outcome document is on-blueprint (6.4).

### The customer outcome documentation template:

**Customer outcome documentation template** *(expandable table)*

| Field | What it records |
|---|---|
| Use case with scope boundary | What does the deployment do and what it does not. |
| Metric before | The business metric as it stood before deployment. |
| Metric after | The same metric after deployment, measured using the same definition. |
| Control in place | What makes the before-and-after comparison auditable rather than merely asserted. |
| Measurement owner | Who owns ongoing measurement after the engagement closes. |
| Reuse potential | How the pattern transfers to other customers or engagements as IP. |

> **Cost · Complexity · Risk**
>
> - **Cost:** Picking the wrong deployment platform or producing a thin outcome document is cheap to do and expensive to undo: residency mismatch can block cutover, and a metrics-only document cannot justify expansion.
> - **Complexity:** Multi-platform routing multiplies integration points, each with its own auth, logging, and failure profile. The entry-point-responsibility map is the only thing that keeps them understandable over time.
> - **Risk:** The expensive failure is a default configuration that quietly breaks data residency, or an outcome document a sponsor cannot take to a CFO because it never captured business value.

*Watch Out · Entry Point & Outcomes · 5 min*

## The outcome document that measured the wrong thing

> **Setup**
>
> A deployment that performed well during a controlled rollout has data behind it. An Architect closing the engagement has everything they need to write the outcome document. Writing it quickly from the metrics already on hand feels like the right move, and the engagement is over before anyone notices what the document cannot answer.

> **An anecdote: the outcome document that could not survive a CFO's first question**
>
> An Architect produced a customer outcome document using the metrics easiest to export from the observability stack: request volume, average latency, and error rate. The customer sponsor took it to their CFO to justify expanding the deployment. The CFO's first question was what the deployment had saved or produced in business terms, and the document could not answer it. The two fields that would have made it usable were never filled in. This is how that played out.
>
> **The sponsor opened with the document as written:** "Here's the deployment. Forty thousand requests a month, sub-two-second average latency, error rate under half a percent."
>
> **The CFO:** "That tells me it runs. What did it do for us? What were claim processing times before this, and what are they now? Because that's the number that justifies spending more."
>
> *The sponsor had no evidence to point to. The document measured that the system worked, but it didn't measure what it changed.*

### What broke: the document captured technical metrics without business outcomes

Volume, latency, and error rate are real and worth tracking, but none of them are a business outcome. The fields that would have made the document usable for the CFO conversation were the before-and-after on the business metric the use case targeted, claims-processing time, and the control that made that comparison auditable. Without the before number, there is no story. Without control, the after number is an assertion. The document was complete as a technical record and useless as a case for expansion.

> **Why this broke: the easy-to-export metrics are rarely those that justify cost**
>
> The observability stack collects your technical metrics for free but without anchoring them in data, you are left with dashboards that look informative and mean nothing. However, the outcome document exists for a different reader, the sponsor who must justify the deployment upward. Capture the before metric at the start, name the control that makes the comparison auditable, and add the reuse note, so the document can do the one job a technical dashboard cannot.

*Entry Point & Outcomes · Checkpoint*

## Checkpoint: pick the platform and the required outcome fields

Try it now. You are given a deployment scenario with three variables: the partner's primary cloud platform, the deployment's regulatory obligation level, and the primary performance constraint. Set the three variables. A decision model maps the combination to a recommended primary platform, a secondary platform where one applies, and the two outcome-document fields the combination needs to be reusable.

- Primary cloud platform
  - AWS
  - GCP
  - Microsoft Foundry
  - Direct (no cloud)
- Regulatory obligation level
  - None
  - Moderate
  - Strict
- Primary performance constraint
  - Latency-sensitive
  - Cost-sensitive
  - Compliance-sensitive

*(once all three variables are set, three answer selectors appear)*

- Your answer: primary platform
  - AWS Bedrock
  - GCP Vertex AI
  - Microsoft Foundry
  - Direct Anthropic API
- Your answer: secondary platform
  - Direct Anthropic API
  - None required
- Your answer: required outcome fields
  - Control in place (auditable) + Measurement owner
  - Metric before + Metric after
  - Metric before + Metric after + Reuse potential

*(result panel, shown only when all three answers match the decision model)*

- **Recommended primary platform:**
- **Secondary platform:**
- **Required outcome fields for reuse:**

*(the decision model in the page script: six curated combinations; the last column is the rationale line of the result panel)*

| *(Variables set)* | Recommended primary platform | Secondary platform | Required outcome fields for reuse | *(Rationale)* |
|---|---|---|---|---|
| AWS<br/>Strict<br/>Compliance-sensitive | AWS Bedrock, configured for explicit in-region execution, because the partner is AWS-standardized and residency is the governing criterion under a strict obligation | Direct Anthropic API for non-regulated back-end tasks where the newest features matter and no residency rule apply | Control in place (auditable) + Measurement owner | The control in place that makes the result auditable, and the measurement owner, because a strict-obligation deployment's outcome document is worthless to a reviewer without an auditable control and a named owner. Verify that the specific compliance requirement (e.g., HIPAA BAA, data sovereignty) is satisfied by the Bedrock configuration in use. |
| AWS<br/>Strict<br/>Latency-sensitive | AWS Bedrock, configured for explicit in-region execution | Direct Anthropic API where residency rule does not apply | Control in place (auditable) + Measurement owner | Residency governs over latency under a strict obligation. Outcome fields remain control and owner, an auditor will ask for these first. |
| AWS<br/>Moderate<br/>Latency-sensitive | AWS Bedrock, region-configured to match procurement | Direct Anthropic API for lowest-latency non-regulated tasks | Metric before + Metric after | Moderate obligation, latency-sensitive → use Bedrock for procurement fit, Direct API where speed matters. Outcome fields: before-and-after business metric is the expansion case. |
| GCP<br/>Strict<br/>Compliance-sensitive | GCP Vertex AI, configured for explicit in-region execution | Direct Anthropic API for non-regulated tasks | Control in place (auditable) + Measurement owner | GCP-standardized + strict obligation → Vertex in-region. Strict obligation requires auditable control and named owner in the outcome document. |
| Direct (no cloud)<br/>None<br/>Latency-sensitive | Direct Anthropic API, newest features, fewest hops | None required | Metric before + Metric after | No residency or procurement constraint → Direct API is the default. Outcome fields: before-and-after business metric tells the expansion story. |
| Direct (no cloud)<br/>None<br/>Cost-sensitive | Direct Anthropic API with prompt caching and model tiering | None required | Metric before + Metric after + Reuse potential | Cost-sensitive with no regulatory constraint → Direct API with aggressive caching. Document reuse potential so the cost-optimization pattern transfers to other engagements. |

*(for AWS, Strict, Compliance-sensitive the result panel shows this text instead of the row above)*

> For the example combination above, the expected outputs are:
>
> **Primary platform:** Bedrock, configured for explicit in-region execution, because the partner is AWS-standardized and residency is the governing criterion under a strict obligation. Verify that the specific compliance requirement (e.g., HIPAA BAA, data sovereignty) is satisfied by the Bedrock configuration in use.
>
> **Secondary platform:** Direct API for non-regulated back-end tasks where the newest features matter and no residency rule apply.
>
> **Required outcome fields:** The control in place that makes the result auditable, and the measurement owner, because a strict-obligation deployment's outcome document is worthless to a reviewer without an auditable control and a named owner.

*(any other combination is computed by the script from the single values below)*

| Primary cloud platform | Recommended primary platform | Secondary platform |
|---|---|---|
| AWS | AWS Bedrock | Direct Anthropic API for non-regulated tasks |
| GCP | GCP Vertex AI | Direct Anthropic API for non-regulated tasks |
| Microsoft Foundry | Microsoft Foundry route (verify residency) | Direct Anthropic API for non-regulated tasks |
| Direct (no cloud) | Direct Anthropic API | None required |

| Regulatory obligation level | Required outcome fields for reuse | *(Rationale)* |
|---|---|---|
| Strict | Control in place (auditable) + Measurement owner | Apply the decision matrix: governing criterion is residency (strict obligation). |
| Moderate | Metric before + Metric after | Apply the decision matrix: governing criterion is procurement fit (moderate obligation). |
| None | Metric before + Metric after | Apply the decision matrix: governing criterion is latency/cost preference (no obligation). |

*(feedback on "Check answer" when all three answers are right, for AWS, Strict, Compliance-sensitive)*

> All three are right. This combination maps to the AWS, strict, compliance-sensitive row of the decision matrix: Bedrock in-region as primary, direct API as the non-regulated secondary, and the auditable control and measurement owner as the load-bearing outcome fields.

*(feedback when all three answers are right, for any other combination)*

> All three are right. The combination maps to the correct platform, secondary route, and outcome fields, the load-bearing decision drivers named in the rationale above.

*(feedback when two answers are right and the obligation level is Strict)*

> The platform choice is right but check the outcome fields, or the reverse. Under a strict obligation, the two fields that carry the weight are the auditable control and the owner, because without them the outcome document cannot satisfy the reviewer this deployment will face.

*(feedback when two answers are right and the obligation level is not Strict)*

> The platform choice is right but check the outcome fields, or the reverse. Re-read the governing criterion for this combination and reconsider whichever piece you have not yet matched.

*(feedback when fewer than two answers are right, for Strict and Compliance-sensitive)*

> Start from the governing criterion. A strict obligation with a compliance-sensitive constraint means residency decides the platform before latency or cost does. Then pick the outcome fields that an auditor for this workload would require.

*(feedback when fewer than two answers are right, for any other combination)*

> Start from the governing criterion. Under this combination, one variable decides the platform before the others do. Then pick the outcome fields that a reviewer for this workload would require.

*(feedback on "Skip")*

> Move on if you need to, but this combination is close to the cumulative brief, so it is worth working through.
