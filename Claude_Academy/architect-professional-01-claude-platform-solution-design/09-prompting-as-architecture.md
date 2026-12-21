# Prompting as Architecture

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/claude-platform-solution-design/486647/scorm/2gvs1pi0tq0sq

## System Prompts & Guardrails

*Teaching · 10 min · Prompting as Architecture*

### Designing system prompts, templates, and guardrails

The model and context screen covered choosing a model tier and a context strategy. The other major lever in that decision area is the prompt itself. At enterprise scale the prompt is not a sentence you type, but an asset you design: a system prompt, a reusable template, and the guardrails that keep both safe and consistent. This is the first of three screens on prompting as an architectural discipline.

#### System-prompt architecture for enterprise reuse

A system prompt for a one-off chat and a system prompt that hundreds of requests a day depend on are different artifacts. The enterprise version is designed for reuse, which means it has structure: a clear statement of role and scope, the constraints the model must hold (what it must not do, what it must always do), and an output contract that names the shape the response has to take. When a system prompt is reused at scale, ambiguity is a defect multiplied across every request.

#### Templates: consistency and safety, enforced

A template is a system prompt with parameterized slots (the parts that change per request) and fixed scaffolding around them. The design goal is that the fixed scaffolding carries the consistency and safety guarantees, so that filling a slot cannot accidentally remove a constraint. A well-designed template makes the safe path the default path: the person using it supplies the variable content and inherits the guardrails without having to re-author them.

#### Description: the 4D competency applied to prompt design

Description is one of the four AI Fluency competencies, the discipline of telling the model precisely what you want: the scope of the task, the format of the output, and the constraints that bound it. Applied to prompt design, Description is what separates a prompt that works in a demo from one that holds in production. A well-described prompt names:

- **The scope:** What is in and out of bounds
- **The format:** The exact output contract
- **The constraints:** The rules that must never be violated

Underspecification is a gap the model fills with its own assumption, differently each time, and is the key failure to watch out for.

#### Diagnosing underspecification gaps

The architect's skill here is reading a prompt for what it fails to say. Where the prompt is silent, the model improvises and improvisation is exactly the non-determinism you do not want in a reused asset. Diagnosing the gap means asking, for each requirement the output must meet, whether the prompt actually states it or merely hopes for it. The fix is to make the implicit explicit: restate the goal alongside the instruction, name the format, and bound the constraints.

> **Cost · Complexity · Risk**
>
> **Cost:** A vague system prompt is paid for in every request that needs correction, retry, or human cleanup. Designing the prompt well once is far cheaper than diagnosing drift across thousands of calls.
>
> **Complexity:** Templates concentrate complexity in one place where it can be reviewed and governed, instead of scattering it across ad-hoc prompts no one owns.
>
> **Risk:** An underspecified guardrail is worse than a missing one, because it creates the appearance of a control without the substance. A constraint the model can quietly route around is not a constraint.

*(Hover definitions on highlighted terms in this screen.)*

- **system prompt**: Instructions set once per deployment to shape Claude's behavior across every request, distinct from the user's per-turn message.
- **guardrails**: A rule or check (in a prompt, code, or pipeline) that constrains Claude's output to stay within defined boundaries.

## Prompt Techniques

*Teaching · 7 min · Prompting as Architecture*

### Prompt engineering techniques across models

Once a prompt is designed for reuse, the next question is which technique to use inside it. The technique is chosen by the complexity of the task, not by habit. This screen covers the main techniques, how the choice changes across models, and how to avoid building bias into the prompt.

#### Technique selection by task complexity

| Technique | What it is | When it fits |
|---|---|---|
| **Zero-shot** | Instruction only, no examples. | Well-specified tasks the model already handles reliably; the default to try first. |
| **Few-shot** | A handful of input/output examples in the prompt. | Tasks where the desired format or judgment is easier to show than to describe. |
| **Chain-of-thought** | Prompt the model to reason step by step before answering. | Multi-step reasoning, arithmetic-like logic, or tasks where the path matters to the answer. |

The progression is deliberate: start zero-shot, add examples only if the task needs them, and add explicit reasoning only if the task's structure demands it. Each step adds tokens and latency, so reach for the lightest technique that meets the requirement.

#### Behavioral differences across models

The same prompt does not behave identically across model tiers or generations. A more capable model may need less scaffolding (fewer examples, less explicit step-by-step instruction) to reach the same quality, while a less capable model may need more. A prompt tuned for one model is a starting point for another, not a finished artifact. This is why a model swap is treated as a release and gated with an evaluation: the prompt-model pairing is what you are actually shipping.

#### Avoiding bias in prompt construction

Prompt construction can introduce bias the task never intended. Leading phrasing, unbalanced examples (few-shot sets that show only one kind of case), and assumptions baked into the instruction all steer the output in ways that can be easy to miss. The discipline is to phrase neutrally, balance examples across the cases the system will actually see, and check whether the prompt presumes an answer it should be eliciting.

#### Checkpoint: technique-selection matrix

For each task below, select the technique (zero-shot / few-shot / chain-of-thought) and type a one-sentence reason. Both are required before submitting.

*(Options in each dropdown)* Zero-shot · Few-shot · Chain-of-thought

*(Each task also has a text box; placeholder: "One-sentence reason…")*

| *(Task)* | *(Correct technique)* | *(Shown after a correct submit)* |
|---|---|---|
| Task 1. Classify a customer support ticket into one of five standard categories: billing, technical, returns, account, or general. | Zero-shot | **Correct: Zero-shot.** The task is well-specified, the categories are named, and the model handles classification reliably without examples. |
| Task 2. Extract structured fields, date, vendor, and amount, from expense receipts that vary widely in layout and formatting. | Few-shot | **Correct: Few-shot.** The desired extraction format is easier to demonstrate with examples than to describe in instructions, especially given layout variation. |
| Task 3. Determine whether a multi-step contract clause creates a liability under three conditions that interact with each other. | Chain-of-thought | **Correct: Chain-of-thought.** The answer depends on a sequence of conditional logic steps; prompting for step-by-step reasoning reduces the chance of skipping an interaction. |
| Task 4. Summarize a 400-word product description into two sentences. | Zero-shot | **Correct: Zero-shot.** Standard summarization on a well-bounded input; adding examples or explicit reasoning steps adds tokens and latency with no quality gain. |

*(Feedback)*

- *(Submitted with an item unanswered)* Answer every item before submitting.
- *(Submitted without a reason typed for every task)* Type a one-sentence reason for every task before submitting.
- *(All correct)* **You matched the technique to the task's complexity, not to habit.** The key split: show don't tell (few-shot) when format is hard to specify; step-by-step (chain-of-thought) when the answer depends on a reasoning path; instruction-only (zero-shot) when the task is clear and bounded.
- *(Any mismatch)* **At least one technique is over-reaching.** Chain-of-thought on a classification or summarization task pays for reasoning tokens on every call with no benefit, the task doesn't require a reasoning path. Re-read the technique-selection table and revise the mismatches.
- *(Skip for now)* **Skipped.** Move on if you need to, but technique selection is tested in the cumulative assembly. Come back before you attempt it.

> **Cost · Complexity · Risk**
>
> **Cost:** Heavier techniques cost tokens and latency on every call. Chain-of-thought on a task that does not need it is a recurring tax for no gain.
>
> **Complexity:** Few-shot examples are content to maintain: as the task evolves, stale examples quietly steer the model wrong.
>
> **Risk:** Bias introduced in the prompt is invisible in any single output and only shows up in aggregate, which is why neutral phrasing and balanced examples are a design requirement, not a polish step.

*(Hover definitions on highlighted terms in this screen.)*

- **tokens**: The unit Claude uses to process text; roughly a word-fragment. Cost and context limits are measured in tokens.

## Prompt Reuse & Skills

*Teaching · 8 min · Prompting as Architecture*

### Caching mechanics, modular prompts, and Skills

Reusable prompts raise a question the one-off prompt never does: how do you reuse them efficiently, and how do you package them so a team can share and govern them? This screen covers the mechanics of caching, the difference between a modular prompt library and a Skill, and the decision of which to use.

> **A cache that never hits**
>
> A team put their reusable analysis prompt into production and saw none of the cost savings caching was supposed to bring. The cause was ordering: they had placed the per-request content (the document being analyzed) at the top of the prompt, ahead of the large fixed instruction block. Because the cache matches on a stable prefix, putting dynamic content first meant the prefix changed on every request and the cache never hit. The fix was to reorder with fixed content first and dynamic content last.

#### Caching mechanics an architect designs around

##### Cache breakpoints

Caching works on a stable prefix. Mark the boundary between the fixed part of the prompt (cacheable) and the variable part (not), and keep the fixed part genuinely fixed.

##### Content ordering

Static before dynamic, always. The large, unchanging instruction block goes first; the per-request content goes after the breakpoint.

##### TTL selection

Match the cache lifetime to how often the fixed content actually changes and how frequently the prompt is called. A prompt called constantly benefits from a longer-lived cache; one called rarely may never amortize the write.

##### When the write overhead is not worth it

Writing to the cache has its own cost. If a prompt is called infrequently or its fixed portion is small, caching can cost more than it saves. Caching is a design decision, not a default to switch on everywhere.

#### Modular prompt libraries vs Skills as versioned reusable units

There are two ways to make a prompt reusable across a team. A modular prompt library is a shared collection of prompt fragments and templates that engineers assemble in their own code. A Skill is a more formal, versioned, self-contained unit: a SKILL.md that packages the instructions, optional executable scripts, and version management, so the whole procedure travels as one governed artifact. A Skill is the reuse primitive named in the foundations screen (packaging a repeatable procedure) applied to prompting.

#### The reuse decision: library or Skill

| Consideration | Lean toward a prompt library | Lean toward a Skill |
|---|---|---|
| **Repeatability** | An assembled, often-tweaked prompt per use. | A stable procedure run the same way every time. |
| **Distribution** | Shared within one codebase or team. | Distributed across teams or products that need the same procedure. |
| **Governance** | Lightweight; engineers own the fragments. | Needs versioning, approval, and rollback, Skills carry that. |

> **Cost · Complexity · Risk**
>
> **Cost:** Caching can cut cost substantially when it hits and add cost when it does not. The economics depend on call frequency and prefix size, so model them before committing.
>
> **Complexity:** A Skill concentrates a procedure into one versioned unit that can be reviewed and rolled back; a sprawl of copy-pasted prompts cannot.
>
> **Risk:** An ungoverned prompt that is copied across teams drifts into many slightly different versions, each with its own quietly different behavior. Versioned reuse is the control.

*(Hover definitions on highlighted terms in this screen.)*

- **caching**: Reuses a previously processed portion of a prompt to reduce cost and latency on repeated or templated requests.
- **Skill**: Reusable instruction packages that extend what Claude can do without rebuilding the prompt each time.

## Exercise: Reusable Prompt Asset

*Exercise · 6 min · Prompting as Architecture*

### Author the reusable prompt asset

> **The brief**
>
> A partner's support organization runs the same operation hundreds of times a day: given a customer's support ticket and the relevant section of the product manual, produce a drafted reply that follows the partner's tone guidelines, cites the manual section it relied on, and never promises a refund or a timeline the agent has not approved.

Draft the reusable prompt asset. Make the three design decisions below and write a brief rationale for each:

1. Where does the stable prefix end and the per-request content begin? Name the breakpoint placement and explain why.
2. How do you enforce the never-promise-a-refund guardrail structurally, not just as a stated instruction? Describe the output contract constraint.
3. Should this ship as a template or a Skill? Name the packaging choice and state the reason.

Write your answer, then reveal the model answer below. Feel free to ask Claude to compare what you've written with the provided answer.

**Your prompt asset design** *(free-text answer box; placeholder: "Name the cache-breakpoint placement, the output-contract guardrail, and the packaging choice, with a brief rationale for each…")*

> **Reveal the model answer**
>
> **Cache-breakpoint placement:** Put the role, tone rules, output contract, and never-promise guardrail first as the stable prefix, then the ticket and manual section as the only per-request content. Dynamic content before the breakpoint means the prefix changes on every call and the cache never hits. At hundreds of calls a day, the stable prefix is where the cost savings live.
>
> **Enforcing the guardrail:** Build it into the output contract as a structural constraint the format requires, not as a sentence in the role text. A rule stated in the role can be drifted past. A constraint built into the output contract shapes the response format and cannot be quietly ignored.
>
> **Packaging:** A versioned Skill. The procedure is stable, run identically hundreds of times a day across the support org, and needs versioning and rollback. A pasted prompt template each agent keeps locally has no central governance, cannot be rolled back, and drifts into slightly different versions over time.
