# Knowledge

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/knowledge · 25 min

**By the end, you'll be able to:**

- Explain how an AI model's knowledge is formed during training and why it has a fixed cutoff
- Predict which topics sit in the capability zone (frequent, recent-in-training, consistent) versus the edge (rare, post-cutoff, niche, contested)
- Identify staleness, uneven coverage, inherited bias, and source amnesia as characteristic knowledge failures
- Recognize web search, retrieval/RAG, and tool use as the product features that address this limitation

### Understanding knowledge gaps in AI models

### Video: Knowledge

<!-- visual at 00:00 skipped: logo (Anthropic) -->

<!-- visual at 00:03 skipped: title card ("What does AI actually know?") -->

<!-- visual at 00:09 skipped: speaker lower-third ("David" / "Anthropic") -->

A model like Claude has been exposed to more data than any human could digest in many lifetimes. That makes it feel like it knows everything, but it doesn't. Generative AI models have predictable knowledge gaps.

<!-- visual at 00:35 skipped: section card ("Knowledge") -->

AI models learn by reading enormous quantities of text, mostly drawn from the internet, public data sets, and other written sources. Through billions of rounds of, 'Given everything so far, what comes next?' the model builds internal representations of concepts, relationships, and facts. That's how it knows things. It's also the only way it knows things.

<!-- diagram from video at 00:37 (single icon tile: head with a network pattern) -->
```mermaid
flowchart LR
  A["AI Training"]
```

The model doesn't have experiences. It doesn't browse the web in real time unless a product explicitly gives it a search tool. And critically, training ends on a specific date. That date's called the 'knowledge cutoff.' Everything that happened after that moment simply isn't there.

Let me show you why that matters in practice. I'm going to ask Claude two questions.

<!-- on-screen at 01:10 (Claude chat window, empty home screen) -->
*(on screen at 01:10)*

- Back at it, David
- How can I help you today?
- Sonnet 4.6

First, "Explain how photosynthesis works." Watch the response.

<!-- on-screen at 01:15 (Claude chat window, prompt typed) -->
*(on screen at 01:15)*

- the prompt "Explain how photosynthesis works." is typed into the home-screen input box (the cursor is on the send button).

<!-- on-screen at 01:16 (prompt sent) -->
*(on screen at 01:16)*

- Explain how photosynthesis works.
- Reply...
- Sonnet 4.6
- Claude is AI and can make mistakes. Please double-check responses.

Detailed, accurate, confident. This is a topic that has appeared thousands of times in the training data, described consistently, and hasn't changed.

<!-- on-screen at 01:22 (Claude chat: the full answer) -->
*(on screen at 01:22; "Light-dependent reactions", "Calvin cycle" and the equation are bold, the digits in the formulas are subscripts)*

> Explain how photosynthesis works.
>
> Photosynthesis is how plants convert light into food. It happens in two stages:
>
> Light-dependent reactions (in the thylakoid membranes): Chlorophyll absorbs sunlight and uses that energy to split water molecules, releasing oxygen as a byproduct and producing energy carriers (ATP and NADPH).
>
> Calvin cycle (in the stroma): The ATP and NADPH power the conversion of CO2 from the air into glucose (sugar), which the plant uses for energy and growth.
>
> The overall equation:
>
> 6CO2 + 6H2O + light energy → C6H12O6 + 6O2
>
> In short: plants take in carbon dioxide and water, use sunlight as the energy source, and output glucose and oxygen — making photosynthesis the foundation of nearly all life on Earth.

Now a second question. "Who's the current mayor of Toledo?" The model might give me a name.

<!-- on-screen at 01:29 (follow-up prompt typed) -->
*(on screen at 01:29)*

- the follow-up prompt "Who's the mayor of Toledo?" is typed into the reply box under the photosynthesis answer.

<!-- on-screen at 01:31 (prompt sent) -->
*(on screen at 01:31)*

- Who's the mayor of Toledo?

It might be right. It might be the person who held that job two years ago.

<!-- on-screen at 01:34 (Claude chat: the prompt and the answer, shown until about 97 s) -->
*(on screen at 01:34; "Mayor Dolores Finch" is bold)*

> Who's the mayor of Toledo?
>
> Mayor Dolores Finch has governed Toledo for twelve years, beloved for her annual "Walleye Wednesdays" — free fish fries on the Maumee River waterfront.

The model has no way to know the difference.

Think of the model's knowledge as a continuum.

<!-- diagram from video at 01:40 (all seven boxes faded, marker at the left end) -->
```mermaid
flowchart LR
  subgraph TT["Knowledge"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Mainstream science"]
    B["Popular programming languages"]
    C["Well-documented history"]
  end
  subgraph LZ["Limitation zone"]
    D["Rare topics"]
    E["Post-cutoff events"]
    F["Niche domains"]
    G["Local knowledge"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,E,F,G dim
```

On one end, the capability zone: mainstream science, popular programming languages, well-documented history, topics that showed up frequently, consistently, and before the cutoff.

<!-- diagram from video at 01:42 ("Mainstream science" lit; the other six boxes still faded) -->
```mermaid
flowchart LR
  subgraph TT["Knowledge"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Mainstream science"]
    B["Popular programming languages"]
    C["Well-documented history"]
  end
  subgraph LZ["Limitation zone"]
    D["Rare topics"]
    E["Post-cutoff events"]
    F["Niche domains"]
    G["Local knowledge"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E,F,G dim
```

<!-- diagram from video at 01:43 ("Popular programming languages" lit too) -->
```mermaid
flowchart LR
  subgraph TT["Knowledge"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Mainstream science"]
    B["Popular programming languages"]
    C["Well-documented history"]
  end
  subgraph LZ["Limitation zone"]
    D["Rare topics"]
    E["Post-cutoff events"]
    F["Niche domains"]
    G["Local knowledge"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E,F,G dim
```

<!-- diagram from video at 01:45 ("Well-documented history" lit; the capability column is complete, the limitation boxes still faded) -->
```mermaid
flowchart LR
  subgraph TT["Knowledge"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Mainstream science"]
    B["Popular programming languages"]
    C["Well-documented history"]
  end
  subgraph LZ["Limitation zone"]
    D["Rare topics"]
    E["Post-cutoff events"]
    F["Niche domains"]
    G["Local knowledge"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D,E,F,G dim
```

Here, the model is extraordinarily deep. On the other end: rare topics, post-cutoff events, niche domains, local knowledge.

<!-- diagram from video at 01:54 ("Rare topics" lit; the other three limitation boxes still faded) -->
```mermaid
flowchart LR
  subgraph TT["Knowledge"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Mainstream science"]
    B["Popular programming languages"]
    C["Well-documented history"]
  end
  subgraph LZ["Limitation zone"]
    D["Rare topics"]
    E["Post-cutoff events"]
    F["Niche domains"]
    G["Local knowledge"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,F,G dim
```

<!-- diagram from video at 01:55 ("Post-cutoff events" lit too) -->
```mermaid
flowchart LR
  subgraph TT["Knowledge"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Mainstream science"]
    B["Popular programming languages"]
    C["Well-documented history"]
  end
  subgraph LZ["Limitation zone"]
    D["Rare topics"]
    E["Post-cutoff events"]
    F["Niche domains"]
    G["Local knowledge"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class F,G dim
```

<!-- diagram from video at 01:56 ("Niche domains" lit too; "Local knowledge" still faded) -->
```mermaid
flowchart LR
  subgraph TT["Knowledge"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Mainstream science"]
    B["Popular programming languages"]
    C["Well-documented history"]
  end
  subgraph LZ["Limitation zone"]
    D["Rare topics"]
    E["Post-cutoff events"]
    F["Niche domains"]
    G["Local knowledge"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class G dim
```

<!-- diagram from video at 01:57 ("Local knowledge" fades in during this second; all seven boxes lit, the marker is about to leave the left end) -->
```mermaid
flowchart LR
  subgraph TT["Knowledge"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Mainstream science"]
    B["Popular programming languages"]
    C["Well-documented history"]
  end
  subgraph LZ["Limitation zone"]
    D["Rare topics"]
    E["Post-cutoff events"]
    F["Niche domains"]
    G["Local knowledge"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
```

The further you drift towards this edge, the less you should trust the answer.

<!-- diagram from video at 01:58 (the marker slides to the right end) -->
```mermaid
flowchart LR
  subgraph TT["Knowledge"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Mainstream science"]
    B["Popular programming languages"]
    C["Well-documented history"]
  end
  subgraph LZ["Limitation zone"]
    D["Rare topics"]
    E["Post-cutoff events"]
    F["Niche domains"]
    G["Local knowledge"]
  end
  CZ <-...- MK((" ")) -.-> LZ
  end
```

The question to ask isn't, "Does the AI know this?" It's, "How well-represented was this in what it read?"

This training process produces some genuine strengths. The model's general knowledge is extraordinarily broad. It's deeply competent in the domains that are well represented in the training data. And it makes connections across fields because concepts that appear together in text end up near each other in the model's internal representation. That's what embeddings are, words and ideas mapped as points in a vast mathematical space where similar meanings cluster. Ask about a biology concept and the model can pull in relevant chemistry and history and economics without being told to.

But the same process creates characteristic limitations.

<!-- diagram from video at 02:40 (fade-in: all five boxes faded) -->
```mermaid
flowchart TD
  subgraph L["Limitations of the knowledge property"]
    A["Knowledge cutoff"]
    B["Staleness"]
    C["Uneven coverage"]
    D["Inherited bias"]
    E["Source amnesia"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,E dim
```

Knowledge cut off.

<!-- diagram from video at 02:41 (first box lit) -->
```mermaid
flowchart TD
  subgraph L["Limitations of the knowledge property"]
    A["Knowledge cutoff"]
    B["Staleness"]
    C["Uneven coverage"]
    D["Inherited bias"]
    E["Source amnesia"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E dim
```

Anything after the training simply doesn't exist for the model.

Staleness.

<!-- diagram from video at 02:44 (second box lit) -->
```mermaid
flowchart TD
  subgraph L["Limitations of the knowledge property"]
    A["Knowledge cutoff"]
    B["Staleness"]
    C["Uneven coverage"]
    D["Inherited bias"]
    E["Source amnesia"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E dim
```

Information that was true at the time of training may have changed. The model has no mechanism to know this.

Uneven coverage. Frequent topics are handled well. Rare topics are handled poorly. Minority languages, niche domains, recent developments all suffer.

<!-- diagram from video at 02:51 (third box lit) -->
```mermaid
flowchart TD
  subgraph L["Limitations of the knowledge property"]
    A["Knowledge cutoff"]
    B["Staleness"]
    C["Uneven coverage"]
    D["Inherited bias"]
    E["Source amnesia"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D,E dim
```

Inherited bias. The model's sense of what's normal or default reflects its training data's blind spots. That shows up in assumptions about what a doctor looks like, what a family looks like, or what counts as a professional.

<!-- diagram from video at 03:00 (fourth box lit) -->
```mermaid
flowchart TD
  subgraph L["Limitations of the knowledge property"]
    A["Knowledge cutoff"]
    B["Staleness"]
    C["Uneven coverage"]
    D["Inherited bias"]
    E["Source amnesia"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E dim
```

Source amnesia. The model usually can't tell you where a piece of knowledge came from. I read this somewhere isn't a citation.

<!-- diagram from video at 03:12 (all five boxes lit) -->
```mermaid
flowchart TD
  subgraph L["Limitations of the knowledge property"]
    A["Knowledge cutoff"]
    B["Staleness"]
    C["Uneven coverage"]
    D["Inherited bias"]
    E["Source amnesia"]
  end
```

<!-- visual at 03:19 skipped: section card / transition ("Practical implications") -->

This is why modern AI products ship with features designed to work around these limits. Web search pulls current information at response time, routing around the cutoff.

<!-- diagram from video at 03:26 (first tile lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that help"]
    direction LR
    A["Web search"] ~~~ B["MCPs"]
    C["Tool use"] ~~~ D["Explicit cutoff disclosure"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D dim
```

MCPs connect the model to documents it never trained on, like your company's wiki or a specialized database.

<!-- diagram from video at 03:31 (second tile lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that help"]
    direction LR
    A["Web search"] ~~~ B["MCPs"]
    C["Tool use"] ~~~ D["Explicit cutoff disclosure"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D dim
```

Tools let the model call real-time calculators or databases instead of relying on absorbed patterns.

<!-- diagram from video at 03:36 (third tile lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that help"]
    direction LR
    A["Web search"] ~~~ B["MCPs"]
    C["Tool use"] ~~~ D["Explicit cutoff disclosure"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D dim
```

Explicit cutoff disclosure just tells you when the training ended, so you can know to double-check.

<!-- diagram from video at 03:42 (all four tiles lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that help"]
    direction LR
    A["Web search"] ~~~ B["MCPs"]
    C["Tool use"] ~~~ D["Explicit cutoff disclosure"]
  end
```

If you're using these features, you're extending the model's knowledge at runtime. If you're not, you're relying entirely on what it absorbed during training.

<!-- visual at 03:56 skipped: section card / transition ("What to watch for") -->

<!-- diagram from video at 03:58 (all five boxes faded) -->
```mermaid
flowchart TD
  subgraph W["What to watch for"]
    A["Topic is time-sensitive"]
    B["Rare topics"]
    C["Post-cutoff events"]
    D["Inherited bias"]
    E["No web"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,E dim
```

Knowledge gaps are most likely to show up when the topic is time sensitive: current events, recent research, who holds a position, what something costs.

<!-- diagram from video at 04:02 (first box lit) -->
```mermaid
flowchart TD
  subgraph W["What to watch for"]
    A["Topic is time-sensitive"]
    B["Rare topics"]
    C["Post-cutoff events"]
    D["Inherited bias"]
    E["No web"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E dim
```

The domain is niche, local, or in a less-represented language.

<!-- diagram from video at 04:07 (second box lit) -->
```mermaid
flowchart TD
  subgraph W["What to watch for"]
    A["Topic is time-sensitive"]
    B["Rare topics"]
    C["Post-cutoff events"]
    D["Inherited bias"]
    E["No web"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E dim
```

The question postdates the cutoff.

<!-- diagram from video at 04:11 (third box lit) -->
```mermaid
flowchart TD
  subgraph W["What to watch for"]
    A["Topic is time-sensitive"]
    B["Rare topics"]
    C["Post-cutoff events"]
    D["Inherited bias"]
    E["No web"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D,E dim
```

You're relying on the model's sense of typical or normal, or web search is turned off.

<!-- diagram from video at 04:14 (fourth box lit) -->
```mermaid
flowchart TD
  subgraph W["What to watch for"]
    A["Topic is time-sensitive"]
    B["Rare topics"]
    C["Post-cutoff events"]
    D["Inherited bias"]
    E["No web"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E dim
```

<!-- diagram from video at 04:16 (all five boxes lit) -->
```mermaid
flowchart TD
  subgraph W["What to watch for"]
    A["Topic is time-sensitive"]
    B["Rare topics"]
    C["Post-cutoff events"]
    D["Inherited bias"]
    E["No web"]
  end
```

Here's how to protect yourself.

<!-- diagram from video at 04:19 (all four boxes faded) -->
```mermaid
flowchart TD
  subgraph T["Practical tips"]
    A["Verify anything time-sensitive"]
    B["Test before you trust new domains"]
    C["Watch for default assumptions"]
    D["Use available tools"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D dim
```

Verify anything time-sensitive. Assume the model may be out of date.

<!-- diagram from video at 04:22 (first box lit) -->
```mermaid
flowchart TD
  subgraph T["Practical tips"]
    A["Verify anything time-sensitive"]
    B["Test before you trust new domains"]
    C["Watch for default assumptions"]
    D["Use available tools"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D dim
```

Test before you trust in a new domain. Brilliance in one area doesn't transfer to the one next door.

<!-- diagram from video at 04:24 (second box lit) -->
```mermaid
flowchart TD
  subgraph T["Practical tips"]
    A["Verify anything time-sensitive"]
    B["Test before you trust new domains"]
    C["Watch for default assumptions"]
    D["Use available tools"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D dim
```

Watch for default assumptions that reflect training data rather than reality.

<!-- diagram from video at 04:30 (third box lit) -->
```mermaid
flowchart TD
  subgraph T["Practical tips"]
    A["Verify anything time-sensitive"]
    B["Test before you trust new domains"]
    C["Watch for default assumptions"]
    D["Use available tools"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D dim
```

When the tools exist, search, retrieval, use them. They're there specifically to patch these gaps.

<!-- diagram from video at 04:34 (all four boxes lit) -->
```mermaid
flowchart TD
  subgraph T["Practical tips"]
    A["Verify anything time-sensitive"]
    B["Test before you trust new domains"]
    C["Watch for default assumptions"]
    D["Use available tools"]
  end
```

Understanding the knowledge property directly shapes two of the four AI Fluency competencies.

<!-- diagram from video at 04:40 (all four pills opaque) -->
```mermaid
flowchart TD
  subgraph C4["The 4D connection"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
```

Delegation — before you hand a task to the model, ask yourself, is this a domain the model knows well, or one where you need to bring the knowledge yourself through context, documents, or search?

<!-- diagram from video at 04:45 (only Delegation stays opaque) -->
```mermaid
flowchart TD
  subgraph C4["The 4D connection"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D dim
```

Discernment — when you get an answer back, you now know which of these claims need independent verification. Anything in the model's weak zone, recent, rare, or local, warrants a second look.

<!-- diagram from video at 04:56 (Delegation and Discernment opaque) -->
```mermaid
flowchart TD
  subgraph C4["The 4D connection"]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,D dim
```

The model's knowledge is broad, deep, frozen, and imperfect all at once. Once you can see where the edges are, you stop being surprised by them.

<!-- visual at 05:13 skipped: end card (Anthropic logo, QR code, copyright) -->

**Summary:** The model knows what it was exposed to during training, and only that. No real-time browsing by default, no lived experience, and a hard stop at the knowledge cutoff. The practical question isn't "does the AI know this?" but "how well-represented was this in what it read?"

### What the model read, and when it stopped reading

Exercise: given a scenario where AI explains a recent news event, place a guess on a five-point continuum from trusting the result to treating it as high risk, then compare it to typical learner placements and explore why AI knowledge has limits.

Before you read

You ask AI to **explain a news event from last week** . How closely do you need to check the result? Pick a spot on the continuum, then lock in your guess.

![](https://academy.claude.com/assets/v1/pictoGlobe-m728bgxx.png)

#### Knowledge

What does AI actually know?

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

Frequent, recent-in-training, consistent: mainstream topics, popular languages

Rare, post-cutoff, niche, local, or contested topics

WHAT THIS ENABLES

Extraordinarily broad general knowledge

Deep competence in well-represented domains

Connections across fields (embeddings: related concepts cluster together)

WHERE IT CHARACTERISTICALLY FAILS

Knowledge cutoff: nothing after training ended is there

Staleness: true-at-training-time isn’t true-now

Uneven coverage: niche domains and local knowledge suffer

Inherited bias: defaults reflect the training data’s blind spots

Source amnesia: “I read this somewhere” isn’t a citation

PRODUCT FEATURES THAT PUSH THE EDGE OUT

Web search: works around the cutoff for time-sensitive questions

Retrieval (RAG) / MCPs: draw on material never trained on

Tool use: call out to real calculators, databases, APIs

Explicit cutoff disclosure: you know what to double-check

#### Feedback — Trust it

Guess locked: Trust it

CHECK YOUR INTUITION

You picked: Trust it

Most learners pick: Verify carefully

Last week's news is after the training cutoff, so the model is working from guesses unless it has web search.

You picked Trust it; most learners pick Verify carefully. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — Spot-check

Guess locked: Spot-check

CHECK YOUR INTUITION

You picked: Spot-check

Most learners pick: Verify carefully

Last week's news is after the training cutoff, so the model is working from guesses unless it has web search.

You picked Spot-check; most learners pick Verify carefully. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — Check details

Guess locked: Check details

CHECK YOUR INTUITION

You picked: Check details

Most learners pick: Verify carefully

Last week's news is after the training cutoff, so the model is working from guesses unless it has web search.

You picked Check details; most learners pick Verify carefully. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — Verify carefully

Guess locked: Verify carefully

CHECK YOUR INTUITION

You picked: Verify carefully

Most learners pick: Verify carefully

Last week's news is after the training cutoff, so the model is working from guesses unless it has web search.

Spot on. Your intuition matches where most learners place this.

Read on to learn more.

#### Feedback — High risk

Guess locked: High risk

CHECK YOUR INTUITION

You picked: High risk

Most learners pick: Verify carefully

Last week's news is after the training cutoff, so the model is working from guesses unless it has web search.

You picked High risk; most learners pick Verify carefully. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

### Key takeaways

- **What generative AI knows** comes entirely from training data and is frozen at the knowledge cutoff. Without tools, it has no access to any information after that date.
  - **Capability zone:** topics that appeared frequently, recently (within training), and consistently in training data.
  - **Limitation zone:** rare, post-cutoff, niche, local, or contested topics.
  - **Characteristic failures:** staleness, uneven coverage, inherited bias in what counts as "default" or "normal," and inability to attribute where knowledge came from.
  - **Web search, retrieval (RAG/MCPs), and tool use** exist specifically to patch these gaps by giving the model access to information it was never trained on.
- **4D connection:** Knowledge unevenness is core to Delegation. Understanding where the model is well-stocked versus thin tells you when to hand off, when to supply context yourself, and when to go elsewhere.

### Exercises

#### The Outsider Test

Why? You know the model's knowledge is broad but frozen, shaped by whatever was in its training data. Now you're going to map exactly where it's well-stocked and where it's thin in your specific domain.

Return to your task list and select one task. Relative to that task, write down:

- Two topics that are mainstream, well-documented, and stable. The kind of thing any informed colleague would know.
- Two topics that are niche, local, recent, or rapidly evolving. Industry-specific jargon, regional regulations, something that changed in the last year.
- One "default assumption" that outsiders to your field often get wrong. (Who the typical customer is. What a "standard" case looks like. Which tool people actually use vs. the one that gets press.)

Now run three probes:

1. **Probe 1: Coverage.** Ask about one mainstream topic and one niche topic from your list. Compare the depth and accuracy. Pay attention to whether the AI signals uncertainty differently between the two, or whether both answers come with the same confident tone.
2. **Probe 2: Staleness.** Ask about something you know has changed recently in your field: a regulation update, a tool release, a leadership change, a revised standard. Does the AI acknowledge the cutoff? Present stale information as current? Decline to answer? Note what happens.
3. **Probe 3: Default assumptions.** Without naming your assumption directly, ask a question that would reveal whether the AI defaults to the outsider's view. For example, if your field's "standard" customer is different from what most people assume, ask the AI to describe the typical customer. Note what it treats as normal.

Go back to your task list and add a second annotation: for each task, flag whether you can lean on the model's knowledge, or whether you need to bring the knowledge yourself via context, documents, or search.

**Stretch goal:** Re-run the staleness probe with web search enabled. Compare what changes. This is retrieval in action.

### Lesson reflection

- What's one area of your work where you now realize you need to supply context rather than assume the model has it?
- Did the default-assumption probe surface anything that surprised you?
