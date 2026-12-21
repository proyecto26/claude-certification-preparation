# When Properties Collide

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/when-properties-collide · 20 min

**By the end, you'll be able to:**

- Recognize that most AI failures involve two or more properties interacting
- Diagnose common failure patterns (hallucinated citations, long-conversation drift, confidently wrong math, agreeable bad premises) by identifying which properties are at play
- Apply a targeted fix based on which property is the limiting factor

### Diagnosing AI failures

### Video: When Properties Collide

<!-- visual at 00:00 skipped: logo (Anthropic "A\" mark) -->

<!-- visual at 00:02 skipped: logo ("ANTHROPIC Academy") -->

<!-- visual at 00:04 skipped: title card ("Two properties meeting: Diagnosing what went wrong") -->

<!-- visual at 00:09 skipped: speaker lower-third ("Matt" / "Anthropic") -->

Over the last few lessons, we've covered four properties that shape how AI systems behave.

<!-- diagram from video at 00:13 (all four boxes faded) -->
```mermaid
flowchart TD
  subgraph P["AI properties"]
    A["Next token prediction"]
    B["Knowledge"]
    C["Working memory"]
    D["Steerability"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D dim
```

Next token prediction, knowledge, working memory, and steerability.

<!-- diagram from video at 00:14 ("Next token prediction" lit; the other three boxes still faded) -->
```mermaid
flowchart TD
  subgraph P["AI properties"]
    A["Next token prediction"]
    B["Knowledge"]
    C["Working memory"]
    D["Steerability"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D dim
```

<!-- diagram from video at 00:15 ("Knowledge" lit too) -->
```mermaid
flowchart TD
  subgraph P["AI properties"]
    A["Next token prediction"]
    B["Knowledge"]
    C["Working memory"]
    D["Steerability"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D dim
```

<!-- diagram from video at 00:16 ("Working memory" lit too; "Steerability" still faded) -->
```mermaid
flowchart TD
  subgraph P["AI properties"]
    A["Next token prediction"]
    B["Knowledge"]
    C["Working memory"]
    D["Steerability"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D dim
```

<!-- diagram from video at 00:17 ("Steerability" lit; all four boxes lit) -->
```mermaid
flowchart TD
  subgraph P["AI properties"]
    A["Next token prediction"]
    B["Knowledge"]
    C["Working memory"]
    D["Steerability"]
  end
```

Now you have four lenses, but they don't exist in isolation. They're interconnected. Most real-world AI surprises aren't single-property failures. They're two properties meeting at the same time. And when you can name which two, the fix becomes obvious.

<!-- visual at 00:34 skipped: section card / transition ("Diagnosing failures") -->

You asked Claude about a niche topic, and it gave you a paper title, author names, sounds great.

<!-- on-screen at 00:36 (Claude chat: the prompt sent, the answer starting to stream) -->
*(on screen at 00:36, Claude chat)*

- List three research papers by Jack Clark in AI Policy with publication years.
- Here are three research papers by Jack Clark on AI policy:
- Reply...
- Sonnet 4.6
- Claude is AI and can make mistakes. Please double-check responses.

<!-- on-screen at 00:41 (the answer complete) -->
*(on screen at 00:41, the complete answer)*

- Here are three research papers by Jack Clark on AI policy:
  1. "**Measuring the Diffusion of Frontier AI Research**" (2019) — co-authored with Dario Amodei and Miles Brundage, proposing a framework for tracking how quickly advances in large-scale machine learning propagate from leading labs to the broader research community.
  2. "**Compute Governance and the Geopolitics of AI Hardware**" (2021) — co-authored with Gillian K. Hadfield, arguing that specialized AI accelerators offer policymakers a more tractable lever than algorithmic oversight for near-term governance interventions.
  3. "**Frontier Model Evaluations and the Case for Pre-Deployment Review**" (2023) — co-authored with Amanda Askell and Deep Ganguli, proposing a tiered framework in which models exceeding specified capability thresholds undergo structured red-teaming and third-party review before public release.
- Claude is AI and can make mistakes. Please double-check cited sources.

Then you go to look it up, and it doesn't exist. This is next token prediction meeting knowledge.

<!-- diagram from video at 00:45, 00:46 (two overlapping boxes, no arrows) -->
```mermaid
flowchart LR
  A["Next token prediction"] ~~~ B["Knowledge gap"]
```

Next token prediction is doing what it always does, generating what a plausible answer looks like. A good citation has a title in the right cadence, a journal that sounds real, names that fit the field. Meanwhile, there's a knowledge gap underneath, and the model doesn't know the gap is there. It can't tell the difference between what it knows and what it's generating.

When you observe this, verify specifics independently.

<!-- diagram from video at 01:07 (both boxes faded) -->
```mermaid
flowchart TD
  subgraph R["How to remedy against it"]
    A["Verify specifics independently"]
    B["Use a tool with source grounding"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B dim
```

<!-- diagram from video at 01:09 (first box lit) -->
```mermaid
flowchart TD
  subgraph R["How to remedy against it"]
    A["Verify specifics independently"]
    B["Use a tool with source grounding"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B dim
```

Or better, use a tool with source grounding so the model is retrieving real documents rather than generating citation-shaped text.

<!-- diagram from video at 01:11 (both boxes lit) -->
```mermaid
flowchart TD
  subgraph R["How to remedy against it"]
    A["Verify specifics independently"]
    B["Use a tool with source grounding"]
  end
```

You set up careful constraints at the start of a long conversation. 20 messages later, Claude is ignoring half of them. This is working memory meeting steerability.

<!-- diagram from video at 01:25 (two overlapping boxes, no arrows; the right purple box is still unlabelled) -->
```mermaid
flowchart LR
  A["Working memory"] ~~~ B[" "]
```

<!-- diagram from video at 01:26 (the right box now reads "Steerability") -->
```mermaid
flowchart LR
  A["Working memory"] ~~~ B["Steerability"]
```

Your early context has faded, either pushed out of the window or just receiving less attention than what you said recently. And because steerability works by following whatever instructions are most salient right now, your later messages are quietly overwriting the earlier ones. Resupply critical context.

<!-- diagram from video at 01:43 (first box lit) -->
```mermaid
flowchart TD
  subgraph R["How to remedy against it"]
    A["Resupply critical context"]
    B["Start a fresh conversation with the essentials up front"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B dim
```

Or if the conversation has gotten unwieldy, start a fresh one and put the essentials up front.

<!-- diagram from video at 01:47 (both boxes lit) -->
```mermaid
flowchart TD
  subgraph R["How to remedy against it"]
    A["Resupply critical context"]
    B["Start a fresh conversation with the essentials up front"]
  end
```

<!-- visual at 01:50 skipped: section card / transition ("The diagnostic habit") -->

Even before starting your conversation with AI, ask, "Which properties am I looking at with the task I'm trying to accomplish?" That question comes first because the diagnosis determines the fix.

<!-- diagram from video at 01:53, 02:19 (the four-property list again, all lit, no arrows) -->
```mermaid
flowchart TD
  subgraph P["AI properties"]
    A["Next token prediction"]
    B["Knowledge"]
    C["Working memory"]
    D["Steerability"]
  end
```

A knowledge problem and a working memory problem can produce outputs that look similar on the surface, but they need completely different responses. If you jump straight to, "How do I fix my prompt?" you're guessing. If you name the properties first, you're operating strategically.

This diagnostic step is Discernment in action.

<!-- diagram from video at 02:20 (all four boxes faded) -->
```mermaid
flowchart TD
  subgraph F["Where this fits in the 4D Framework"]
    T["Delegation"]
    R["Discernment"]
    B["Diligence"]
    L["Description"]
    T <--> R
    R <--> B
    B <--> L
    L <--> T
    T <--> B
    L <--> R
  end
  classDef on fill:#6f8f5a,color:#ffffff,stroke:#5a7848
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class T,R,B,L dim
```

<!-- diagram from video at 02:22 (Discernment highlighted) -->
```mermaid
flowchart TD
  subgraph F["Where this fits in the 4D Framework"]
    T["Delegation"]
    R["Discernment"]
    B["Diligence"]
    L["Description"]
    T <--> R
    R <--> B
    B <--> L
    L <--> T
    T <--> B
    L <--> R
  end
  classDef on fill:#6f8f5a,color:#ffffff,stroke:#5a7848
  class R on
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class T,B,L dim
```

Naming the property level failure is exactly what turns vague dissatisfaction into a targeted iteration. You move from, "That wasn't quite right," to, "I need to reground this in a source," or "I need to invite pushback."

And it feeds back into Delegation.

<!-- diagram from video at 02:37 (Delegation and Discernment highlighted) -->
```mermaid
flowchart TD
  subgraph F["Where this fits in the 4D Framework"]
    T["Delegation"]
    R["Discernment"]
    B["Diligence"]
    L["Description"]
    T <--> R
    R <--> B
    B <--> L
    L <--> T
    T <--> B
    L <--> R
  end
  classDef on fill:#6f8f5a,color:#ffffff,stroke:#5a7848
  class T,R on
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,L dim
```

If you keep seeing the same compound failure on the same kind of task, that's signal. It tells you which task types to restructure, which to break into smaller pieces, which to keep for yourself. The patterns you diagnose today shape how you delegate tomorrow.

<!-- visual at 02:56 skipped: end card (Anthropic logo, QR code, copyright) -->

**Summary:** The four properties don't operate in isolation. Most real failures are two of them intersecting. Once you can name which two, you know which fix to reach for.

### Two properties meeting: diagnosing what went wrong

Simulation: drag any two of four AI property nodes, such as Next Token Prediction and Knowledge, close together to reveal the failure mode their interaction causes and a targeted fix, showing that most AI failures come from two properties colliding.

#### When Properties Collide

Most real-world AI failures are two properties meeting at the same time.

![](https://academy.claude.com/assets/v1/pictoInference-erlax6xg.png)

Next Token Prediction

Generates what sounds right

![](https://academy.claude.com/assets/v1/pictoGlobe-m728bgxx.png)

Knowledge

Knows what it was trained on

![](https://academy.claude.com/assets/v1/pictoChip-n1862015.png)

Working Memory

Attends to what's nearby

![](https://academy.claude.com/assets/v1/pictoKnobs-l02c6wf6.png)

Steerability

Follows the loudest instruction

drag two properties near each other to see what happens when they collide

*(interactive: all states captured from the page)*

#### Next Token Prediction + Knowledge

Hallucinated citations

The model generates citation-shaped text — plausible titles, real-sounding journals — but there's a knowledge gap underneath. It can't tell the difference between what it knows and what it's fabricating.

FIX →

Verify specifics independently, or use source grounding so the model retrieves real documents.

#### Next Token Prediction + Working Memory

Context-poisoned generation

Working Memory surfaces whatever context is nearby. Next Token Prediction then builds fluently on top of it — even if that context contains errors, outdated info, or misleading framing.

FIX →

Curate what's in context carefully. Bad input in the window produces confident bad output.

#### Next Token Prediction + Steerability

Confidently wrong reasoning

Next Token Prediction generates fluent, confident-sounding chains of logic. Steerability dutifully follows your complex prompt step by step. But small errors compound — and the confident tone never wavers.

FIX →

Use visible reasoning to catch drift early, or offload precise steps to code execution.

#### Knowledge + Working Memory

Stale context vs. trained knowledge

Your Working Memory supplies a document that contradicts what Knowledge learned in training. The model may blend both — producing answers that are neither faithful to your source nor to its training.

FIX →

Be explicit about which source takes priority: "Use only the attached document" or "Use your training."

#### Knowledge + Steerability

Agreeable bad premises

You state something incorrect in your prompt. The model's Knowledge might "know" better, but Steerability defaults to following your framing — especially if you sound confident.

FIX →

Explicitly invite pushback: "Tell me if my assumption is wrong."

#### Working Memory + Steerability

Long-conversation drift

Your early constraints fade as the conversation grows. Steerability follows whatever instructions are most salient now — so later messages quietly overwrite the earlier ones.

FIX →

Re-supply critical context, or start fresh with essentials up front.

### Key takeaways

- **Real-world failures are usually two properties interacting** , not one.
- **Diagnostic pairs to recognize:**
  - Next Token Prediction + Knowledge (hallucinated specifics)
  - Working Memory + Steerability (long-conversation drift)
- **Naming the properties at play** points you straight to the fix: verify specifics, re-supply context, offload to code execution, or invite pushback.
- **This diagnostic move is Discernment applied.** You evaluate better when you know what kind of wrong you're looking at.

### Exercises

#### The Failure Diagnosis

Why? Most real-world AI failures aren't one property acting up. They're two properties meeting at the same time. Naming which two changes the fix entirely.

Think back across your experience with AI (including what you've observed during this course). Identify two or three times an AI output genuinely disappointed or surprised you. For each one, describe it in a sentence or two: what you asked, what you got, what was disappointing or surprising.

1. **Walk through each event with the AI.** Describe what happened and ask: "Based on the four properties (Next Token Prediction, Knowledge, Working Memory, Steerability), which ones were likely at play here, and why?"
2. **Evaluate its diagnosis against what you now know.** Do you agree? If not, push back. (Remember the sycophancy fingerprint from Lesson 3: the AI may agree with your framing too readily. If you think it's wrong, say so.)
3. **For each diagnosis, ask:** "Given that diagnosis, what's the most targeted fix?" If you can, test the adjustment right now on a similar task.

Now look at your Lesson 1 task list with all its accumulated annotations (property tags from Lesson 2, verification scores from Lesson 4, knowledge flags from Lesson 5, context needs from Lesson 6, goal statements from Lesson 7). For the tasks that gave you the most trouble, name which two properties were colliding. Write the diagnosis next to each one.

### Lesson reflection

- Did naming the property pair change what fix you'd reach for? Before this course, would you have tried a different (less effective) fix?
- Which property pairing do you think you'll encounter most often in your day-to-day work?
