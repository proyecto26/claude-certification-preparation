# Intro to AI Capabilities and Limitations

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/intro-to-ai-capabilities-and-limitations · 15 min

**By the end, you'll be able to:**

- Understand what this course covers and how it's structured
- Explain why this material is durable even as models and products keep changing
- See how the Capabilities and Limitations framework and the 4D Framework work together

### Welcome to the AI Capabilities and Limitations Course

### Video: Intro to AI Capabilities and Limitations

<!-- visual at 00:00, 00:03 skipped: logo and title card ("Welcome to the AI Capabilities & Limitations Course") -->

<!-- visual at 00:09 skipped: speaker lower-third ("Kristen", "Anthropic") -->

If you've taken our AI Fluency Framework and Foundations course, you already know the 4Ds: Delegation, Description, Discernment, and Diligence.

<!-- diagram from video at 00:21 -->
```mermaid
flowchart TD
  A["Delegation"]
```

<!-- diagram from video at 00:22 -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
```

<!-- diagram from video at 00:23 -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
```

Those are human competencies. They're what you do when you collaborate with AI.

<!-- diagram from video at 00:31 -->
```mermaid
flowchart TD
  subgraph HC["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
```

This course is the companion piece. It's about what the machine does when a human prompts it, and why.

<!-- diagram from video at 00:33 -->
```mermaid
flowchart LR
  subgraph HC["Human competencies"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  subgraph AP["AI properties"]
    E["Steerability"]
    F["Working memory"]
    G["Next token prediction"]
    H["Knowledge"]
  end
```

We're going to help you build a working mental model of where AI outputs actually come from. Importantly, this course centers on how AI is created, so it will remain useful and relevant even as AI models and products change.

<!-- visual at 00:48 skipped: section card ("AI as a prediction engine") -->

You can't delegate a task to AI without knowing where the model is strong and where it's weak. You can't discern the quality of an output from AI without some picture of how that output was produced, and what to look out for. Everything you learn in this course is actionable through the 4Ds. Understanding that AI is a prediction engine changes how you describe tasks to it. Understanding the context window changes how you delegate long tasks. The two frameworks fit together.

<!-- visual at 01:20 skipped: section card ("What's ahead") -->

Here's the roadmap for the course.

<!-- diagram from video at 01:23 (all three greyed out) -->
```mermaid
flowchart TD
  subgraph R["Course roadmap"]
    A["Two training stages"]
    B["Four core properties of generative AI"]
    C["How everything interconnects"]
  end
  classDef dim fill:#f4f2ec,color:#c8c4ba,stroke:#e6e2d8
  class A,B,C dim
```

First, we'll look at the two training stages that give an AI its character, and the fingerprints each one leaves on the finished system, pre-training and fine-tuning.

<!-- diagram from video at 01:25 -->
```mermaid
flowchart TD
  subgraph R["Course roadmap"]
    A["Two training stages"]
    B["Four core properties of generative AI"]
    C["How everything interconnects"]
  end
  classDef dim fill:#f4f2ec,color:#c8c4ba,stroke:#e6e2d8
  class B,C dim
```

Pre-training builds a document completer, while fine-tuning shapes AI into an assistant. Both stages matter for understanding why the model behaves the way it does.

And then we'll cover four core properties of generative AI: next token prediction, knowledge, working memory, and steerability.

<!-- diagram from video at 01:44 -->
```mermaid
flowchart TD
  subgraph R["Course roadmap"]
    A["Two training stages"]
    B["Four core properties of generative AI"]
    C["How everything interconnects"]
  end
  classDef dim fill:#f4f2ec,color:#c8c4ba,stroke:#e6e2d8
  class C dim
```

Each property is a continuum. You'll learn to evaluate where your task falls along the continuum for each property, whether it's in the capability zone or drifting towards the edge.

Finally, we'll look at how everything interconnects.

<!-- diagram from video at 02:03 -->
```mermaid
flowchart TD
  subgraph R["Course roadmap"]
    A["Two training stages"]
    B["Four core properties of generative AI"]
    C["How everything interconnects"]
  end
```

Most real-world failures with AI are two properties meeting. A hallucinated citation is next token prediction meeting a knowledge gap.

<!-- diagram from video at 02:11 (title above two unlabelled boxes, side by side) -->
```mermaid
flowchart LR
  subgraph H["Hallucinated citation"]
    direction LR
    A["(empty light purple box)"]
    B["(empty darker purple box)"]
  end
```

<!-- diagram from video at 02:12 (boxes labelled, still side by side) -->
```mermaid
flowchart LR
  subgraph H["Hallucinated citation"]
    direction LR
    A["Next token prediction"]
    B["Knowledge gap"]
  end
```

<!-- diagram from video at 02:13 (the boxes slide together and overlap; no arrow or line is drawn) -->
```mermaid
flowchart LR
  subgraph H["Hallucinated citation"]
    direction LR
    A["Next token prediction"]
    B["Knowledge gap"]
  end
```

Drift over a long conversation is working memory meeting steerability.

<!-- diagram from video at 02:15 (title above two unlabelled boxes, side by side) -->
```mermaid
flowchart LR
  subgraph D["Drift over a long conversation"]
    direction LR
    A["(empty light purple box)"]
    B["(empty darker purple box)"]
  end
```

<!-- diagram from video at 02:16 (left box labelled) -->
```mermaid
flowchart LR
  subgraph D["Drift over a long conversation"]
    direction LR
    A["Working memory"]
    B["(empty darker purple box)"]
  end
```

<!-- diagram from video at 02:17 (both boxes labelled, still side by side) -->
```mermaid
flowchart LR
  subgraph D["Drift over a long conversation"]
    direction LR
    A["Working memory"]
    B["Steerability"]
  end
```

<!-- diagram from video at 02:18 (the boxes slide together and overlap; no arrow or line is drawn) -->
```mermaid
flowchart LR
  subgraph D["Drift over a long conversation"]
    direction LR
    A["Working memory"]
    B["Steerability"]
  end
```

When you can name the combination, you know why it's happening and what to do about it.

<!-- visual at 02:23 skipped: section card ("Why this framework is durable") -->

Models will keep changing. Context windows grow. Hallucination rates drop. New features ship every month. The specifics shift constantly. But the shape of these properties stays useful. Next token prediction will still be next token prediction a year from now. The knowledge cutoff might move, but there will still be one. The context window might get bigger, but it'll still be an edge. What you're building here is a durable mental model, one that survives daily product updates and model releases.

<!-- visual at 02:53, 02:54, 02:56 skipped: section card ("How to get the most out of this course") -->

As with all courses, the person doing the work is doing the learning. To get the most out of this course, spend time doing the exercises. The exercises are where the learning happens. We've designed them so you're testing each property against your own work in a domain where you're the expert. That's deliberate. You need to explore situations where you can actually tell if something's off.

So bring real tasks. Run real prompts. When we cover working memory, load in your actual long documents. When we cover next token prediction, ask about your actual niche topics. The goal is a calibration you can feel, not a list of terms you memorize.

<!-- visual at 03:44 skipped: Anthropic end card (logo, QR code, copyright) -->

**Summary:** The 4D Framework teaches YOU how to collaborate with AI. This course teaches you how AI is able to work with you. Together they're one system: human competencies on one side and machine properties on the other.

### A mental model of the machine

Course roadmap

1. **What we mean by AI** — What is generative AI and how does it differ from other types of AI?
2. **How AI is trained** — How do pretraining and fine tuning give AI its character?
3. **Properties of AI** — What are next token prediction, knowledge, working memory, and steerability?
4. **Putting it all together** — What happens when properties collide in real life situations?
5. **Next steps** — How do you use this knowledge to use AI safely, effectively, and ethically?

### Key takeaways

- **The AI Fluency Framework (4Ds)** describes human competencies. This course describes the machine properties those competencies respond to.
- **Generative AI has four core properties:** Next Token Prediction, knowledge, working memory, and steerability.
- **This material is durable** because the properties stay stable even as models improve. Boundaries shift but the properties remain the same.

### Exercises

#### Mapping Your Current AI Use

Why? This is the foundation for every exercise that follows in this course.

1. **List 4–6 tasks you've actually used AI for in the last two weeks.** If you haven't used AI much yet, list tasks you'd like to use it for. Be specific: "drafted a client email explaining a project delay" tells you something. "Writing" doesn't.
2. **For each task, note one line:** did the output land on the first try, or did you need to rework it before it was usable? Don't overthink this. A quick gut check is fine.
3. **Now share your list with Claude (or any AI assistant) and ask:** "For each of these tasks, what's one way this could go wrong if I'm not paying attention?" See if the failure modes it names feel relatable. If they don't, push back: "That doesn't match my experience. Here's what actually went wrong..."

Hold onto this list. You'll return to it in every lesson, and it'll look different each time you do.

### Lesson reflection

- Which of your listed tasks felt "safe" to hand to AI, and which felt risky? Can you articulate why yet?
- What's one AI behavior you've noticed (good or bad) that you couldn't explain at the time?
