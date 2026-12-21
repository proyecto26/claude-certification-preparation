# Wrap-up

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/enterprise-integration-production/486648/scorm/v95o12hftmxa

*Cumulative · Module · 13 min*

## Production readiness builder

> **The brief**
>
> A 600-person management consulting firm wants to deploy an internal knowledge assistant. The assistant should help consultants retrieve relevant excerpts from past engagement reports, answer questions about firm methodologies, and generate first-draft responses to client RFPs using past work as a source. The knowledge corpus is 12,000 documents, ranging from 5 to 80 pages each. Consultants use the assistant during active engagements, with peak usage of 800 requests per day. The firm has a $3,000/month cost ceiling. Response time must be under 8 seconds at p95. The firm has an existing SSO system (e.g., Okta or others) and a document management system (e.g. SharePoint or others). Several documents contain client-confidential information that is subject to NDA.

Click-to-reveal answers to compare with your responses; feel free to ask Claude to compare what you’ve written with the provided answer.

**Decision 1, Eval strategy. Before any build begins, you need to define what success looks like for this system. What is your primary eval task? How will you measure retrieval relevance and RFP draft quality? What eval type do you use for each? Name one behavior suited to a code-based eval and one suited to a model-based eval. What is your golden dataset strategy? How will you handle the client-confidentiality constraint?**

*(answer box hint)* Type your answer…

**Decision 2, POC-to-production checklist. You have a working prototype. What do you need to verify before the firm commits to deployment? Build a cost model for the scenario. Does the projected cost fall within the $3,000/month ceiling? Which reliability pattern is most critical for this deployment and why? Name the failure mode specific to this architecture type that you are most concerned about.**

*(answer box hint)* Type your answer…

**Decision 3, Use-case sizing and feasibility. Run the use case through the four AI properties. Is this feasible as scoped? Apply the working memory axis. Do the 80-page documents present a constraint? Apply the knowledge axis. The firm's proprietary methodologies are not in training data. What is the mitigation? State the feasibility verdict and name the load-bearing boundary condition.**

*(answer box hint)* Type your answer…

**Decision 4, Integration pattern selection. The firm has Okta SSO and SharePoint. Where does the Okta identity boundary sit relative to the Claude call? The documents in SharePoint include client-confidential files, how do you handle the data handling constraint? What do you instrument for observability?**

*(answer box hint)* Type your answer…

**Decision 5, A/B testing posture. The firm wants to test a new retrieval configuration that they believe will improve RFP draft quality. Frame the hypothesis. What is the treatment, the primary metric, and the constraint on secondary metrics? Estimate the required sample size. The baseline task success rate is 70% and you want to detect a 5-point improvement. What does this mean for the experiment duration at 800 requests per day? What input distribution control do you need given the corpus structure?**

*(answer box hint)* Type your answer…

> **Model answer**
>
> **Decision 1, Eval strategy:** Code-based eval: schema compliance on extracted citations (document name, page number, section). Model-based eval: relevance and appropriateness of the draft response to the RFP. Golden dataset: built from past RFPs with redacted client names, sourced from the firm's historical engagements. Client-confidential documents are excluded from the eval set unless the client has given explicit approval.
>
> **Decision 2, POC-to-production checklist:** Cost model: 800 requests/day × 30 days = 24,000 requests/month. System prompt ~2,000 tokens (methodology overview + instructions) + retrieved context ~3,000 tokens + query ~200 tokens = ~5,200 input tokens. Output ~600 tokens. At Sonnet tier with caching on the stable system prompt, projected cost is within range. These are flat averages, and the answer should make that clear: the projection assumes requests cluster near the mean with no heavy tail. The corpus runs from 5 to 80 pages, so retrieved-context size is likely bimodal, and a tail of large excerpt requests understates input cost on a flat average model. The within-ceiling verdict holds under the assumed distribution and should be checked with the sensitivity analysis from the sizing cluster before it is relied on. Reliability: fallback chain from Sonnet to Haiku for latency spikes. Most critical failure mode: retrieval quality drift as documents are added to the corpus. If new documents are indexed inconsistently, retrieval precision degrades and draft quality degrades with it.
>
> **Decision 3, Use-case sizing and feasibility:** Working memory: No individual document in this corpus (up to 80 pages, approximately 29,000 tokens) exceeds the current Claude context window of 1 million tokens on most current models. The binding working memory constraint is corpus scale: 12,000 documents cannot be loaded into context simultaneously. This is what drives the RAG architecture. At ~29,000 tokens per 80-page document, a single document at the maximum length fits well within the context window and does not present a working memory constraint on its own. Across the full 12,000-document corpus, average document length across the 5–80-page range is roughly 14,600 tokens. The total corpus represents approximately 175 million tokens. This far exceeds any context window. For individual documents within this size range, chunking strategies are available but are not the load-bearing constraint here. The architecture requires a retrieval layer to surface relevant excerpts at query time. Knowledge: The firm's proprietary methodologies are not in Claude's training data, which means the model cannot supply them from memory. The mitigation is retrieval: the methodology documents are indexed in the same RAG layer as the engagement reports and are surfaced into the context window at query time when a question is relevant to them. This is the standard compensating control for knowledge gaps on domain-specific content. The system does not need Claude to know the methodologies; it needs Claude to reason over methodology excerpts that the retrieval layer puts in front of it. The constraint is that retrieval quality must be high enough to surface the right methodology content for a given query. If retrieval misses the relevant section, the response will be incomplete regardless of how well the model reasons over what it receives. Retrieval precision on methodology queries should be tracked as a separate metric in the eval suite and in production observability. Feasibility verdict: Feasible with constraints. All four AI property axes are addressable within the scoped architecture. Working memory constraints are resolved by the RAG layer. Knowledge gaps on proprietary methodologies are resolved by indexing those documents into the same retrieval corpus. The steerability requirement is met by the system prompt structure and the output schema for RFP drafts. The load-bearing boundary condition is retrieval index coverage and freshness. The system works as long as the retrieval index contains the relevant methodology and engagement documents and is kept current as the corpus changes. If the index is incomplete, if documents are added without being indexed, or if the index drifts out of sync with the document management system, the knowledge axis mitigation fails and the system will produce responses that omit or misrepresent firm methodology. That condition must be documented as an explicit operational constraint in the statement of work.
>
> **Decision 4, Integration pattern selection:** Identity: Okta token is verified server-side. User role and authorized document sets are injected into the system prompt by the server, not supplied by the user. Client-confidential handling: documents tagged as confidential in SharePoint are only retrievable by consultants whose role includes the relevant client engagement. The retrieval layer enforces this access control before passing content to Claude. PII: client names in documents are replaced with anonymized identifiers before the document enters the context window. Observability: log model version, input token count (with caching hit/miss), retrieval precision per request (measured against the grounding documents), and output token count. Log user role and session ID at the context layer. Capture the consultant's acceptance or revision of the RFP draft as the outcome signal. Alert on latency p95 crossing 8 seconds and on retrieval precision dropping below threshold.
>
> **Decision 5, A/B testing posture:** Hypothesis: The new retrieval configuration will increase RFP draft task success rate (as measured by consultant acceptance of the draft without major revision) from 70% to at least 75%, without increasing latency p95 above 8 seconds or cost per request by more than 10%. Sample size: detecting a 5-point improvement at 70% baseline with 80% power and 5% significance requires approximately 1,500 sessions per group. At 800 requests per day split evenly, this takes approximately 4 days, which is feasible. Input distribution control: ensure the treatment and control groups have similar distributions of RFP complexity (proxy: document length and number of source documents retrieved). Segment by RFP type if possible.

*(Self-assessment guidance shown with the model answer)*

Compare your answers across all five decisions. Strong answers name specific numbers (cost model, ~175M-token corpus, 1,500 sessions/group, ~4 days) and tie each decision to the next: the sizing model feeds the cost ceiling, the feasibility boundary condition (retrieval coverage and freshness) feeds observability, and the eval feeds the A/B primary metric.

*Reference · Wrap-up*

## Glossary

The key terms used across this module, in alphabetical order. Click a term to expand its definition.

**5xx errors**

The class of HTTP status codes (500–599) indicating a server-side failure to fulfill an otherwise valid request. Common examples include 500 (Internal Server Error), 503 (Service Unavailable) and 529 (Overloaded Error). Usually transient and resolvable with retry and backoff, distinct from 4xx codes which indicate a client-side problem.

**BAA (Business Associate Agreement)**

A contract required under HIPAA between a covered entity (or business associate) and a vendor that handles protected health information on its behalf. The BAA specifies the safeguards the vendor will apply to PHI. For Claude deployments, BAA coverage is configuration-specific: the same surface may be BAA-covered on one delivery route and not on another. Check coverage by configuration, not by product.

**Caching**

Caching stores reusable prompt content so the system does not need to reprocess it on every request. It is most effective when the system prompt is long and stable, reducing both token cost and response latency; the response you receive is identical to what you would get without caching.

**Circuit breaker**

A reliability control that monitors the error rate on a downstream dependency and, when errors exceed a defined threshold, blocks further requests to that dependency for a cooldown window so that one degraded component does not consume the calling system's capacity. Sits at the service boundary, distinct from retries (close to the API call) and fallback chains (in the orchestration layer).

**Data-residency pinning**

Configuring the integration so that model execution happens in a specified geographic region, typically to satisfy sectoral regulations, or internal data-residency policy. Pinning is implemented at the delivery route level on CSP-mediated integrations. The pin must be set at the integration layer and verified at request time, not assumed by the entry point choice alone.

**DPA (Data Processing Agreement)**

A contract between a data controller and a data processor defining how personal data may be handled on the controller's behalf, including processing scope, security obligations, sub-processor terms, and breach notification.

**Eval**

A structured test set used to measure whether a model is performing well enough on a defined task. An eval pairs inputs with expected outputs or quality criteria, runs them against the model, and produces a score you can compare across model versions, prompts, or configurations. Evals are how teams decide whether a change is an improvement or a regression before it reaches production.

**Exponential backoff**

Exponential backoff is a retry strategy where, after a failed request, the system waits before trying again and each successive wait is longer than the last, typically doubling each time.

**GDPR (General Data Protection Regulation)**

The European Union (EU) regulation governing the processing of personal data of individuals in the EU and European Economic Area (EEA). Establishes lawful-basis requirements, data subject rights, controller and processor obligations, and fines up to 4% of global annual turnover.

**Generator-verifier loop**

A two-stage pattern in which a model-generated output is checked by a second pass before being used downstream. The verifier may be a deterministic code-based check (schema validation, comparison against an authoritative value) or a second model call scoped to evaluation. Used as a compensating control where the underlying task requires more precision than single-pass generation reliably provides.

**Hallucination rate**

The percentage of responses in which the model invented, inferred, or stated information that was not supported by the input, source data, or allowed logic.

**Live state**

Data that changes during the lifetime of a conversation or process: an order status, an inventory count, a price, a calendar slot, a user's current session. Live state is distinct from static reference material because the correct answer at 10:00 a.m. may be wrong by 10:05. Systems that need live state require a direct lookup against the source of truth, not a stored snapshot.

**Median latency**

Median latency is the time it takes to complete the middle request in the distribution, which means 50% of requests are faster and 50% are slower. It is also called p50 latency.

**p95 (95th-percentile latency)**

The latency value below which 95% of requests complete, with the slowest 5% falling above it. Used as a production design target because SLA breaches and user abandonment are driven by the slow tail of the distribution rather than the median.

**PHI (Protected Health Information)**

Individually identifiable health information held or transmitted by a covered entity or business associate under the US Health Insurance Portability and Accountability Act (HIPAA). Processing PHI requires a Business Associate Agreement with any third party that handles it.

**RAG (retrieval-augmented generation)**

A pattern in which a knowledge corpus is chunked and indexed in a preprocessing step, and at query time the chunks most relevant to the user input are retrieved and passed into the model's context. Suited to static or slow-moving knowledge such as manuals, internal documentation, and regulatory text. Not suited to live transactional state, where retrieval returns a snapshot that may already be stale and a tool call to the system of record is the correct mechanism.

**Rate limit**

A server-enforced cap on the number of requests a client may make within a defined time window. When the cap is exceeded, the server rejects further requests (typically with HTTP 429) until the window resets. A rate-limit response indicates throttling rather than failure and is a transient condition that resolves with backoff.

**Regex**

Regex stands for regular expression. It is a rule-based pattern used to find or validate text that matches a specific format, such as email addresses, phone numbers, Social Security numbers, or credit card patterns.

**Schema**

The required structure, format, and rules for the output. This defines what fields must appear, their data types, allowed values, and how the response should be organized.

**SSO (single sign-on)**

An authentication arrangement in which a user signs in once to a central identity provider and gains access to multiple downstream applications without re-authenticating.

**Structured fields**

Structured fields are those which require specific outputs that must be populated in a defined format, such as customer name, invoice number, date, amount, or policy ID. These are discrete data elements, not free-form narrative text.

**Timeout**

A failure mode in which a request does not receive a response within the client's or server's configured wait period and is terminated. Typically caused by transient server load, network latency, or a downstream dependency under stress, rather than a permanent fault.

**Tool use**

The capability that lets Claude call external functions, APIs, or services during a response instead of only generating text. The model decides when to invoke a tool, what arguments to pass, and how to use the result in its next step. Tool use is what turns Claude from a text generator into a system that can read files, query databases, search the web, or take action in other software.

**Transient error**

A transient error is a temporary failure that is expected to resolve on its own without any permanent fix, meaning if you try the same request again after a short wait, it will likely succeed.

*Recap · Module · 3 min*

## Five takeaways

Key takeaways:

**01 · Evals as acceptance criteria**

Write the eval suite before the production code. Keep the golden dataset current with every system change. Use the eval as the gate for every model swap or prompt revision.

**02 · POC to production**

Estimate cost and latency at production volume before committing to architecture. Build retries, fallback chains, and circuit breakers into the initial design. Name the failure mode specific to your architecture type and document the mitigation.

**03 · Use-case sizing and feasibility**

Run every new use case through the four AI properties before issuing a feasibility verdict. State the verdict in one of three forms: feasible as scoped, feasible with constraints, or not feasible. Document the load-bearing boundary condition for every constrained verdict.

**04 · Enterprise integration patterns**

Enforce identity at the server side. Pass only the minimum necessary data into the context window. Build observability instrumentation at design time, not after the first incident.

**05 · A/B testing and observability**

Identify the primary metric and the sample size before running any experiment. At scale, separate per-request observability from aggregate dashboards. Build a translation layer that maps technical metrics to the business metrics the stakeholder cares about.

### Sources

- Anthropic Skilljar, Building with the Claude API: eval workflow stages, model-based vs. code-based evals, cost and latency modeling, caching, tool use, streaming.
- Anthropic Skilljar, Claude 101: model family overview, context windows, general Claude capabilities.
- Anthropic Skilljar, Claude Code in Action: Claude Code as an integration entry point, agentic patterns in practice.
- Anthropic Skilljar, AI Capabilities and Limitations: four AI properties framework, foundational concepts.
- [platform.claude.com/docs](https://platform.claude.com/docs): models overview page (capability and context-window figures), pricing page (per-token price points for cost modeling), and prompt caching page (caching mechanics and consistency risk guidance).
- Anthropic, Building Effective Agents: workflow and agent design patterns; when to use agents vs. simpler architectures.
- Anthropic Cookbook: failure-mode candidates and worked patterns.
