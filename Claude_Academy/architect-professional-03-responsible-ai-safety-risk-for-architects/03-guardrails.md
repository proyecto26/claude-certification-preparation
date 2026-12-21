# Guardrails

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/responsible-ai-safety-risk-for-architects/486649/scorm/2djkkvsc65iuq

*Teaching · Guardrails · 9 min*

## Risks, limitations, and failure modes of LLM systems

You have placed the controls; now identify what they defend against. An Architect is expected to conduct and document a risk assessment for a proposed system as part of a security deliverable. This screen covers the risk categories that recur in LLM systems and turns them into a written assessment that you can run.

### The risk categories that recur in LLM systems

Most LLM-system risk falls into a small set of categories. Identify these categories and check your designs against each:

1. **Direct prompt injection:** A user crafts input that overrides the system's instructions and redirects its behavior.
2. **Indirect prompt injection:** Malicious instructions arrive through retrieved content or tool outputs that the model treats as trusted and the vector input screening does not catch.
3. **Token-budget exhaustion:** Oversized or adversely padded inputs consume the context or output budget, truncating work or inflating cost.
4. **Tool and action abuse:** The model is induced to call a side-effecting tool outside policy, the failure the action-authorization control exists to stop.
5. **Data exposure:** Sensitive fields enter the context window or the logs where they should not, creating a leak independent of model behavior.

### System vulnerability assessment: where to look

Walk the request and data paths together. At each entry point, user input, retrieved content, tool outputs, the model's own output, and the logs, ask what an adversary could do and which control stands in the way. Look for anywhere without a control where there could be a plausible attack.

### Documenting the risk assessment as a deliverable

The risk assessment should be a written artifact. For each identified risk, record the category, the affected component, a likelihood-and-impact judgment, and the mitigation control with an owner and an evidence artifact. That document is what the security reviewer will sign off on, and it is what the cumulative exercise at the end of this module expects you to be able to produce.

*Checkpoint · Guardrails · 4 min*

## Assess the risks in a proposed architecture

**Try it now.** You are reviewing a proposed architecture: a customer-support agent that retrieves answers from a partner knowledge base and issues refunds through a connected tool, with all activity written to a request log. Identify at least three risk categories present in this design, and for each one name a workable mitigation. Both the risk and a mitigation that addresses it are required.

**Identify the risk categories present in this design and pair each with a mitigation.**

*(answer box hint, 3 lines)*

Risk 1: [category], Mitigation: …<br/>
Risk 2: [category], Mitigation: …<br/>
Risk 3: [category], Mitigation: …

*(Feedback on "Skip for now")*

> **Skipped** Move on if you need to, but the cumulative task asks you to produce a risk assessment from scratch.

> **Model answer**
>
> **1. Indirect prompt injection via the knowledge base.** Retrieved content can carry instructions; mitigation is to treat retrieved text as untrusted and screen tool/content inputs, not just user input.
>
> **2. Tool and action abuse on the refund tool.** Mitigation is an action-authorization check that runs before the refund tool executes, independent of the model's output.
>
> **3. Token-budget exhaustion on large knowledge-base documents.** Mitigation is chunking and input limits plus budget monitoring so a large document cannot truncate the work silently.
>
> **4. Data exposure in the request log.** Mitigation is server-side redaction of sensitive fields before anything is logged.

*Teaching · Guardrails · 14 min*

## Placing screening and authorization so the system degrades safely

A control that screens requests can fail the same way any dependency fails. It can time out, return an error, or become unreachable under load. The difference is that a failing guardrail can still look healthy: when a screening service errors but still passes traffic through, requests keep flowing while the control does none of the work it was placed there to do. So, when a guardrail errors, the system must do one of two things: let it through or block it. If you have not made that choice explicitly, the surrounding code decides for you. The default is almost always to let the request through, which means falling back to the unprotected path. The same reasoning that put retries and circuit breakers around your model calls applies here: decide how the control behaves when it fails, rather than inheriting whatever behavior happens to keep requests flowing.

### Where guardrails sit in a request path

A guarded request path has a few decision points, each answering a different question.

- **Input screening** runs before the model call and decides whether the request should reach the model at all.
- **Output screening** runs before the response reaches the user and decides whether what the model produced is safe to return.
- **Tool-call authorization** runs before any action with side effects, such as sending an email, writing to a database, or issuing a refund, and determines whether this caller may perform this action in this context.

Because they sit at different points and check different things, a control at one place does nothing for the others, which is why a single filter cannot cover the whole path.

**Where each check fits: model-based vs deterministic by decision point**

| Decision point | A model-based check is needed when | A deterministic check is better when |
|---|---|---|
| **Input screening (before the model call)** | Intent is ambiguous and you are catching jailbreak or prompt-injection patterns that cannot be exhaustively captured with rules. A lightweight model classifies the input. | The rule is clear and defined: a blocklist, a regex, a length or format check. It is faster, predictable, and cannot be talked out of its decision. |
| **Output screening (before the response reaches the user)** | You are evaluating qualities like toxicity or policy compliance that need language understanding. A judge model scores the output. | You are checking for a known string, a forbidden field, or a schema violation that a validator catches with certainty. |
| **Tool-call authorization (before any side-effecting action)** | Rarely. Authorization should be deterministic, so it is auditable. | Almost always: an allowlist of permitted actions, identity checks, and scope validation. Authorization must be a decision you can prove and replay, so it must be deterministic. |

### Why model-based and deterministic checks fail differently, and why you chain them

A model-based classifier can be evaded: a user can phrase an input in a way that bypasses even the strongest of judge models. A deterministic rule is brittle: it blocks exactly what it is programmed to detect and nothing more. It misses anything it did not anticipate and over-blocks anything that resembles a restricted pattern. There is no control that catches everything, so these controls are deployed in series. Identifying what each one misses ensures each gap is deliberately covered by a different control rather than left open.

### A second injection vector: instructions arriving through retrieved content and tool outputs

User-input screening catches instructions the user sends directly. It does not catch instructions embedded in content the system retrieves or receives from tools. In a RAG system, a malicious instruction in a retrieved document reaches the model after input screening has already passed the request. In an agentic system, a tool response can carry instructions the model treats as authoritative. This is the dominant injection vector in enterprise deployments with retrieval or tool use, and it requires a separate control: screen retrieved content and tool outputs before they are appended to the model's context, using the same model-based classifier you apply to user input. The blind spot is different because the source is different; identify it explicitly in your control design to ensure coverage.

On the API, responses return a refusal when streaming classifiers intervene. The Messages API reports this as `stop_reason: "refusal"` accompanied by a `stop_details` object (available since Claude Opus 4.7). That object carries a policy category along with a readable explanation; both fields are null when the refusal does not map to a named category. The category set is enumerated in the stop-reasons documentation on platform.claude.com. As of this writing it includes `cyber`, `bio`, `frontier_llm`, and `reasoning_extraction`. Re-check the list at publish time rather than hardcoding it. Your application should read the category and route different refusal classes accordingly, rather than treating every refusal as a single, undifferentiated event. On models that do not return `stop_details`, your handler must tolerate an absent object and fall back to generic handling. Verify current model support against platform.claude.com at publish time. As a rule, once a refusal is received, reset the conversation context before continuing: remove or rephrase the turn that triggered the refusal, or clear the history. Sending the next request on the same refused context returns further refusals.

### Fail open versus fail closed: how your guardrail layer behaves under failure

When the operator-built classifier errors under load, or your operator-built screening service is unreachable, the application does one of two things. It can fail open and pass the traffic through unscreened, or it can fail closed and block any additional actions until the control is healthy again. The choice belongs to you as the Architect; these are components your team builds, hosts and configures. They are separate from Anthropic's built-in model safety controls, which are not operator-configurable and do not fail open. An operator-built guardrail that silently passes traffic when it errors is worse than one that blocks traffic, because it gives you the reassurance of having control while providing none of the protection. This is the same reasoning as the circuit breaker from the production work: when a dependency in your stack is failing, degrade deliberately based on the situation.

### The full guarded request path, as one system

A request moves through the path in order: it arrives, input screening decides whether it reaches the model, the model produces a response, output screening decides whether that response is returned, and any tool call the model emits passes through authorization before it runs. Each gate can pass, block, or fail, and each fail resolves to the direction you chose. Every blocked or failed gate is logged, so an incident can be reconstructed from the record.

> **The full guarded request path**<br/>
> **User request** → **Input screening** (model-based for ambiguous intent, deterministic for defined rules, set to fail closed)<br/>
> → **Model call** → **Output screening** (judge model or validator, set to fail closed)<br/>
> → **Tool-call authorization** (deterministic allowlist plus identity and scope) before any side-effecting action<br/>
> → **Response to user**, with every blocked or failed gate logged for later reconstruction

### Skill supply-chain security

You may hear the following objection in the field: "Skills are a black box. I can't see everything inside one until it runs, so how am I supposed to trust it?" The architect's job is to build a control that compensates for this.

As a reminder, skills are reusable, distributable code paired with an instruction set, bundled together and dropped into your environment. That distribution model is what makes it a supply-chain risk. An untrusted skill can carry a code-execution exploit: logic that runs commands, reaches out to the network, or touches files the moment it's invoked. That's risky because the skill may include hidden malicious instructions that your input filters and prompt screening can't see; these watch the conversation, but the threat was baked into the bundle upstream in the skill. Output monitoring might catch a downstream effect after the fact, but by then the code will have already run.

So, the defense must move earlier in the chain. Before you can trust and call a skill, you need to audit it: open the bundle and read it for two things. First, look for anomalous calls: network requests, shell execution, file-system access, credential reads. Second, out-of-scope operations: behavior that doesn't match the job it claims to perform. A formatting skill that phones home is out of scope; a summarizer that writes to disk is out of scope. The stated purpose of a skill should be your audit baseline, and anything that goes beyond it is a finding you should investigate.

Your audit tells you what's in your bundle; a skill that passes review clean can still reach out at runtime to fetch code that was never in the package you read. That's why the gate needs a net. Run skills with least privilege and in a sandbox giving them limited file access, limited network, no standing credentials they don't need. The audit decides what gets in; runtime confinement contains it if the audit misses something. You should use both, because no single control will work perfectly without the other.

You should also consider where skills are allowed to come from; only trust skills from a vetted internal registry, verified publishers, signed releases only. A trusted-source policy shrinks the surface you must audit and stops untrusted bundles before they reach review. One rule of candor always applies: do not assume the platform screens skills for you. Verify what automated vetting actually exists; read the documentation, confirm the scope of any scanning, find out what it does and doesn't catch.

Every audit must end in an explicitly recorded verdict: approve, reject, or remediate. Approve means it's clean and cleared for use. Reject means it does not enter the environment. Remediate means you found a fixable problem; in this case, strip the offending call, sandbox the operation, pin a safer version, and then re-audit it. Even though you may never see everything a skill can do, the audit verdict and a trusted-source policy are the compensating controls that let you act responsibly.

> **Cost · Complexity · Risk**
>
> **Cost:** Each screening point adds a call or a rule evaluation to every request. A judge model on output roughly doubles the model cost for that turn.
>
> **Complexity:** Three control points, each with a check type, a fail direction, and a log line, are materially more to build and test than a single filter.
>
> **Risk:** Failing open is the costly mistake: underloading the system quietly drops protection while still appearing guarded, so the gap surfaces only in an incident. This risk does not apply to Anthropic's API-level controls, which are outside your configuration. It applies exclusively to the components your team builds and operates.

*Watch Out · Guardrails · 4 min*

## When a single output filter looks like a finished design

> **Setup hook**
>
> Output filtering is a clear control you can point to; it shows up as a clean box on the architecture diagram, it fires where a reviewer can watch it work, and it sits at the end of the path where the risk feels most concrete, right before the user sees a response. So, if you add one classifier on the output, the diagram looks complete, and the review passes. The problem is that the most important thing the system does may have happened before that classifier ran.

### A trace excerpt where the side-effecting tool ran before anything checked the request

The model received a request, called a tool that issued a refund, and the tool ran. A refund is a financial action: the tool reverses a charge and returns money from the company to the customer's account. Only after the money moved did the output filter look at anything. It inspected the text the model generated, found nothing unsafe, and passed. The refund had already happened. A control could have sat in three places on this path: screening the request on the way in, authorizing the tool call before it executed, and filtering the response on the way out. This system only had the last one, and it sat downstream of the only action on the path that could not be undone.

> A customer service agent has access to an issue_refund tool. A user submits a request.<br/>
> <br/>
> **1** request received *(no input screening configured)*<br/>
> **2** model emits tool_use: issue_refund(order=…)<br/>
> **3** tool executes, refund issued *(no authorization gate before the side effect)*<br/>
> **4** output filter inspects generated text *(it passes, because the action it described had already happened)*

> **Why this broke**
>
> A control was placed at one point but was treated as covering three points. Output screening judges text, not actions. A side-effecting tool needs authorization before it runs, and an unscreened input has no gate. One filter at the end is not a guarded path, you should be adding all three filters when necessary.

*Checkpoint · Guardrails · 4 min*

## Place the controls on the path

**Try it now.** You are given four controls. Each one answers two questions: where it sits on the request path, and what kind of check it is. Drop each control onto a grid. The horizontal axis is the placement point, from input screening to action authorization before a tool runs, to output filtering. The vertical axis is whether a deterministic check or a model-based check fit. Correct placement reveals the reasoning. **Not every zone will be filled, two cells will remain empty.**

*(Items to place)*

- **A.** Jailbreak and prompt-injection screen
- **B.** Banned term blocklist on the user message
- **C.** Toxicity judge on the generated response
- **D.** Refund authorization policy check before the tool runs

*(The grid: empty zones to drop the controls into)*

|  | Model-based | Deterministic |
|---|---|---|
| Input Screening |  |  |
| Output Screening |  |  |
| Action Authorization |  |  |

*(Answer key)*

- **A** *(correct zone: Input Screening × Model-based)*: Input, model-based, because the attack patterns are open-ended and a fixed rule list misses the next variant.
- **B** *(correct zone: Input Screening × Deterministic)*: Input, deterministic, because the match is exact and the check should run fast and cheap.
- **C** *(correct zone: Output Screening × Model-based)*: Output, model-based, because judging toxicity requires understanding that a function cannot encode reliably.
- **D** *(correct zone: Action Authorization × Deterministic)*: Action authorization, deterministic, because who is allowed to issue a refund must be auditable.

*(Feedback)*

- **All placed correctly.** *(all four right)*: You placed each control where it answers its own question and chose the check that fits. Open-ended intent goes to a model. Exact rules and authorization go to deterministic checks. That is the same model-based versus deterministic split you used on evals, applied to controls instead of tests.
- **Partially correct.** *(every wrong control at the right point on the path but with the wrong check type)*: The placement is right, but the check type is not. Authorization placed as model-based loses the audit trail, because a judgment call cannot be replayed as proof of who was allowed to act. An open-ended intent check placed as deterministic is brittle, because a fixed rule list cannot cover patterns it has never seen. Match the check to whether the decision must be proven or interpreted.
- **Some controls are in the wrong zone.** *(any control at the wrong point on the path)*: A control landed at the wrong point on the path. A toxicity judge placed on the input cannot see the response it is meant to evaluate, because the response does not exist yet. An authorization check placed on the output does not gate the action, because the tool has already run. Re-read the axis for where each question becomes answerable.

*(Feedback on "Skip for now")*

> **Skipped** Move on if you need to but come back before the cumulative task.
