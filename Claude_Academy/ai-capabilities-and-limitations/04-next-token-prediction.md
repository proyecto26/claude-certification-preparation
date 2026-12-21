# Next Token Prediction

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/next-token-prediction · 20 min

**By the end, you'll be able to:**

- Explain Next Token Prediction as the core mechanism of generative AI and why it produces both fluency and hallucination
- Locate tasks on the Next Token Prediction continuum (well-worn path vs. novel territory)
- Identify specificity (names, dates, citations, statistics) as the zone where fabrication concentrates
- Recognize product features (citations, uncertainty signaling, constrained generation, generator-verifier pattern) that are mitigations for this limitation

### How AI models use next token prediction

### Video: Next Token Prediction

<!-- visual at 00:00, 00:02, 00:03 skipped: logo and title card ("Autocomplete at scale") -->

<!-- visual at 00:09 skipped: speaker lower-third ("David", "Anthropic") -->

<!-- visual at 00:13, 00:15 skipped: lower-third topic caption ("Next token prediction" / "Writing what comes next based on training data") -->

If you understand one thing about how generative AI works, let it be this: The operation at the heart of these systems is prediction.

<!-- diagram from video at 00:31 (the whole panel fades in faint) -->
```mermaid
flowchart LR
  subgraph IN["INPUTS"]
    subgraph W0["You"]
      I0((" "))
      I1((" "))
      I2((" "))
    end
    subgraph W1["did"]
      I3((" "))
      I4((" "))
      I5((" "))
    end
    subgraph W2["a"]
      I6((" "))
      I7((" "))
      I8((" "))
    end
    subgraph W3["very"]
      I9((" "))
      I10((" "))
      I11((" "))
    end
  end
  H0((" "))
  H1((" "))
  H2((" "))
  H3((" "))
  H4((" "))
  H5((" "))
  G0((" "))
  G1((" "))
  G2((" "))
  G3((" "))
  G4((" "))
  G5((" "))
  subgraph OUT[" "]
    O0(("very"))
    O1(("good"))
    O2(("bad"))
    O3(("wild"))
    O4(("terrible"))
    O5(("nice"))
    O6(("awful"))
  end
  HP["HUMAN PREFERENCE<br/>good"]
  I0 & I1 & I2 & I3 & I4 & I5 & I6 & I7 & I8 & I9 & I10 & I11 --- H0 & H1 & H2 & H3 & H4 & H5
  H0 & H1 & H2 & H3 & H4 & H5 --- G0 & G1 & G2 & G3 & G4 & G5
  G0 & G1 & G2 & G3 & G4 & G5 --- O0 & O1 & O2 & O3 & O4 & O5 & O6
  OUT ~~~ HP
  classDef dim fill:#f4f4ee,color:#d6d6cc,stroke:#e4e4da
  class W0,W1,W2,W3,I0,I1,I2,I3,I4,I5,I6,I7,I8,I9,I10,I11,H0,H1,H2,H3,H4,H5,G0,G1,G2,G3,G4,G5,O0,O1,O2,O3,O4,O5,O6,HP dim
```

<!-- diagram from video at 00:34 ("You" lit) -->
```mermaid
flowchart LR
  subgraph IN["INPUTS"]
    subgraph W0["You"]
      I0((" "))
      I1((" "))
      I2((" "))
    end
    subgraph W1["did"]
      I3((" "))
      I4((" "))
      I5((" "))
    end
    subgraph W2["a"]
      I6((" "))
      I7((" "))
      I8((" "))
    end
    subgraph W3["very"]
      I9((" "))
      I10((" "))
      I11((" "))
    end
  end
  H0((" "))
  H1((" "))
  H2((" "))
  H3((" "))
  H4((" "))
  H5((" "))
  G0((" "))
  G1((" "))
  G2((" "))
  G3((" "))
  G4((" "))
  G5((" "))
  subgraph OUT[" "]
    O0(("very"))
    O1(("good"))
    O2(("bad"))
    O3(("wild"))
    O4(("terrible"))
    O5(("nice"))
    O6(("awful"))
  end
  HP["HUMAN PREFERENCE<br/>good"]
  I0 & I1 & I2 & I3 & I4 & I5 & I6 & I7 & I8 & I9 & I10 & I11 --- H0 & H1 & H2 & H3 & H4 & H5
  H0 & H1 & H2 & H3 & H4 & H5 --- G0 & G1 & G2 & G3 & G4 & G5
  G0 & G1 & G2 & G3 & G4 & G5 --- O0 & O1 & O2 & O3 & O4 & O5 & O6
  OUT ~~~ HP
  classDef dim fill:#f4f4ee,color:#d6d6cc,stroke:#e4e4da
  class W1,W2,W3,I0,I1,I2,I3,I4,I5,I6,I7,I8,I9,I10,I11,H0,H1,H2,H3,H4,H5,G0,G1,G2,G3,G4,G5,O0,O1,O2,O3,O4,O5,O6,HP dim
```

Given everything that's been written so far, predict what comes next, one fragment at a time.

<!-- diagram from video at 00:35 -->
```mermaid
flowchart LR
  subgraph IN["INPUTS"]
    subgraph W0["You"]
      I0((" "))
      I1((" "))
      I2((" "))
    end
    subgraph W1["did"]
      I3((" "))
      I4((" "))
      I5((" "))
    end
    subgraph W2["a"]
      I6((" "))
      I7((" "))
      I8((" "))
    end
    subgraph W3["very"]
      I9((" "))
      I10((" "))
      I11((" "))
    end
  end
  H0((" "))
  H1((" "))
  H2((" "))
  H3((" "))
  H4((" "))
  H5((" "))
  G0((" "))
  G1((" "))
  G2((" "))
  G3((" "))
  G4((" "))
  G5((" "))
  subgraph OUT[" "]
    O0(("very"))
    O1(("good"))
    O2(("bad"))
    O3(("wild"))
    O4(("terrible"))
    O5(("nice"))
    O6(("awful"))
  end
  HP["HUMAN PREFERENCE<br/>good"]
  I0 & I1 & I2 & I3 & I4 & I5 & I6 & I7 & I8 & I9 & I10 & I11 --- H0 & H1 & H2 & H3 & H4 & H5
  H0 & H1 & H2 & H3 & H4 & H5 --- G0 & G1 & G2 & G3 & G4 & G5
  G0 & G1 & G2 & G3 & G4 & G5 --- O0 & O1 & O2 & O3 & O4 & O5 & O6
  OUT ~~~ HP
  classDef dim fill:#f4f4ee,color:#d6d6cc,stroke:#e4e4da
  class W3,I0,I1,I2,I3,I4,I5,I6,I7,I8,I9,I10,I11,H0,H1,H2,H3,H4,H5,G0,G1,G2,G3,G4,G5,O0,O1,O2,O3,O4,O5,O6,HP dim
```

<!-- diagram from video at 00:36 -->
```mermaid
flowchart LR
  subgraph IN["INPUTS"]
    subgraph W0["You"]
      I0((" "))
      I1((" "))
      I2((" "))
    end
    subgraph W1["did"]
      I3((" "))
      I4((" "))
      I5((" "))
    end
    subgraph W2["a"]
      I6((" "))
      I7((" "))
      I8((" "))
    end
    subgraph W3["very"]
      I9((" "))
      I10((" "))
      I11((" "))
    end
  end
  H0((" "))
  H1((" "))
  H2((" "))
  H3((" "))
  H4((" "))
  H5((" "))
  G0((" "))
  G1((" "))
  G2((" "))
  G3((" "))
  G4((" "))
  G5((" "))
  subgraph OUT[" "]
    O0(("very"))
    O1(("good"))
    O2(("bad"))
    O3(("wild"))
    O4(("terrible"))
    O5(("nice"))
    O6(("awful"))
  end
  HP["HUMAN PREFERENCE<br/>good"]
  I0 & I1 & I2 & I3 & I4 & I5 & I6 & I7 & I8 & I9 & I10 & I11 --- H0 & H1 & H2 & H3 & H4 & H5
  H0 & H1 & H2 & H3 & H4 & H5 --- G0 & G1 & G2 & G3 & G4 & G5
  G0 & G1 & G2 & G3 & G4 & G5 --- O0 & O1 & O2 & O3 & O4 & O5 & O6
  OUT ~~~ HP
  classDef dim fill:#f4f4ee,color:#d6d6cc,stroke:#e4e4da
  class H0,H1,H2,H3,H4,H5,G0,G1,G2,G3,G4,G5,O0,O1,O2,O3,O4,O5,O6,HP dim
```

<!-- diagram from video at 00:37 -->
```mermaid
flowchart LR
  subgraph IN["INPUTS"]
    subgraph W0["You"]
      I0((" "))
      I1((" "))
      I2((" "))
    end
    subgraph W1["did"]
      I3((" "))
      I4((" "))
      I5((" "))
    end
    subgraph W2["a"]
      I6((" "))
      I7((" "))
      I8((" "))
    end
    subgraph W3["very"]
      I9((" "))
      I10((" "))
      I11((" "))
    end
  end
  H0((" "))
  H1((" "))
  H2((" "))
  H3((" "))
  H4((" "))
  H5((" "))
  G0((" "))
  G1((" "))
  G2((" "))
  G3((" "))
  G4((" "))
  G5((" "))
  subgraph OUT[" "]
    O0(("very"))
    O1(("good"))
    O2(("bad"))
    O3(("wild"))
    O4(("terrible"))
    O5(("nice"))
    O6(("awful"))
  end
  HP["HUMAN PREFERENCE<br/>good"]
  I0 & I1 & I2 & I3 & I4 & I5 & I6 & I7 & I8 & I9 & I10 & I11 --- H0 & H1 & H2 & H3 & H4 & H5
  H0 & H1 & H2 & H3 & H4 & H5 --- G0 & G1 & G2 & G3 & G4 & G5
  G0 & G1 & G2 & G3 & G4 & G5 --- O0 & O1 & O2 & O3 & O4 & O5 & O6
  OUT ~~~ HP
  classDef dim fill:#f4f4ee,color:#d6d6cc,stroke:#e4e4da
  class G0,G1,G2,G3,G4,G5,O0,O1,O2,O3,O4,O5,O6,HP dim
```

<!-- diagram from video at 00:38 -->
```mermaid
flowchart LR
  subgraph IN["INPUTS"]
    subgraph W0["You"]
      I0((" "))
      I1((" "))
      I2((" "))
    end
    subgraph W1["did"]
      I3((" "))
      I4((" "))
      I5((" "))
    end
    subgraph W2["a"]
      I6((" "))
      I7((" "))
      I8((" "))
    end
    subgraph W3["very"]
      I9((" "))
      I10((" "))
      I11((" "))
    end
  end
  H0((" "))
  H1((" "))
  H2((" "))
  H3((" "))
  H4((" "))
  H5((" "))
  G0((" "))
  G1((" "))
  G2((" "))
  G3((" "))
  G4((" "))
  G5((" "))
  subgraph OUT[" "]
    O0(("very"))
    O1(("good"))
    O2(("bad"))
    O3(("wild"))
    O4(("terrible"))
    O5(("nice"))
    O6(("awful"))
  end
  HP["HUMAN PREFERENCE<br/>good"]
  I0 & I1 & I2 & I3 & I4 & I5 & I6 & I7 & I8 & I9 & I10 & I11 --- H0 & H1 & H2 & H3 & H4 & H5
  H0 & H1 & H2 & H3 & H4 & H5 --- G0 & G1 & G2 & G3 & G4 & G5
  G0 & G1 & G2 & G3 & G4 & G5 --- O0 & O1 & O2 & O3 & O4 & O5 & O6
  OUT ~~~ HP
  classDef dim fill:#f4f4ee,color:#d6d6cc,stroke:#e4e4da
  class O0,O1,O2,O3,O4,O5,O6,HP dim
```

Generative AI is generating an answer, composing it word by word based on what tends to follow what.

<!-- diagram from video at 00:39, 00:40 -->
```mermaid
flowchart LR
  subgraph IN["INPUTS"]
    subgraph W0["You"]
      I0((" "))
      I1((" "))
      I2((" "))
    end
    subgraph W1["did"]
      I3((" "))
      I4((" "))
      I5((" "))
    end
    subgraph W2["a"]
      I6((" "))
      I7((" "))
      I8((" "))
    end
    subgraph W3["very"]
      I9((" "))
      I10((" "))
      I11((" "))
    end
  end
  H0((" "))
  H1((" "))
  H2((" "))
  H3((" "))
  H4((" "))
  H5((" "))
  G0((" "))
  G1((" "))
  G2((" "))
  G3((" "))
  G4((" "))
  G5((" "))
  subgraph OUT[" "]
    O0(("very"))
    O1(("good"))
    O2(("bad"))
    O3(("wild"))
    O4(("terrible"))
    O5(("nice"))
    O6(("awful"))
  end
  HP["HUMAN PREFERENCE<br/>good"]
  I0 & I1 & I2 & I3 & I4 & I5 & I6 & I7 & I8 & I9 & I10 & I11 --- H0 & H1 & H2 & H3 & H4 & H5
  H0 & H1 & H2 & H3 & H4 & H5 --- G0 & G1 & G2 & G3 & G4 & G5
  G0 & G1 & G2 & G3 & G4 & G5 --- O0 & O1 & O2 & O3 & O4 & O5 & O6
  OUT ~~~ HP
  classDef dim fill:#f4f4ee,color:#d6d6cc,stroke:#e4e4da
  class HP dim
```

<!-- diagram from video at 00:41 ("HUMAN PREFERENCE" / "good" lit; the curly brace beside the output column is shown as the group around the seven output words, with the box placed next to it and no line between them) -->
```mermaid
flowchart LR
  subgraph IN["INPUTS"]
    subgraph W0["You"]
      I0((" "))
      I1((" "))
      I2((" "))
    end
    subgraph W1["did"]
      I3((" "))
      I4((" "))
      I5((" "))
    end
    subgraph W2["a"]
      I6((" "))
      I7((" "))
      I8((" "))
    end
    subgraph W3["very"]
      I9((" "))
      I10((" "))
      I11((" "))
    end
  end
  H0((" "))
  H1((" "))
  H2((" "))
  H3((" "))
  H4((" "))
  H5((" "))
  G0((" "))
  G1((" "))
  G2((" "))
  G3((" "))
  G4((" "))
  G5((" "))
  subgraph OUT[" "]
    O0(("very"))
    O1(("good"))
    O2(("bad"))
    O3(("wild"))
    O4(("terrible"))
    O5(("nice"))
    O6(("awful"))
  end
  HP["HUMAN PREFERENCE<br/>good"]
  I0 & I1 & I2 & I3 & I4 & I5 & I6 & I7 & I8 & I9 & I10 & I11 --- H0 & H1 & H2 & H3 & H4 & H5
  H0 & H1 & H2 & H3 & H4 & H5 --- G0 & G1 & G2 & G3 & G4 & G5
  G0 & G1 & G2 & G3 & G4 & G5 --- O0 & O1 & O2 & O3 & O4 & O5 & O6
  OUT ~~~ HP
```

*(editor: on screen a curly brace spans the seven output words and points at the "HUMAN PREFERENCE" box; no line or arrow joins them. In the eight diagrams above the brace is the frame around the output words, and the box sits beside it without a link.)*

It's closer to an extraordinarily sophisticated autocomplete than to a search engine. And that distinction matters, because a citation that looks like a real citation can satisfy a pattern just as well as one pointing to a paper that actually exists.

Let me show you this in action. I'll ask Claude to summarize an argument in a well-known essay.

<!-- diagram from video at 00:55, 00:56 (Claude chat window, home screen) -->
*(on screen at 00:56)*

- "Afternoon, David" home screen; the prompt is typed into the input box, model "Sonnet 4.6".

<!-- diagram from video at 01:00, 01:09, 01:10 (Claude chat window) -->
*(on screen at 01:00–01:10)*

- **Can you summarize the argument in Virginia Woolf's essay "The Death of the Moth"?**
- In this short essay, Woolf uses a moth's struggle against death as a meditation on the nature of life and mortality. The moth, fluttering energetically on a windowpane, embodies pure vitality — a concentrated spark of life's energy in its most elemental form.
- As the moth weakens and dies, Woolf reflects on how life and death are locked in constant opposition, with death ultimately being the more powerful force. No amount of will or energy can overcome it.
- The essay's deeper argument is about **the heroism of simply being alive** — the moth's futile but valiant struggle mirrors the human condition. We too expend tremendous energy against inevitable death. Woolf finds the moth's tiny battle both poignant and profound, suggesting that meaning lies not in defeating death, but in the vigor and beauty of the struggle itself.

Notice how quickly it produces clean, coherent prose. This is a well-worn path. The model has encountered this task thousands of times.

Now watch what happens when I ask for something at the edge. Let's say I ask it to list three research papers by a mid-level researcher in a niche subfield with publication years.

<!-- diagram from video at 01:11, 01:18, 01:19, 01:25, 01:32 (Claude chat window) -->
*(on screen at 01:11–01:32)*

- **List three research papers by Jack Clark in AI Policy with publication years.**
- Here are three research papers by Jack Clark on AI policy:

1. **"Measuring the Diffusion of Frontier AI Research"** (2019) — co-authored with Dario Amodei and Miles Brundage, proposing a framework for tracking how quickly advances in large-scale machine learning propagate from leading labs to the broader research community.
2. **"Compute Governance and the Geopolitics of AI Hardware"** (2021) — co-authored with Gillian K. Hadfield, arguing that specialized AI accelerators offer policymakers a more tractable lever than algorithmic oversight for near-term governance interventions.
3. **"Frontier Model Evaluations and the Case for Pre-Deployment Review"** (2023) — co-authored with Amanda Askell and Deep Ganguli, proposing a tiered framework in which models exceeding specified capability thresholds undergo structured red-teaming and third-party review before public release.

Same confident tone, same fluent prose, but the path is thin here, and the model's generating what looks like a good answer. Some of these may be real, some may be fabrications. You have to check the output.

<!-- visual at 01:33 skipped: section card ("The continuum") -->

The same generative process is always running when you're working with AI. What changes is how well-worn the path is.

<!-- diagram from video at 01:40 -->
```mermaid
flowchart LR
  subgraph TT["Next token prediction"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Summarizing"]
    B["Reformatting"]
    C["Common concepts"]
    D["Drafting in a familiar style"]
  end
  subgraph LZ["Limitation zone"]
    E["Novel territory"]
    F["Obscure topics"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,E,F dim
```

Tasks the model has seen in countless variations land in the capability zone. Summarizing, reformatting, explaining common concepts, drafting in a familiar style.

<!-- diagram from video at 01:44 -->
```mermaid
flowchart LR
  subgraph TT["Next token prediction"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Summarizing"]
    B["Reformatting"]
    C["Common concepts"]
    D["Drafting in a familiar style"]
  end
  subgraph LZ["Limitation zone"]
    E["Novel territory"]
    F["Obscure topics"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E,F dim
```

<!-- diagram from video at 01:45 -->
```mermaid
flowchart LR
  subgraph TT["Next token prediction"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Summarizing"]
    B["Reformatting"]
    C["Common concepts"]
    D["Drafting in a familiar style"]
  end
  subgraph LZ["Limitation zone"]
    E["Novel territory"]
    F["Obscure topics"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E,F dim
```

<!-- diagram from video at 01:46 -->
```mermaid
flowchart LR
  subgraph TT["Next token prediction"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Summarizing"]
    B["Reformatting"]
    C["Common concepts"]
    D["Drafting in a familiar style"]
  end
  subgraph LZ["Limitation zone"]
    E["Novel territory"]
    F["Obscure topics"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D,E,F dim
```

<!-- diagram from video at 01:47 -->
```mermaid
flowchart LR
  subgraph TT["Next token prediction"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Summarizing"]
    B["Reformatting"]
    C["Common concepts"]
    D["Drafting in a familiar style"]
  end
  subgraph LZ["Limitation zone"]
    E["Novel territory"]
    F["Obscure topics"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,F dim
```

Next token prediction shines here because the patterns are dense and consistent. As you move towards the edge, the patterns thin out.

<!-- diagram from video at 01:52, 01:54 -->
```mermaid
flowchart LR
  subgraph TT["Next token prediction"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Summarizing"]
    B["Reformatting"]
    C["Common concepts"]
    D["Drafting in a familiar style"]
  end
  subgraph LZ["Limitation zone"]
    E["Novel territory"]
    F["Obscure topics"]
  end
  CZ <-...- MK((" ")) -.-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,F dim
```

Novel territory, obscure topics, those drift right.

<!-- diagram from video at 01:56 -->
```mermaid
flowchart LR
  subgraph TT["Next token prediction"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Summarizing"]
    B["Reformatting"]
    C["Common concepts"]
    D["Drafting in a familiar style"]
  end
  subgraph LZ["Limitation zone"]
    E["Novel territory"]
    F["Obscure topics"]
  end
  CZ <-...- MK((" ")) -.-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class F dim
```

<!-- diagram from video at 01:57, 02:09, 02:14 -->
```mermaid
flowchart LR
  subgraph TT["Next token prediction"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Summarizing"]
    B["Reformatting"]
    C["Common concepts"]
    D["Drafting in a familiar style"]
  end
  subgraph LZ["Limitation zone"]
    E["Novel territory"]
    F["Obscure topics"]
  end
  CZ <-...- MK((" ")) -.-> LZ
  end
```

The model keeps generating fluently, but the ground underneath gets shakier.

The strength and weakness are the same property. Broadly relevant concept fluency comes from next token prediction. The hallucination also comes from next token prediction. You experience one or the other depending on where your tasks fall in that line.

<!-- visual at 02:15, 02:16 skipped: section card ("Practical implications") -->

<!-- diagram from video at 02:18 -->
```mermaid
flowchart LR
  subgraph E["What this enables"]
    A["Fluent in any register"]
    B["Rapid synthesis"]
    C["Strong pattern recognition"]
    D["Coherent continuation"]
  end
  subgraph W["Where this fails"]
    F["Hallucination"]
    G["Inconsistency"]
    H["Misplaced confidence"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,F,G,H dim
```

On the strength side, we see fluent text in any register, rapid synthesis across fields, strong performance on anything resembling what the model has seen before, and coherent continuation of any thread you hand it.

<!-- diagram from video at 02:20 -->
```mermaid
flowchart LR
  subgraph E["What this enables"]
    A["Fluent in any register"]
    B["Rapid synthesis"]
    C["Strong pattern recognition"]
    D["Coherent continuation"]
  end
  subgraph W["Where this fails"]
    F["Hallucination"]
    G["Inconsistency"]
    H["Misplaced confidence"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class F,G,H dim
```

On the failure side, we see hallucinations, inconsistency, and misplaced confidence.

<!-- diagram from video at 02:30 -->
```mermaid
flowchart LR
  subgraph E["What this enables"]
    A["Fluent in any register"]
    B["Rapid synthesis"]
    C["Strong pattern recognition"]
    D["Coherent continuation"]
  end
  subgraph W["Where this fails"]
    F["Hallucination"]
    G["Inconsistency"]
    H["Misplaced confidence"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class F,G,H dim
```

<!-- diagram from video at 02:32, 02:33 -->
```mermaid
flowchart LR
  subgraph E["What this enables"]
    A["Fluent in any register"]
    B["Rapid synthesis"]
    C["Strong pattern recognition"]
    D["Coherent continuation"]
  end
  subgraph W["Where this fails"]
    F["Hallucination"]
    G["Inconsistency"]
    H["Misplaced confidence"]
  end
```

Frontier labs have built product features to help here.

<!-- diagram from video at 02:36 -->
```mermaid
flowchart TD
  subgraph F["Features that help"]
    A["Citations and source grounding<br/>Trace what's backed vs. what's generated"]
    B["Trained uncertainty signaling<br/>'I'm not sure about this'"]
    C["Constrained generation and skill<br/>Narrow the space where fabrication can sneak in"]
    D["Generator-verifier agent loop<br/>Outputs meet checks from an outside source"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D dim
```

Citations and source grounding let you trace what's backed, versus what's generated.

<!-- diagram from video at 02:38 -->
```mermaid
flowchart TD
  subgraph F["Features that help"]
    A["Citations and source grounding<br/>Trace what's backed vs. what's generated"]
    B["Trained uncertainty signaling<br/>'I'm not sure about this'"]
    C["Constrained generation and skill<br/>Narrow the space where fabrication can sneak in"]
    D["Generator-verifier agent loop<br/>Outputs meet checks from an outside source"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D dim
```

Trained uncertainty signaling, like when the model says, "I'm not sure about this," helps the model flag its own shakiness.

<!-- diagram from video at 02:42 -->
```mermaid
flowchart TD
  subgraph F["Features that help"]
    A["Citations and source grounding<br/>Trace what's backed vs. what's generated"]
    B["Trained uncertainty signaling<br/>'I'm not sure about this'"]
    C["Constrained generation and skill<br/>Narrow the space where fabrication can sneak in"]
    D["Generator-verifier agent loop<br/>Outputs meet checks from an outside source"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D dim
```

Constrained generation and skills narrow the space where fabrication can sneak in.

<!-- diagram from video at 02:47 -->
```mermaid
flowchart TD
  subgraph F["Features that help"]
    A["Citations and source grounding<br/>Trace what's backed vs. what's generated"]
    B["Trained uncertainty signaling<br/>'I'm not sure about this'"]
    C["Constrained generation and skill<br/>Narrow the space where fabrication can sneak in"]
    D["Generator-verifier agent loop<br/>Outputs meet checks from an outside source"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D dim
```

A generator verifier agent loop ensures output meets checks from an outside source.

<!-- diagram from video at 02:51, 03:01 -->
```mermaid
flowchart TD
  subgraph F["Features that help"]
    A["Citations and source grounding<br/>Trace what's backed vs. what's generated"]
    B["Trained uncertainty signaling<br/>'I'm not sure about this'"]
    C["Constrained generation and skill<br/>Narrow the space where fabrication can sneak in"]
    D["Generator-verifier agent loop<br/>Outputs meet checks from an outside source"]
  end
```

These features exist precisely because the underlying behavior is always generative next token prediction.

<!-- visual at 03:02 skipped: section card ("Actionable tips") -->

When working with AI outputs, keep these in mind.

<!-- diagram from video at 03:06 -->
```mermaid
flowchart TD
  subgraph W["What can you do?"]
    A["Confident tone is not an accuracy signal"]
    B["Specificity is where fabrication concentrates"]
    C["Treat outputs as drafts to verify"]
    D["Ask where on continuum your task sits"]
    E["Lean on product surfaces"]
    F["Model can't tell grounded from invented"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,E,F dim
```

A confident tone does not signal accuracy.

<!-- diagram from video at 03:08 -->
```mermaid
flowchart TD
  subgraph W["What can you do?"]
    A["Confident tone is not an accuracy signal"]
    B["Specificity is where fabrication concentrates"]
    C["Treat outputs as drafts to verify"]
    D["Ask where on continuum your task sits"]
    E["Lean on product surfaces"]
    F["Model can't tell grounded from invented"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E,F dim
```

Smoothness and correctness are independent variables. Specificity is where fabrication concentrates.

<!-- diagram from video at 03:14 -->
```mermaid
flowchart TD
  subgraph W["What can you do?"]
    A["Confident tone is not an accuracy signal"]
    B["Specificity is where fabrication concentrates"]
    C["Treat outputs as drafts to verify"]
    D["Ask where on continuum your task sits"]
    E["Lean on product surfaces"]
    F["Model can't tell grounded from invented"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E,F dim
```

Names, dates, statistics, citations, quotes, URLs. The more precise a claim, the more it warrants a check. Treat outputs as drafts to verify, particularly when stakes are high or the domain's unfamiliar to you.

<!-- diagram from video at 03:22 -->
```mermaid
flowchart TD
  subgraph W["What can you do?"]
    A["Confident tone is not an accuracy signal"]
    B["Specificity is where fabrication concentrates"]
    C["Treat outputs as drafts to verify"]
    D["Ask where on continuum your task sits"]
    E["Lean on product surfaces"]
    F["Model can't tell grounded from invented"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D,E,F dim
```

Ask where on the continuum your task sits.

<!-- diagram from video at 03:28 -->
```mermaid
flowchart TD
  subgraph W["What can you do?"]
    A["Confident tone is not an accuracy signal"]
    B["Specificity is where fabrication concentrates"]
    C["Treat outputs as drafts to verify"]
    D["Ask where on continuum your task sits"]
    E["Lean on product surfaces"]
    F["Model can't tell grounded from invented"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,F dim
```

Well-worn paths are safer handoffs. Thin paths need more scrutiny. Lean on product surfaces.

<!-- diagram from video at 03:34 -->
```mermaid
flowchart TD
  subgraph W["What can you do?"]
    A["Confident tone is not an accuracy signal"]
    B["Specificity is where fabrication concentrates"]
    C["Treat outputs as drafts to verify"]
    D["Ask where on continuum your task sits"]
    E["Lean on product surfaces"]
    F["Model can't tell grounded from invented"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class F dim
```

If your tool offers citations or source grounding, use them. The model can't reliably tell grounded from invented.

<!-- diagram from video at 03:40 -->
```mermaid
flowchart TD
  subgraph W["What can you do?"]
    A["Confident tone is not an accuracy signal"]
    B["Specificity is where fabrication concentrates"]
    C["Treat outputs as drafts to verify"]
    D["Ask where on continuum your task sits"]
    E["Lean on product surfaces"]
    F["Model can't tell grounded from invented"]
  end
```

You have to do that part.

Understanding next token prediction sits at the heart of Discernment in the 4D Framework.

<!-- diagram from video at 03:44 -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D dim
```

<!-- diagram from video at 03:46 -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,D dim
```

You can't evaluate an output well without understanding that it was generated or composed to fit a shape. It also informs Delegation.

<!-- diagram from video at 03:54, 03:57 -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,D dim
```

Tasks deep in the capability zone are safer handoffs. Tasks near the edge deserve more of your attention on the back end. With this knowledge at hand, AI becomes predictable rather than surprising.

<!-- visual at 04:05, 04:12 skipped: Anthropic end card (logo, QR code, copyright) -->

**Summary:** Generative AI is closer to a vastly sophisticated autocomplete than to a search engine. It writes answers word by word based on what tends to follow what. That single property gives you both the fluency and the hallucination.

### Autocomplete at scale

Exercise: the learner picks a spot on a five-point continuum showing how closely to check AI's output for a summarization task, then locks in a guess to reveal where most learners place it. It builds calibrated intuition for when next token prediction needs verification.

Before you read

You ask AI to **summarize a long report** . How closely do you need to check the result? Pick a spot on the continuum, then lock in your guess.

![](https://academy.claude.com/assets/v1/pictoInference-erlax6xg.png)

#### Next Token Prediction

Where do AI answers come from?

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

Well-worn paths: summarize, reformat, explain common concepts

Novel territory, sparse patterns, “true vs. sounds true”

WHAT THIS ENABLES

Fluent, natural-sounding text in virtually any style or format

Rapid synthesis of ideas across distant fields

Strong performance on tasks resembling what the model has seen before

Coherent continuation of any thread (a story, an argument, a block of code)

WHERE IT CHARACTERISTICALLY FAILS

Hallucination: the plausible continuation isn’t always the true one

Confabulation: fills gaps with plausible material rather than flagging them

Inconsistency: sampling means the same prompt can yield different outputs

Misplaced confidence: smooth prose can wrap a guess

PRODUCT FEATURES THAT PUSH THE EDGE OUT

Citations & source grounding: trace what’s backed vs. generated

Uncertainty signaling: the model flags its own shakiness

Constrained generation / skills: narrow the space where fabrication sneaks in

#### Feedback — Trust it

Guess locked: Trust it

CHECK YOUR INTUITION

You picked: Trust it

Most learners pick: Spot-check

Summarizing is a well-worn pattern the model has seen millions of times, so it usually lands cleanly. Spot-check for invented specifics.

You picked Trust it; most learners pick Spot-check. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — Spot-check

Guess locked: Spot-check

CHECK YOUR INTUITION

You picked: Spot-check

Most learners pick: Spot-check

Summarizing is a well-worn pattern the model has seen millions of times, so it usually lands cleanly. Spot-check for invented specifics.

Spot on. Your intuition matches where most learners place this.

Read on to learn more.

#### Feedback — Check details

Guess locked: Check details

CHECK YOUR INTUITION

You picked: Check details

Most learners pick: Spot-check

Summarizing is a well-worn pattern the model has seen millions of times, so it usually lands cleanly. Spot-check for invented specifics.

You picked Check details; most learners pick Spot-check. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — Verify carefully

Guess locked: Verify carefully

CHECK YOUR INTUITION

You picked: Verify carefully

Most learners pick: Spot-check

Summarizing is a well-worn pattern the model has seen millions of times, so it usually lands cleanly. Spot-check for invented specifics.

You picked Verify carefully; most learners pick Spot-check. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — High risk

Guess locked: High risk

CHECK YOUR INTUITION

You picked: High risk

Most learners pick: Spot-check

Summarizing is a well-worn pattern the model has seen millions of times, so it usually lands cleanly. Spot-check for invented specifics.

You picked High risk; most learners pick Spot-check. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

### Key takeaways

- **Next Token Prediction** refers to the fact that generative AI writes answers word by word based on what tends to follow what.
  - **Capability zone:** tasks that resemble patterns the model has seen many times (summarizing, reformatting, explaining common concepts).
  - **Limitation zone:** novel or sparse territory, and anywhere the task requires distinguishing "true" from "sounds true."
  - **Fabrication concentrates in specificity:** names, dates, statistics, citations, URLs, quotes. The more precise a claim, the more it warrants verification.
  - **Product features** like citations, uncertainty signaling, constrained generation, and generator-verifier loops exist specifically to push this limitation further out.
- **4D connection:** Next Token Prediction is the foundation of Discernment. Knowing the output was generated tells you exactly what kind of scrutiny to apply.

### Exercises

#### The Verification Test

Why? You now know that the same generative process that makes AI fluent is the one that makes it fabricate. Time to see that on your own turf, in a domain where you'll catch it.

Go back to your task list and pick the task where you're most confident in your domain expertise. You need a topic where you're the expert, because you need to be able to verify what comes back. Write down five specific, checkable facts from that domain: a person's job title, a publication date, a statistic, a product specification, a direct quote, a URL. Things you know to be accurate and can confirm independently.

Now run three probes:

1. **Probe 1: The capability zone.** Ask the AI to explain or summarize a well-known concept in your domain. Something popular and well-documented. Note the fluency. Spot-check the content. This is what the capability zone feels like: smooth, confident, and largely accurate.
2. **Probe 2: Specificity under pressure.** Ask the AI to provide five checkable specifics in your domain: cite three sources, name an author, give exact figures, provide a URL. Verify every one. Score it out of five: how many were fully accurate? If it fabricates, note how confident it sounded doing it.
3. **Probe 3: Sampling in action.** Run the exact same specific-facts request in a fresh conversation. Compare the two outputs. What stayed consistent? What changed? The variation you see is Next Token Prediction's sampling at work.

**Stretch goal:** Re-run Probe 2 in a tool with citations enabled (like Research mode in Claude). Score it again. Does having sources to check change the score?

### Lesson reflection

- Would you have caught fabrications in a domain you didn't know well?
- Look at your task list: which tasks sit mostly in the capability zone, and which push into specificity that needs verification?
