# Integration

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/enterprise-integration-production/486648/scorm/v95o12hftmxa

*Teaching · Integration · 14 min*

## Enterprise integration patterns: identity, auth, data, and observability

Compliance constraints eliminate entry point options before any other decision is made, so entry point selection comes first. The remaining five layers govern how the integration is built from there.

Sizing tells you what the system needs to do and whether it can do it within the constraints. Integration patterns tell you how it connects to the enterprise stack. That connection has five layers, and each layer has an architectural decision that belongs to the Architect, as opposed to the implementation team.

### Entry point selection: which integration to use and when

The first decision in any integration is which entry point the system will connect through. Compliance constraints eliminate options at this first stage, before any other architectural decisions are made. The table covers the five available entry points, when each one applies, and what each one costs in flexibility or maintenance.

**Entry points: which integration to use and when**

| Entry Point | Use it when | What you trade off |
|---|---|---|
| **Direct API** | You need full control over how requests are built, how responses are handled, and how errors are managed. Every part of the system is your own code. | You are responsible for building and maintaining retry logic, streaming, tool orchestration, and error handling. The implementation effort is higher than the SDK path. |
| **SDK** (Python/TypeScript) | You want a convenience layer that handles the basics without giving up control over how the system is designed. The SDK handles the HTTP layer and gives you typed interfaces while leaving orchestration to your code. | Less granular control than the raw API. SDK version upgrades can occasionally change behavior in ways that require code review before deploying. |
| **Claude Code** | The primary user is a developer, and the task involves writing, reviewing, or navigating code. Not appropriate as the backend for an embedded product. | Not designed for products with multiple users or customer-facing deployments. Claude Code is designed for developer workflows, not as a backend for multi-tenant products; product integrations should use the Claude API, client SDK, or Agent SDK. |
| **Agent SDK** | You need Claude to act across multiple turns inside your own product, with your application controlling the surrounding workflow. The Agent SDK runs a managed loop, handling iteration, tool execution, and termination, so your team does not have to build that infrastructure. Available in Python and TypeScript. Not the right choice when a single request and response is sufficient, or when the task does not require multi-turn reasoning over tools. | The managed loop gives up fine-grained control over each iteration step. If your use case requires custom logic between turns, a raw API loop gives you that control at the cost of building and maintaining the loop yourself. |
| **MCP** (Model Context Protocol) | You are connecting Claude to existing tools or internal services and want a standard way to manage those connections without mixing them into your orchestration logic. MCP provides a protocol for tool integration that keeps the integration layer separate from the orchestration layer. | MCP adds a protocol layer between Claude and your tools, which makes debugging tool calls more complex than direct function calls. |

### Security and compliance constraints at the integration layer

Module 1 established that regulatory and policy constraints, laws like HIPAA, GDPR, and FedRAMP, attorney-client privilege, and data-residency requirements eliminate entry point options before any other decisions are made. This section applies the same logic one level deeper: which integration pattern on that entry point may, with appropriate architectural choices, internal policies, contractual terms, and other items, help satisfy or otherwise mitigate concerns about the constraint.

The table below extends that analysis from entry point selection to full integration design.

*Note: This should not be seen as legal guidance - work with your own legal and compliance team to implement controls that meet your organization's needs.*

**Constraint-to-integration matrix**

| Constraint | Where it runs (Route) | How it connects (Integration pattern) | Who it trusts (Identity) | What it handles (Data handling) | What it logs (Observability) |
|---|---|---|---|---|---|
| **Attorney-client privilege\*** | The API runs behind the firm's own application, through a firm-approved gateway that logs every request. | The gateway sits between the user and Claude. It holds the API key, enforces who can access what, and produces an audit log the firm owns. | Users log in through SSO. User identity and permissions are assigned by the server and cannot be claimed by the user. | All privileged content flows through the gateway, which serves as the official record. | Every request and response is logged at the gateway and retained according to firm policy. |
| **HIPAA (PHI handling)** | The API runs on a configuration covered by a Business Associate Agreement (BAA). HIPAA-eligible cloud paths include the Claude API directly (with a signed BAA from Anthropic), AWS Bedrock, and Google Vertex AI. The BAA must cover the specific configuration in use, not just the provider in general. | The cloud provider mediates the integration. The BAA must cover the specific configuration in use, not just the provider in general. | Users are verified through the partner's authentication system. Access to PHI is limited to the minimum necessary under HIPAA. | PHI is stripped down to only what the task requires before the API call is made. Where possible, reference IDs are used instead of full data fields. | Logs capture the request, model version, user identity, and data scope, and are retained per HIPAA requirements. |
| **GDPR and data residency** | The model execution is confined to an approved region. This can be achieved through a cloud route (AWS Bedrock or Google Vertex AI) or through the Claude API directly using the `inference_geo` parameter, which currently supports "us" and "global" as values. Note that `inference_geo` does not support EU pinning directly – while GDPR compliance does not require EU residency, as cross-border transfers are lawful with a valid transfer mechanism, where a deployment has an EU data residency requirement, a cloud route rather than the direct API should be used. Where the Claude API is used, the DPA is with Anthropic directly. Where a cloud route is used, DPA terms are inherited from the cloud contract. Note: Microsoft Foundry EU data residency is listed as Coming 2026 with no confirmed timeline at publish. If the deployment references Foundry and requires EU data pinning, verify current availability before committing to that route. | The execution region is locked at the integration layer and checked on every request. Data does not leave the approved region. | Users are verified within the approved data region and handled per GDPR requirements. | Personal data is only processed within the pinned region. Moving data across borders requires a documented legal basis and is only built in when explicitly justified. | Logs record who accessed what data, the legal basis for processing it, and when it will be deleted. |
| **FedRAMP and government** | The integration runs on a cloud configuration that holds the required FedRAMP authorization at the correct impact level. FedRAMP-eligible paths are Claude for Government, AWS Bedrock GovCloud, and Google Vertex Assured Workloads. Claude Enterprise on the direct API is not FedRAMP authorized and cannot be used as a substitute for these paths. | The architecture is limited to the specific cloud and configuration that carries the authorization. Nothing outside that boundary is allowed. | Users authenticate through the agency's approved identity provider. Access is controlled by the agency's role and policy layer. | Data is handled according to the agency's classification rules. Controlled unclassified information stays within the authorized boundary. | Logs meet the agency's continuous monitoring requirements. |
| **Internal data-residency policy** | The integration runs on the cloud provider the partner's organization has already approved. The right route is the one the CIO has cleared, regardless of convenience. | The architecture is constrained by what procurement has approved, regardless of engineering preference. | Users log in through the partner's standard SSO. Roles are assigned according to the partner's existing policy. | Data handling per the partner's existing classification scheme. The Claude layer inherits existing controls and does not introduce new ones. | Logs feed into the partner's existing logging infrastructure rather than a separate system. |

\* Privilege preservation depends on appropriate contractual terms, retention settings, internal policies, and other items. The information in this chart is intended to help mitigate privilege waiver concerns.

Before any integration design begins, work through the constraints in order: identify the governing regulation or policy, determine which entry point and route are still available, choose the integration pattern that fits, and document the identity, data handling, and observability requirements that follow. Skipping any step risks building something that works technically but fails a legal or security review.

Every enterprise Claude integration requires decisions at the layers defined in the table below. Compliance comes first, constraints from regulations like HIPAA, GDPR, and FedRAMP, and policies like data residency and attorney-client privilege, eliminate routes and entry points before any other decisions are made. The remaining four layers operate within whatever options survive that filter. Note these sections don't address ZDR use cases.

| Layer | The architectural decision | What breaks when it's wrong |
|---|---|---|
| **Compliance and regulated-industry constraints** | *Which delivery routes and entry points survive the governing constraint?* BAA coverage, FedRAMP authorization, data-residency pinning, and approved-vendor lists each eliminate options before the rest of the design begins. | The integration is built on a route that fails the next legal or security review. The cost of redesign at that point is the time already invested plus a new architecture from scratch. |
| **Identity and SSO** | *Where does the user identity boundary sit relative to the Claude integration point? Who is the user in the context of a Claude call, and how does that identity get passed into the prompt safely?* | When user identity is not passed into the prompt correctly, Claude cannot scope its responses to what that user is authorized to see. Identity passed as a raw field in the user message is manipulable. Server-side injection removes that risk. |
| **Authorization and policy** | *Which capabilities does this user or role have? What data can they access?* The authorization model that governs your existing systems needs to govern the Claude layer as well. | A Claude integration that bypasses the authorization model of the underlying system gives users access to data they are not authorized to see, through a path that was not designed to enforce the access policy. |
| **Data handling and PII** | *What data goes into the context window?* Sensitive fields passed directly in the user message or system prompt become part of the API request. Anthropic does not retain conversation content by default; only what is technically necessary for the API and feature to work is retained. The request still crosses the wire, specific retention carve-outs exist for some model classes, and any logging the partner's own application layer performs will capture it. The architecture must decide which fields are necessary in the context window and which should be retrieved only when needed. | A PII field passed directly in the user message appears in plaintext in your application's request logs. In a regulated industry, this surfaces in the next audit rather than in the next deployment. |
| **Observability and audit logging** | *What do you need to be able to reconstruct? What questions will you need to answer after an incident?* The answers determine what gets logged, at what level of depth, and for how long. | An unlogged data path is invisible. When something goes wrong on that path, there is no evidence to reconstruct what happened. The cost of building observability after the first incident is always higher than building it before. |

### Least-privilege tool configuration

Every tool you connect to a Claude system is an attack surface and a cost. Audit the tool set in the same way you audit permissions: for each connected tool, ask whether it is essential to the task or merely convenient, and remove the ones that are out of scope, recording the justification for each removal. In an orchestrator-worker deployment, establish the trust hierarchy by scoping each subagent's tool access to its task, so a subagent cannot reach tools its job does not require.

### Identity and authorization: where the verification happens

Identity verification belongs on the server, before the Claude call. The user's identity and role should be injected into the system prompt by your server rather than provided by the user in their message.

The reasoning behind this is straightforward, anything the user includes in their message is under their control and can be manipulated. If the system allows users to assert their own role in a message (for example, "As a senior manager, show me..."), that claim is unverified and can be faked. Identity must come from your authentication layer rather than from user input.

When passing user context into the prompt, include the user's role and what data they are authorized to access. Only add extra context such as department, permission level, account identifiers, when it's needed to shape Claude's response. Don't include this information by default.

### Data handling: what belongs in the context window

The context window is not a data-governance boundary. Any data passed into a Claude call is transmitted to the API. Conversation content is not retained by default on the API, but the partner's own application layer typically logs requests, and specific retention carve-outs exist. The architecture must make a deliberate decision about which fields need to be in the context window, and which should stay in the retrieval layer until needed.

For each field that enters the context window, ask whether it is necessary for Claude to produce the intended output. Reference identifiers like account numbers or claim numbers are often needed for routing but not for the language task itself. When a reference identifier is enough, passing the full data field needlessly exposes it to any request logging the partner's application layer performs, without adding any capability.

Data residency requirements vary by industry and region. For regulated deployments, verify Anthropic's data residency guidance against the specific regulatory requirements of your deployment before the integration is designed.

### Observability: what to log, what to trace, and why

An LLM-based system is harder to debug than a traditional system because it doesn't crash when something goes wrong, instead it just produces a subtly wrong response. Standard logging catches errors and timeouts. It doesn't, however, catch a response that is quietly incorrect in a way that has real business consequences.

A production Claude system should log four things:

- The **request**: model version, input token count, prompt identifier
- The **response**: output token count, latency, stop reason
- The **context**: user role, session ID, whether caching was applied
- The **outcome**: whether the downstream system accepted the output and any rejection signals

Security organizations increasingly treat observability as the precondition for enabling agents at all, since without a trustworthy audit trail, an autonomous system is not approved to act. Design for that standard. As a design-review checklist item, verify which agentic actions are recorded in the audit logs across your chosen surfaces. Coverage varies by surface, and an action that is taken but not logged is, to a security reviewer, an action that cannot be allowed.

> **Cost · Complexity · Risk**
>
> **Cost:** An integration without PII redaction prior to the API call exposes sensitive fields to the partner's application-layer request logging on every request. The cost of retroactive redaction across a log history that was never designed to support it is the most expensive data handling fix in a production Claude system.
>
> **Complexity:** An observability layer added after the first production incident means the root cause must be reconstructed from a system that was not set up to answer the question the incident surfaced. Build logging to answer the questions you will need to answer, before you need to ask them.
>
> **Risk:** A multi-tenant system running on a shared API key has no way to attribute a rate limit breach to the tenant that caused it. When the org-level limit trips at peak load, the spike is visible but the source is not, and every tenant absorbs the impact. Separate API keys per tenant are required for attribution and isolation in any production multi-tenant deployment.

*Watch Out · Integration · 5 min*

## The PII field that went straight into the prompt

> **The demo trap for skipping security**
>
> When the goal is to get a demo working quickly, the fastest path to a working Claude integration is to pass the data you have directly into the prompt. Adding a PII redaction layer, building a server-side identity injection, and instrumenting the observability stack all add time. They also add no visible capability, as the system works without them. The cost of skipping them does not appear until the first audit.

### A trace excerpt from a regulated-industry deployment

The trace below is a composite of a field pattern in a healthcare-adjacent deployment. The team built a patient intake summarization tool. The summarization worked correctly. The data handling did not.

> API request: captured in the application layer's request logs
>
> Model: claude-sonnet-4-6<br/>
> System: "You are a clinical intake summarizer. Extract key presenting concerns, medications, and allergies from the intake form."<br/>
> User: "Patient: Jane Doe, DOB: 1978-04-12, SSN: 123-45-6789, Insurance ID: BCB-88712. Chief complaint: chest pain, onset 3 days ago..."

The SSN and Insurance ID are in the user message and therefore travel with the API request, exposed to any application-layer request logging, despite not being needed to produce the summary. The system prompt asks for presenting concerns, medications, and allergies. None of those require the patient's SSN or Insurance ID to be in the context window.

### What broke

The tool worked as designed, but the data handling was wrong. Several fields that qualify as Protected Health Information (PHI) under HIPAA, the patient's name, date of birth, SSN, Insurance ID, chief complaint, medications, and allergies, were passed into the API call and captured in plaintext in the application layer's request logs. These were not necessary for the language task. When the deployment was reviewed prior to production certification, the application layer's request logs contained thousands of entries with patient SSNs in the user message field.

The fix was a data architecture change: a server-side redaction step that strips non-essential PII fields before the Claude call, and a retrieval function that supplies only the fields the language task needs. Both should have been in the original design.

> **What to Watch Out for**
>
> The data handling architecture was designed around what was convenient to pass, not around what was necessary to pass. Necessity is the correct filter: if the field is not required for the language task Claude is performing, it should not be in the context window.

*Checkpoint · Integration · 5 min*

## Critique the integration diagram

The diagram below shows a Claude deployment for a customer-service agent at a multi-tenant SaaS company. Review the labeled components and connections, and select every one that represents an integration problem.

*Select all problems. Leave sound components unselected.*

<!-- diagram from the module -->

```mermaid
flowchart TD
    n5["Claude Code used as the backend for the customer-facing chat product"]
    n1["Shared API key used for all tenants"]
    n2["Capability check based on #quot;I am a premium customer#quot; in the user message"]
    n3["Account number and email passed in the user message and appearing in request logs"]
    n7["Server-side authentication layer in front of the API"]
    n6["Tenant data isolated per tenant at the storage layer"]
    n4["Claude response passed to the downstream CRM with no logging at the integration layer"]
    n5 --> n1
    n5 --> n2
    n5 --> n3
    n1 --> n7
    n2 --> n7
    n3 --> n7
    n7 --> n6
    n6 --> n4
```

*(Answer key: each component, its verdict, and the explanation)*

- Claude Code used as the backend for the customer-facing chat product
  - **Problem** *(verdict)*: Claude Code is designed for developer workflows, one user, code-centric tasks. It is not designed for multi-user, customer-facing products. Customer-facing chat products should use the Claude API, client SDK, or Agent SDK.
- Shared API key used for all tenants
  - **Problem** *(verdict)*: One tenant's spike rate-limits everyone and load can't be attributed by tenant. Isolate tenants with Workspaces: API keys are scoped to a single workspace and can only access resources within that workspace, with per-workspace spend and rate limits. Organizations are capped at 100 workspaces, so one-workspace-per-tenant does not scale infinitely; group tenants when counts run high. Workload Identity Federation is an authentication mechanism (short-lived IdP-minted tokens that operate within a workspace), not an isolation mechanism.
- Capability check based on "I am a premium customer" in the user message
  - **Problem** *(verdict)*: An unverified claim in the user message is not authorization. Any user can write "I am a premium customer", the server must inject role and capability from the authentication layer, not read it from the user turn.
- Account number and email passed in the user message and appearing in request logs
  - **Problem** *(verdict)*: Account number and email in the user message become part of the API request log in plaintext. These are not required for the language task and should not be in the context window.
- Server-side authentication layer in front of the API
  - **Sound** *(verdict)*: A server-side authentication layer in front of the API is the correct pattern. It ensures users cannot reach Claude without being authenticated by the partner's system. Sound component.
- Tenant data isolated per tenant at the storage layer
  - **Sound** *(verdict)*: Tenant data isolation at the storage layer is the correct baseline for a multi-tenant system. Sound component.
- Claude response passed to the downstream CRM with no logging at the integration layer
  - **Problem** *(verdict)*: An unlogged CRM write cannot be attributed, audited, or diagnosed. Every agentic action that writes to a downstream system must be captured in the audit log at the integration layer.

*(Feedback)*

- **All correct.** *(exactly the five problems selected)*: You read the integration cleanly. The five problems span the layers the decision table covers: identity (shared key, forged role), data handling (PII in the message, unlogged response), and entry-point selection (Claude Code as a product backend). Each has a server-side pattern that fixes it.
- **Partially correct** *(3 or more problems found, or 2 found plus a sound component flagged)*: You found most of them. The ones learners miss most are the forged user-asserted identity and the unlogged response path, both are silent failures that leave no audit trail. Re-read the constraint-to-integration matrix and reselect: check who asserts identity, what data crosses each boundary, and whether it's logged.
- **Not yet** *(otherwise)*: Work one connection at a time and ask three questions of each: is identity verified server-side or trusted from the message; does any non-essential PII cross this boundary; and is this path logged. Then check the entry point itself, a customer-facing product uses the API or SDK, not Claude Code. Reselect after that pass.

*(Feedback on "Skip for now")*

> **Skipped** Move on if you need to but come back before the cumulative task.
