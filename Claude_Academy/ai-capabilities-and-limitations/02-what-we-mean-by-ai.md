# What We Mean by AI

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/what-we-mean-by-ai · 15 min

**By the end, you'll be able to:**

- Distinguish generative AI from the classification and prediction AI you already encounter daily
- Understand that generative AI's properties exist on a continuum from capability to limitation
- Preview the four core properties you'll explore in depth: Next Token Prediction, knowledge, working memory, and steerability

### What we mean by generative AI

### Video: What We Mean by AI

Before we go anywhere, let's be clear about what we mean by AI, because it's actually a broad term that means many different things.

The recommendation engine picking your next video, the spam filter in your inbox, the fraud model flagging a suspicious charge on your card, the system routing your customer service call, all of that is AI.

<!-- diagram from video at 00:16 (fade-in: all four tiles faint) -->
```mermaid
flowchart TD
  subgraph G["AI that's not generative"]
    A["Recommendation engine"]
    B["Spam filter"]
    C["Fraud model"]
    D["Customer service call routing system"]
  end
  classDef dim fill:#fafaf7,color:#cfcfc8,stroke:#eeeeea
  class A,B,C,D dim
```

<!-- diagram from video at 00:17 ("Recommendation engine" filled in) -->
```mermaid
flowchart TD
  subgraph G["AI that's not generative"]
    A["Recommendation engine"]
    B["Spam filter"]
    C["Fraud model"]
    D["Customer service call routing system"]
  end
  classDef dim fill:#fafaf7,color:#cfcfc8,stroke:#eeeeea
  class B,C,D dim
```

<!-- diagram from video at 00:20 -->
```mermaid
flowchart TD
  subgraph G["AI that's not generative"]
    A["Recommendation engine"]
    B["Spam filter"]
    C["Fraud model"]
    D["Customer service call routing system"]
  end
  classDef dim fill:#fafaf7,color:#cfcfc8,stroke:#eeeeea
  class C,D dim
```

<!-- diagram from video at 00:22 -->
```mermaid
flowchart TD
  subgraph G["AI that's not generative"]
    A["Recommendation engine"]
    B["Spam filter"]
    C["Fraud model"]
    D["Customer service call routing system"]
  end
  classDef dim fill:#fafaf7,color:#cfcfc8,stroke:#eeeeea
  class D dim
```

<!-- diagram from video at 00:25 -->
```mermaid
flowchart TD
  subgraph G["AI that's not generative"]
    A["Recommendation engine"]
    B["Spam filter"]
    C["Fraud model"]
    D["Customer service call routing system"]
  end
```

None of it, however, is generative. These systems sort, rank, classify, and predict. They're enormously useful, and they're running in the background of your life constantly. They're also not what this series is about.

<!-- visual at 00:43 skipped: section card ("What's changed") -->

What's changed recently is the rise of generative AI. These are systems that produce new content rather than categorizing existing content: text, images, code, audio, video.

<!-- diagram from video at 00:49 -->
```mermaid
flowchart TD
  G["Generative AI<br/>AI that creates new content rather than classifying or analyzing existing content"]
```

Generative AI is created through two stages.

<!-- diagram from video at 01:00 (fade-in: both boxes faint) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef dim fill:#fafaf7,color:#cfcfc8,stroke:#eeeeea
  class A,B dim
```

First, it's trained on massive amounts of data to learn patterns, that's pre-training.

<!-- diagram from video at 01:02 ("Pretraining" filled in) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef dim fill:#fafaf7,color:#cfcfc8,stroke:#eeeeea
  class B dim
```

Then it's refined to be broadly safe, ethical, and helpful. That's fine tuning.

<!-- diagram from video at 01:06 -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
```

You'll learn more about these in the next lesson.

<!-- visual at 01:12, 01:13 skipped: section card ("The continuum") -->

Generative AI at its core is a prediction system. AI isn't uniformly capable or uniformly unreliable. It's strong and weak along specific, predictable axes. And most of the time, the strength and weakness come from the same underlying property of the machine. An AI can write compellingly because it's a prediction engine.

<!-- diagram from video at 01:32 (fade-in: everything faint) -->
```mermaid
flowchart LR
  subgraph NTP["Next token prediction"]
    A["Writes compellingly"] <-.-> B["Hallucinates"]
    CZ["Capability zone"]
    LZ["Limitation zone"]
    A ~~~ CZ
    B ~~~ LZ
  end
  classDef dim fill:#f3e6df,color:#d9c9c0,stroke:#ecdcd4
  class A,B,CZ,LZ dim
  linkStyle 0 stroke:#d9c9c0
```

<!-- diagram from video at 01:33 ("Writes compellingly" filled in) -->
```mermaid
flowchart LR
  subgraph NTP["Next token prediction"]
    A["Writes compellingly"] <-.-> B["Hallucinates"]
    CZ["Capability zone"]
    LZ["Limitation zone"]
    A ~~~ CZ
    B ~~~ LZ
  end
  classDef dim fill:#f3e6df,color:#d9c9c0,stroke:#ecdcd4
  class B,CZ,LZ dim
  linkStyle 0 stroke:#d9c9c0
```

It also hallucinates because it's a prediction engine.

<!-- diagram from video at 01:37 -->
```mermaid
flowchart LR
  subgraph NTP["Next token prediction"]
    A["Writes compellingly"] <-.-> B["Hallucinates"]
    CZ["Capability zone"]
    LZ["Limitation zone"]
    A ~~~ CZ
    B ~~~ LZ
  end
  classDef dim fill:#f3e6df,color:#d9c9c0,stroke:#ecdcd4
  class CZ,LZ dim
  linkStyle 0 stroke:#d9c9c0
```

On one end, a capability zone.

<!-- diagram from video at 01:40 -->
```mermaid
flowchart LR
  subgraph NTP["Next token prediction"]
    A["Writes compellingly"] <-.-> B["Hallucinates"]
    CZ["Capability zone"]
    LZ["Limitation zone"]
    A ~~~ CZ
    B ~~~ LZ
  end
  classDef dim fill:#f3e6df,color:#d9c9c0,stroke:#ecdcd4
  class LZ dim
  linkStyle 0 stroke:#d9c9c0
```

On the other, a limitation zone.

<!-- diagram from video at 01:42 ("Limitation zone" caption filled in; the dashed arrow is still faint) -->
```mermaid
flowchart LR
  subgraph NTP["Next token prediction"]
    A["Writes compellingly"] <-.-> B["Hallucinates"]
    CZ["Capability zone"]
    LZ["Limitation zone"]
    A ~~~ CZ
    B ~~~ LZ
  end
  linkStyle 0 stroke:#d9c9c0
```

The mechanism itself is always operating the same way. What varies is where your specific task lands on that line.

<!-- diagram from video at 01:48 (the dashed arrow turns dark) -->
```mermaid
flowchart LR
  subgraph NTP["Next token prediction"]
    A["Writes compellingly"] <-.-> B["Hallucinates"]
    CZ["Capability zone"]
    LZ["Limitation zone"]
    A ~~~ CZ
    B ~~~ LZ
  end
```

The skill you're building in this series is learning to feel out where those edges are.

<!-- visual at 01:56 skipped: section card ("The four properties of generative AI") -->

Let's do a quick overview of the four properties of generative AI you'll learn in this course.

"Next token prediction."

<!-- diagram from video at 02:04 -->
```mermaid
flowchart TD
  A["Next Token Prediction<br/>Where do AI answers come from?"]
  B["Knowledge<br/>What does AI actually know?"]
  C["Working Memory<br/>What is the AI paying attention to right now?"]
  D["Steerability<br/>How much am I in control?"]
  classDef dim fill:#fafaf7,color:#cfcfc8,stroke:#eeeeea
  class B,C,D dim
```

Where do the answers actually come from? Unless you've enabled or directed it to use an external source, the model isn't looking things up. It's writing what comes next based on the content it's been trained on, one fragment at a time.

"Knowledge."

<!-- diagram from video at 02:19 -->
```mermaid
flowchart TD
  A["Next Token Prediction<br/>Where do AI answers come from?"]
  B["Knowledge<br/>What does AI actually know?"]
  C["Working Memory<br/>What is the AI paying attention to right now?"]
  D["Steerability<br/>How much am I in control?"]
  classDef dim fill:#fafaf7,color:#cfcfc8,stroke:#eeeeea
  class C,D dim
```

What does the model actually know? Its knowledge is broad but uneven, frozen at a training cutoff, and shaped by whatever was in the data it learned from.

"Working memory."

<!-- diagram from video at 02:30, 02:34 -->
```mermaid
flowchart TD
  A["Next Token Prediction<br/>Where do AI answers come from?"]
  B["Knowledge<br/>What does AI actually know?"]
  C["Working Memory<br/>What is the AI paying attention to right now?"]
  D["Steerability<br/>How much am I in control?"]
  classDef dim fill:#fafaf7,color:#cfcfc8,stroke:#eeeeea
  class D dim
```

What is the model paying attention to right now? Just like humans, models don't have unlimited memories. What's in the context window is what's available to the AI.

"Steerability."

<!-- diagram from video at 02:42 -->
```mermaid
flowchart TD
  A["Next Token Prediction<br/>Where do AI answers come from?"]
  B["Knowledge<br/>What does AI actually know?"]
  C["Working Memory<br/>What is the AI paying attention to right now?"]
  D["Steerability<br/>How much am I in control?"]
```

How much are you in control? These systems are remarkably directable. But there can be a gap between what you intended and what actually landed.

We'll deep dive into each of these properties and how knowing about them can empower you to make good decisions when using AI. The goal here isn't to make you distrust AI. It's also not to make you fully delegate all your tasks. It's calibrated trust, neither granting it nor withholding it wholesale.

By the end of the course, you'll be able to ask, "Where does my task sit on the continuum for each property of generative AI?" "Is this well-trodden territory, or am I out near an edge?" "What are the stakes if I'm wrong?" With this model, the behavior of generative AI starts feeling predictable, and that puts you in control.

<!-- visual at 03:27 skipped: Anthropic end card (logo, QR code, copyright) -->

**Summary:** Most AI in the world (spam filters, recommendations, fraud detection) isn't generative. This course is about the kind that is: transformer-based text models that produce new content one token at a time.

### Building a mental model of the machine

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

- **Generative AI produces new content** rather than classifying existing content.
- **AI isn't uniformly capable or uniformly unreliable.** It's strong and weak along four predictable axes: Next Token Prediction, Knowledge, Working Memory, and Steerability.
- **Each property is a continuum.** The same mechanism gives you both the capability and the limitation.
- **Calibrated trust** means locating your task on the continuum, not granting or withholding trust wholesale.

### Exercises

#### Generative or Not?

Why? You just learned that generative AI is fundamentally different from the AI that filters your spam and recommends your next video. Now you're going to use that distinction on your own experience.

1. **List five AI-powered features you've interacted with this week.** Cast a wide net: autocomplete, photo tagging, spam filtering, chatbot answers, translation, product recommendations, voice assistants.
2. **For each one, jot down your call:** is it producing new content, or is it sorting, ranking, and classifying existing content?
3. **Share your list with an AI and ask it to check your calls.** For any you got wrong (or weren't sure about), ask it to explain the distinction in one sentence. Then ask: "Which of these five is most likely to have a failure mode this course will help me understand?"
4. **Go back to your Lesson 1 task list.** For each task, tag it with the property question that feels most relevant right now:
  - Where do the answers come from? (Next Token Prediction)
  - What does it know? (Knowledge)
  - What's it paying attention to? (Working Memory)
  - How much am I in control? (Steerability)

You're not expected to get these right. You're creating predictions you'll test over the next four lessons.

### Lesson reflection

- Did the generative/classification distinction with AI change how you think about any tool you use?
- Look at how you tagged your task list. Did any task feel like it could belong under more than one property?
