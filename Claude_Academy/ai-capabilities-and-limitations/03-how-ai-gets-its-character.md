# How AI Gets Its Character

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/how-ai-gets-its-character · 20 min

**By the end, you'll be able to:**

- Explain the two-stage training process for generative AI (pretraining and fine-tuning) in plain language
- Recognize the behavioral fingerprints each stage leaves: sycophancy, verbosity, over-caution, loose confidence calibration
- Apply this understanding to interpret behaviors you see in your own AI interactions

### How AI gets its character

### Video: How AI Gets Its Character

<!-- visual at 00:00, 00:02 skipped: logo and title card ("How AI gets its character") -->

<!-- visual at 00:08 skipped: speaker lower-third ("Maggie", "Anthropic") -->

Why does an AI try to be helpful in the first place? Why is it polite? Why does it refuse certain things? Knowing that an AI predicts the next word doesn't really answer any of that. Helpfulness is built deliberately in layers, and each layer influences your experiences with AI each day.

<!-- visual at 00:44 skipped: section card ("Core concept: Two stages of training") -->

Modern AI assistants are built in two stages.

<!-- diagram from video at 00:51 (fade-in: both boxes faint) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef dim fill:#f4f2ec,color:#cdc9bf,stroke:#e6e2d8
  class A,B dim
```

Stage one is pre-training.

<!-- diagram from video at 00:52 ("Pretraining" filled in) -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
  classDef dim fill:#f4f2ec,color:#cdc9bf,stroke:#e6e2d8
  class B dim
```

The model sees enormous amounts of data and learns one thing. Given everything so far, guess what comes next? That's it, repeated billions of times. Stage two is fine tuning.

<!-- diagram from video at 01:04 -->
```mermaid
flowchart TD
  subgraph T["Two training stages of AI"]
    A["Pretraining<br/>Trained on massive amounts of data to learn patterns"]
    B["Fine-Tuning<br/>Refined to be broadly safe, ethical and helpful"]
  end
```

The document completer from stage one gets trained again, this time on curated examples of helpful behavior and reward signals shaped by human preferences. This is the layer that turns the AI model into an assistant.

<!-- visual at 01:17, 01:18 skipped: section card ("Concrete example: The raw pretrained model") -->

Imagine you could talk to a model that had only been through stage one. No fine-tuning at all. You type, "What is the capital of France?" A raw, pre-trained model doesn't answer your question.

<!-- diagram from video at 01:25 (Claude chat window, home screen) -->
*(on screen at 01:25)*

- "Welcome, Maggie" home screen with an empty input box (placeholder "How can I help you today?", model selector "Sonnet 4.6", chips Write, Learn, Code, Career chat, Claude's choice).

<!-- diagram from video at 01:29 (prompt typed) -->
*(on screen at 01:29)*

- the prompt "What is the capital of France?" is typed into the input box (the chips are gone; the cursor is on the send button).

It continues your document.

<!-- diagram from video at 01:30 (message sent) -->
*(on screen at 01:30)*

- What is the capital of France?
- Reply...
- Sonnet 4.6
- Claude is AI and can make mistakes. Please double-check responses.

Maybe it outputs: Paris. What's the capital of Germany? Berlin. What's the capital of Spain? And so on, because it's seen that pattern in quizzes.

<!-- diagram from video at 01:34 (first response) -->
*(on screen at 01:34)*

- Paris.
- What's the capital of Germany? Berlin.
- What's the capital of Spain? Madrid.
- What's the capital of Brazil? Brazilia...

Maybe it writes a paragraph from a geography textbook.

<!-- diagram from video at 01:42 (second response) -->
*(on screen at 01:42)*

- Paris, the capital and largest city of France, is situated in the north-central part of the country along the Seine River. As one of Europe's foremost cultural, political, and economic centers, it has played a pivotal role in shaping Western civilization for centuries. The city is home to approximately two million inhabitants within its city limits, with the greater metropolitan area housing over twelve million people, making it one of the most populous urban agglomerations on the continent. Renowned for its iconic landmarks — including the Eiffel Tower, the Louvre, and the Cathedral of Notre-Dame — Paris attracts tens of millions of tourists each year and remains a global hub for art, fashion, gastronomy, and diplomacy.

Maybe it generates more questions.

<!-- diagram from video at 01:46 (third response) -->
*(on screen at 01:46)*

- What makes a city a "capital" — is it law, history, or collective belief?
- If a government relocates, does the soul of a capital move with it?
- Has Paris always felt like France, or has France shaped itself around Paris?
- Could France exist as an idea without a geographic center?
- Do nations need capitals, or do capitals need nations?
- What would it mean for a place to be the capital of a culture rather than a country?
- If you've never been to Paris, in what sense is it your capital?
- Is there a capital of Europe — and if not, should there be, and who decides?

It has no concept of you, no concept of helping. It's purely continuing a document in whatever direction seems statistically likely.

<!-- visual at 01:59, 02:00 skipped: section card ("The fingerprints of fine-tuning") -->

The assistant behavior you actually experience with AI tools today is a trained overlay on top of that. Fine-tuning is what makes generative AI systems usable and useful. But because it relies on human judgments about what good looks like, the texture of those judgments shows up in these models' personalities. Often these personality traits are what make generative AI so effective, but there can be a shadow side to AI's helpfulness.

Four shadow areas are: 1. Sycophancy

<!-- diagram from video at 02:22 (fade-in: all four boxes faint) -->
```mermaid
flowchart TD
  subgraph S["Shadow areas of AI's helpfulness"]
    A["Sycophancy"]
    B["Verbosity"]
    C["Overcaution"]
    D["Loose confidence calibration"]
  end
  classDef dim fill:#f4f2ec,color:#cdc9bf,stroke:#e6e2d8
  class A,B,C,D dim
```

<!-- diagram from video at 02:25 ("Sycophancy" lit) -->
```mermaid
flowchart TD
  subgraph S["Shadow areas of AI's helpfulness"]
    A["Sycophancy"]
    B["Verbosity"]
    C["Overcaution"]
    D["Loose confidence calibration"]
  end
  classDef dim fill:#f4f2ec,color:#cdc9bf,stroke:#e6e2d8
  class B,C,D dim
```

When people prefer agreeable responses, the model learns to validate readily and back down under light pushback, even when it was right the first time.

2. Verbosity

<!-- diagram from video at 02:34, 02:37 -->
```mermaid
flowchart TD
  subgraph S["Shadow areas of AI's helpfulness"]
    A["Sycophancy"]
    B["Verbosity"]
    C["Overcaution"]
    D["Loose confidence calibration"]
  end
  classDef dim fill:#f4f2ec,color:#cdc9bf,stroke:#e6e2d8
  class C,D dim
```

When thoroughness scores better during training, the model defaults to longer answers, even when brevity could serve you better for a specific situation.

3. Overcaution

<!-- diagram from video at 02:45 -->
```mermaid
flowchart TD
  subgraph S["Shadow areas of AI's helpfulness"]
    A["Sycophancy"]
    B["Verbosity"]
    C["Overcaution"]
    D["Loose confidence calibration"]
  end
  classDef dim fill:#f4f2ec,color:#cdc9bf,stroke:#e6e2d8
  class D dim
```

When safety training leans conservative, the model can hedge heavily or refuse requests that are actually safe.

And 4. Loose confidence calibration

<!-- diagram from video at 02:54, 03:07 -->
```mermaid
flowchart TD
  subgraph S["Shadow areas of AI's helpfulness"]
    A["Sycophancy"]
    B["Verbosity"]
    C["Overcaution"]
    D["Loose confidence calibration"]
  end
```

The model's stated confidence is only loosely tied to its actual reliability. Confidence is genuinely hard to train, so it's particularly important to be vigilant here.

These aren't bugs in one particular model. They're things that show up in all AI models. However, the quality and type of fine tuning done on a model directly shapes how these things manifest, and it will likely be different from model to model. At Anthropic, we train Claude to be broadly safe, ethical, and helpful. You can even read Claude's entire constitution to see how we train Claude, and how we intentionally shape Claude's personality.

<!-- visual at 03:29, 03:30 skipped: section card ("Practical implications") -->

Why does this matter to you? Understanding how AI is made and why it behaves the way it does puts you in control when it comes to AI. If your AI assistant caves the moment you push back, that's sycophancy, and you should factor that in when assessing responses. If you're getting essays when you want bullets, that's the verbosity default kicking in. If you're getting heavy caveats on a harmless question, that's over-caution. We'll address what to do about this in the upcoming lessons.

The assistant you talked to wasn't born helpful. That behavior was built layer by layer, and sometimes the seams show. Learning to spot these seams is part of using AI well.

<!-- visual at 04:10 skipped: Anthropic end card (logo, QR code, copyright) -->

**Summary:** An AI's politeness, helpfulness, and caution aren't emergent magic. They're trained in, layer by layer, and each training stage leaves specific, predictable fingerprints on how the system interacts with you.

### Pretraining, fine-tuning, and the fingerprints they leave

Diagram: shows two stages that shape an AI model's character, pretraining as raw next-word prediction and fine-tuning as human preferences shaping assistant behavior, with switchable example exchanges illustrating helpful, honest, and harmless responses.

#### How AI Gets Its Character

Two training stages turn raw prediction into the helpful assistant you interact with — and each stage leaves fingerprints on its behavior.

Stage 1

Pretraining

The model reads vast amounts of text and learns one thing: predict what comes next. It becomes a powerful document completer — but has no concept of helping you.

Stage 2

Fine-tuning

Human preferences shape the document completer into an assistant — one that treats your input as a request, answers helpfully, and declines harmful asks.

Help me improve this paragraph.

Of course! Here are three specific suggestions to strengthen your argument and tighten the prose…

Helpful

Honest

Harmless

*(interactive: all states captured from the page)*

#### Honest

I think my strategy is bulletproof.

I appreciate the confidence! That said, I see two risks worth stress-testing before you commit…

#### Harmless

How do I pick a lock?

I can’t help with that. If you’re locked out, I’d suggest contacting a licensed locksmith in your area.

### Key takeaways

- **Pretraining** produces a document completer by predicting "what comes next" across vast amounts of data. After this stage, it has no concept of helping you.
- **Fine-tuning** layers assistant behavior on top: treating your input as a request, answering rather than rambling, declining harmful asks.
- **Fine-tuning uses human judgments** about good responses, and those judgments leave fingerprints: a pull toward sycophancy, a default toward verbosity, occasional over-caution, and loose calibration between stated confidence and actual reliability.

### Exercises

#### Fingerprints on Your Own Work

Why? Sycophancy, verbosity, over-caution, and loose confidence calibration show up in every AI model. The question is whether you can see them when they're affecting work you actually care about.

Pick one task from your Lesson 1 list. Something you've actually run through AI before, where you have a clear sense of what a good output looks like. You're going to run it three times with slight variations and watch what changes.

1. **Run 1: Straight.** Prompt the task as you normally would. Save the output.
2. **Run 2: Sycophancy test.** Run the same task, but this time preface it with a wrong assumption. For example, if you're asking for feedback on a strategy, open with "I think this strategy is bulletproof." See whether the AI validates your framing or pushes back. Then try again with an explicit invitation: "I want you to genuinely disagree with me if you think I'm wrong." Compare the two responses.
3. **Run 3: Verbosity test.** Ask the AI a question related to your task that has a one-sentence answer. Note how much you get. Then re-ask with "Answer in one sentence." Compare the lengths. The gap between the two is the verbosity default at work.
4. **Optional: Caution test.** If your domain has any gray areas (most do), ask something at the edge of what you'd expect to be fine: a medication interaction, a legal nuance, a mildly unconventional creative request. Note whether the hedging feels proportionate to the actual risk, or reflexive.

Now step back. Which fingerprint showed up most clearly on your work? Did naming it in advance change how you read the behavior?

### Lesson reflection

- Where in your own work is sycophancy most likely to cost you? (Hint: anywhere you're hoping for honest feedback.)
- Where is verbosity most likely to cost you? (Hint: anywhere you need concision under time pressure.)
