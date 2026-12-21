# Discernment for code

> Source: https://academy.claude.com/courses/ai-fluency-for-builders/discernment-for-code · 30 min

**By the end, you'll be able to:**

- Evaluate AI-generated work across five lenses: correctness, quality, fit, experience, and responsibility
- Raise your quality bar beyond "it works" by learning failure modes specific to AI-built products
- Catch AI's predictable technical blind spots before they reach production

### Discernment for code

### Video: Discernment for code

You've now built something with AI. It runs. The tests pass. But so what?

Think about the project we've been building. Did it handle a scenario where a patient's estimated wait time suddenly jumps from 10 minutes to 90? Did it account and solve for different patient needs? Did it build in historical biases from the existing data? A working product and a good product are not always the same thing. And when AI can produce a working product in minutes, your ability to tell the difference becomes the most valuable skill in the room.

<!-- visual at 00:38 skipped: section title card "Discernment: Five lenses to evaluate code" -->

This module gives you a structure for that judgment. Five lenses and five questions to ask of anything that AI builds.

<!-- diagram from video at 00:41 (all five tiles lit) -->
```mermaid
flowchart TD
  subgraph F["Five lenses to look at what AI builds"]
    A["Functional integrity"]
    B["Production readiness"]
    C["Problem fit"]
    D["Experience quality"]
    E["Responsible impact"]
  end
```

The first lens is functional integrity.

<!-- diagram from video at 00:49 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph FI["Functional integrity"]
    f1["Does it actually work?"]
    f2["Technical code review is necessary but not sufficient to determine if your product works"]
    f3["When building with AI, consider all test cases to ensure functional integrity"]
  end
  classDef faded opacity:0.4
  class f1,f2,f3 faded
```

Does it actually work?

<!-- diagram from video at 00:51 (first statement lit) -->
```mermaid
flowchart TD
  subgraph FI["Functional integrity"]
    f1["Does it actually work?"]
    f2["Technical code review is necessary but not sufficient to determine if your product works"]
    f3["When building with AI, consider all test cases to ensure functional integrity"]
  end
  classDef faded opacity:0.4
  class f2,f3 faded
```

Bugs, errors, security holes. This is where most code review stops.

<!-- diagram from video at 00:53 (second statement lit) -->
```mermaid
flowchart TD
  subgraph FI["Functional integrity"]
    f1["Does it actually work?"]
    f2["Technical code review is necessary but not sufficient to determine if your product works"]
    f3["When building with AI, consider all test cases to ensure functional integrity"]
  end
  classDef faded opacity:0.4
  class f3 faded
```

It's necessary, but it's not close to sufficient.

In our project example, AI built sound logic to display wait times, but did it account for patient priority? What about conflicting data points and determining which one to display? When building, consider the full gamut of functional tests: unit tests, integration tests, regression tests, edge cases, end-to-end.

<!-- diagram from video at 01:11 (all lit) -->
```mermaid
flowchart TD
  subgraph FI["Functional integrity"]
    f1["Does it actually work?"]
    f2["Technical code review is necessary but not sufficient to determine if your product works"]
    f3["When building with AI, consider all test cases to ensure functional integrity"]
  end
```

And here's a habit that matters. AI should be building tests alongside the code, not after it.

<!-- on-screen at 01:22 -->
*(on screen at 01:22, pull quote over the speaker shot)*

> AI should be building tests alongside the code, not after

When you prompt, ask it to write test cases in the very same pass, then build in regular checkpoints. A test suite that hasn't been run is not a safety net. It's just a false sense of security.

The second lens is production readiness.

<!-- diagram from video at 01:37 (slide appears, statements faded; Production readiness icon) -->
```mermaid
flowchart TD
  subgraph PR["How to verify product readiness"]
    p1["Ask AI to test its own outputs"]
    p2["Generate production scenarios and check how code would handle those scenarios"]
    p3["Ask explicitly, #quot;What production assumptions does the code make?#quot;"]
  end
  classDef faded opacity:0.4
  class p1,p2,p3 faded
```

Does it actually work well? Performance, scalability, reliability, what happens under load? What happens when hundreds of people try to refresh at the same time?

AI has specific blind spots here. So how do you verify this in your building process? A few concrete moves: ask AI to stress test its own output, have it generate production scenarios, and check how the code handles them.

<!-- diagram from video at 01:55 (first statement lit) -->
```mermaid
flowchart TD
  subgraph PR["How to verify product readiness"]
    p1["Ask AI to test its own outputs"]
    p2["Generate production scenarios and check how code would handle those scenarios"]
    p3["Ask explicitly, #quot;What production assumptions does the code make?#quot;"]
  end
  classDef faded opacity:0.4
  class p2,p3 faded
```

<!-- diagram from video at 02:00 (second statement lit) -->
```mermaid
flowchart TD
  subgraph PR["How to verify product readiness"]
    p1["Ask AI to test its own outputs"]
    p2["Generate production scenarios and check how code would handle those scenarios"]
    p3["Ask explicitly, #quot;What production assumptions does the code make?#quot;"]
  end
  classDef faded opacity:0.4
  class p3 faded
```

Ask it explicitly, "What production assumptions does this code make?"

<!-- diagram from video at 02:04 (all lit) -->
```mermaid
flowchart TD
  subgraph PR["How to verify product readiness"]
    p1["Ask AI to test its own outputs"]
    p2["Generate production scenarios and check how code would handle those scenarios"]
    p3["Ask explicitly, #quot;What production assumptions does the code make?#quot;"]
  end
```

You'll surface things that were missed in the first pass.

In your project, did the code account for when the API call takes five seconds too long? Does the display freeze, show stale data, or fail gracefully? AI doesn't think about that. That's with you.

The third lens is problem fit.

<!-- diagram from video at 02:23 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph PF["Problem fit"]
    q1["Does it solve the actual problem?"]
    q2["The problem the user thinks they have and the actual problem could be different"]
  end
  classDef faded opacity:0.4
  class q1,q2 faded
```

Is it the right thing? Does it solve the user's actual problem?

<!-- diagram from video at 02:25 (first statement lit) -->
```mermaid
flowchart TD
  subgraph PF["Problem fit"]
    q1["Does it solve the actual problem?"]
    q2["The problem the user thinks they have and the actual problem could be different"]
  end
  classDef faded opacity:0.4
  class q2 faded
```

Or the problem the user thinks they have?

<!-- diagram from video at 02:29 (all lit) -->
```mermaid
flowchart TD
  subgraph PF["Problem fit"]
    q1["Does it solve the actual problem?"]
    q2["The problem the user thinks they have and the actual problem could be different"]
  end
```

Those can diverge, as you saw in the last lesson.

The patient asked about wait times, and at face value AI can build an estimated wait time display, but what the patient really needed to know was if there was a pediatrician available in the next 20 minutes, so they could assess if their child's fever is critical or not. AI solved the stated problem, but you need to check whether that's the real problem.

The fourth lens is experience quality.

<!-- diagram from video at 02:52 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph EQ["Experience quality"]
    e1["Is it actually good?"]
    e2["Is the experience clear, intuitive, accessible?"]
    e3["AI doesn't have taste, it replicates patterns"]
  end
  classDef faded opacity:0.4
  class e1,e2,e3 faded
```

Is it actually good?

<!-- diagram from video at 02:55 (first statement lit) -->
```mermaid
flowchart TD
  subgraph EQ["Experience quality"]
    e1["Is it actually good?"]
    e2["Is the experience clear, intuitive, accessible?"]
    e3["AI doesn't have taste, it replicates patterns"]
  end
  classDef faded opacity:0.4
  class e2,e3 faded
```

Is the experience clear, intuitive, accessible?

<!-- diagram from video at 02:56 (second statement lit) -->
```mermaid
flowchart TD
  subgraph EQ["Experience quality"]
    e1["Is it actually good?"]
    e2["Is the experience clear, intuitive, accessible?"]
    e3["AI doesn't have taste, it replicates patterns"]
  end
  classDef faded opacity:0.4
  class e3 faded
```

AI doesn't have taste, it has patterns.

<!-- diagram from video at 02:58 (all lit) -->
```mermaid
flowchart TD
  subgraph EQ["Experience quality"]
    e1["Is it actually good?"]
    e2["Is the experience clear, intuitive, accessible?"]
    e3["AI doesn't have taste, it replicates patterns"]
  end
```

It will give you a competent interface that no one enjoys using. For a clinical wait time tool, that's not just an aesthetic problem, it's a patient safety issue. It's your job as the builder to notice this, and translate it into something concrete and fixable. We'll talk more about Experience Discernment in the next lesson.

The fifth lens is responsible impact.

<!-- diagram from video at 03:18 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph RI["Responsible impact"]
    r1["Is it responsible?"]
    r2["Bias, privacy, unintended consequences"]
    r3["Make sure code doesn't propagate harmful assumptions"]
  end
  classDef faded opacity:0.4
  class r1,r2,r3 faded
```

Is it responsible?

<!-- diagram from video at 03:21 (first statement lit) -->
```mermaid
flowchart TD
  subgraph RI["Responsible impact"]
    r1["Is it responsible?"]
    r2["Bias, privacy, unintended consequences"]
    r3["Make sure code doesn't propagate harmful assumptions"]
  end
  classDef faded opacity:0.4
  class r2,r3 faded
```

Bias? Privacy? Unintended consequences?

<!-- diagram from video at 03:23 (second statement lit) -->
```mermaid
flowchart TD
  subgraph RI["Responsible impact"]
    r1["Is it responsible?"]
    r2["Bias, privacy, unintended consequences"]
    r3["Make sure code doesn't propagate harmful assumptions"]
  end
  classDef faded opacity:0.4
  class r3 faded
```

Who could this harm? What does it assume about the user that might not be true?

<!-- diagram from video at 03:26 (all lit) -->
```mermaid
flowchart TD
  subgraph RI["Responsible impact"]
    r1["Is it responsible?"]
    r2["Bias, privacy, unintended consequences"]
    r3["Make sure code doesn't propagate harmful assumptions"]
  end
```

Let's look back at the clinical wait time tool. Is the algorithm estimating wait times trained on historical data. If that data reflects existing bias, systemic inequities contributing to longer wait times for certain demographics, the model may reproduce that same pattern. It won't flag it, it will just display a number.

Build guardrails.

<!-- diagram from video at 03:50 ("Build guardrails" lit, the other two still faded) -->
```mermaid
flowchart TD
  subgraph R["How to build responsible code"]
    A["Build guardrails"]
    B["Ask AI to name its biases"]
    C["Question all assumptions in the code"]
  end
  classDef faded opacity:0.4
  class B,C faded
```

Ask AI to name its bias as it builds.

<!-- diagram from video at 03:52 (second statement lit) -->
```mermaid
flowchart TD
  subgraph R["How to build responsible code"]
    A["Build guardrails"]
    B["Ask AI to name its biases"]
    C["Question all assumptions in the code"]
  end
  classDef faded opacity:0.4
  class C faded
```

And most importantly, question all assumptions.

<!-- diagram from video at 03:55 (all three lit) -->
```mermaid
flowchart TD
  subgraph R["How to build responsible code"]
    A["Build guardrails"]
    B["Ask AI to name its biases"]
    C["Question all assumptions in the code"]
  end
```

Most engineering education stops at the first two lenses, but builders need all five.

<!-- diagram from video at 03:58 (the grid returns, all five tiles lit) -->
```mermaid
flowchart TD
  subgraph F["Five lenses to look at what AI builds"]
    A["Functional integrity"]
    B["Production readiness"]
    C["Problem fit"]
    D["Experience quality"]
    E["Responsible impact"]
  end
```

<!-- diagram from video at 04:00 (only the first two lenses stay lit) -->
```mermaid
flowchart TD
  subgraph F["Five lenses to look at what AI builds"]
    A["Functional integrity"]
    B["Production readiness"]
    C["Problem fit"]
    D["Experience quality"]
    E["Responsible impact"]
  end
  classDef faded opacity:0.4
  class C,D,E faded
```

<!-- diagram from video at 04:04 (all five lit again) -->
```mermaid
flowchart TD
  subgraph F["Five lenses to look at what AI builds"]
    A["Functional integrity"]
    B["Production readiness"]
    C["Problem fit"]
    D["Experience quality"]
    E["Responsible impact"]
  end
```

And here's what you'll find when you start applying them. The biggest problems are almost never at lens 1.

<!-- diagram from video at 04:10 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph F["Final thoughts"]
    A["AI needs your oversight to produce a product that matters"]
    B["When something's not good enough, how you address it tells you something about how you work with AI"]
  end
  classDef faded opacity:0.4
  class A,B faded
```

AI is good at producing code that runs. It needs your oversight to produce a product that matters.

<!-- diagram from video at 04:13 (first statement lit) -->
```mermaid
flowchart TD
  subgraph F["Final thoughts"]
    A["AI needs your oversight to produce a product that matters"]
    B["When something's not good enough, how you address it tells you something about how you work with AI"]
  end
  classDef faded opacity:0.4
  class B faded
```

One more thing, when you find something that isn't good enough, notice your own instinct.

<!-- diagram from video at 04:18 (both lit) -->
```mermaid
flowchart TD
  subgraph F["Final thoughts"]
    A["AI needs your oversight to produce a product that matters"]
    B["When something's not good enough, how you address it tells you something about how you work with AI"]
  end
```

Do you reach in and fix it yourself, or do you go back and describe better what you needed? Neither is wrong, but the pattern tells you something about how you're working with AI, and whether you're building Discernment, or just building.

<!-- visual at 04:40 skipped: end card "Visit anthropic.com/learn" -->


**Summary:** When AI can spin up a working product in minutes, “working” stops being the bar. You’ll learn where AI-built products typically fail, the technical blind spots that surface in production but not in development, and how to build the taste that AI doesn’t have.

*(Interactive explorer on the course page. The widget labels below are kept as rendered on the page.)*

Explorer: five tabs present lenses for judging AI-generated code beyond whether it runs, each pairing a guiding question with a concrete check and a common AI failure mode, moving from easily tested criteria to ones requiring human judgment.

The Five Lenses of Discernment

Lens 1 is easy to test — run it and see. By Lens 5, you’re making judgment calls AI can’t make for you.

Functional Integrity

Production Readiness

Problem Fit

Experience Quality

Responsible Impact

Lens 1

Functional Integrity

Does it work?

✓

Produces correct output for real inputs, not just test data

Common AI failure

Code that passes unit tests but breaks on real data the prompt never covered

*(interactive: all states captured from the page)*

#### LENS 2 — Production Readiness

Does it work well?

✓

Handles concurrent users without race conditions

Common AI failure

Smooth in dev, broken under load or behind a real infrastructure stack

#### LENS 3 — Problem Fit

Is it the right thing?

✓

Solves the user’s actual need, not just the literal spec you wrote

Common AI failure

Technically complete feature that addresses the prompt but misses the underlying need

#### LENS 4 — Experience Quality

Is it good?

✓

Users can complete the core task without help or instruction

Common AI failure

Generic UI patterns that technically work but feel uninvested — confused or frustrated users

#### LENS 5 — Responsible Impact

Is it responsible?

✓

Transparent about AI’s role — doesn’t present generated content as verified fact

Common AI failure

AI-generated content presented as authoritative, or a demographic left out by default

### Key takeaways

- **Code that runs can still fail.** The default AI output is technically complete but often misses the point.
- **AI has predictable blind spots** in concurrency, security, and anything that only breaks at scale.
- **Taste is a builder skill.** AI delivers functional. Making it worth using is on you.

### Exercise

#### User testing the Clinic project

Put your build in front of a partner playing a patient or clinic admin — don’t explain, don’t help. Watch where they get confused, what they ignore, and what they wanted that you never built. Write down three things you’d change and which lens each falls under.

### Lesson reflection

- Which of the five lenses do you naturally apply, and which do you have to remind yourself to check?
- When AI produces something that isn’t good enough, what’s your instinct: fix it yourself, or describe it better?
