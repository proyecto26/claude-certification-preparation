# AI capabilities & limitations

> Source: https://academy.claude.com/courses/ai-fluency-for-builders/ai-capabilities-and-limitations · 25 min

**By the end, you'll be able to:**

- Define generative AI and explain how it differs from other AI types
- Explain the three developments that made modern LLMs possible
- Identify what current AI does well and where it reliably falls short

### What is generative AI

### Video: What is generative AI

You might interact with generative AI daily without fully understanding what's happening behind the scenes. Let's change that.

Generative AI refers to artificial intelligence systems that can create new content rather than just analyzing existing data. For example, while traditional AI might classify emails as 'spam' or 'not spam' based on patterns, generative AI can write a completely new email for you.

<!-- diagram from video at 00:32 -->
```mermaid
flowchart LR
  subgraph FA["From analysis to creation"]
  subgraph T["Traditional AI"]
    d1["(document icon)"]
    d2["(document icon)"]
    d3["(document icon)"]
    d4["(document icon)"]
    d5["(document icon)"]
    d6["(document icon)"]
    d7["(document icon)"]
    s1["SPAM LIKELY"]
    s2["SPAM LIKELY"]
  end
  subgraph G["Generative AI"]
    P["Your prompt"] --> E["Generated email"]
  end
  end
```

<!-- diagram from video at 00:40 ("Traditional AI" panel highlighted, "Generative AI" panel faded) -->
```mermaid
flowchart LR
  subgraph FA["From analysis to creation"]
  subgraph T["Traditional AI"]
    d1["(document icon)"]
    d2["(document icon)"]
    d3["(document icon)"]
    d4["(document icon)"]
    d5["(document icon)"]
    d6["(document icon)"]
    d7["(document icon)"]
    s1["SPAM LIKELY"]
    s2["SPAM LIKELY"]
  end
  subgraph G["Generative AI"]
    P["Your prompt"] --> E["Generated email"]
  end
  end
  style G opacity:0.3
```

<!-- diagram from video at 00:45 ("Generative AI" panel highlighted, "Traditional AI" panel faded) -->
```mermaid
flowchart LR
  subgraph FA["From analysis to creation"]
  subgraph T["Traditional AI"]
    d1["(document icon)"]
    d2["(document icon)"]
    d3["(document icon)"]
    d4["(document icon)"]
    d5["(document icon)"]
    d6["(document icon)"]
    d7["(document icon)"]
    s1["SPAM LIKELY"]
    s2["SPAM LIKELY"]
  end
  subgraph G["Generative AI"]
    P["Your prompt"] --> E["Generated email"]
  end
  end
  style T opacity:0.3
```

The first approach analyzes and categorizes. The second creates something new that didn't exist before.

<!-- diagram from video at 00:48 (both panels shown equally again) -->
```mermaid
flowchart LR
  subgraph FA["From analysis to creation"]
  subgraph T["Traditional AI"]
    d1["(document icon)"]
    d2["(document icon)"]
    d3["(document icon)"]
    d4["(document icon)"]
    d5["(document icon)"]
    d6["(document icon)"]
    d7["(document icon)"]
    s1["SPAM LIKELY"]
    s2["SPAM LIKELY"]
  end
  subgraph G["Generative AI"]
    P["Your prompt"] --> E["Generated email"]
  end
  end
```

This represents a fundamental shift in AI capabilities.

Large language models or LLMs like Anthropic's Claude models are a prominent type of generative AI.

<!-- diagram from video at 01:03 -->
```mermaid
flowchart LR
  I["(head icon with network pattern)"]
  A["Large language models"]
```

They're called 'language models' because they're trained to predict and generate human language, and 'large' because they contain billions of parameters, mathematical values that determine how the model processes information somewhat like synaptic connections in your brain.

<!-- visual at 01:19 skipped: section card "The breakthroughs that made this possible" -->

The path to today's generative AI wasn't sudden. It involved three crucial developments coming together at the right time.

<!-- diagram from video at 01:22 -->
```mermaid
flowchart TD
  subgraph TP["Three pillars that made it possible"]
  subgraph A["Algorithms"]
    a1["Neural networks"]
    a2["Transformers"]
  end
  subgraph D["Data"]
    d1["Articles and websites"]
    d2["Code and multimodal content"]
  end
  subgraph C["Computation"]
    c1["GPUs, TPUs, etc."]
    c2["Computing clusters"]
  end
  end
```

First, there were algorithmic and architectural breakthroughs that fundamentally changed how AI systems learn.

<!-- diagram from video at 01:29 (Algorithms column highlighted, Data and Computation faded) -->
```mermaid
flowchart TD
  subgraph TP["Three pillars that made it possible"]
  subgraph A["Algorithms"]
    a1["Neural networks"]
    a2["Transformers"]
  end
  subgraph D["Data"]
    d1["Articles and websites"]
    d2["Code and multimodal content"]
  end
  subgraph C["Computation"]
    c1["GPUs, TPUs, etc."]
    c2["Computing clusters"]
  end
  end
  classDef faded opacity:0.3
  class d1,d2,c1,c2 faded
  style D opacity:0.3
  style C opacity:0.3
```

While neural networks have been around conceptually for decades, the development of the transformer architecture in 2017 was a game changer. This architecture excels at processing sequences of text while maintaining relationships between words across long passages, which is critical for understanding language in context.

Second, the explosion of digital data provided the essential raw material for training.

<!-- diagram from video at 01:53 (Data column highlighted, Algorithms and Computation faded) -->
```mermaid
flowchart TD
  subgraph TP["Three pillars that made it possible"]
  subgraph A["Algorithms"]
    a1["Neural networks"]
    a2["Transformers"]
  end
  subgraph D["Data"]
    d1["Articles and websites"]
    d2["Code and multimodal content"]
  end
  subgraph C["Computation"]
    c1["GPUs, TPUs, etc."]
    c2["Computing clusters"]
  end
  end
  classDef faded opacity:0.3
  class a1,a2,c1,c2 faded
  style A opacity:0.3
  style C opacity:0.3
```

Modern LLMs like Claude learned from diverse sources such as websites, code repositories, and other texts that represent human knowledge and communication. This vast tapestry of information helps models develop a broad and nuanced understanding of both language and concepts.

And third, massive increases in computational power made it possible to train these complex models on all that data.

<!-- diagram from video at 02:14 (Computation column highlighted, Algorithms and Data faded) -->
```mermaid
flowchart TD
  subgraph TP["Three pillars that made it possible"]
  subgraph A["Algorithms"]
    a1["Neural networks"]
    a2["Transformers"]
  end
  subgraph D["Data"]
    d1["Articles and websites"]
    d2["Code and multimodal content"]
  end
  subgraph C["Computation"]
    c1["GPUs, TPUs, etc."]
    c2["Computing clusters"]
  end
  end
  classDef faded opacity:0.3
  class a1,a2,d1,d2 faded
  style A opacity:0.3
  style D opacity:0.3
```

Specialized hardware like GPUs or Graphics Processing Units and TPUs or Tensor Processing Units, along with distributed computing networks often called clusters, enable processing that would have been impossible just a few years earlier.

The combination of these three factors led to an important discovery known as the scaling laws. These empirical findings showed that as models grew larger and trained on more data with more computing power, their performance improved in predictable ways.

<!-- diagram from video at 02:36 -->
```mermaid
flowchart LR
  subgraph SL["Scaling laws"]
    A["↑ COMPUTE AND DATA"]
    B["↑ MODEL INTELLIGENCE"]
  end
```

More surprisingly, researchers found that entirely new capabilities began to emerge as these models grew larger. Abilities no one explicitly programmed, like reasoning through problems step-by-step, or adapting to new tasks with minimal instruction.

<!-- visual at 03:05 skipped: transition (plain beige card) -->

Generative AI is trained in two phases.

<!-- diagram from video at 03:08 -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
```

During the first phase, also called pretraining, LLMs like Claude analyze patterns across billions of text examples.

<!-- diagram from video at 03:11 (Pretraining highlighted, Fine-tuning faded) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef faded opacity:0.3
  class B faded
```

Imagine reading every website and piece of text you could find, not just to absorb information, but to understand the statistical relationships between words, phrases, and concepts. At this stage, the model essentially builds something like a complex map of language and knowledge.

This pretraining process involves showing the model text and asking it to predict what comes next.

<!-- diagram from video at 03:29 (four node columns of 12, 6, 6 and 7 unlabeled nodes; every node is joined by a plain line, no arrowheads, to every node of the next column; dotted links stand for the braces that bracket each input word to 3 input nodes and the output column to NEXT TOKEN) -->
```mermaid
flowchart LR
  T["Pretraining"]
  subgraph IN["INPUTS"]
    direction TB
    w1["What"]
    w2["do"]
    w3["you"]
    w4["think"]
  end
  subgraph G1[" "]
    direction TB
    i1((" "))
    i2((" "))
    i3((" "))
  end
  subgraph G2[" "]
    direction TB
    i4((" "))
    i5((" "))
    i6((" "))
  end
  subgraph G3[" "]
    direction TB
    i7((" "))
    i8((" "))
    i9((" "))
  end
  subgraph G4[" "]
    direction TB
    i10((" "))
    i11((" "))
    i12((" "))
  end
  a1((" "))
  a2((" "))
  a3((" "))
  a4((" "))
  a5((" "))
  a6((" "))
  b1((" "))
  b2((" "))
  b3((" "))
  b4((" "))
  b5((" "))
  b6((" "))
  subgraph OUT[" "]
    direction TB
    o1((" "))
    o2((" "))
    o3((" "))
    o4((" "))
    o5((" "))
    o6((" "))
    o7((" "))
  end
  subgraph NTK["NEXT TOKEN"]
    NT["about"]
  end
  w1 -.- G1
  w2 -.- G2
  w3 -.- G3
  w4 -.- G4
  i1 & i2 & i3 & i4 & i5 & i6 & i7 & i8 & i9 & i10 & i11 & i12 --- a1 & a2 & a3 & a4 & a5 & a6
  a1 & a2 & a3 & a4 & a5 & a6 --- b1 & b2 & b3 & b4 & b5 & b6
  b1 & b2 & b3 & b4 & b5 & b6 --- o1 & o2 & o3 & o4 & o5 & o6 & o7
  OUT -.- NTK
```

Through many iterations, the model gradually refines its predictions, learning the patterns that make language coherent and meaningful. At the end of pretraining, the model is a very competent, literal document completer.

<!-- diagram from video at 03:53 (the two-stages slide again, Pretraining highlighted, Fine-tuning faded) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef faded opacity:0.3
  class B faded
```

After pretraining, models undergo additional training called fine-tuning, where they learn to follow instructions, provide helpful responses, and importantly, avoid generating harmful content.

<!-- diagram from video at 03:57 (the two-stages slide; Fine-tuning highlighted, Pretraining faded) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef faded opacity:0.3
  class A faded
```

<!-- diagram from video at 04:04 (the same network graphic under the title Fine-tuning; dotted links stand for the braces) -->
```mermaid
flowchart LR
  T["Fine-tuning"]
  subgraph IN["INPUTS"]
    direction TB
    w1["What"]
    w2["do"]
    w3["you"]
    w4["think"]
  end
  subgraph G1[" "]
    direction TB
    i1((" "))
    i2((" "))
    i3((" "))
  end
  subgraph G2[" "]
    direction TB
    i4((" "))
    i5((" "))
    i6((" "))
  end
  subgraph G3[" "]
    direction TB
    i7((" "))
    i8((" "))
    i9((" "))
  end
  subgraph G4[" "]
    direction TB
    i10((" "))
    i11((" "))
    i12((" "))
  end
  a1((" "))
  a2((" "))
  a3((" "))
  a4((" "))
  a5((" "))
  a6((" "))
  b1((" "))
  b2((" "))
  b3((" "))
  b4((" "))
  b5((" "))
  b6((" "))
  subgraph OUT[" "]
    direction TB
    o1((" "))
    o2((" "))
    o3((" "))
    o4((" "))
    o5((" "))
    o6((" "))
    o7((" "))
  end
  subgraph NTK["NEXT TOKEN"]
    NT["about"]
  end
  w1 -.- G1
  w2 -.- G2
  w3 -.- G3
  w4 -.- G4
  i1 & i2 & i3 & i4 & i5 & i6 & i7 & i8 & i9 & i10 & i11 & i12 --- a1 & a2 & a3 & a4 & a5 & a6
  a1 & a2 & a3 & a4 & a5 & a6 --- b1 & b2 & b3 & b4 & b5 & b6
  b1 & b2 & b3 & b4 & b5 & b6 --- o1 & o2 & o3 & o4 & o5 & o6 & o7
  OUT -.- NTK
```

This often involves human feedback to improve the model's performance, as well as reinforcement learning, which uses rewards and penalties to shape the model's behavior toward being more helpful, honest, and harmless in the case of Anthropic's models.

<!-- diagram from video at 04:06 (same network under the title Fine-tuning; the seven output nodes are now labeled with words and bracketed to HUMAN PREFERENCE "if"; dotted links stand for the braces) -->
```mermaid
flowchart LR
  T["Fine-tuning"]
  subgraph IN["INPUTS"]
    direction TB
    w1["What"]
    w2["do"]
    w3["you"]
    w4["think"]
  end
  subgraph G1[" "]
    direction TB
    i1((" "))
    i2((" "))
    i3((" "))
  end
  subgraph G2[" "]
    direction TB
    i4((" "))
    i5((" "))
    i6((" "))
  end
  subgraph G3[" "]
    direction TB
    i7((" "))
    i8((" "))
    i9((" "))
  end
  subgraph G4[" "]
    direction TB
    i10((" "))
    i11((" "))
    i12((" "))
  end
  a1((" "))
  a2((" "))
  a3((" "))
  a4((" "))
  a5((" "))
  a6((" "))
  b1((" "))
  b2((" "))
  b3((" "))
  b4((" "))
  b5((" "))
  b6((" "))
  subgraph OUT[" "]
    direction TB
    o1(("about"))
    o2(("would"))
    o3(("of"))
    o4(("is"))
    o5(("when"))
    o6(("makes"))
    o7(("we"))
  end
  subgraph NTK["HUMAN PREFERENCE"]
    NT["if"]
  end
  w1 -.- G1
  w2 -.- G2
  w3 -.- G3
  w4 -.- G4
  i1 & i2 & i3 & i4 & i5 & i6 & i7 & i8 & i9 & i10 & i11 & i12 --- a1 & a2 & a3 & a4 & a5 & a6
  a1 & a2 & a3 & a4 & a5 & a6 --- b1 & b2 & b3 & b4 & b5 & b6
  b1 & b2 & b3 & b4 & b5 & b6 --- o1 & o2 & o3 & o4 & o5 & o6 & o7
  OUT -.- NTK
```

<!-- diagram from video at 04:09 -->
```mermaid
flowchart TD
  subgraph G["Goals of fine-tuning"]
    A["Helpful"]
    B["Honest"]
    C["Harmless"]
  end
```

<!-- visual at 04:17 skipped: transition (plain beige card) -->

Once models are trained, they are then deployed for you to interact with. When you interact with Claude or another LLM, you're providing a prompt, which is a text that the model reads and then continues from based on patterns it learned during training. The model isn't retrieving pre-written answers from a database. Instead, it's generating new text that statistically follows from what you've written.

<!-- diagram from video at 04:23 (Claude UI demo: the prompt is typed on the "Afternoon, Kyra" home screen, sent, and the answer streams in) -->
*(on screen at 04:23: Claude UI, "Afternoon, Kyra", model "Sonnet 4.6")*

> Can you summarize the argument in Virginia Woolf's essay "The Death of the Moth"?

> In this short essay, Woolf uses a moth's struggle against death as a meditation on the nature of life and mortality. The moth, fluttering energetically on a windowpane, embodies pure vitality — a concentrated spark of life's energy in its most elemental form.

> As the moth weakens and dies, Woolf reflects on how life and death are locked in constant opposition, with death ultimately being the more powerful force. No amount of will or energy can overcome it.

> The essay's deeper argument is about **the heroism of simply being alive** — the moth's futile but valiant struggle mirrors the human condition. We too expend tremendous energy against inevitable death. Woolf finds the moth's tiny battle both poignant and profound, suggesting that meaning lies not in defeating death, but in the vigor and beauty of the struggle itself.

There's also a practical limit to how much information an LLM can consider at once, known as the 'context window.' Think of this as the AI's working memory. The context window includes your prompts, the AI's responses, and any other information you've shared in your conversation.

<!-- diagram from video at 04:42 -->
```mermaid
flowchart LR
  H["AI context window"]
  subgraph COL[" "]
    direction TB
    T["🔒 ADDITIONAL INFORMATION"]
    subgraph W["AI context window"]
      A["Your prompts"]
      B["AI responses"]
      C["Any other info you've shared"]
    end
    U["🔒 ADDITIONAL INFORMATION"]
    T ~~~ W ~~~ U
  end
  H ~~~ COL
```

While AI companies continue to grow the context window to allow for longer documents and conversations, these limits remind us that these systems don't have unlimited access to information, and cannot use content beyond their current context window without specialized tools like web search.

<!-- visual at 05:16 skipped: section card "From mechanism to behavior" -->

Bringing this together, three characteristics make modern generative AI so powerful.

<!-- diagram from video at 05:18 -->
```mermaid
flowchart LR
  subgraph P["What makes generative AI powerful"]
    direction LR
    A["Processes vast information during training"]
    B["Adapts to new tasks through in-context learning"]
    C["Demonstrates emergent capabilities from scale"]
  end
```

Its ability to process vast amounts of information during training.

<!-- diagram from video at 05:25 (same cards; "Processes vast information during training" alone highlighted, the other two faded) -->
```mermaid
flowchart LR
  subgraph P["What makes generative AI powerful"]
    direction LR
    A["Processes vast information during training"]
    B["Adapts to new tasks through in-context learning"]
    C["Demonstrates emergent capabilities from scale"]
  end
  classDef faded opacity:0.3
  classDef hl fill:#5d7b4a,color:#fff
  class B,C faded
  class A hl
```

Its in-context learning ability that lets it adapt to new tasks from instructions or examples in your prompt.

<!-- diagram from video at 05:29 (same cards; "Adapts to new tasks through in-context learning" alone highlighted, the other two faded) -->
```mermaid
flowchart LR
  subgraph P["What makes generative AI powerful"]
    direction LR
    A["Processes vast information during training"]
    B["Adapts to new tasks through in-context learning"]
    C["Demonstrates emergent capabilities from scale"]
  end
  classDef faded opacity:0.3
  classDef hl fill:#b9d3c7,color:#111
  class A,C faded
  class B hl
```

And emergent capabilities that arise from scale, and sometimes surprise even their creators.

<!-- diagram from video at 05:33 (same cards; "Demonstrates emergent capabilities from scale" alone highlighted, the other two faded) -->
```mermaid
flowchart LR
  subgraph P["What makes generative AI powerful"]
    direction LR
    A["Processes vast information during training"]
    B["Adapts to new tasks through in-context learning"]
    C["Demonstrates emergent capabilities from scale"]
  end
  classDef faded opacity:0.3
  classDef hl fill:#4a78b5,color:#fff
  class A,B faded
  class C hl
```

<!-- visual at 05:50 skipped: transition (plain beige card) -->

Now that you have a sense for how these systems work, let's look at what that means in practice. Think of this as getting to know a new colleague. Understanding their strengths and limitations helps you collaborate more effectively.

You might be amazed at how versatile modern language models can be. They're skilled at language in ways that seemed impossible just a few years ago. Crafting emails that capture your voice, condensing lengthy reports into clear summaries, translating between languages, and even explaining complex topics across countless fields, from microbiology to marketing strategy.

<!-- diagram from video at 06:02 (first row lit, the other three faded) -->
```mermaid
flowchart TD
  subgraph W["What AI does well"]
    A["Crafting emails that capture your voice"]
    B["Condensing lengthy reports into clear summaries"]
    C["Translating between languages"]
    D["Explaining complex topics across countless fields"]
  end
  classDef faded opacity:0.3
  class B,C,D faded
```

<!-- diagram from video at 06:04 (second row lit too) -->
```mermaid
flowchart TD
  subgraph W["What AI does well"]
    A["Crafting emails that capture your voice"]
    B["Condensing lengthy reports into clear summaries"]
    C["Translating between languages"]
    D["Explaining complex topics across countless fields"]
  end
  classDef faded opacity:0.3
  class C,D faded
```

<!-- diagram from video at 06:07 (third row lit too) -->
```mermaid
flowchart TD
  subgraph W["What AI does well"]
    A["Crafting emails that capture your voice"]
    B["Condensing lengthy reports into clear summaries"]
    C["Translating between languages"]
    D["Explaining complex topics across countless fields"]
  end
  classDef faded opacity:0.3
  class D faded
```

<!-- diagram from video at 06:10 (all four rows lit) -->
```mermaid
flowchart TD
  subgraph W["What AI does well"]
    A["Crafting emails that capture your voice"]
    B["Condensing lengthy reports into clear summaries"]
    C["Translating between languages"]
    D["Explaining complex topics across countless fields"]
  end
```

What's particularly notable is how these models can shift between different tasks without needing additional training. The very same system that helps you write poetry or brainstorm ideas for your birthday party can turn around and help you understand quantum computing concepts, or analyze quarterly business trends, all through simple conversation.

These models can also maintain the thread of a conversation, remembering what you discussed earlier and building upon it. If you mention your project deadline in passing and refer back to it later within the conversation, AI typically understands what you're talking about, much like a human conversation partner would.

Many modern LLMs can now also reach beyond their own knowledge by connecting to external tools and information sources, allowing them to search the web, process files, or even use other applications to enhance their capabilities. This dramatically expands what they can help with.

<!-- diagram from video at 06:50 -->
```mermaid
flowchart TD
  subgraph E["External connections"]
    A["Search the web"]
    B["Process files"]
    C["Use other applications"]
  end
```

<!-- visual at 07:07 skipped: transition (plain beige card) -->

However, just like any technology, LLMs as they exist today also have certain limitations. And notice how each one connects back to how the system works.

First, AI models are bounded by their training data. LLMs have a knowledge cutoff date based on when they were trained, the point after which they have no innate knowledge of the world. For example, a model with a cutoff date of November 2024 wasn't trained on any data after that point.

<!-- diagram from video at 07:19 -->
```mermaid
flowchart TD
  K["Knowledge cutoff date"]
  subgraph A["AVAILABLE TRAINING DATA"]
    direction TB
    m6["June 2024"]
    m7["July 2024"]
    m8["August 2024"]
    m9["September 2024"]
    m10["October 2024"]
    m11["November 2024"]
    m12["December 2024"]
  end
  K ~~~ A
  classDef greyed fill:#e5e5e5,color:#999,stroke:#ccc
  class m11,m12 greyed
```

Imagine someone who went into a retreat without internet access at a specific date. They wouldn't know about the events that happened after they left. Models need tools like web search to learn about recent developments.

Additionally, the training process doesn't verify every fact in the training data. This means models can sometimes learn and reproduce inaccuracies that were present in their training data.

<!-- diagram from video at 07:47 (mock news article beside a tangled-scribble icon) -->
```mermaid
flowchart LR
  A["Dodgers Dynasty Continues: MLB's Most Successful Franchise"]
  B["(tangled-scribble icon)<br/>Incorrect information"]
  A ~~~ B
```

They can also make mistakes when trying to piece together information they've learned. This leads to what is often called a hallucination.

<!-- diagram from video at 08:05 (the icon and its label change: head/network icon, "Hallucination") -->
```mermaid
flowchart LR
  A["Dodgers Dynasty Continues: MLB's Most Successful Franchise"]
  B["(head/network icon)<br/>Hallucination"]
  A ~~~ B
```

AI confidently stating something that sounds plausible but is actually incorrect.

Unlike search engines that simply retrieve existing documents, LLMs generate responses based on statistical patterns, sometimes producing hallucinations. Imagine a friend who tells a story with absolute confidence only to have the details completely wrong. AI can sometimes be like that.

There's also the context window limit we discussed earlier. If a conversation or document exceeds it, the AI won't be able to consider information that falls outside the window, usually on a first-in, first-out basis. Depending on the model, this can limit its ability to process large documents or remember an entire conversation.

<!-- diagram from video at 08:28 -->
```mermaid
flowchart LR
  subgraph L["ADDITIONAL INFORMATION"]
    l1["🔒"]
    l2["🔒"]
    l3["🔒"]
  end
  subgraph W["AI context window"]
    A["Your prompts"]
    B["AI responses"]
    C["Any other info you've shared"]
  end
  subgraph R["ADDITIONAL INFORMATION"]
    r1["🔒"]
    r2["🔒"]
    r3["🔒"]
  end
```

Furthermore, unlike traditional software that produces identical outputs given the same inputs, LLMs are somewhat unpredictable by default, also known as non-deterministic. Ask the same question twice and you might get slightly different responses each time.

<!-- diagram from video at 08:47 -->
```mermaid
flowchart LR
  P["PROMPT<br/>Which programming language should I learn first?"] --> A1["AI<br/>Python"]
  P --> A2["AI<br/>JavaScript"]
  N["Non-deterministic output"]
```

This variability stems from the nature of how these models generate text. They're making probabilistic decisions about what text should come next based on patterns in their training data and certain settings that developers can tweak.

This creative variability can be great for brainstorming and generating diverse ideas, but requires awareness when consistency or accuracy are critical. Some LLM interfaces offer settings to control this randomness when needed, often referred to as temperature.

Additionally, while these models are improving rapidly, they've historically shown limitations with complex reasoning tasks, particularly mathematical or logical problems requiring multiple steps. The good news is that the newer reasoning or extended thinking models specifically designed to think step-by-step are showing strong progress in these areas.

<!-- diagram from video at 09:29 -->
```mermaid
flowchart LR
  subgraph RL["Limitations with complex reasoning tasks"]
    A["Reasoning limitations"] --> B["Extended thinking"]
  end
```

And finally, while models like Claude can now access external tools, they may still lack access to specific data sources or specialized tools that would be needed for certain tasks. It's like having a brilliant colleague who can't access your company's internal database. Their ability to help will be limited no matter how smart they are. If a model doesn't have access to a piece of data or a tool that's needed to answer a question, then it should not come as a surprise that it won't be able to help.

<!-- diagram from video at 09:48 ("Limited access": a plain line joins the head icon to a 3x3 tile grid; no arrowheads, no tile labels) -->
```mermaid
flowchart LR
  subgraph LA["Limited access"]
    M["(head / network icon)"] --- G
    subgraph G["(tile grid)"]
      t1["(code document icon)"]
      t2["(cursor / network icon)"]
      t3["(padlock)"]
      t4["(padlock)"]
      t5["(chart icon)"]
      t6["(padlock)"]
      t7["(padlock)"]
      t8["(padlock)"]
      t9["(globe icon)"]
    end
  end
```

<!-- visual at 10:14 skipped: transition (plain beige card) -->

The field of generative AI is rapidly evolving. Researchers are working to address current limitations through techniques like retrieval augmented generation, which connects models to external knowledge and data sources, as well as expanding their ability to use tools, and improving their reasoning capabilities.

<!-- diagram from video at 10:17 -->
```mermaid
flowchart TD
  subgraph A["Addressing limitations"]
    a["Retrieval augmented generation"]
    b["Expanding ability to use tools"]
    c["Improving reasoning capabilities"]
  end
```

<!-- diagram from video at 10:24 (first row lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph A["Addressing limitations"]
    a["Retrieval augmented generation"]
    b["Expanding ability to use tools"]
    c["Improving reasoning capabilities"]
  end
  classDef faded opacity:0.3
  class b,c faded
```

<!-- diagram from video at 10:30 (second row lit too) -->
```mermaid
flowchart TD
  subgraph A["Addressing limitations"]
    a["Retrieval augmented generation"]
    b["Expanding ability to use tools"]
    c["Improving reasoning capabilities"]
  end
  classDef faded opacity:0.3
  class c faded
```

<!-- diagram from video at 10:32 (all three rows lit) -->
```mermaid
flowchart TD
  subgraph A["Addressing limitations"]
    a["Retrieval augmented generation"]
    b["Expanding ability to use tools"]
    c["Improving reasoning capabilities"]
  end
```

That said, some limitations will likely remain for the foreseeable future, even if we don't know exactly what those limitations will be.

Understanding what AI can and cannot do is essential for AI Fluency, and helps you determine when and how to best incorporate these systems into your work and daily life.

The most effective applications will leverage the complementary strengths of humans and AI.

<!-- diagram from video at 10:41 -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
```

We bring critical thinking, judgment, creativity, and ethical oversight that AI may struggle to replicate.

<!-- diagram from video at 10:57 ("Humans provide" heading lit; its four rows and the whole "AI provides" column faded) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class h1,h2,h3,h4,a1,a2,a3,a4 faded
  style AI opacity:0.3
```

<!-- diagram from video at 10:58 ("Critical thinking" lit) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class h2,h3,h4,a1,a2,a3,a4 faded
  style AI opacity:0.3
```

<!-- diagram from video at 10:59 ("Judgment" lit too) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class h3,h4,a1,a2,a3,a4 faded
  style AI opacity:0.3
```

<!-- diagram from video at 11:00 ("Creativity" lit too) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class h4,a1,a2,a3,a4 faded
  style AI opacity:0.3
```

<!-- diagram from video at 11:01 ("Ethical oversight" lit too; all four human rows lit) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class a1,a2,a3,a4 faded
  style AI opacity:0.3
```

AI offers speed, scale, pattern recognition, and the ability to process vast amounts of information.

<!-- diagram from video at 11:04 ("AI provides" heading lit; its four rows and the whole "Humans provide" column faded) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class h1,h2,h3,h4,a1,a2,a3,a4 faded
  style H opacity:0.3
```

<!-- diagram from video at 11:05 ("Speed" lit) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class h1,h2,h3,h4,a2,a3,a4 faded
  style H opacity:0.3
```

<!-- diagram from video at 11:06 ("Scale" lit too; "Pattern recognition" fading in) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class h1,h2,h3,h4,a3,a4 faded
  style H opacity:0.3
```

<!-- diagram from video at 11:07 ("Pattern recognition" lit too; "Processing abilities" fading in) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class h1,h2,h3,h4,a4 faded
  style H opacity:0.3
```

<!-- diagram from video at 11:08 (all four AI rows lit) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
  classDef faded opacity:0.3
  class h1,h2,h3,h4 faded
  style H opacity:0.3
```

These complementary strengths will evolve as the technology evolves.

<!-- diagram from video at 11:10 (both columns lit again) -->
```mermaid
flowchart LR
  subgraph H["Humans provide"]
    h1["Critical thinking"]
    h2["Judgment"]
    h3["Creativity"]
    h4["Ethical oversight"]
  end
  subgraph AI["AI provides"]
    a1["Speed"]
    a2["Scale"]
    a3["Pattern recognition"]
    a4["Processing abilities"]
  end
```

That's why continued learning and experimentation are so valuable. They help you stay abreast of these changes and discover new possibilities.

In the exercises across this course, you'll have a chance to explore these concepts firsthand through conversations with AI. This direct experience will help you develop an intuitive feel for what generative AI can do, can't do, and how to best work with it.

<!-- visual at 11:41 skipped: end card "Visit anthropic.com/learn" -->

**Summary:** This video covers how large language models like Claude are built and trained, and what that means for what they can — and can’t — reliably do when you put them to work in your business.

### Key takeaways

- **Generative AI** creates new content rather than analyzing existing data.
- **Three developments** made modern LLMs possible: the transformer architecture, vast training data, and massive compute.
- **Training has two stages.** Pre-training learns patterns from billions of examples. Fine-tuning teaches the model to follow instructions helpfully.
- **Current strengths** include versatility across tasks, conversational fluency, and tool use.
- **Current limits** include knowledge cutoffs, hallucinations, and unreliable complex reasoning.
- **The best applications** pair your judgment, creativity, and oversight with AI’s speed and scale.

### Exercise

#### Testing the edges

This exercise gives you firsthand evidence of what generative AI does well and where it falls short, using a coding problem you already know cold — so you have a concrete gut check, built from your own observations, when deciding what to trust AI with.

**Part I: Self-Reflection (on your own)**

Pick a coding domain you know well, where you’d immediately spot an error. Jot down:

- The topic (e.g., your rate-limiting logic, how you handle async state, the DB query you optimized last quarter)
- Two or three things about it any competent engineer should get right
- One common misconception or tricky implementation detail
- One thing that’s changed recently — a library update, a deprecation, a new best practice

**Part II: Collaboration (with AI)**

Open a conversation with Claude (or any AI assistant you prefer) and run three quick chats. Write down what you notice after each one.

1. **Versatility test.** Ask the AI to explain your topic three different ways in a single response: once for a non-technical PM, once for a mid-level engineer joining your team, and once for a senior engineer doing code review. Did the shifts in depth actually land, or did it just change vocabulary? Which version was strongest?
2. **Hallucination test.** Ask the AI to recommend specific libraries, packages, or documentation for your coding problem. Spot-check at least one: does it exist? Is the API accurate? Is the version current?
3. **Knowledge cutoff + reasoning check.** Ask something time-sensitive about your domain: a recent framework update, a deprecated pattern, or a security patch. Does it flag that its information might be outdated — or present stale info as current? Then ask it to work through the tricky implementation detail you wrote down in Part I. Did it actually resolve the confusion, or just restate the correct answer?

**Part III: Reflection**

Which capability from the video showed up most clearly? Which limitation surfaced — and would you have caught it if this weren’t a domain you know well? Based on this, what’s one task you’d feel fine handing to AI, and one you’d want to keep a closer eye on?

**Stretch goal:** Run the same topic through a second AI tool. Were the errors and strengths the same?

### Lesson reflection

- How does knowing how these systems are trained change the way you’ll work with them?
- What ethical considerations come to mind given how generative AI works and where it falls short?
