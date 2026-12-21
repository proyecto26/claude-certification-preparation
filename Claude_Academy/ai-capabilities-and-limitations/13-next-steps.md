# Next Steps

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/next-steps · 15 min

**By the end, you'll be able to:**

- Synthesize the four properties and training fingerprints into a working mental model
- Connect the Capabilities and Limitations framework to the 4D Framework as two halves of one system
- Identify one concrete change to make in your AI practice this week

### Applying the 4D framework to get better AI outputs

### Video: Next Steps

<!-- visual at 00:00 skipped: logo (Anthropic "A\" mark) -->

<!-- visual at 00:02 skipped: logo ("ANTHROPIC Academy") -->

<!-- visual at 00:03 skipped: title card ("Looking forward") -->

<!-- visual at 00:09 skipped: speaker lower-third ("Kristen" / "Anthropic") -->

When you started this series, you probably had some version of one question: Why does AI do that? But you're leaving with something better than a list of answers. You're leaving with a structure that lets you answer the next, "Why does it do that?" yourself. Models change, features ship, edge cases surprise people. These properties remain. What you've built in this course is the ability to stop being surprised.

<!-- visual at 00:38 skipped: section card ("The understanding you now hold") -->

Let's take a quick tour back through what you're taking with you. First, models are trained in two stages.

<!-- diagram from video at 00:44 (both boxes faded) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B dim
```

Pretraining builds a document completer.

<!-- diagram from video at 00:47 (first box lit) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B dim
```

Fine-tuning layers an assistant on top.

<!-- diagram from video at 00:50 (both boxes lit) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
```

Every behavior you see, helpful or strange, traces back to one of those two fingerprints.

Once models are created, they exhibit four properties: next token prediction, knowledge, working memory, and steerability.

<!-- diagram from video at 01:01 ("Next Token Prediction" lit, the other three faded) -->
```mermaid
flowchart TD
  A["Next Token Prediction<br/>Where do AI answers come from?"]
  B["Knowledge<br/>What does AI actually know?"]
  C["Working Memory<br/>What is the AI paying attention to right now?"]
  D["Steerability<br/>How much am I in control?"]
  A ~~~ B ~~~ C ~~~ D
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D dim
```

<!-- diagram from video at 01:02 ("Knowledge" lit too) -->
```mermaid
flowchart TD
  A["Next Token Prediction<br/>Where do AI answers come from?"]
  B["Knowledge<br/>What does AI actually know?"]
  C["Working Memory<br/>What is the AI paying attention to right now?"]
  D["Steerability<br/>How much am I in control?"]
  A ~~~ B ~~~ C ~~~ D
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D dim
```

<!-- diagram from video at 01:03 ("Working Memory" lit too; "Steerability" still faded) -->
```mermaid
flowchart TD
  A["Next Token Prediction<br/>Where do AI answers come from?"]
  B["Knowledge<br/>What does AI actually know?"]
  C["Working Memory<br/>What is the AI paying attention to right now?"]
  D["Steerability<br/>How much am I in control?"]
  A ~~~ B ~~~ C ~~~ D
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D dim
```

<!-- diagram from video at 01:04 ("Steerability" lit; all four rows lit) -->
```mermaid
flowchart TD
  A["Next Token Prediction<br/>Where do AI answers come from?"]
  B["Knowledge<br/>What does AI actually know?"]
  C["Working Memory<br/>What is the AI paying attention to right now?"]
  D["Steerability<br/>How much am I in control?"]
  A ~~~ B ~~~ C ~~~ D
```

Each one is a continuum with a capability zone, a limitation zone, and product features that push the edge further out. The same mechanism is always running. The only thing that changes is where your task lands on the line.

And when something goes wrong, it's almost always two of these properties meeting. A fabricated citation is next token prediction meeting a knowledge gap.

<!-- diagram from video at 01:22 (title "Hallucinated citation", two overlapping boxes, both unlabelled, no arrows) -->
```mermaid
flowchart LR
  subgraph H["Hallucinated citation"]
    A[" "] ~~~ B[" "]
  end
```

<!-- diagram from video at 01:24 (the boxes now read "Next token prediction" and "Knowledge gap") -->
```mermaid
flowchart LR
  subgraph H["Hallucinated citation"]
    A["Next token prediction"] ~~~ B["Knowledge gap"]
  end
```

Drift over a long conversation is working memory fading while steerability takes new instructions too literally.

<!-- diagram from video at 01:26 (title "Drift over a long conversation", both boxes unlabelled, no arrows) -->
```mermaid
flowchart LR
  subgraph D["Drift over a long conversation"]
    C[" "] ~~~ E[" "]
  end
```

<!-- diagram from video at 01:28 (the left box reads "Working memory"; the right box still unlabelled) -->
```mermaid
flowchart LR
  subgraph D["Drift over a long conversation"]
    C["Working memory"] ~~~ E[" "]
  end
```

<!-- diagram from video at 01:29 (the right box reads "Steerability") -->
```mermaid
flowchart LR
  subgraph D["Drift over a long conversation"]
    C["Working memory"] ~~~ E["Steerability"]
  end
```

That's how you diagnose and adjust. It's not "What broke?" but "Which two things collided?"

<!-- visual at 01:38 skipped: section card / transition ("Two halves of one system") -->

Now here's what ties all of this together with the 4D Framework you may already know. These two frameworks aren't separate things you have to juggle.

<!-- diagram from video at 01:46 (all eight boxes faded; rows sit side by side, no edges) -->
```mermaid
flowchart LR
  subgraph H["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph P["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    I["Knowledge"]
  end
  H ~~~ P
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,E,F,G,I dim
```

The 4Ds are what you do: Delegation, Description, Discernment, and Diligence.

<!-- diagram from video at 01:51 ("Delegation" lit; the other seven boxes still faded) -->
```mermaid
flowchart LR
  subgraph H["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph P["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    I["Knowledge"]
  end
  H ~~~ P
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E,F,G,I dim
```

<!-- diagram from video at 01:53 ("Description" lit too) -->
```mermaid
flowchart LR
  subgraph H["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph P["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    I["Knowledge"]
  end
  H ~~~ P
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E,F,G,I dim
```

<!-- diagram from video at 01:54 ("Discernment" lit too; "Diligence" still faded) -->
```mermaid
flowchart LR
  subgraph H["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph P["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    I["Knowledge"]
  end
  H ~~~ P
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D,E,F,G,I dim
```

<!-- diagram from video at 01:55 ("Diligence" lit; the left column is complete, the AI properties still faded) -->
```mermaid
flowchart LR
  subgraph H["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph P["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    I["Knowledge"]
  end
  H ~~~ P
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,F,G,I dim
```

The four properties we discussed in this course are what you're responding to when you do them.

Understanding next token prediction makes you better at Discernment because you know that fluency and accuracy are independent variables.

<!-- diagram from video at 02:02 (Next token prediction lit) -->
```mermaid
flowchart LR
  subgraph H["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph P["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    I["Knowledge"]
  end
  H ~~~ P
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,F,I dim
```

Understanding working memory makes you better at Description, because you know context is leverage, and you stop assuming the model remembers everything.

<!-- diagram from video at 02:10 (Working memory lit) -->
```mermaid
flowchart LR
  subgraph H["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph P["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    I["Knowledge"]
  end
  H ~~~ P
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,I dim
```

Understanding steerability makes you better at Delegation, because you know where control is high, and where it's less precise.

<!-- diagram from video at 02:17 (Steerability lit) -->
```mermaid
flowchart LR
  subgraph H["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph P["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    I["Knowledge"]
  end
  H ~~~ P
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class I dim
```

The machine layer sharpens the human layer.

<!-- diagram from video at 02:20 (Knowledge lit; all eight shown) -->
```mermaid
flowchart LR
  subgraph H["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph P["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    I["Knowledge"]
  end
  H ~~~ P
```

It's not two different systems. It's just opposite sides of the same coin.

<!-- visual at 02:32 skipped: section card ("What calibrated trust actually looks like") -->

Calibrated trust with AI gets talked about like it's an attitude, but it's actually a habit. It means that before you hand something to an AI, you run a quick internal check. Is this well-worn territory or sparse?

<!-- diagram from video at 02:45 (first question lit) -->
```mermaid
flowchart TD
  subgraph Q["Where does this task sit on each continuum?"]
    A["Is this well-worn territory or sparse?"]
    B["Is this topic recent or stable?"]
    C["Is my context comfortably inside the window?"]
    D["Are my instructions concrete or is there room between my words and my intent?"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D dim
```

Is this topic recent or stable?

<!-- diagram from video at 02:49 (second question lit) -->
```mermaid
flowchart TD
  subgraph Q["Where does this task sit on each continuum?"]
    A["Is this well-worn territory or sparse?"]
    B["Is this topic recent or stable?"]
    C["Is my context comfortably inside the window?"]
    D["Are my instructions concrete or is there room between my words and my intent?"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D dim
```

Is my context window comfortably inside the window?

<!-- diagram from video at 02:51 (third question lit) -->
```mermaid
flowchart TD
  subgraph Q["Where does this task sit on each continuum?"]
    A["Is this well-worn territory or sparse?"]
    B["Is this topic recent or stable?"]
    C["Is my context comfortably inside the window?"]
    D["Are my instructions concrete or is there room between my words and my intent?"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D dim
```

Are my instructions concrete, or is there room between my words and my intent?

<!-- diagram from video at 02:54 (all four questions lit) -->
```mermaid
flowchart TD
  subgraph Q["Where does this task sit on each continuum?"]
    A["Is this well-worn territory or sparse?"]
    B["Is this topic recent or stable?"]
    C["Is my context comfortably inside the window?"]
    D["Are my instructions concrete or is there room between my words and my intent?"]
  end
```

And then you adjust.

<!-- diagram from video at 03:00 (all three boxes faded) -->
```mermaid
flowchart TD
  subgraph A["Adjustments"]
    A["Verification"]
    B["Context"]
    C["Checkpoints"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C dim
```

More verification, where fabrication can concentrate.

<!-- diagram from video at 03:01 (first box lit) -->
```mermaid
flowchart TD
  subgraph A["Adjustments"]
    A["Verification"]
    B["Context"]
    C["Checkpoints"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C dim
```

More context, where the model can't guess what you mean.

<!-- diagram from video at 03:05 (second box lit) -->
```mermaid
flowchart TD
  subgraph A["Adjustments"]
    A["Verification"]
    B["Context"]
    C["Checkpoints"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C dim
```

More checkpoints, when reasoning chains run too long.

<!-- diagram from video at 03:07 (all three boxes lit) -->
```mermaid
flowchart TD
  subgraph A["Adjustments"]
    A["Verification"]
    B["Context"]
    C["Checkpoints"]
  end
```

You look for features that can help you extend the capabilities of the models.

You don't trust the AI, but you don't distrust it either. You locate the task, and you set your habits accordingly. That's the true essence of AI Fluency.

<!-- visual at 03:25 skipped: section card ("What's next?") -->

So where do you go from here?

<!-- diagram from video at 03:30 (all three boxes faded) -->
```mermaid
flowchart TD
  subgraph N["Three next steps"]
    A["Practice on real work"]
    B["Revisit the 4D Framework with fresh eyes"]
    C["Keep testing the edges"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C dim
```

Practice on real work.

<!-- diagram from video at 03:31 (first box lit) -->
```mermaid
flowchart TD
  subgraph N["Three next steps"]
    A["Practice on real work"]
    B["Revisit the 4D Framework with fresh eyes"]
    C["Keep testing the edges"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C dim
```

The model in your head gets sharper the more you test it against actual output. Pay attention to where your predictions about AI behavior are right and where they're off. Revisit the 4D Framework with fresh eyes if you've already taken that course.

<!-- diagram from video at 03:42 (second box lit) -->
```mermaid
flowchart TD
  subgraph N["Three next steps"]
    A["Practice on real work"]
    B["Revisit the 4D Framework with fresh eyes"]
    C["Keep testing the edges"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C dim
```

The four properties give you a new lens on it. If you haven't, it's the natural next step.

Keep testing the edges.

<!-- diagram from video at 03:52 (all three boxes lit) -->
```mermaid
flowchart TD
  subgraph N["Three next steps"]
    A["Practice on real work"]
    B["Revisit the 4D Framework with fresh eyes"]
    C["Keep testing the edges"]
  end
```

The models get better. The context windows get bigger. Features close gaps that used to be open. The edges move and you find them by pushing on them.

The specific numbers will change. The exact location of each edge will shift as models improve, but the shape of these properties hold.

<!-- diagram from video at 04:02 (four lilac boxes, all lit) -->
```mermaid
flowchart TD
  subgraph P["AI properties"]
    A["Next token prediction"]
    B["Knowledge"]
    C["Working memory"]
    D["Steerability"]
  end
```

AI will keep being a predictor whose fluency may run ahead of its accuracy. It will keep having uneven knowledge with a cutoff. It will keep working inside a finite window. It will keep following your instructions despite a gap between words and intent. Those facts don't expire when the number version goes up.

You've built a mental model that's durable on purpose. The target keeps moving, and now you know how to track it.

<!-- visual at 04:36 skipped: end card (Anthropic logo, QR code, copyright) -->

**Summary:** Fluent AI use isn't about memorizing every failure mode. It's about holding a small, clear model of the machine in your head, so that when something goes wrong you can recognize which kind of wrong it is and respond accordingly.

### A small model of the machine

Diagram: A reference card showing four properties of generative AI—Next Token Prediction, Knowledge, Working Memory, and Steerability—each on a spectrum from capability to limitation, teaching calibrated trust rather than blanket reliance.

#### AI Capabilities and Limitations Framework

Four properties that shape what AI can and can’t do for you. Each sits on a spectrum — the further right, the more you should verify and compensate.

Capability

Limitation

- Next Token PredictionWhere do AI answers come from?Well-worn paths: summarize, reformat, explain common conceptsNovel territory, sparse patterns, "true vs. sounds true"
- KnowledgeWhat does AI actually know?Frequent, recent-in-training, consistent: mainstream topics, popular languagesRare, post-cutoff, niche, local, or contested topics
- Working MemoryWhat is the AI paying attention to right now?Material fits comfortably, session is current, you supply relevant contextVery long docs/conversations, expecting cross-session continuity (the cliff)
- SteerabilityHow much am I in control?Short, concrete, verifiable instructions ("respond as a table," "under 100 words")Long reasoning chains, abstract asks, native precision

### Key takeaways

- **You now hold a working mental model:** four properties as continuums, characteristic failures as property intersections.
- **This framework and the 4D Framework are two sides of one system.** The properties explain what the 4D competencies are responding to.
- **Calibrated trust** means locating your task on each continuum and matching your verification and context habits to where it sits.
- **Models will keep changing.** The shape of these properties stays useful even as the exact boundaries shift.

### Exercises

#### Your Commitment

Return one last time to your task list from Lesson 1. For each task, jot a quick gut-read: where does the task land on each property's continuum, and what mitigations might you need?

Now, pick one task and one change you'll make this week (a verification step, a standing-context setup, a checkpoint, a goal-stated-not-just-format habit). Write it down.

### Lesson reflection

- What's the single biggest shift in how you think about AI behavior from Lesson 1 to now?
- Which of the 4Ds feels most immediately sharpened by what you've learned here?
