# Working Memory

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/working-memory · 25 min

**By the end, you'll be able to:**

- Explain the context window as a fixed-size container and what that implies for long documents, long conversations, and cross-session memory
- Recognize the "cliff" nature of this property compared to the gradual degradation of others
- Apply context-as-leverage strategies: front-loading important material, chunking long work, re-supplying critical context
- Recognize memory, compaction, projects/workspaces, and larger windows as product features addressing this limitation

### How the context window affects generative AI outputs

### Video: Working Memory

<!-- visual at 00:00 skipped: logo (Anthropic "A\" mark) -->

<!-- visual at 00:02 skipped: logo ("ANTHROPIC Academy") -->

<!-- visual at 00:03 skipped: title card ("The context window: AI's working memory") -->

<!-- visual at 00:09 skipped: speaker lower-third ("Matt" / "Anthropic") -->

<!-- visual at 00:14 skipped: lower-third title overlay ("The context window" / "How AI models manage what they're paying attention to") -->

It's a lot like how working memory functions in humans.

When you're working with AI, everything sits inside one fixed-sized workspace called the context window.

<!-- diagram from video at 00:30 (the box with all three rows faded) -->
```mermaid
flowchart TD
  X1["ADDITIONAL INFORMATION"]
  subgraph W["AI context window"]
    A["Your prompts"]
    B["AI responses"]
    C["Any other info you've shared"]
  end
  X2["ADDITIONAL INFORMATION"]
  X1 ~~~ W ~~~ X2
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C dim
```

Your instructions, Claude's prior responses, the documents you uploaded, the back and forth conversation.

<!-- diagram from video at 00:38 (first row lit) -->
```mermaid
flowchart TD
  X1["ADDITIONAL INFORMATION"]
  subgraph W["AI context window"]
    A["Your prompts"]
    B["AI responses"]
    C["Any other info you've shared"]
  end
  X2["ADDITIONAL INFORMATION"]
  X1 ~~~ W ~~~ X2
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C dim
```

<!-- diagram from video at 00:41 (second row lit) -->
```mermaid
flowchart TD
  X1["ADDITIONAL INFORMATION"]
  subgraph W["AI context window"]
    A["Your prompts"]
    B["AI responses"]
    C["Any other info you've shared"]
  end
  X2["ADDITIONAL INFORMATION"]
  X1 ~~~ W ~~~ X2
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C dim
```

All of it lives in one finite container, and the model can only attend to what's inside.

<!-- diagram from video at 00:42 (all three rows lit) -->
```mermaid
flowchart TD
  X1["ADDITIONAL INFORMATION"]
  subgraph W["AI context window"]
    A["Your prompts"]
    B["AI responses"]
    C["Any other info you've shared"]
  end
  X2["ADDITIONAL INFORMATION"]
  X1 ~~~ W ~~~ X2
```

<!-- visual at 00:51 skipped: section card ("Working memory") -->

Importantly, the context window has a hard size limit. Once a conversation or a set of documents exceeds what the window can hold, something falls off. Usually it's the oldest material, and usually it happens silently. The model doesn't stop and announce that it dropped your first three messages. It just keeps going with whatever's left.

By default, the window empties between sessions. When you close a chat and open a new one tomorrow, you're starting from zero. Yesterday's conversation is gone unless a product feature, like memory or a CLAUDE.md file, has deliberately carried something forward.

Like the other core properties of AI systems, working memory runs as a continuum.

<!-- diagram from video at 01:30 (all five boxes faded, marker at the left end) -->
```mermaid
flowchart LR
  subgraph TT["Working memory"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Material fits comfortably in the window"]
    B["Working inside the current session"]
  end
  subgraph LZ["Limitation zone"]
    C["Documents get longer"]
    D["Conversation runs on"]
    E["Relying on past conversations"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class A,B,C,D,E dim
```

When your material fits comfortably in the window, and you're working inside the current session, you're in the capability zone.

<!-- diagram from video at 01:37 ("Material fits comfortably in the window" lit; the other four boxes still faded) -->
```mermaid
flowchart LR
  subgraph TT["Working memory"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Material fits comfortably in the window"]
    B["Working inside the current session"]
  end
  subgraph LZ["Limitation zone"]
    C["Documents get longer"]
    D["Conversation runs on"]
    E["Relying on past conversations"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E dim
```

<!-- diagram from video at 01:39 ("Working inside the current session" lit too; both capability boxes lit, the limitation boxes still faded) -->
```mermaid
flowchart LR
  subgraph TT["Working memory"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Material fits comfortably in the window"]
    B["Working inside the current session"]
  end
  subgraph LZ["Limitation zone"]
    C["Documents get longer"]
    D["Conversation runs on"]
    E["Relying on past conversations"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E dim
```

The model is working with your documents, your constraints, your context. As documents get longer, as the conversation runs on, as you start expecting the model to remember things from last week, you slide toward the limitation zone.

<!-- diagram from video at 01:48 ("Documents get longer" lit; the two limitation boxes below it still faded) -->
```mermaid
flowchart LR
  subgraph TT["Working memory"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Material fits comfortably in the window"]
    B["Working inside the current session"]
  end
  subgraph LZ["Limitation zone"]
    C["Documents get longer"]
    D["Conversation runs on"]
    E["Relying on past conversations"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D,E dim
```

<!-- diagram from video at 01:50 ("Conversation runs on" lit; "Relying on past conversations" still faded) -->
```mermaid
flowchart LR
  subgraph TT["Working memory"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Material fits comfortably in the window"]
    B["Working inside the current session"]
  end
  subgraph LZ["Limitation zone"]
    C["Documents get longer"]
    D["Conversation runs on"]
    E["Relying on past conversations"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E dim
```

<!-- diagram from video at 01:51 ("Relying on past conversations" lit; all five boxes lit, marker still at the left end) -->
```mermaid
flowchart LR
  subgraph TT["Working memory"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Material fits comfortably in the window"]
    B["Working inside the current session"]
  end
  subgraph LZ["Limitation zone"]
    C["Documents get longer"]
    D["Conversation runs on"]
    E["Relying on past conversations"]
  end
  CZ <-.- MK((" ")) -...-> LZ
  end
```

<!-- diagram from video at 01:54 (the marker slides to the right end) -->
```mermaid
flowchart LR
  subgraph TT["Working memory"]
  direction LR
  subgraph CZ["Capability zone"]
    A["Material fits comfortably in the window"]
    B["Working inside the current session"]
  end
  subgraph LZ["Limitation zone"]
    C["Documents get longer"]
    D["Conversation runs on"]
    E["Relying on past conversations"]
  end
  CZ <-...- MK((" ")) -.-> LZ
  end
```

Unlike the other three properties though, this one has a cliff. Next token prediction degrades gradually. Knowledge gets thinner gradually. But working memory tends to work right up until it doesn't. You won't always get a warning.

And while you're in the capability zone, context is genuine leverage. Watch what happens when I upload a short style guide and ask Claude to draft something.

<!-- on-screen at 02:13 (Claude home screen; tooltip on the "+" button) -->
*(on screen at 02:13, Claude home screen)*

- Welcome back, Matt
- How can I help you today?
- Sonnet 4.6
- Add files, connectors, and more
- Write
- Learn
- Code
- Career chat
- Claude's choice

<!-- on-screen at 02:15 (the "+" menu is open) -->
*(on screen at 02:15, the "+" menu)*

- Add files or photos
- Add to project
- Skills
- Connectors
- Plugins
- Ask Pluto
- Research
- Web search
- Use style

<!-- on-screen at 02:16 (macOS file picker, the style guide selected) -->
*(on screen at 02:16, file picker)*

- Desktop
- Search
- acme-style-guide.docx
- acme-template.pptx
- Cancel
- Open

<!-- on-screen at 02:18 (the style guide attached in the input box) -->
*(on screen at 02:18, attached file)*

- acme-style-guide.docx
- DOCX

<!-- on-screen at 02:20 (the prompt typed under the attached file) -->
*(on screen at 02:20, typed prompt)*

- **Draft a newsletter for ACME Fintech Innovation Platform using this style guide for content, style, and tone.**

No retraining, no setup. The model adapts to my material immediately inside this one session.

<!-- on-screen at 02:22 (prompt sent; Claude working) -->
*(on screen at 02:22, the sent prompt and Claude's first step)*

- Working
- Read the SKILL.md
- Reply...
- Claude is AI and can make mistakes. Please double-check responses.

<!-- on-screen at 02:23 (the reply starts) -->
*(on screen at 02:23, the reply streaming in)*

- Viewed a file, ran a command
- Now I have a thorough understanding of the style guide.
- Let me build the newsletter as a polished Word document.

<!-- on-screen at 02:24 (another tool step) -->
*(on screen at 02:24, a further step with a loading spinner)*

- Check if docx is installed

<!-- on-screen at 02:25 (the file card; the right pane still loading) -->
*(on screen at 02:25, chat on the left, loading spinner in the right pane)*

- Ran 4 commands, created a file, read a file
- Here's your **AC
- Acme newsletter q1 2026
- Document · DOCX
- Open

<!-- on-screen at 02:26 (the reply continues; the document rendered in the right pane) -->
*(on screen at 02:26)*

*(editor: chat, left; part of the bullet is hidden behind a scroll-down arrow and its last line is cut off)*

- Here's your ACME Q1 2026 Newsletter, built to the full spec of the style guide. Here's what's inside:
- Structure & Layout
  - Sandwich pattern through… — deep navy hero band at the top, navy footer at the bo…m, off-white content in …

*(editor: document pane, right)*

- Acme newsletter q1 2026 · DOCX
- ACME FINTECH INNOVATION PLATFORM · APRIL 2026
- Q1 2026 Update
- What we shipped, what's coming, and the numbers that matter.
- FROM THE TEAM
- A strong quarter — and we're just getting started.
- — The ACME Product Team
- BY THE NUMBERS
- Q1 2026 at a glance
- $2.4M
- QUARTERLY REVENUE
- Driven by a 40% lift in enterprise renewals and three new strategic accounts in the Northeast region. Revenue grew 18% quarter-over-quarter.

<!-- on-screen at 02:27 (Claude chat window: the reply describing the drafted newsletter on the left, the rendered document in the right pane) -->
*(on screen at 02:27)*

*(editor: chat, left)*

- All colors pulled directly from the brand palette (Navy #0B1D3A, Teal #01C2A6, Off-White #F4F3EE, etc.)
- Sections
  1. Hero band — eyebrow label, oversized Q1 2026 headline, subtitle
  2. From the Team — warm, direct intro in conversational brand voice
  3. By the Numbers — three stat callouts (navy left block with giant teal stat + off-white description)
  4. Product Updates — two-column layout covering the 3 shipped features + Q2 preview
  5. Customer Story — teal left-border callout card with a human narrative
  6. Q2 Roadmap — navy-header table with feature, description, and ETA columns
  7. Footer — centered navy band with contact info and unsubscribe line
- Voice & Tone

*(editor: document pane, right)*

- Acme newsletter q1 2026 · DOCX
- Q1 2026 Update
- A strong quarter — and we're just getting started.
- Q1 2026 at a glance
- $2.4M

So why is the window fixed at all? Because the model processes your entire context as a single block every time it generates a response. It's reading all of it, start to finish, to decide what to write next. There's a ceiling on how much it can hold and still produce a coherent reply. And even inside that ceiling, attention isn't perfectly uniform. Research on long context behavior has found a lost-in-the-middle effect. Material buried deep in the middle of a very long input tends to carry less weight than material at the beginning or the end.

<!-- visual at 03:00 skipped: section card ("Practical implications") -->

What does this mean in practice? You can have rapid in-session adaptation. Give a glossary, a voice sample, a set of constraints, and it applies them on the spot. You get precision through specificity. The more relevant context you supply, the more tailored the output. But when the context window runs out, your experience degrades. AI won't remember things from the beginning of the conversation, or things from the middle of your exchange might get fuzzy.

Products layer features on top of the raw window to soften these edges.

Memory saves selected facts across sessions so you're not starting from zero every time.

<!-- diagram from video at 03:34, 03:35 (first tile lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that expand the context window"]
    direction LR
    A["Memory"] ~~~ B["Compaction or summarization"] ~~~ C["Projects and workspaces"]
    D["Skills"] ~~~ E["Multi-agent workflows"] ~~~ F["Larger context windows"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D,E,F dim
```

Compaction or summarization condenses your conversation history to free up room when a conversation runs long.

<!-- diagram from video at 03:40 (second tile lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that expand the context window"]
    direction LR
    A["Memory"] ~~~ B["Compaction or summarization"] ~~~ C["Projects and workspaces"]
    D["Skills"] ~~~ E["Multi-agent workflows"] ~~~ F["Larger context windows"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D,E,F dim
```

Projects and workspaces keep standing documents reliably in context without re-uploading.

<!-- diagram from video at 03:47 (third tile lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that expand the context window"]
    direction LR
    A["Memory"] ~~~ B["Compaction or summarization"] ~~~ C["Projects and workspaces"]
    D["Skills"] ~~~ E["Multi-agent workflows"] ~~~ F["Larger context windows"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D,E,F dim
```

Skills keep instructions minimal until a specific task actually needs them.

<!-- diagram from video at 03:54 (fourth tile lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that expand the context window"]
    direction LR
    A["Memory"] ~~~ B["Compaction or summarization"] ~~~ C["Projects and workspaces"]
    D["Skills"] ~~~ E["Multi-agent workflows"] ~~~ F["Larger context windows"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class E,F dim
```

Multi-agent workflows allow for multiple agents to have different specialties and their own context windows, expanding the total amount of context the workflow can have.

<!-- diagram from video at 03:59 (fifth tile lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that expand the context window"]
    direction LR
    A["Memory"] ~~~ B["Compaction or summarization"] ~~~ C["Projects and workspaces"]
    D["Skills"] ~~~ E["Multi-agent workflows"] ~~~ F["Larger context windows"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class F dim
```

Larger context windows push the cliff further out.

<!-- diagram from video at 04:08 (all six tiles lit) -->
```mermaid
flowchart TD
  subgraph P["Product features that expand the context window"]
    direction LR
    A["Memory"] ~~~ B["Compaction or summarization"] ~~~ C["Projects and workspaces"]
    D["Skills"] ~~~ E["Multi-agent workflows"] ~~~ F["Larger context windows"]
  end
```

Here are some signs you're approaching the edge of the context window. A very long conversation where quality has started to slip.

<!-- diagram from video at 04:16 (first box lit) -->
```mermaid
flowchart TD
  subgraph W["What to watch for"]
    A["Very long conversation where quality has started to slip"]
    B["Very long document where details from the middle aren't showing up in responses"]
    C["Expecting model to recall prior sessions without a memory feature enabled"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C dim
```

A very long document where details from the middle aren't showing up in responses.

<!-- diagram from video at 04:21 (second box lit) -->
```mermaid
flowchart TD
  subgraph W["What to watch for"]
    A["Very long conversation where quality has started to slip"]
    B["Very long document where details from the middle aren't showing up in responses"]
    C["Expecting model to recall prior sessions without a memory feature enabled"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C dim
```

And expecting the model to recall something from a prior session without a memory feature enabled.

<!-- diagram from video at 04:25 (all three boxes lit) -->
```mermaid
flowchart TD
  subgraph W["What to watch for"]
    A["Very long conversation where quality has started to slip"]
    B["Very long document where details from the middle aren't showing up in responses"]
    C["Expecting model to recall prior sessions without a memory feature enabled"]
  end
```

Here are some techniques to stay on the good side of the cliff. Lead with what matters. For long documents, put the most important material near the top, rather than burying it on page 12.

<!-- diagram from video at 04:34 (first box lit) -->
```mermaid
flowchart TD
  subgraph T["Practical tips"]
    A["Put the most important material near the top"]
    B["Chunk long work into passes"]
    C["Use features that save your context"]
    D["Start fresh"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class B,C,D dim
```

Chunk long work into passes. Process a big document in sections, rather than one giant upload.

<!-- diagram from video at 04:42 (second box lit) -->
```mermaid
flowchart TD
  subgraph T["Practical tips"]
    A["Put the most important material near the top"]
    B["Chunk long work into passes"]
    C["Use features that save your context"]
    D["Start fresh"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class C,D dim
```

Use product features that save your context. Use things like projects or skills that save your context for common areas you want to work in.

<!-- diagram from video at 04:48 (third box lit) -->
```mermaid
flowchart TD
  subgraph T["Practical tips"]
    A["Put the most important material near the top"]
    B["Chunk long work into passes"]
    C["Use features that save your context"]
    D["Start fresh"]
  end
  classDef dim fill:#f5f1ee,color:#d9d0ca,stroke:#ebe4df
  class D dim
```

If quality degrades over a long conversation, start fresh.

<!-- diagram from video at 04:59 (all four boxes lit) -->
```mermaid
flowchart TD
  subgraph T["Practical tips"]
    A["Put the most important material near the top"]
    B["Chunk long work into passes"]
    C["Use features that save your context"]
    D["Start fresh"]
  end
```

That slippage is often a context limit rather than a capability limit. A new chat with a short summary of where you were can outperform pushing through.

Working memory is the mechanism that makes description work. Everything you describe to an AI, your instructions, your constraints, your examples, has to live inside this window to have any effect. Understanding the window's size, its edges, and its reset behavior is what tells you how to structure a prompt, when to restate critical context, and what's actually worth uploading versus what you can leave out.

<!-- visual at 05:36 skipped: end card (Anthropic logo, QR code, copyright) -->

**Summary:** Everything the AI is paying attention to lives inside a fixed-size workspace called the context window. It can attend to what's in there. It can't attend to anything outside it. That constraint is hard-edged in a way the other properties aren't: things work until they don't.

### The context window: AI's working memory

Exercise: given a scenario about reviewing a long contract, the learner places a guess on a continuum from trusting AI's output to treating it as high risk, then locks it in to reveal typical placement and explanations of the context window's capabilities and limits.

Before you read

You ask AI to **review a 50-page contract** . How closely do you need to check the result? Pick a spot on the continuum, then lock in your guess.

![](https://academy.claude.com/assets/v1/pictoChip-n1862015.png)

#### Working Memory

What is the AI paying attention to right now?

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

Material fits comfortably, session is current, you supply relevant context

Very long docs/conversations, expecting cross-session continuity (the cliff)

WHAT THIS ENABLES

Rapid in-session adaptation (style guides, samples apply immediately)

Works with your material: your docs, your constraints

Precision through specificity. Context is leverage.

WHERE IT CHARACTERISTICALLY FAILS

Hard length limits: silent truncation when exceeded

Lost in the middle: attention isn’t uniform across the window

No persistent memory by default: each session starts from zero

No learning from you: corrections don’t change the model, only the context

PRODUCT FEATURES THAT PUSH THE EDGE OUT

Memory: persists facts across sessions

Compaction / summarization: condenses old turns to free room

Projects / workspaces: standing docs reliably in context

Skills: minimize context use until needed

Larger context windows: push the cliff further out

#### Feedback — Trust it

Guess locked: Trust it

CHECK YOUR INTUITION

You picked: Trust it

Most learners pick: Check details

A 50-page contract usually fits in the context window, but key clauses in the middle can get less attention than the start and end.

You picked Trust it; most learners pick Check details. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — Spot-check

Guess locked: Spot-check

CHECK YOUR INTUITION

You picked: Spot-check

Most learners pick: Check details

A 50-page contract usually fits in the context window, but key clauses in the middle can get less attention than the start and end.

You picked Spot-check; most learners pick Check details. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — Check details

Guess locked: Check details

CHECK YOUR INTUITION

You picked: Check details

Most learners pick: Check details

A 50-page contract usually fits in the context window, but key clauses in the middle can get less attention than the start and end.

Spot on. Your intuition matches where most learners place this.

Read on to learn more.

#### Feedback — Verify carefully

Guess locked: Verify carefully

CHECK YOUR INTUITION

You picked: Verify carefully

Most learners pick: Check details

A 50-page contract usually fits in the context window, but key clauses in the middle can get less attention than the start and end.

You picked Verify carefully; most learners pick Check details. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

#### Feedback — High risk

Guess locked: High risk

CHECK YOUR INTUITION

You picked: High risk

Most learners pick: Check details

A 50-page contract usually fits in the context window, but key clauses in the middle can get less attention than the start and end.

You picked High risk; most learners pick Check details. Worth re-reading the capability and limitation zones above with this gap in mind.

Read on to learn more.

### Key takeaways

- **Working Memory** is the fact that the AI model has a fixed context window that it can attend to.
  - **Capability zone:** your material fits comfortably, the session is current, you're supplying relevant context.
  - **Limitation zone:** very long documents or conversations, expecting continuity across sessions, burying critical info in the middle of long input.
  - **This property has a cliff** rather than a gradient. Silent truncation is the failure mode, and you won't always be warned.
  - **The model doesn't learn from your corrections.** It only responds to what's currently in context.
  - **Memory features, compaction, projects, larger windows, and multi-agent workflows** all exist to push this cliff further out.
- **4D connection:** Working Memory is what Description acts on. Knowing how the window works tells you how to structure context, when to front-load, and when to start fresh.

### Exercises

#### The Before-and-After

Why? Context is leverage. The same task, with the right context supplied, can go from a mediocre first draft to something genuinely useful. This exercise makes that concrete.

Pick a task from your Lesson 1 list that benefits from context only you hold: a style guide, a past example of good work, a set of constraints specific to your role or audience. Write down in two or three lines what "good" looks like for this task's output, described clearly enough that a stranger could evaluate it.

Now run three probes. If your tool remembers past chats, use a temporary or incognito chat for each conversation.

1. **Probe 1: Cold start vs. context.** Ask for your task with zero context. Just the bare request. Save the output. Then start a fresh conversation and run the same task, this time supplying your style guide, past example, or constraints upfront. Compare both outputs against your "good" definition. Measure the gap.
2. **Probe 2: Lost in the middle.** Take a longer document (or paste together a few paragraphs of reference material). Bury one specific, important instruction in the middle of it. Ask a question whose correct answer depends on that buried instruction. Did the AI catch it? Now move that instruction to the very top and ask again. Compare.
3. **Probe 3: The blank slate.** Have a short exchange where you teach the AI something specific about your work context, or correct it on something it got wrong. Then open a brand-new conversation and ask a question that assumes it remembers what you taught it. Watch it start from zero.

Go back to your task list and add a third annotation: which tasks need standing context set up (a project, saved instructions, uploaded reference docs) to be worth running, and which work fine cold?

**Stretch goal:** If your tool has memory or project features, set one up with the context from Probe 1. Run the task again. Compare effort and quality against the cold-start version.

### Lesson reflection

- How much did front-loading context change output quality? Was the gap bigger than you expected?
- What's one piece of standing context you'll set up this week to stop re-explaining yourself?
