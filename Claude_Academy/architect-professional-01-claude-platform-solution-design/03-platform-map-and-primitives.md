# Platform Map & Primitives

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/claude-platform-solution-design/486647/scorm/2gvs1pi0tq0sq

## The Platform Map

*Teaching · 12 min · Platform Map & Primitives*

### Entry points, build-time interfaces, delivery routes

Throughout this course you will choose how a user reaches Claude, but before that, you need a consistent set of vocabulary. Three terms are often used interchangeably, but they sit at different layers of the architecture. This screen teaches each of these terms. Choosing between them comes later, once the rest of the design is in place.

#### Three layers, three distinct decisions

These three layers are not alternatives to one another. Every deployment involves all three and confusing them is the most common source of muddled architecture conversations.

**Entry Points**

What a person or system directly interacts with. Entry Points are the wrappers that decide who can talk to Claude and how.

**Examples:** Claude.ai (web, mobile, desktop), Claude Code, a custom application built on the API.

**Build-time interfaces**

How an engineer programs against Claude, the layer the partner's code is written to.

**Examples:** The direct API, the SDKs, MCP, the Agent SDK.

**Delivery routes**

Where API traffic terminates. Delivery routes determine whose infrastructure the request runs on.

**Examples:** Anthropic directly, AWS Bedrock, GCP Vertex AI, Microsoft Foundry.

#### Why keeping the layers distinct matters

An entry point is chosen for the user and the work. A build-time interface is chosen for the engineering team and the integration. A delivery route is chosen for the partner's cloud commitments and compliance posture. These are three different conversations with three different stakeholders, and a decision in one layer rarely dictates the others.

For now, focus on learning their names and their distinction. Selecting among them under real constraints will be taught later, once you have a model, a pattern, and an architecture to fit them to.

> **A failure that came from collapsing the layers**
>
> A proposal for a retail banking workflow solution put Claude Code, an engineering entry point, in front of a non-engineering audience because, in the author's words, "it's all Claude." It is all Claude, in the sense that the same model sits underneath every entry point. But the entry point is the wrapper, and Claude Code was built for developers running a terminal, not for bank branch staff following a workflow. Treating the three layers as one erased the distinction that should have ruled the choice out immediately.

> **Cost · Complexity · Risk**
>
> **Cost:** Every entry point carries its own integration cost. Picking the wrong layer because the vocabulary was unclear can lead to paying for the wrong solution, then paying again to replace it.
>
> **Complexity:** When the three layers are named and discussed precisely, a design review can isolate exactly which decision is contested. When they are blurred, the review argues in circles.
>
> **Risk:** An entry point chosen before the user is named is a common and avoidable architecture error that is often traceable to collapsing these three distinct layers into one concept.

## Checkpoint: Platform Layers

*Checkpoint · 4 min · Platform Map & Primitives*

### Place each piece in its layer

Click a platform piece to select it, then click the right layer bucket to place it. Click a placed chip to return it to the pool. All 8 items must be placed before submitting.

*(Buckets)* Entry Points · Build-time Interfaces · Delivery Routes

| *(Item)* | *(Correct bucket)* |
|---|---|
| claude.ai | Entry Points |
| Direct API | Build-time Interfaces |
| Claude Desktop | Entry Points |
| SDKs | Build-time Interfaces |
| Bedrock / Vertex / Foundry | Delivery Routes |
| Claude Code | Entry Points |
| MCP | Build-time Interfaces |
| Agent SDK | Build-time Interfaces |

*(Feedback)*

- *(All correct)* **All eight in the right layer.** The build-time interfaces all describe how code reaches Claude, the entry points describe who reaches Claude, and the route describes where the request runs.
- *(6–7 correct)* **N of 8 correct.** The misses usually sit on the interface layer. A build-time interface is the layer your code is written to, not something a person opens. Move those and try again.
- *(5 or fewer correct)* **N of 8 correct.** Start over with the three pieces a person opens directly, claude.ai, Claude Desktop, Claude Code, those are the entry points. Then place the rest.
- *(Skip for now)* **Skipped.** The platform layers come up again throughout the module, so come back and sort them correctly before the cumulative assembly.

## The AI Primitives

*Teaching · 16 min · Platform Map & Primitives*

### The parts an architect assembles solutions from

Every pattern and architecture in this course is an assembly of a small set of primitives. Name them once, here, so the later lessons become combinations of parts you already recognize.

This screen names the seven primitives, their job, and a one-line statement to teach you what each one is for. You are not choosing among them yet; you are learning what each one is for.

#### Seven primitives, seven jobs

Read each primitive as a single job. Rather than going deep on any one primitive, keep a wholistic view of all seven for now. A key skill as an architect is composing these primitives to develop a solution.

Click each card to flip it: the front names the primitive and its one-word job, the back gives the one-line definition.

*(Flip cards; front and back of each card.)*

| *(Front: label)* | *(Front: title)* | *(Back)* |
|---|---|---|
| Act | **Tools** | What lets the model take an action or fetch a result from your code, a function the model can call. |
| Connect | **MCP** | A protocol for exposing a set of tools so multiple Claude clients can reach the same entry points. |
| Isolate / parallelize | **Subagents** | Hand a scoped sub-task to a separate context so work runs in isolation or in parallel. |
| Guarantee | **Hooks** | Deterministic code that fires on defined events to enforce a rule the model cannot skip. |
| Package a procedure | **Skills** | A versioned, reusable unit (instructions plus optional scripts) that packages a repeatable procedure. |
| Coordinate peers | **Agent Teams** | Multiple agents working as coordinated peers, each owning part of a larger goal. |
| Compose at runtime | **Dynamic Workflows** | Assemble the steps of a workflow at runtime rather than fixing them in advance. |

Agent Teams (coordinated peer agents) and Dynamic Workflows (runtime composition) extend older vocabulary of single agents and fixed workflows. You will see them named in current practitioner conversations even though many existing systems predate them.

#### Why inventory them now

The patterns taught later in this module, the augmented call, the workflow, the agent, are not abstract categories. Each pattern is a particular assembly of the seven primitives. A workflow is steps wired in your code, often using tools. An agent is the model choosing its own sequence of tool calls. A multi-agent system is an orchestrator delegating to subagents. When you reach those lessons, you will be composing primitives you have already named, not meeting them for the first time.

> **Scenario: A failure that came from missing shared vocabulary**
>
> In an architecture review, someone said "we'll use an agent." Five people in the room heard five different things: one heard a single tool-using model, one heard a multi-step workflow, one heard a team of subagents, one heard Claude Code, and one heard a chatbot. The design conversation stalled for twenty minutes before anyone realized they were describing different architectures with the same word. By establishing a common understanding of the primitive vocabulary, the team can operate with clarity and efficiency.

> **Cost · Complexity · Risk**
>
> **Cost:** Reaching for a heavier primitive than the job requires is paid for in latency, tokens, and operational surface area, every request. E.g., Using a team of agents when a single tool call would suffice.
>
> **Complexity:** Each primitive added to a design is a part to build, observe, and govern. The discipline is to use the fewest primitives necessary to meet the requirement.
>
> **Risk:** Without a shared vocabulary, teams cannot effectively communicate because they do not agree on what the parts are.

*(Hover definitions on highlighted terms in this screen.)*

- **entry points**: The interface through which end users or systems access Claude in production (e.g. claude.ai, a custom app, an API integration).

## Checkpoint: Match Primitives

*Checkpoint · 4 min · Platform Map & Primitives*

### Match the primitive to the job

Match each item on the left to its match on the right across the three sets. This is the readiness check before the design half of the module. Answer all three sets, then submit.

#### Set 1 of 3: Behavior properties to their design consequence

Match each property to the design consequence it creates.

*(Options in each dropdown)* Why evaluation frameworks exist · Why retrieval and tools exist · Why context strategy is a design decision · Why human-in-the-loop placement matters

| *(Item)* | *(Correct match)* |
|---|---|
| Non-determinism | Why evaluation frameworks exist |
| Knowledge boundary | Why retrieval and tools exist |
| Context as a finite resource | Why context strategy is a design decision |
| Confidence is not correctness | Why human-in-the-loop placement matters |

#### Set 2 of 3: Platform pieces to their layer

Match each platform piece to the layer it sits in.

*(Options in each dropdown)* Entry point · Build-time interface · Delivery route

| *(Item)* | *(Correct match)* |
|---|---|
| Claude Code | Entry point |
| MCP | Build-time interface |
| Bedrock | Delivery route |

#### Set 3 of 3: Primitives to their job

Match each primitive to the one-word job it does.

*(Options in each dropdown)* Act · Isolate / parallelize · Guarantee · Package a procedure

| *(Item)* | *(Correct match)* |
|---|---|
| Tools | Act |
| Subagents | Isolate / parallelize |
| Hooks | Guarantee |
| Skills | Package a procedure |

*(Feedback)*

- *(Submitted with an item unanswered)* Answer every item before submitting.
- *(All correct)* **Foundations are in place.** You can name the forces you design around (Set 1), the layers you choose among (Set 2), and the parts you assemble (Set 3). The design work starts now.
- *(Misses in one set)* **Most of it holds.** The set with the misses tells you which foundation screen to revisit: Set 1 points to the four-properties lesson, Set 2 to the platform map, Set 3 to the primitives inventory. Re-read that one screen and redo just that table.
- *(Misses in more than one set)* **More than one set is off.** Take them one table at a time: revisit the four-properties lesson for Set 1, the platform map for Set 2, and the primitives inventory for Set 3, then redo each table in order.
- *(Skip for now)* **Skipped.** Skipping is discouraged here. This is the gate between knowing the vocabulary and applying it, and the three sets map directly to the three foundation screens. Come back and complete all three tables before moving into the design lessons.
