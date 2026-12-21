# Steerability

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/steerability · 25 min

**By the end, you'll be able to:**

- Explain why steerability works (fine-tuning taught the model instruction-following) and why it has limits (instructions are followed via pattern-matching, not understanding)
- Predict where control is tightest (short, concrete, verifiable instructions) versus loosest (long reasoning chains, abstract asks, native precision tasks)
- Identify reasoning drift, letter-over-spirit, and brittle arithmetic as characteristic steerability failures
- Recognize system prompts, code execution, visible reasoning, and structured outputs as product features addressing this limitation

### How steerability affects generative AI outputs

### Video: Steerability

<!-- visual at 00:00 skipped: logo (Anthropic "A\" mark) -->

<!-- visual at 00:02 skipped: logo ("ANTHROPIC Academy") -->

<!-- visual at 00:03 skipped: title card ("Steerability in AI models") -->

<!-- visual at 00:09 skipped: speaker lower-third ("Matt" / "Anthropic") -->

If you've ever told an AI, "Be concise," and it dutifully trimmed the response but cut the one part you cared about, you've already encountered this topic.

Steerability is the model's ability to follow your directions.

<!-- diagram from video at 00:38 (single icon tile: hand on a slider) -->
```mermaid
flowchart LR
  A["Steerability"]
```

You say, "Respond with a table," and you get a table. You say, "Write this from a skeptic's point of view," and it shifts perspective.

<!-- diagram from video at 00:48 (all five tiles faded) -->
```mermaid
flowchart TD
  subgraph W["Ways to steer AI's output"]
    direction LR
    A["Specify a role"] ~~~ B["Specify a tone"] ~~~ C["Specify a format"]
    D["Provide a word limit"] ~~~ E["Provide a set of rules"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,E dim
```

Specify a role, a tone, a format, a word limit, a set of rules, and the model applies them, often on the first try.

<!-- diagram from video at 00:49 ("Specify a role" lit; the other four tiles still faded) -->
```mermaid
flowchart TD
  subgraph W["Ways to steer AI's output"]
    direction LR
    A["Specify a role"] ~~~ B["Specify a tone"] ~~~ C["Specify a format"]
    D["Provide a word limit"] ~~~ E["Provide a set of rules"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E dim
```

<!-- diagram from video at 00:50 ("Specify a tone" lit too) -->
```mermaid
flowchart TD
  subgraph W["Ways to steer AI's output"]
    direction LR
    A["Specify a role"] ~~~ B["Specify a tone"] ~~~ C["Specify a format"]
    D["Provide a word limit"] ~~~ E["Provide a set of rules"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E dim
```

<!-- diagram from video at 00:51 ("Specify a format" and "Provide a word limit" lit; "Provide a set of rules" still faded) -->
```mermaid
flowchart TD
  subgraph W["Ways to steer AI's output"]
    direction LR
    A["Specify a role"] ~~~ B["Specify a tone"] ~~~ C["Specify a format"]
    D["Provide a word limit"] ~~~ E["Provide a set of rules"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E dim
```

<!-- diagram from video at 00:52 ("Provide a set of rules" lit; all five tiles lit) -->
```mermaid
flowchart TD
  subgraph W["Ways to steer AI's output"]
    direction LR
    A["Specify a role"] ~~~ B["Specify a tone"] ~~~ C["Specify a format"]
    D["Provide a word limit"] ~~~ E["Provide a set of rules"]
  end
```

This didn't happen automatically. Out of the box, a pre-trained model is a document completer with no concept of helping.

<!-- diagram from video at 00:59 (first box lit) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B dim
```

Fine-tuning is a second round of training where the model learns from curated examples of good assistant behavior.

<!-- diagram from video at 01:03 (both boxes lit) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
```

That's where it picks up the habit of treating your text as a request, breaking tasks into steps, and following the rules you set.

But steerability isn't the same thing as understanding. The model follows your instructions through the same pattern completion engine it uses for everything else. There's always some gap between the words you typed and the intent you had in mind, and many interesting AI limitations live in that gap.

Let me show you what that gap looks like. I'll ask Claude, "Summarize this report in under 100 words. And make it punchy." So that's 100 words. It's punchy.

<!-- on-screen at 01:34 (Claude home screen with the PDF attached, input still empty) -->
*(on screen at 01:34, Claude home screen)*

- Good evening, Matt
- Meridian Financial Group
- PDF
- How can I help you today?
- Sonnet 4.6
- Write
- Learn
- Code
- Career chat
- Claude's choice

<!-- on-screen at 01:38 (the prompt typed in) -->
*(on screen at 01:38, typed prompt)*

- **Summarize this report in under 100 words. And make it punchy.**
- Sonnet 4.6

<!-- on-screen at 01:39 (the message sent with the PDF; loading indicator) -->
*(on screen at 01:39, the sent message)*

- **Summarize this report in under 100 words. And make it punchy.**
- Reply...
- Claude is AI and can make mistakes. Please double-check responses.

<!-- on-screen at 01:44 (the answer, complete) -->
*(on screen at 01:44, the complete answer)*

- **Meridian Financial Group is firing on all cylinders.** ESG assets hit $156B (+47%), infrastructure returns crushed benchmarks at 16.3%, and regulatory ratings are "exemplary." The board greenlit asset sales, Southeast Asia expansion, and a $47M equity retention program to stop tech companies poaching their best people. Key tensions to watch: ESG margins running 15% below traditional products, talent turnover at 14.3% in critical roles, and heavy concentration in Asia-Pacific infrastructure. Big bets on renewables, digital transformation, and sustainable finance — but profitability vs. purpose remains the central balancing act.

The instruction was followed to the letter. But the one qualified finding I actually needed made the summary less punchy, so it got cut. The model honored what I said and missed what I meant.

It helps to picture your instructions on a spectrum. On one end, you've got directions that are short, concrete, and easy to check. "Respond as a table." "Under 100 words." "Use this exact schema." These sit firmly in the capability zone. The pattern is simple to match, and you can verify it at a glance. Slide toward the other end, and control starts to thin out. Long chains of reasoning where a small mistake in step two quietly carries through steps three, four, and five. Abstract directions like, "Be insightful" where the model has to guess what you mean.

So the question to ask yourself isn't, "Did I write a good prompt?" It's more like, "How much room is there between what I typed and what I actually want?" When you're in the capability zone, steerability gives you a lot.

<!-- diagram from video at 02:44 (all seven boxes faded, marker at the left end) -->
```mermaid
flowchart LR
  subgraph TT["Steerability"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Tight control over format and style"]
    B["Ability to set a persona"]
    C["Multi-step task execution"]
    D["Iterative refinement"]
  end
  subgraph LZ["Limitation zone"]
    E["Reasoning drift"]
    F["Literal over nuanced"]
    G["Instructions as an attack surface"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,E,F,G dim
```

Tight control over format and style, the ability to set a persona and have the model hold it across a whole conversation, multi-step task execution where you lay out a process and it works through it, and iterative refinement where shorter, more formal, try the opposite angle, all land.

<!-- diagram from video at 02:48 ("Tight control over format and style" lit; the other six boxes still faded) -->
```mermaid
flowchart LR
  subgraph TT["Steerability"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Tight control over format and style"]
    B["Ability to set a persona"]
    C["Multi-step task execution"]
    D["Iterative refinement"]
  end
  subgraph LZ["Limitation zone"]
    E["Reasoning drift"]
    F["Literal over nuanced"]
    G["Instructions as an attack surface"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E,F,G dim
```

<!-- diagram from video at 02:50 ("Ability to set a persona" lit too) -->
```mermaid
flowchart LR
  subgraph TT["Steerability"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Tight control over format and style"]
    B["Ability to set a persona"]
    C["Multi-step task execution"]
    D["Iterative refinement"]
  end
  subgraph LZ["Limitation zone"]
    E["Reasoning drift"]
    F["Literal over nuanced"]
    G["Instructions as an attack surface"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E,F,G dim
```

<!-- diagram from video at 02:56 ("Multi-step task execution" lit too; "Iterative refinement" still faded) -->
```mermaid
flowchart LR
  subgraph TT["Steerability"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Tight control over format and style"]
    B["Ability to set a persona"]
    C["Multi-step task execution"]
    D["Iterative refinement"]
  end
  subgraph LZ["Limitation zone"]
    E["Reasoning drift"]
    F["Literal over nuanced"]
    G["Instructions as an attack surface"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D,E,F,G dim
```

<!-- diagram from video at 03:00 ("Iterative refinement" lit; the capability column is complete, the limitation boxes still faded) -->
```mermaid
flowchart LR
  subgraph TT["Steerability"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Tight control over format and style"]
    B["Ability to set a persona"]
    C["Multi-step task execution"]
    D["Iterative refinement"]
  end
  subgraph LZ["Limitation zone"]
    E["Reasoning drift"]
    F["Literal over nuanced"]
    G["Instructions as an attack surface"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,F,G dim
```

Drift toward the edge and you'll see reasoning drift.

<!-- diagram from video at 03:05 (the marker slides to the right end) -->
```mermaid
flowchart LR
  subgraph TT["Steerability"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Tight control over format and style"]
    B["Ability to set a persona"]
    C["Multi-step task execution"]
    D["Iterative refinement"]
  end
  subgraph LZ["Limitation zone"]
    E["Reasoning drift"]
    F["Literal over nuanced"]
    G["Instructions as an attack surface"]
  end
  CZ <-...- MK((" ")) -.-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,F,G dim
```

<!-- diagram from video at 03:08 (first limitation box lit) -->
```mermaid
flowchart LR
  subgraph TT["Steerability"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Tight control over format and style"]
    B["Ability to set a persona"]
    C["Multi-step task execution"]
    D["Iterative refinement"]
  end
  subgraph LZ["Limitation zone"]
    E["Reasoning drift"]
    F["Literal over nuanced"]
    G["Instructions as an attack surface"]
  end
  CZ <-...- MK((" ")) -.-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class F,G dim
```

Small errors compound over long chains and the model doesn't notice. Letter over spirit. Like we just saw, the instruction is honored literally but uselessly.

<!-- diagram from video at 03:14 (second limitation box lit) -->
```mermaid
flowchart LR
  subgraph TT["Steerability"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Tight control over format and style"]
    B["Ability to set a persona"]
    C["Multi-step task execution"]
    D["Iterative refinement"]
  end
  subgraph LZ["Limitation zone"]
    E["Reasoning drift"]
    F["Literal over nuanced"]
    G["Instructions as an attack surface"]
  end
  CZ <-...- MK((" ")) -.-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class G dim
```

Instructions as an attack surface. Because the model follows instructions embedded in text, a malicious instruction hidden inside a document or web page can be followed too.

<!-- diagram from video at 03:19 (all seven boxes lit) -->
```mermaid
flowchart LR
  subgraph TT["Steerability"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Tight control over format and style"]
    B["Ability to set a persona"]
    C["Multi-step task execution"]
    D["Iterative refinement"]
  end
  subgraph LZ["Limitation zone"]
    E["Reasoning drift"]
    F["Literal over nuanced"]
    G["Instructions as an attack surface"]
  end
  CZ <-...- MK((" ")) -.-> LZ
  end
```

This is called prompt injection. More of a security concern than a daily one, but worth knowing exists.

A few product features are built specifically to narrow these gaps. System prompts and custom instructions give you standing directions that don't dilute as the conversation gets longer.

<!-- diagram from video at 03:41 (first box lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that help"]
    A["System prompts and custom instructions"]
    B["Visible reasoning"]
    C["Structured output modes"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C dim
```

Visible reasoning lets you catch drift at step two rather than discovering it in the final answer.

<!-- diagram from video at 03:47 (second box lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that help"]
    A["System prompts and custom instructions"]
    B["Visible reasoning"]
    C["Structured output modes"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C dim
```

And structured output modes, JSON schemas, function calling, narrow the room for letter over spirit wandering.

<!-- diagram from video at 03:52 (all three boxes lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that help"]
    A["System prompts and custom instructions"]
    B["Visible reasoning"]
    C["Structured output modes"]
  end
```

<!-- visual at 03:59, 04:00 skipped: section card / transition ("Actionable tips") -->

State the goal alongside the steps.

<!-- diagram from video at 04:02 (first box lit) -->
```mermaid
flowchart TD
  subgraph S["Staying in the capability zone"]
    A["State the goal alongside the steps"]
    B["Break long chains with checkpoints"]
    C["Restate the goal rather than the instruction"]
    D["Keep concrete, verifiable instructions near the task"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D dim
```

"I'm trying to persuade a skeptical audience," gives the model more to work with than a format spec alone. Break long chains with checkpoints.

<!-- diagram from video at 04:10 (second box lit) -->
```mermaid
flowchart TD
  subgraph S["Staying in the capability zone"]
    A["State the goal alongside the steps"]
    B["Break long chains with checkpoints"]
    C["Restate the goal rather than the instruction"]
    D["Keep concrete, verifiable instructions near the task"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D dim
```

Ask for an intermediate result you can verify before the model keeps going. When an instruction lands literally but uselessly, restate the goal rather than the instruction.

<!-- diagram from video at 04:17 (third box lit) -->
```mermaid
flowchart TD
  subgraph S["Staying in the capability zone"]
    A["State the goal alongside the steps"]
    B["Break long chains with checkpoints"]
    C["Restate the goal rather than the instruction"]
    D["Keep concrete, verifiable instructions near the task"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D dim
```

Repeating, "Be concise" louder doesn't fix a concision problem that was really an intent problem. Keep concrete, verifiable instructions near the task.

<!-- diagram from video at 04:29 (all four boxes lit) -->
```mermaid
flowchart TD
  subgraph S["Staying in the capability zone"]
    A["State the goal alongside the steps"]
    B["Break long chains with checkpoints"]
    C["Restate the goal rather than the instruction"]
    D["Keep concrete, verifiable instructions near the task"]
  end
```

Short and checkable beats long and ambiguous.

In the 4D Framework, steerability is both the thing Description exploits and the constraint it operates inside. Good Description narrows the gap between your words and your intent, and it shapes Delegation too. Tasks that need long reasoning chains or native numeric precision need either tighter human checkpoints or a different tool entirely.

The model will follow you. Your job is to make sure 'following you' and 'doing what you actually need' point in the same direction.

<!-- visual at 05:04 skipped: end card (Anthropic logo, QR code, copyright) -->

**Summary:** The model follows your instructions the same way it does everything else: by continuing a pattern. That makes it remarkably steerable. It also means there's always a gap between what you intended and what landed, and most of the interesting failures live in that gap.

### How much are you actually in control?

Exercise: for a scenario with a strict word-count instruction, the learner places a guess on a five-point continuum from "trust it" to "high risk," then locks it in to see where most learners land and why, revealing steerability's strengths, failure patterns, and mitigating product features.

Before you read

You ask AI to **write exactly 100 words, no more** . How closely do you need to check the result? Pick a spot on the continuum, then lock in your guess.

![](https://academy.claude.com/assets/v1/pictoKnobs-l02c6wf6.png)

#### Steerability

How much am I in control?

Capability

Limitation

Trust it

Spot-check

Check details

Verify carefully

High risk

Pick a stop, then lock in your guess. The lesson opens up once you do.

Lock in my guess

*(interactive: all states captured from the page)*

#### After "Lock in my guess" (shown for any stop)

Your guess

Typical

Short, concrete, verifiable instructions (“respond as a table,” “under 100 words”)

Long reasoning chains, abstract asks, native precision

WHAT THIS ENABLES

Precise control over format, style, length, and tone

Role-setting: adopt a persona or expertise framing and hold it

Multi-step task execution following a clear process

Iterative refinement (“make it shorter,” “more specific here”)

WHERE IT CHARACTERISTICALLY FAILS

Reasoning drift: small errors compound over long chains

Letter over spirit: instruction satisfied literally, intent missed

Prompt injection: unwanted/unsafe instructions in documents can be followed too

PRODUCT FEATURES THAT PUSH THE EDGE OUT

System prompts / custom instructions: standing directions that don’t dilute

Code execution: offload math to an actual interpreter

Visible reasoning: catch drift at step two, not the final answer

Structured output modes: cut down on letter-over-spirit wandering

#### Feedback — Trust it

Guess locked: Trust it

CHECK YOUR INTUITION

You picked: Trust it

Most learners pick: Spot-check

Format and length instructions are exactly what fine-tuning optimized for. The model follows them closely, though exact counts can drift by a word or two.

You picked Trust it; most learners pick Spot-check. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — Spot-check

Guess locked: Spot-check

CHECK YOUR INTUITION

You picked: Spot-check

Most learners pick: Spot-check

Format and length instructions are exactly what fine-tuning optimized for. The model follows them closely, though exact counts can drift by a word or two.

Spot on. Your intuition matches where most learners place this.

Read on to learn more.

#### Feedback — Check details

Guess locked: Check details

CHECK YOUR INTUITION

You picked: Check details

Most learners pick: Spot-check

Format and length instructions are exactly what fine-tuning optimized for. The model follows them closely, though exact counts can drift by a word or two.

You picked Check details; most learners pick Spot-check. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — Verify carefully

Guess locked: Verify carefully

CHECK YOUR INTUITION

You picked: Verify carefully

Most learners pick: Spot-check

Format and length instructions are exactly what fine-tuning optimized for. The model follows them closely, though exact counts can drift by a word or two.

You picked Verify carefully; most learners pick Spot-check. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — High risk

Guess locked: High risk

CHECK YOUR INTUITION

You picked: High risk

Most learners pick: Spot-check

Format and length instructions are exactly what fine-tuning optimized for. The model follows them closely, though exact counts can drift by a word or two.

You picked High risk; most learners pick Spot-check. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

### Key takeaways

- **Steerability** means the model follows instructions via Next Token Prediction.
  - **Capability zone:** short, concrete, verifiable instructions. Format specs, length limits, explicit roles.
  - **Limitation zone:** long chains of reasoning, abstract or ambiguous instructions, anything requiring native numerical or logical precision.
  - **Characteristic failures:** reasoning drift (small errors compound) and letter-over-spirit (the instruction was honored but the intent wasn't).
  - **System prompts, code execution, visible reasoning, and structured output modes** exist to keep your intent from diluting.
  - **When an instruction is followed literally but uselessly, restate the goal.** Repeating the instruction with more force won't close the gap.
- **4D connection:** Steerability is what makes Description powerful and what bounds it. Understanding the gap between words and intent changes how you write prompts and where you insert checkpoints.

### Exercises

#### The Goal Rewrite

Why? The gap between what you say and what you mean is where most steerability failures live. This exercise teaches you to prompt from intent, not just from instruction.

Pick a task from your Lesson 1 list that involves multiple steps or a specific output format. Write down the goal in one sentence: what you're actually trying to accomplish, not just what the output should look like. ("Convince my team this timeline is realistic" is a goal. "Three bullet points" is a format.)

Now run three probes:

1. **Probe 1: Tight control.** Give a short, concrete, verifiable instruction related to your task: "respond as a three-column table," "exactly five bullet points," "second person throughout." Check whether it held precisely. This is the capability zone: the instruction is simple enough to pattern-match perfectly.
2. **Probe 2: Reasoning drift.** Ask for a version of your task that requires 4–5 dependent steps. Review the output step by step. Did a small error early on carry through to the end? Now try again, but ask the AI to stop and show you the result of step 2 before continuing. Compare what you get when you insert a checkpoint versus when you let it run.
3. **Probe 3: Letter vs. spirit.** Give an instruction that could be satisfied literally but uselessly. "Make this shorter" on a draft where the real problem is structure. "Make this more professional" on an email where the real problem is that it's burying the ask. See what you get. Then re-prompt with the goal stated explicitly alongside the instruction: "Make this shorter. My goal is to keep the executive's attention through the key finding on page two." Compare.

Go back to your task list. For any multi-step tasks, note where you'd insert a checkpoint. For any tasks where you've been prompting with format alone, draft the goal statement you'll add next time.

### Lesson reflection

- How often have you been stating format but not goal? What changes when you include both?
- What's one recurring task where you'll add a mid-process checkpoint starting this week?
