# Generative AI fundamentals

> Source: https://academy.claude.com/courses/ai-fluency-framework-foundations/generative-ai-fundamentals · 6 min

**By the end, you'll be able to:**

- Define generative AI and how it differs from other AI types
- Recognize the key characteristics and technological foundations of generative AI

### Video: Generative AI fundamentals

<!-- visual at 00:00 skipped: title cards (logo, course title, then "Deep Dive: What is Generative AI? Part 1: Fundamentals") -->

You might interact with generative AI daily without fully understanding what's happening behind the scenes. Let's change that.

<!-- visual at 00:15 skipped: speaker lower-third (name card) -->

#### From analysis to creation

Generative AI refers to artificial intelligence systems that can create new content rather than just analyzing existing data.

<!-- diagram from video at 00:37 (two panels; slide in, both panels lit; left panel: 3x3 grid of document icons, two tagged "SPAM LIKELY", no arrows) -->
```mermaid
flowchart LR
  subgraph S0["From analysis to creation"]
    subgraph T["Traditional AI"]
      d1["(document icon)"] ~~~ d2["(document icon)"] ~~~ d3["(document icon)"]
      d4["(document icon)"] ~~~ d5["(document icon)"] ~~~ d6["SPAM LIKELY<br/>(document icon)"]
      d7["SPAM LIKELY<br/>(document icon)"] ~~~ d8["(document icon)"] ~~~ d9["(document icon)"]
    end
    subgraph G["Generative AI"]
      P["Your prompt"] --> E["Generated email"]
    end
  end
```

For example, while traditional AI might classify emails as spam or not spam based on patterns, generative AI can write a completely new email for you.

<!-- diagram from video at 00:47 (same slide; "Traditional AI" panel highlighted, "Generative AI" panel faded) -->
```mermaid
flowchart LR
  subgraph S0["From analysis to creation"]
    subgraph T["Traditional AI"]
      d1["(document icon)"] ~~~ d2["(document icon)"] ~~~ d3["(document icon)"]
      d4["(document icon)"] ~~~ d5["(document icon)"] ~~~ d6["SPAM LIKELY<br/>(document icon)"]
      d7["SPAM LIKELY<br/>(document icon)"] ~~~ d8["(document icon)"] ~~~ d9["(document icon)"]
    end
    subgraph G["Generative AI"]
      P["Your prompt"] --> E["Generated email"]
    end
  end
  classDef dim opacity:0.4
  class G dim
```

<!-- diagram from video at 00:52 (same slide; "Generative AI" panel highlighted, "Traditional AI" panel faded) -->
```mermaid
flowchart LR
  subgraph S0["From analysis to creation"]
    subgraph T["Traditional AI"]
      d1["(document icon)"] ~~~ d2["(document icon)"] ~~~ d3["(document icon)"]
      d4["(document icon)"] ~~~ d5["(document icon)"] ~~~ d6["SPAM LIKELY<br/>(document icon)"]
      d7["SPAM LIKELY<br/>(document icon)"] ~~~ d8["(document icon)"] ~~~ d9["(document icon)"]
    end
    subgraph G["Generative AI"]
      P["Your prompt"] --> E["Generated email"]
    end
  end
  classDef dim opacity:0.4
  class T dim
```

- The first approach analyzes and categorizes.

  <!-- diagram from video at 00:56 (same slide; both panels lit again) -->
  ```mermaid
  flowchart LR
    subgraph S0["From analysis to creation"]
      subgraph T["Traditional AI"]
        d1["(document icon)"] ~~~ d2["(document icon)"] ~~~ d3["(document icon)"]
        d4["(document icon)"] ~~~ d5["(document icon)"] ~~~ d6["SPAM LIKELY<br/>(document icon)"]
        d7["SPAM LIKELY<br/>(document icon)"] ~~~ d8["(document icon)"] ~~~ d9["(document icon)"]
      end
      subgraph G["Generative AI"]
        P["Your prompt"] --> E["Generated email"]
      end
    end
  ```

- The second creates something new that didn't exist before.

This represents a fundamental shift in AI capabilities. Large language models, or LLMs, like Anthropic's Claude models, are a prominent type of generative AI. They're called language models because they're trained to predict and generate human language, and large because they contain billions of parameters, mathematical values that determine how the model processes information, somewhat like synaptic connections in your brain.

#### Three pillars that made it possible

The path to today's generative AI wasn't sudden. It involved three crucial developments coming together at the right time.

<!-- diagram from video at 01:31 (three columns, no arrows; slide in, all three columns lit) -->
```mermaid
flowchart LR
  subgraph S0["Three pillars that made it possible"]
    subgraph A["Algorithms"]
      a1["Neural networks"] ~~~ a2["Transformers"]
    end
    subgraph D["Data"]
      d1["Articles and websites"] ~~~ d2["Code and multimodal content"]
    end
    subgraph C["Computation"]
      c1["GPUs, TPUs, etc."] ~~~ c2["Computing clusters"]
    end
  end
```

##### Algorithms
Neural networks, Transformers

First, there were algorithmic and architectural breakthroughs that fundamentally changed how AI systems learn.

<!-- diagram from video at 01:39 (three columns, no arrows; the column being discussed is highlighted: "Algorithms") -->
```mermaid
flowchart LR
  subgraph S0["Three pillars that made it possible"]
    subgraph A["Algorithms"]
      a1["Neural networks"] ~~~ a2["Transformers"]
    end
    subgraph D["Data"]
      d1["Articles and websites"] ~~~ d2["Code and multimodal content"]
    end
    subgraph C["Computation"]
      c1["GPUs, TPUs, etc."] ~~~ c2["Computing clusters"]
    end
  end
  style A fill:#4a6b3a,color:#fff
```

While neural networks have been around conceptually for decades, the development of the transformer architecture in 2017 was a game changer. This architecture excels at processing sequences of text while maintaining relationships between words across long passages, which is critical for understanding language in context.

##### Data
Articles & websites, Code and multimodal content

Second, the explosion of digital data provided the essential raw material for training.

<!-- diagram from video at 02:05 (same three columns; the highlight has moved to "Data") -->
```mermaid
flowchart LR
  subgraph S0["Three pillars that made it possible"]
    subgraph A["Algorithms"]
      a1["Neural networks"] ~~~ a2["Transformers"]
    end
    subgraph D["Data"]
      d1["Articles and websites"] ~~~ d2["Code and multimodal content"]
    end
    subgraph C["Computation"]
      c1["GPUs, TPUs, etc."] ~~~ c2["Computing clusters"]
    end
  end
  style D fill:#4a6b3a,color:#fff
```

Modern LLMs like Claude learn from diverse sources such as websites, code repositories, and other texts that represent human knowledge and communication. This vast tapestry of information helps models develop a broad and nuanced understanding of both language and concepts.

##### Computation
GPUs, TPUs, and Computing clusters

And third, massive increases in computational power made it possible to train these complex models on all that data.

<!-- diagram from video at 02:29 (same three columns; the highlight has moved to "Computation") -->
```mermaid
flowchart LR
  subgraph S0["Three pillars that made it possible"]
    subgraph A["Algorithms"]
      a1["Neural networks"] ~~~ a2["Transformers"]
    end
    subgraph D["Data"]
      d1["Articles and websites"] ~~~ d2["Code and multimodal content"]
    end
    subgraph C["Computation"]
      c1["GPUs, TPUs, etc."] ~~~ c2["Computing clusters"]
    end
  end
  style C fill:#4a6b3a,color:#fff
```

Specialized hardware like GPUs, or graphics processing units, and TPUs, or tensor processing units, along with distributed computing networks, often called clusters, enabled processing that would have been impossible just a few years earlier.

#### Scaling laws

Compute and Data, Model Intelligence

The combination of these three factors led to an important discovery known as the scaling laws. These empirical findings showed that as models grew larger and trained on more data with more computing power, their performance improved in predictable ways.

<!-- diagram from video at 02:52 (two separate upward arrows side by side; no arrow joins them) -->
```mermaid
flowchart BT
  subgraph S0["Scaling laws"]
    c0[" "] --> c1["COMPUTE AND DATA"]
    m0[" "] --> m1["MODEL INTELLIGENCE"]
  end
```

More surprisingly, researchers found that entirely new capabilities began to emerge as these models grew larger, abilities no one explicitly programmed, like reasoning through problems step by step, or adapting to new tasks with minimal instruction.

#### Behind the scenes of LLMs

Let's peek under the hood at how these systems actually work.

##### Pre-training

During initial training, also called pre-training, LLMs like Claude analyze patterns across billions of text examples. Imagine reading every website and piece of text you could find, not just to absorb information, but to understand the statistical relationships between words, phrases, and concepts. At this stage, the model essentially builds something like a complex map of language and knowledge. This pre-training process involves showing the model text and asking it to predict what comes next.

<!-- diagram from video at 03:22 ("Behind the scenes of LLMs: Pre-training": four node columns of 12, 6, 6 and 7 unlabelled nodes, every node joined by a plain line to every node of the next column; each input word is joined by a brace, drawn here as a dotted link, to three first-column nodes; the last column is braced to the "NEXT TOKEN" box) -->
```mermaid
flowchart LR
  T0["Behind the scenes of LLMs: Pre-training"]
  subgraph IN["INPUTS"]
    direction TB
    w1["What"] ~~~ w2["do"] ~~~ w3["you"] ~~~ w4["think"]
  end
  subgraph A[" "]
    direction TB
    a1((" ")) ~~~ a2((" ")) ~~~ a3((" ")) ~~~ a4((" ")) ~~~ a5((" ")) ~~~ a6((" ")) ~~~ a7((" ")) ~~~ a8((" ")) ~~~ a9((" ")) ~~~ a10((" ")) ~~~ a11((" ")) ~~~ a12((" "))
  end
  subgraph B[" "]
    direction TB
    b1((" ")) ~~~ b2((" ")) ~~~ b3((" ")) ~~~ b4((" ")) ~~~ b5((" ")) ~~~ b6((" "))
  end
  subgraph C[" "]
    direction TB
    c1((" ")) ~~~ c2((" ")) ~~~ c3((" ")) ~~~ c4((" ")) ~~~ c5((" ")) ~~~ c6((" "))
  end
  subgraph D[" "]
    direction TB
    d1((" ")) ~~~ d2((" ")) ~~~ d3((" ")) ~~~ d4((" ")) ~~~ d5((" ")) ~~~ d6((" ")) ~~~ d7((" "))
  end
  w1 -.- a1 & a2 & a3
  w2 -.- a4 & a5 & a6
  w3 -.- a7 & a8 & a9
  w4 -.- a10 & a11 & a12
  a1 & a2 & a3 & a4 & a5 & a6 & a7 & a8 & a9 & a10 & a11 & a12 --- b1 & b2 & b3 & b4 & b5 & b6
  b1 & b2 & b3 & b4 & b5 & b6 --- c1 & c2 & c3 & c4 & c5 & c6
  c1 & c2 & c3 & c4 & c5 & c6 --- d1 & d2 & d3 & d4 & d5 & d6 & d7
  d1 & d2 & d3 & d4 & d5 & d6 & d7 -.- O["NEXT TOKEN<br/>about"]
```

Through many iterations, the model gradually refines its predictions, learning the patterns that make language coherent and meaningful.

##### Fine-tuning

After pre-training, models undergo additional training called fine-tuning, where they learn to follow instructions, provide helpful responses, and importantly, avoid generating harmful content. This often involves human feedback to improve the model's performance, as well as reinforcement learning, which uses rewards and penalties to shape the model's behavior toward being more helpful, honest, and harmless in the case of Anthropic's models.

<!-- diagram from video at 04:04 ("Behind the scenes of LLMs: Fine-tuning": the same network; the seven last-column nodes now carry the words "about", "would", "of", "is", "when", "makes", "we" and are braced, drawn here as a dotted link, to the "HUMAN PREFERENCE" box) -->
```mermaid
flowchart LR
  T0["Behind the scenes of LLMs: Fine-tuning"]
  subgraph IN["INPUTS"]
    direction TB
    w1["What"] ~~~ w2["do"] ~~~ w3["you"] ~~~ w4["think"]
  end
  subgraph A[" "]
    direction TB
    a1((" ")) ~~~ a2((" ")) ~~~ a3((" ")) ~~~ a4((" ")) ~~~ a5((" ")) ~~~ a6((" ")) ~~~ a7((" ")) ~~~ a8((" ")) ~~~ a9((" ")) ~~~ a10((" ")) ~~~ a11((" ")) ~~~ a12((" "))
  end
  subgraph B[" "]
    direction TB
    b1((" ")) ~~~ b2((" ")) ~~~ b3((" ")) ~~~ b4((" ")) ~~~ b5((" ")) ~~~ b6((" "))
  end
  subgraph C[" "]
    direction TB
    c1((" ")) ~~~ c2((" ")) ~~~ c3((" ")) ~~~ c4((" ")) ~~~ c5((" ")) ~~~ c6((" "))
  end
  subgraph D[" "]
    direction TB
    d1["about"] ~~~ d2["would"] ~~~ d3["of"] ~~~ d4["is"] ~~~ d5["when"] ~~~ d6["makes"] ~~~ d7["we"]
  end
  w1 -.- a1 & a2 & a3
  w2 -.- a4 & a5 & a6
  w3 -.- a7 & a8 & a9
  w4 -.- a10 & a11 & a12
  a1 & a2 & a3 & a4 & a5 & a6 & a7 & a8 & a9 & a10 & a11 & a12 --- b1 & b2 & b3 & b4 & b5 & b6
  b1 & b2 & b3 & b4 & b5 & b6 --- c1 & c2 & c3 & c4 & c5 & c6
  c1 & c2 & c3 & c4 & c5 & c6 --- d1 & d2 & d3 & d4 & d5 & d6 & d7
  d1 & d2 & d3 & d4 & d5 & d6 & d7 -.- O["HUMAN PREFERENCE<br/>if"]
```

> Anthropic goals of fine-tuning: Helpful, Honest and Harmless

<!-- diagram from video at 04:20 (three stacked bars, no arrows; slide in, all three lit) -->
```mermaid
flowchart TD
  subgraph G["Anthropic goals of fine-tuning"]
    h1["Helpful"] ~~~ h2["Honest"] ~~~ h3["Harmless"]
  end
```

<!-- diagram from video at 04:25 (same slide; "Helpful" highlighted, the others faded) -->
```mermaid
flowchart TD
  subgraph G["Anthropic goals of fine-tuning"]
    h1["Helpful"] ~~~ h2["Honest"] ~~~ h3["Harmless"]
  end
  classDef dim opacity:0.4
  class h2,h3 dim
```

<!-- diagram from video at 04:26 (same slide; "Honest" highlighted, the others faded) -->
```mermaid
flowchart TD
  subgraph G["Anthropic goals of fine-tuning"]
    h1["Helpful"] ~~~ h2["Honest"] ~~~ h3["Harmless"]
  end
  classDef dim opacity:0.4
  class h1,h3 dim
```

<!-- diagram from video at 04:27 (same slide; "Harmless" highlighted, the others faded) -->
```mermaid
flowchart TD
  subgraph G["Anthropic goals of fine-tuning"]
    h1["Helpful"] ~~~ h2["Honest"] ~~~ h3["Harmless"]
  end
  classDef dim opacity:0.4
  class h1,h2 dim
```

<!-- diagram from video at 04:28 (same slide; all three lit again) -->
```mermaid
flowchart TD
  subgraph G["Anthropic goals of fine-tuning"]
    h1["Helpful"] ~~~ h2["Honest"] ~~~ h3["Harmless"]
  end
```

Once models are trained, they are then deployed for you to interact with. When you interact with Claude or another LLM, you're providing a prompt, which is text that the model reads and then continues from based on patterns it learned during training. The model isn't retrieving pre-written answers from a database. Instead, it's generating new text that statistically follows from what you've written.

##### AI Context Window

There's also a practical limit to how much information an LLM can consider at once, known as the context window.

<!-- diagram from video at 04:50 (the window alone, no arrows; slide in, all three boxes lit) -->
```mermaid
flowchart LR
  subgraph W["AI context window"]
    p["Your prompts"]
    r["AI responses"]
    o["Any other info you've shared"]
  end
```

Think of this as the AI's working memory. The context window includes your prompts, the AI responses, and any other information you've shared in your conversation.

<!-- diagram from video at 05:01 (same slide; "Your prompts" highlighted, the other boxes faded) -->
```mermaid
flowchart LR
  subgraph W["AI context window"]
    p["Your prompts"]
    r["AI responses"]
    o["Any other info you've shared"]
  end
  classDef dim opacity:0.4
  class r,o dim
```

<!-- diagram from video at 05:03 (same slide; "AI responses" highlighted, the others faded) -->
```mermaid
flowchart LR
  subgraph W["AI context window"]
    p["Your prompts"]
    r["AI responses"]
    o["Any other info you've shared"]
  end
  classDef dim opacity:0.4
  class p,o dim
```

<!-- diagram from video at 05:04 (same slide; "Any other info you've shared" highlighted, the others faded) -->
```mermaid
flowchart LR
  subgraph W["AI context window"]
    p["Your prompts"]
    r["AI responses"]
    o["Any other info you've shared"]
  end
  classDef dim opacity:0.4
  class p,r dim
```

<!-- diagram from video at 05:07 (same slide; all three boxes lit again) -->
```mermaid
flowchart LR
  subgraph W["AI context window"]
    p["Your prompts"]
    r["AI responses"]
    o["Any other info you've shared"]
  end
```

While AI companies continue to grow the context window to allow for longer context documents and conversations, these limits remind us that these systems don't have unlimited access to information and cannot use content beyond its current context window without specialized tools like web search.

<!-- diagram from video at 05:13 (columns labelled "ADDITIONAL INFORMATION" with greyed padlock tiles appear on both sides, outside the window; no arrows) -->
```mermaid
flowchart LR
  subgraph L["ADDITIONAL INFORMATION"]
    l1["🔒"]
    l2["🔒"]
    l3["🔒"]
  end
  subgraph W["AI context window"]
    p["Your prompts"]
    r["AI responses"]
    o["Any other info you've shared"]
  end
  subgraph R["ADDITIONAL INFORMATION"]
    r1["🔒"]
    r2["🔒"]
    r3["🔒"]
  end
```

#### What makes generative AI powerful

Bringing this together, the three characteristics that make modern generative AI so powerful include: first, its ability to process vast amounts of information during training, allowing it to learn complex and nuanced patterns in language and knowledge.

<!-- diagram from video at 05:27 (three cards in a row, no arrows; slide in, all three lit) -->
```mermaid
flowchart LR
  subgraph S0["What makes generative AI powerful"]
    p1["Processes vast information during training and learns complex patterns"] ~~~ p2["Adapts to new tasks through in-context learning"] ~~~ p3["Demonstrates emergent capabilities from scale"]
  end
```

<!-- diagram from video at 05:32 (same slide; card 1 highlighted, the others faded) -->
```mermaid
flowchart LR
  subgraph S0["What makes generative AI powerful"]
    p1["Processes vast information during training and learns complex patterns"] ~~~ p2["Adapts to new tasks through in-context learning"] ~~~ p3["Demonstrates emergent capabilities from scale"]
  end
  classDef dim opacity:0.4
  class p2,p3 dim
```

Second, its in-context learning ability.

<!-- diagram from video at 05:42 (same slide; card 2 highlighted, the others faded) -->
```mermaid
flowchart LR
  subgraph S0["What makes generative AI powerful"]
    p1["Processes vast information during training and learns complex patterns"] ~~~ p2["Adapts to new tasks through in-context learning"] ~~~ p3["Demonstrates emergent capabilities from scale"]
  end
  classDef dim opacity:0.4
  class p1,p3 dim
```

LLMs can adapt to new tasks based on instructions or examples in your prompt without requiring additional training. And third, emergent capabilities that arise from scale.

<!-- diagram from video at 05:51 (same slide; card 3 highlighted, the others faded) -->
```mermaid
flowchart LR
  subgraph S0["What makes generative AI powerful"]
    p1["Processes vast information during training and learns complex patterns"] ~~~ p2["Adapts to new tasks through in-context learning"] ~~~ p3["Demonstrates emergent capabilities from scale"]
  end
  classDef dim opacity:0.4
  class p1,p2 dim
```

As these models grow larger, they develop abilities that weren't explicitly designed into them, sometimes surprising even their creators.

1. Processes vast information during training and learns complex patterns:
Its ability to process vast amounts of information during training, allowing it to learn complex and nuanced patterns in language and knowledge.
2. Adapts to new tasks through in-context learning
Its in-context learning ability. LLMs can adapt to new tasks based on instructions or examples in their prompt without requiring additional training.
3. Demonstrates emergent capabilities from scale 
Emerging capabilities that arise from scale. As these models grow larger, they develop abilities that weren't explicitly designed into them, sometimes surprising even their creators

<!-- visual at 06:01 skipped: next-lesson title slide "UP NEXT: Part 2: Capabilities and limitations" -->
<!-- visual at 06:10 skipped: end card (partner logos, QR code, licence line) -->

**Summary:** This video introduces the concept of generative AI, focusing on its ability to create new content rather than just analyzing what already exists. We walk through how large language models (LLMs) like Claude actually work and the technological journey that made them possible, from algorithmic breakthroughs like the transformer architecture to vast training datasets and powerful computing. We also explain how these systems learn through pre-training and fine-tuning and discuss concepts like context windows and emergent capabilities.

### Key takeaways

- **Generative AI creates new content.** Traditional AI might sort an email as spam; generative AI can write a new one.
- **Three developments made it possible:** the transformer architecture, large amounts of digital text, and enough computing power to train on it.
- **Training happens in two stages.** In pre-training, the model learns patterns by predicting what comes next. In fine-tuning, it learns to follow instructions and be helpful.
- **A model writes its answer as it goes.** It doesn't look up an answer someone wrote earlier. It generates text that follows from your prompt.
- **The context window is its working memory.** It can only use what fits there, unless it has tools such as web search.

### My notes

- *(reworded: the course words this differently now)* This represents a fundamental shift in AI capabilities. Large language models, or LLMs, like anthropics cloud models, are a prominent type of generative AI.
They're called language models because they're trained to predict and generate human language, and large because they contain billions of parameters. Mathematical values that determine how the model processes information, somewhat like synaptic connections in your brain.

- *(reworded: the course words this differently now)* The explosion of digital data provided the essential raw material for training. Modern LLMs like Claude learn from diverse sources such as websites, code repositories, and other text that represent human knowledge and communication. This vast tapestry of information helps models develop a broad and nuanced understanding of both language and concepts.

- *(reworded: the course words this differently now)* Massive increases in computational power made it possible to train these complex models on all that data. Specialized hardware like GPUs or Graphics Processing Units and TPUs or Tensor Processing Units, along with Distributed Computing Networks often called clusters, enable processing that would have been impossible just a few years earlier.

- *(reworded: the course words this differently now)* The combination of these three factors led to an important discovery, known as the scaling laws. These empirical findings showed that as models grew larger and were trained on more data with more computing power, their performance improved in predictable ways. More surprisingly, researchers found that entirely new capabilities began to emerge as these models grew larger. Abilities no one explicitly programmed, like reasoning through problems step-by-step or adapting to new tasks with minimal instruction.

- *(reworded: the course words this differently now)* In initial training, also called pre-training, LLMs like Claude analyze patterns across billions of text examples. Imagine reading every website and piece of text you could find, not just to absorb information, but to understand the statistical relationships between words, phrases, and concepts. At this stage, the model essentially builds something like a complex map of language and knowledge. This pre-training process involves showing the model text and asking it to predict what comes next. Through many iterations, the model gradually refines its predictions, learning the patterns that make language coherent and meaningful.

- *(reworded: the course words this differently now)* Pre-training models undergo additional training called fine-tuning, where they learn to follow instructions, provide helpful responses, and importantly avoid generating harmful content. This often involves human feedback to improve the model's performance, as well as reinforcement learning, which uses rewards and penalties to shape the model's behavior toward being more helpful, honest, and harmless in the case of Anthropix models.

- *(reworded: the course words this differently now)* There's also a practical limit to how much information an LLM can consider at once, known as the context window. It says the AI's working memory. The context window includes your prompts, the AI responses, and any other information you've shared in your conversation. While AI companies continue to grow the context window to allow for longer context documents and conversations, these limits remind us that these systems don't have unlimited access to information and cannot use content beyond its current context window without specialized tools like web search.

- *(reworded: the course words this differently now)* Here introduces the concept of generative AI, focusing on its ability to create new content rather than just analyzing what already exists. We walk through how large language models (LLMs) like Claude actually work and the technological journey that made them possible, from algorithmic breakthroughs like the transformer architecture to vast training datasets and powerful computing. We also explain how these systems learn through pre-training and fine-tuning and discuss concepts like context windows and emergent capabilities.
