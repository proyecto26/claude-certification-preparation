# Pattern Selection

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/claude-platform-solution-design/486647/scorm/2gvs1pi0tq0sq

## Pattern Selection

*Teaching · 13 min · Pattern Selection*

### Composing primitives into augmented call, workflow, agent

Once you've established which parts of a task Claude owns versus what your systems and people own, the next decision is structural: what shape does Claude's involvement take?

There are three patterns to choose from: an augmented LLM, a workflow, and an agent. Each one takes a different position on two axes: predictability (how predictable the path through the work is) and model autonomy (how much autonomy you're willing to hand to the model).

#### Three patterns for structuring Claude's involvement

*(Tabs; each panel is written out below.)*

##### Augmented LLM

A single model invocation: you send the request, the model completes the task, and your code handles the wiring around it. You can add tool use, retrieval, or extended thinking to that call, but the model is still doing one bounded job in one pass. The control flow never branches based on what the model decides. Use this when the task is well-defined, the output is something you can verify, and there's no reason to split the work across multiple steps.

##### Workflow

You decompose the task into named steps and orchestrate them in your own code. Each step may or may not call Claude. Because the control flow lives in your code rather than inside the model, you can log it, test it, and reason about its behavior the same way you would any other piece of software. Use this when error cost is real, observability matters, and the steps can be determined in advance.

##### Agent

You give Claude a goal and a set of tools and the model determines its own sequence of steps to reach that goal. The control flow lives inside the model, not in your code. That's what makes it an agent rather than a workflow: the path through the work is not written in advance anywhere you can inspect. Use this only when the path through the work cannot be enumerated in advance, and only when the cost of an unexpected or inconsistent output is acceptable and recoverable. In production, agents are typically bound by constrained tool entry points, per-turn budgets, explicit permissions, and stopping criteria. These constraints are not options; they keep an agent from becoming a liability.

#### Mapping use cases by predictability and autonomy

Plot any use case on two axes: how predictable the path is, and how much autonomy you are willing to grant the model.

<!-- diagram from the module -->

```mermaid
quadrantChart
    x-axis "LOW PREDICTABILITY" --> "HIGH PREDICTABILITY"
    y-axis "MODEL AUTONOMY: LOW" --> "HIGH"
    Agent: [0.28, 0.83]
    Workflow: [0.50, 0.55]
    Augmented LLM: [0.72, 0.26]
```

- **Agent**: High autonomy, low predictability. The model owns the trajectory.
- **Workflow**: Predictable shape; bounded model judgment inside each step.
- **Augmented LLM**: High predictability, low autonomy. One bounded model call.

**Augmented LLMs** sit in the high-predictability, low-autonomy quadrant. You know the task, you know what good looks like, and the model executes it once.

**Workflows** occupy the middle band. The overall shape is predictable, but each step may involve model judgment in a contained way.

**Agents** sit in the high-autonomy, low-predictability corner. This is the pattern to reach for when enumerating the steps in advance and is the expensive part of the problem: open-ended investigation, long-horizon work, and tasks where the next move depends on what the last one turned up. Claude Code is a production-proven example: it explores an unfamiliar codebase, decides which files to read based on what it has already found, and runs multi-step engineering work that no one could script ahead of time. That is the capability agents unlock, but the associated cost is just as real. This is where non-deterministic failures concentrate in production, because the model's trajectory is the control flow and there's no code boundary where a guard can sit.

#### Sub-patterns within workflows

Choosing a workflow doesn't fully specify the design. There are four shapes a workflow can take, and each reflects a different assumption about how the steps relate to each other.

| Sub-pattern | Shape | When it earns its place | Examples |
|---|---|---|---|
| **Chaining** | Step 2 takes step 1's output as its input, working sequentially and linearly. | Use this when the task naturally decomposes into stages with clear handoffs, such as extract, then classify, then summarize. Each stage has a defined output that the next stage consumes. | A contract review pipeline: the first call extracts all obligations and deadlines from the raw document, the second classifies each by risk level, and the third drafts a summary memo for the lawyer. Each stage has a clean output the next stage consumes. |
| **Routing** | A classifier, often Claude itself, decides which downstream path to take. | Use this when inputs vary in kind and different kinds require different handling. | An incoming support ticket arrives: A classifier reads it and routes billing questions to a retrieval index over account data, technical issues to a retrieval index over product documentation, and escalations directly to a human queue. The same input entry point, three different handling paths. |
| **Parallelization** | Multiple model calls run concurrently; results are aggregated or voted on. | Use this when sub-tasks are independent and can run at the same time. Reviewing multiple files or reviewing distinct sections of a long document fits this shape because neither sub-task depends on the other's output. | A due diligence review across twelve supplier contracts: Each contract is sent to a separate model call simultaneously. All twelve results are returned and aggregated into a single risk report. No call depends on another's output, so there's no reason to run them sequentially. |
| **Evaluator-optimizer** | One model call produces a first attempt at the output. A second call evaluates it and requests revision. The loop repeats until a quality criterion is met or a retry limit is reached. | Use this when quality is verifiable but a single attempt isn't reliable enough. Code generation ran against a test suite, or structured-output extraction with a strict schema, are common applications. | A model drafts a response to a customer complaint. A second model call grades the draft against a rubric (does it name the specific issue, take ownership, offer concrete next steps in the brand's tone) and checks whether the output matches the expected structure. If it doesn't, the evaluator returns specific feedback and the generator rewrites. The loop exits when every rubric item passes or hits a retry limit. |

These four patterns aren't mutually exclusive. Most production workflows combine more than one pattern, and the right choice is usually the simplest one that meets the error tolerance and observability requirements of the task, and revisit that choice once you have production data; escalate only when measurement shows the simpler pattern falling short.

#### A framework for choosing the right pattern: five factors in sequence

Walk through these five factors in sequence. For each one, ask whether the factor rules out any of the three patterns – Augmented LLM, Workflows, Agent. The first factor that rules out a pattern is the deciding one. The table below shows what each pattern costs you on each factor, so you can see exactly where the tradeoffs land.

| Factor | The question to answer | Augmented LLM | Workflow | Agent |
|---|---|---|---|---|
| **Predictability** | Can you enumerate the steps in advance? | Low: single bounded task. | Low: you wrote the path. | High: trajectory is unpredictable by design. |
| **Error cost** | What does a wrong answer cost: a retry, an audit, a lawsuit? | Medium: exposes you to the model's output distribution without step-level guards. | Low: deterministic guards sit between steps. | High: exposes you to the full output distribution across multiple turns. |
| **Observability** | Can your operations team see what happened and reconstruct why? | Medium: a single call is easy to log but opaque inside. | Low: steps log as code does, with standard tooling. | High: the trajectory reads like a transcript; most current observability tooling isn't built to alert on this. |
| **Latency budget** | What is the user-visible deadline? | Low: fastest in standard configurations, though extended thinking or retrieval adds time. | Medium: predictable but additive in duration. | High: runtime is open-ended; budget for the worst case, not the median. |
| **Cost** | What's the per-request token cost at your expected volume? | Low: fewest tokens per request. | Medium: scales with step count. | High: iterative reasoning, multi-turn tool use, retries, and growing context can materially increase token usage and latency. Poorly bounded agents are often the most expensive pattern. |

#### Try prompting before you consider fine-tuning

If prompting feels unreliable, the instinct for many engineers is to reach for fine-tuning. On Claude, that's usually the wrong first move. Work through this sequence first:

- Optimize the prompt. Most reliability problems are prompt problems.
- Add tool use or retrieval if the prompt alone isn't enough.
- Move to a stronger pattern like an evaluator-optimizer if quality still isn't where it needs to be.
- Only then consider fine-tuning.

Fine-tuning does have a place, but in specific situations:

- The task runs at very high volume and inference cost is the real constraint.
- Latency is critical and a smaller specialized model will outperform a prompted general one.
- The output needs to follow a consistent format and prompting hasn't solved it reliably.

Outside those situations, fine-tuning locks you to a fixed model version and narrows your options without much to show for it. Treat it as the last step in a deliberate progression, not a quick fix for a prompt that isn't working yet.

> **Note on availability**
>
> Fine-tuning Claude is not broadly available. Access is limited, varies by model and delivery route, and changes as Anthropic expands the program. Confirm current options with the Anthropic account team before recommending this path to a partner.

These three patterns are not abstract categories. Each is an assembly of the primitives you inventoried in the foundations section: an augmented call is the model plus tools; a workflow is primitives wired together in your own code; an agent is the model choosing its own sequence of tool calls. Choosing a pattern is choosing how to compose those parts.

#### Skills-based architecture as a packaging option

Alongside choosing a pattern, decide how the capability is packaged. Three options sit on a spectrum: a prompt-only solution (instructions alone), direct tool use (the model calls functions in your code), and a Skills-based architecture (a versioned, reusable Skill that packages the procedure, its instructions, and any scripts as one governed unit). Reach for a Skill when the same procedure runs repeatedly, needs to be distributed across teams or products, or must be versioned and governed.

Apply the Delegation lens to the pattern itself: does this pattern grant Claude appropriate or excessive decision authority for the risk profile in front of you? An agent that can act autonomously is the right choice only when the stakes and reversibility of its actions justify the autonomy it is given.

> **Cost · Complexity · Risk**
>
> **Cost:** Agents don't automatically cost more than workflows. What drives cost is how much context accumulates across the conversation and how many model calls are made. A poorly designed workflow can cost more than a well-designed agent. Design matters more than the pattern label.
>
> **Complexity:** Workflows and agents fail in different ways. A workflow fails when a step in your code fails. An agent fails when the model makes a bad decision somewhere in a sequence of turns. That second type of failure is harder to spot and harder to diagnose, and your standard debugging tools won't catch it the same way.
>
> **Risk:** An agent's autonomy is your liability surface. An agent can do anything its tools allow, including combinations you didn't test for. The broader the tool permissions, the larger the space of things that can go wrong. Keep the tool entry point as narrow as the task allows.

*(Hover definitions on highlighted terms in this screen.)*

- **augmented call**: The simplest agentic pattern: a single Claude call enhanced with tools or retrieval, no multi-step orchestration.

## Watch Out: Flexibility vs Non-determinism

*Watch Out · 4 min · Pattern Selection*

### When the team wanted flexibility and got non-determinism

> **Setup hook: when teams pick agents and shouldn't**
>
> This is a common mistake. Agents are often chosen because a task feels open-ended, not because the task requires one. But feeling uncertain about how to structure the work is different from a task where the steps genuinely can't be determined in advance. If you could have written the steps in code, you could have used a workflow instead of an agent and avoided taking on unnecessary complexity of non-deterministic control flow.

The three quotes below are from a single team's 90-day retrospective. Each one names a different layer of the same underlying mistake.

> "We picked an agent because we didn't want to constrain it too early. By month two we'd added so many guardrail tools we'd basically rewritten the workflow inside the agent loop, minus the logging."

> "Compliance came in and asked which step approved the disbursement. We pointed at a model turn. They asked which version of the model. We checked the trace. The version had rolled forward two weeks earlier and nobody had re-validated."

> "The actual paths through the system, when we mined the traces, fell into only four shapes. Four. We could have written that as a router and four chains and saved ourselves six months."

#### What broke and why

Each quote names a distinct failure, and they compound in order.

**The team optimized for unknown future flexibility instead of the known present shape.** When the team mined their traces at month three, the actual paths through the system fell into four shapes, all enumerable from week one. The workflow they needed was a router with four chains. They built an agent instead and spent six months reconstructing that structure inside the loop.

**Non-determinism became a compliance problem.** When an auditor asked which step had approved a disbursement, the team could only point to a model turn. What the agent pattern specifically added was having no discrete, auditable step to point to. This is how agent autonomy becomes a compliance risk: not in normal operation, but when an external party needs a deterministic answer and the system can only produce a trajectory.

**An unpinned model version compounded the gap.** The auditor then asked which version of the model had run. The trace showed the version had rolled forward two weeks earlier with no re-validation checkpoint. That roll-forward is a model-governance gap and would have been a problem under any pattern: an unpinned version with no re-validation gate or a workflow that shipped the same way would have inherited the same exposure. Only one of these two failures is about the agent pattern itself.

> Choosing an agent when you're not sure if it is the right pattern is not a safe default. An agent is the right choice only when the steps through the work genuinely can't be determined in advance. If the steps are known upfront, choosing an agent over a workflow means paying for flexibility you won't use: extra tokens, latency, and audit gaps that surface when compliance asks something your traces can't answer.
>
> Agents shouldn't be avoided, but they should be fit for purpose. If the work had been genuinely unpredictable, an agent would have been the right call for exactly that reason. This team's mistake was jumping to an agent when the four paths through their system were knowable from the start. A router and four chains would have given them a clean, auditable structure. Instead, they spent six months rebuilding that structure by hand inside an agent loop.

*(Hover definitions on highlighted terms in this screen.)*

- **Non-determinism**: The property that identical inputs to Claude can produce different outputs across calls, unlike traditional deterministic code.

## Multi-Agent Systems

*Teaching · 9 min · Pattern Selection*

### Multi-agent systems and orchestration

Pattern selection told you when to reach for an agent. Some problems are too large or too varied for a single agent to hold in one context. When that happens, the design moves to multiple agents working together: an orchestrator that decomposes the work and subagents that each carry part of it. This screen teaches how those systems are structured, how they fail, and where a human belongs in the loop.

#### Orchestrator and subagents: roles, delegation, synthesis

A multi-agent system has two roles.

**The orchestrator**

Owns the goal: it decomposes the work, decides what to delegate, and synthesizes the results into a single answer. The orchestrator never does the sub-task work itself; its job is delegation and synthesis.

**The subagents**

Own scoped sub-tasks: each runs in its own context, does one piece, and returns a result.

Three things must be designed, not assumed: how the work is decomposed into sub-tasks, how each subagent's result is structured so the orchestrator can combine it, and how the orchestrator resolves conflicts or gaps when the results come back.

#### The worked pattern: fan-out over a large work item

The most common multi-agent shape is a fan-out. For example: A parent agent faces a work item too large for one context: a 400-file codebase to audit, a 200-document corpus to summarize, and a regulatory filing to check against fifty rules. The orchestrator splits the item into independent units, dispatches one subagent per unit (in parallel where the units do not depend on each other), and then synthesizes the returned results into a single deliverable. Here the win is twofold: each subagent works in a clean context sized to its unit, and independent units run concurrently.

#### Error recovery: where a failure can be caught, and where it cannot

In a multi-agent system, the architectural question to ask is 'Where is each failure mode recoverable?'.

- A subagent failure is usually recoverable: if one unit fails, the orchestrator can retry it, route it elsewhere, or drop it and flag the gap, while the rest of the work proceeds.
- An orchestrator failure is usually not recoverable: if the agent that owns the goal and holds the synthesis loses its thread, the whole run fails, and partial subagent work may be stranded.

Design for this asymmetry, make subagent work idempotent and retryable, and protect the orchestrator's state.

| Failure | Where it lands | Design response |
|---|---|---|
| A subagent returns a malformed or empty result | Subagent boundary (recoverable) | Validate each result; retry or re-route the failed unit; record the gap rather than failing the run. |
| Two subagents return conflicting results | Synthesis step (recoverable) | Give the orchestrator an explicit conflict-resolution rule, or escalate the conflict to a human. |
| The orchestrator loses the goal or its synthesis state | Orchestrator (often unrecoverable) | Protect orchestrator state; checkpoint progress so a failed run can resume rather than restart. |
| Traces fragment across orchestrator and subagents | Observability (cross-cutting) | Propagate a shared trace identifier so a single run is reconstructable end to end. |

#### Human-in-the-loop checkpoint patterns for agent workflows

A multi-agent system can take many actions before a human ever sees the output, which makes checkpoint placement a deliberate design choice. A human-in-the-loop checkpoint is a gate that pauses execution for review, positioned by the risk and reversibility of the action about to be taken. Place a gate before any irreversible or high-stakes action a subagent would otherwise take autonomously; sample lower-stakes actions rather than gating each one. The full treatment of routing by stakes will be covered in a later section, here the point is that the gate is part of the orchestration design, not bolted on afterward.

> **Cost · Complexity · Risk**
>
> **Cost:** Multi-agent systems multiply token spend, every subagent has its own context, and the orchestrator pays to synthesize. Reach for the pattern when the work genuinely exceeds one context, not as a default.
>
> **Complexity:** Each added agent is another failure boundary to observe and govern. The discipline is the fewest agents that meet the requirement, with clear ownership of the goal.
>
> **Risk:** The dangerous failure is the silent one: a subagent drops a unit and the orchestrator synthesizes a confident, complete-looking answer over incomplete work. Validate coverage, do not assume it.

## Watch Out: Fan-out Drop

*Watch Out · 4 min · Pattern Selection*

### When fan-out hid a dropped unit

#### The trace

A compliance team built a multi-agent system to check a 50-section vendor contract against an internal policy checklist. The orchestrator fanned the work out to one subagent per section, each returning a pass/flag verdict, and synthesized a clean summary: "48 sections reviewed, 3 flagged." The summary read as complete and was circulated to the legal lead.

Two sections had never been reviewed. One subagent had timed out and returned nothing; another had failed to parse a scanned page and returned an empty result. The orchestrator, given no coverage check, counted only the results it received and reported "48 reviewed", but there were 50 sections, and nobody had told the synthesis step to reconcile the count.

#### What broke and why

- **No coverage check at synthesis.** The orchestrator synthesized over the results it happened to receive, with no rule that the number of results must equal the number of units dispatched.
- **A recoverable failure was never recovered.** A timed-out subagent is the recoverable case, but only if something retries it or flags the gap. Here the failure was silent because nothing was watching the boundary.
- **Confident synthesis over incomplete work.** The output's fluency masked the gap. A multi-agent system fails most dangerously when the summary looks complete and is not.

> **Why this broke**
>
> Completeness was assumed, not verified. The orchestrator dispatched 50 units and reported on the results it received. Two units never came back, and nothing in the design noticed the difference. Three gaps lined up to let that through.
>
> 1. **The count was never reconciled.** The synthesis step added up the verdicts it received and stopped there. No rule said the number of results had to match the number of units dispatched, so 48 returned results became "48 reviewed" instead of "two are missing."
> 2. **A recoverable failure had nothing watching it.** A timed-out subagent and an empty parse result are both the recoverable case, but only when something retries the unit or flags the gap. No component owned the subagent boundary, so both failures passed silently.
> 3. **The output read as complete.** The summary was fluent and well-formed, which is exactly what made the gap invisible. A multi-agent system fails most dangerously when a confident summary is built over work that was never finished. The fix is a coverage check at synthesis: results returned must equal units dispatched, or the run flags the difference before anyone reads the summary.

*(Hover definitions on highlighted terms in this screen.)*

- **multi-agent system**: An architecture where multiple Claude instances (agents) each handle a subtask, coordinated by an orchestrating layer.
- **fanned the work out**: Fan-out: splitting one task across multiple parallel agent calls; a common source of silently dropped units of work if not tracked.

## Checkpoint: Critique Orchestration

*Checkpoint · 5 min · Pattern Selection*

### Critique the orchestration design

> **Draft architecture submitted for review**
>
> Below is a draft multi-agent architecture submitted for review: an orchestrator fanning a large document-classification job out to subagents. Six components are listed. Select the three that carry a control or failure-boundary defect.

Select **exactly 3** components that carry a control or failure-boundary defect.

<!-- diagram from the module -->

```mermaid
flowchart TD
    n1["1. Orchestrator decomposes the corpus into per-document units"]
    n2["2. Subagents run in parallel, each returns a verdict"]
    n3["3. Synthesis sums returned verdicts into a report"]
    n4["4. Irreversible action (auto-archive) taken with no human gate"]
    n5["5. No retry or gap-flag on a failed subagent"]
    n6["6. Shared trace ID propagated to every subagent"]
    n1 --> n2
    n2 --> n3
    n3 --> n4
```

| *(#)* | *(Component, with a checkbox)* | *(Is selecting it correct?)* |
|---|---|---|
| 1 | Orchestrator decomposes the corpus into per-document units | *(no)* |
| 2 | Subagents run in parallel, each returns a verdict | *(no)* |
| 3 | Synthesis sums returned verdicts into a report | *(yes)* |
| 4 | Irreversible action (auto-archive) taken with no human gate | *(yes)* |
| 5 | No retry or gap-flag on a failed subagent | *(yes)* |
| 6 | Shared trace ID propagated to every subagent | *(no)* |

*(Feedback)*

- *(Exactly the three correct components selected)* **You found all three.** Notice what they share: each is a place where a failure or a high-stakes action crosses a boundary unobserved. That's where multi-agent designs break.
- *(Otherwise)* **N of 3 correct defects selected; M incorrect.** The defect most often missed is the synthesis step: summing verdicts without checking that results returned equal units dispatched lets silent gaps through. Re-read the error-recovery and reconciliation section, then reselect.
- *(Skip for now)* **Skipped.** The cumulative assembly asks you to name an orchestrated subagent role in your own design, so revisit this before you attempt it.

*(Hover definitions on highlighted terms in this screen.)*

- **multi-agent**: An architecture where multiple Claude instances (agents) each handle a subtask, coordinated by an orchestrating layer.
