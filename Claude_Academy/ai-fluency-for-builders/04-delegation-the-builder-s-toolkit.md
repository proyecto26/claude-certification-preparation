# Delegation & the builder's toolkit

> Source: https://academy.claude.com/courses/ai-fluency-for-builders/delegation-the-builder-s-toolkit · 15 min

**By the end, you'll be able to:**

- Introduce the builder's toolkit and where AI adds value at each stage
- Explain why delegating implementation is safe and delegating judgment is not
- Write acceptance tests that define done before a single line of code exists

### Delegation & the builder's toolkit

### Video: Delegation & the builder's toolkit

If you've spent any time building with AI, you've probably noticed something. The hard part isn't getting AI to write code, the hard part is knowing what code you want an AI to write. Many people think of delegating something to an AI as a simple yes or no question.

<!-- diagram from video at 00:16 -->
```mermaid
flowchart LR
  subgraph S["Should I delegate this to AI?"]
    Y["Yes"]
    N["No"]
  end
```

But for builders, knowing exactly what and how to delegate is much more complex.

<!-- diagram from video at 00:22 -->
```mermaid
flowchart LR
  subgraph D["Delegating to AI as a builder"]
    A["What to delegate"]
    B["How to delegate it"]
  end
```

Your customer comes to you with a problem. How do you decompose it into something that you can actually build? And what role does AI play at each stage of that work?

Here's a useful frame. Imagine yourself as the lead on a project and AI as your team.

<!-- diagram from video at 00:36 (slide appears, all four statements faded) -->
```mermaid
flowchart TD
  subgraph L["A great team lead"]
    A["Frames the problem so it's clear what needs solving"]
    B["Sets goals to measure what good looks like"]
    C["Decides what to tackle first"]
    D["Knows which decisions to make themselves"]
  end
  classDef faded opacity:0.4
  class A,B,C,D faded
```

A great lead doesn't just assign tasks. They frame the problem so everyone understands what they're solving.

<!-- diagram from video at 00:41 (first statement lit) -->
```mermaid
flowchart TD
  subgraph L["A great team lead"]
    A["Frames the problem so it's clear what needs solving"]
    B["Sets goals to measure what good looks like"]
    C["Decides what to tackle first"]
    D["Knows which decisions to make themselves"]
  end
  classDef faded opacity:0.4
  class B,C,D faded
```

They set goals so the team knows what good looks like.

<!-- diagram from video at 00:47 (second statement lit) -->
```mermaid
flowchart TD
  subgraph L["A great team lead"]
    A["Frames the problem so it's clear what needs solving"]
    B["Sets goals to measure what good looks like"]
    C["Decides what to tackle first"]
    D["Knows which decisions to make themselves"]
  end
  classDef faded opacity:0.4
  class C,D faded
```

They decide what to tackle first.

<!-- diagram from video at 00:51 (third statement lit) -->
```mermaid
flowchart TD
  subgraph L["A great team lead"]
    A["Frames the problem so it's clear what needs solving"]
    B["Sets goals to measure what good looks like"]
    C["Decides what to tackle first"]
    D["Knows which decisions to make themselves"]
  end
  classDef faded opacity:0.4
  class D faded
```

And critically, they know which decisions to make themselves, and which ones to hand off.

<!-- diagram from video at 00:54 (all four lit) -->
```mermaid
flowchart TD
  subgraph L["A great team lead"]
    A["Frames the problem so it's clear what needs solving"]
    B["Sets goals to measure what good looks like"]
    C["Decides what to tackle first"]
    D["Knows which decisions to make themselves"]
  end
```

That's Delegation in the builder sense. And it starts well before any code gets written.

Every builder carries a toolkit that they may not know that they have.

<!-- diagram from video at 01:03 (title only; subtitle and six tiles faded) -->
```mermaid
flowchart LR
  subgraph T["The builder's toolkit"]
    direction LR
    N["AI can help with all six of these capabilities, but it's much stronger at some than others"]
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded opacity:0.4
  class N,E,D,A,I,J,SH faded
```

You could boil it down to six capabilities you can reach for at any different moment in a build.

<!-- diagram from video at 01:08 (six tiles lit, subtitle still faded) -->
```mermaid
flowchart LR
  subgraph T["The builder's toolkit"]
    direction LR
    N["AI can help with all six of these capabilities, but it's much stronger at some than others"]
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded opacity:0.4
  class N faded
```

AI can help with all six, but it's much stronger at some than others, and knowing the difference is a key part of AI fluency for builders.

<!-- diagram from video at 01:12 (subtitle lit too, no line yet) -->
```mermaid
flowchart LR
  subgraph T["The builder's toolkit"]
    direction LR
    N["AI can help with all six of these capabilities, but it's much stronger at some than others"]
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
```

The first capability is empathy.

<!-- diagram from video at 01:20 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph EM["Empathy"]
    e1["What does the person we're building for actually need?"]
    e2["Talk to users and observe what frustrates them"]
    e3["AI can help organize learnings, not make observations"]
  end
  classDef faded opacity:0.4
  class e1,e2,e3 faded
```

What does the person we're building for actually need?

<!-- diagram from video at 01:21 (first statement lit) -->
```mermaid
flowchart TD
  subgraph EM["Empathy"]
    e1["What does the person we're building for actually need?"]
    e2["Talk to users and observe what frustrates them"]
    e3["AI can help organize learnings, not make observations"]
  end
  classDef faded opacity:0.4
  class e2,e3 faded
```

Not what they said that they want, but what will actually truly help their work. This is where you talk to users and observe what frustrates them.

<!-- diagram from video at 01:29 (second statement lit) -->
```mermaid
flowchart TD
  subgraph EM["Empathy"]
    e1["What does the person we're building for actually need?"]
    e2["Talk to users and observe what frustrates them"]
    e3["AI can help organize learnings, not make observations"]
  end
  classDef faded opacity:0.4
  class e3 faded
```

AI can help you organize what you learn here, but it can't sit with a clinic receptionist and notice that she checks her phone 40 times a day because patients keep calling to ask about wait times.

<!-- diagram from video at 01:33 (all three lit) -->
```mermaid
flowchart TD
  subgraph EM["Empathy"]
    e1["What does the person we're building for actually need?"]
    e2["Talk to users and observe what frustrates them"]
    e3["AI can help organize learnings, not make observations"]
  end
```

That observation is all you.

The second is design.

<!-- diagram from video at 01:45 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph DE["Design"]
    d1["What should we build, and why?"]
    d2["Weigh trade-offs, make bets, decide what matters"]
    d3["AI can generate options, not make judgment calls"]
  end
  classDef faded opacity:0.4
  class d1,d2,d3 faded
```

What should we build, and why?

<!-- diagram from video at 01:47 (first statement lit) -->
```mermaid
flowchart TD
  subgraph DE["Design"]
    d1["What should we build, and why?"]
    d2["Weigh trade-offs, make bets, decide what matters"]
    d3["AI can generate options, not make judgment calls"]
  end
  classDef faded opacity:0.4
  class d2,d3 faded
```

This is where you weigh trade-offs, make bets, and decide what matters.

<!-- diagram from video at 01:49 (second statement lit) -->
```mermaid
flowchart TD
  subgraph DE["Design"]
    d1["What should we build, and why?"]
    d2["Weigh trade-offs, make bets, decide what matters"]
    d3["AI can generate options, not make judgment calls"]
  end
  classDef faded opacity:0.4
  class d3 faded
```

Should it be a text message or a web page? Should it show exact wait times or ranges? Those are judgment calls. All AI can do is generate options, but the judgment about which option fits is yours.

<!-- diagram from video at 01:59 (all three lit) -->
```mermaid
flowchart TD
  subgraph DE["Design"]
    d1["What should we build, and why?"]
    d2["Weigh trade-offs, make bets, decide what matters"]
    d3["AI can generate options, not make judgment calls"]
  end
```

Third is architecture.

<!-- diagram from video at 02:05 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph AR["Architecture"]
    a1["How should it be structured?"]
    a2["AI knows patterns, but not your circumstances"]
    a3["Ideal for human and AI collaboration"]
  end
  classDef faded opacity:0.4
  class a1,a2,a3 faded
```

How should the thing be structured?

<!-- diagram from video at 02:07 (first statement lit) -->
```mermaid
flowchart TD
  subgraph AR["Architecture"]
    a1["How should it be structured?"]
    a2["AI knows patterns, but not your circumstances"]
    a3["Ideal for human and AI collaboration"]
  end
  classDef faded opacity:0.4
  class a2,a3 faded
```

What are the pieces, and how do they fit together? AI knows patterns.

<!-- diagram from video at 02:12 (second statement lit) -->
```mermaid
flowchart TD
  subgraph AR["Architecture"]
    a1["How should it be structured?"]
    a2["AI knows patterns, but not your circumstances"]
    a3["Ideal for human and AI collaboration"]
  end
  classDef faded opacity:0.4
  class a3 faded
```

It's seen a thousand systems like the one you're sketching, but it doesn't know your constraints, your team skills, or what you need to change six months from now. 'Human plus AI' works really, really well here.

<!-- diagram from video at 02:22 (all three lit) -->
```mermaid
flowchart TD
  subgraph AR["Architecture"]
    a1["How should it be structured?"]
    a2["AI knows patterns, but not your circumstances"]
    a3["Ideal for human and AI collaboration"]
  end
```

Fourth is implementation, writing the actual code.

<!-- diagram from video at 02:25 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph IM["Implementation"]
    i1["Writing the actual code"]
    i2["AI is the strongest at writing working code effectively"]
    i3["Define clear tests and success checkpoints"]
  end
  classDef faded opacity:0.4
  class i1,i2,i3 faded
```

<!-- diagram from video at 02:27 (first statement lit) -->
```mermaid
flowchart TD
  subgraph IM["Implementation"]
    i1["Writing the actual code"]
    i2["AI is the strongest at writing working code effectively"]
    i3["Define clear tests and success checkpoints"]
  end
  classDef faded opacity:0.4
  class i2,i3 faded
```

This is where AI is the strongest.

<!-- diagram from video at 02:29 (second statement lit) -->
```mermaid
flowchart TD
  subgraph IM["Implementation"]
    i1["Writing the actual code"]
    i2["AI is the strongest at writing working code effectively"]
    i3["Define clear tests and success checkpoints"]
  end
  classDef faded opacity:0.4
  class i3 faded
```

Once you know what you're building, and how it should be structured, AI can write working code effectively. This is the capability you should delegate most aggressively. If you've entered this stage without clearly defined tests and success checkpoints, you've probably skipped a step.

<!-- diagram from video at 02:41 (all three lit) -->
```mermaid
flowchart TD
  subgraph IM["Implementation"]
    i1["Writing the actual code"]
    i2["AI is the strongest at writing working code effectively"]
    i3["Define clear tests and success checkpoints"]
  end
```

Fifth is judgment.

<!-- diagram from video at 02:47 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph JU["Judgment"]
    j1["Does it work? Is the product good?"]
    j2["AI will tell you if the code runs, but not if it feels right"]
    j3["Requires your expertise, standards, and perspectives"]
  end
  classDef faded opacity:0.4
  class j1,j2,j3 faded
```

Does it actually work? Is it actually good?

<!-- diagram from video at 02:48 (first statement lit) -->
```mermaid
flowchart TD
  subgraph JU["Judgment"]
    j1["Does it work? Is the product good?"]
    j2["AI will tell you if the code runs, but not if it feels right"]
    j3["Requires your expertise, standards, and perspectives"]
  end
  classDef faded opacity:0.4
  class j2,j3 faded
```

Would you put your name on it? AI will tell you the code runs, but it won't tell you if the experience feels right, whether the edge cases matter, or whether you've solved a real problem at hand.

<!-- diagram from video at 02:52 (second statement lit) -->
```mermaid
flowchart TD
  subgraph JU["Judgment"]
    j1["Does it work? Is the product good?"]
    j2["AI will tell you if the code runs, but not if it feels right"]
    j3["Requires your expertise, standards, and perspectives"]
  end
  classDef faded opacity:0.4
  class j3 faded
```

Judgment requires your expertise, standards, and perspective.

<!-- diagram from video at 03:01 (all three lit) -->
```mermaid
flowchart TD
  subgraph JU["Judgment"]
    j1["Does it work? Is the product good?"]
    j2["AI will tell you if the code runs, but not if it feels right"]
    j3["Requires your expertise, standards, and perspectives"]
  end
```

Last is shipping.

<!-- diagram from video at 03:05 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph SH["Shipping"]
    s1["Getting the product to real users and learning from what happens"]
    s2["Communication, measurement, and iteration"]
    s3["AI can draft release notes, but does not understand user experience"]
  end
  classDef faded opacity:0.4
  class s1,s2,s3 faded
```

Getting it to real users and learning from what happens.

<!-- diagram from video at 03:06 (first statement lit) -->
```mermaid
flowchart TD
  subgraph SH["Shipping"]
    s1["Getting the product to real users and learning from what happens"]
    s2["Communication, measurement, and iteration"]
    s3["AI can draft release notes, but does not understand user experience"]
  end
  classDef faded opacity:0.4
  class s2,s3 faded
```

This means communication, measurement, iteration.

<!-- diagram from video at 03:10 (second statement lit) -->
```mermaid
flowchart TD
  subgraph SH["Shipping"]
    s1["Getting the product to real users and learning from what happens"]
    s2["Communication, measurement, and iteration"]
    s3["AI can draft release notes, but does not understand user experience"]
  end
  classDef faded opacity:0.4
  class s3 faded
```

AI can draft release notes, but it can't read the room when your user hesitates before clicking.

<!-- diagram from video at 03:13 (all three lit) -->
```mermaid
flowchart TD
  subgraph SH["Shipping"]
    s1["Getting the product to real users and learning from what happens"]
    s2["Communication, measurement, and iteration"]
    s3["AI can draft release notes, but does not understand user experience"]
  end
```

Now look at the shape of that list.

<!-- diagram from video at 03:18 (the toolkit returns, everything lit, no line) -->
```mermaid
flowchart LR
  subgraph T["The builder's toolkit"]
    direction LR
    N["AI can help with all six of these capabilities, but it's much stronger at some than others"]
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
```

Implementation sits right in the middle, and that's where AI is the strongest.

<!-- diagram from video at 03:20 (Architecture and Implementation stay lit, the other tiles fade; a plain double-headed line appears above the tiles) -->
```mermaid
flowchart LR
  X1((" ")) <--> X2((" "))
  subgraph T["The builder's toolkit"]
    direction LR
    N["AI can help with all six of these capabilities, but it's much stronger at some than others"]
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded opacity:0.4
  class E,D,J,SH faded
```

<!-- diagram from video at 03:24 (the middle label appears above the line) -->
```mermaid
flowchart LR
  X1((" ")) <--> S["Where AI use is strongest"] <--> X2((" "))
  subgraph T["The builder's toolkit"]
    direction LR
    N["AI can help with all six of these capabilities, but it's much stronger at some than others"]
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded opacity:0.4
  class E,D,J,SH faded
```

Empathy, judgment, and shipping sit at the edges, and that's where AI is the weakest.

<!-- diagram from video at 03:25 (highlight flips to the edge tiles; middle tiles and middle label faded) -->
```mermaid
flowchart LR
  X1((" ")) <--> S["Where AI use is strongest"] <--> X2((" "))
  subgraph T["The builder's toolkit"]
    direction LR
    N["AI can help with all six of these capabilities, but it's much stronger at some than others"]
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded opacity:0.4
  class A,I,S faded
```

<!-- diagram from video at 03:28 (end labels appear at both ends of the line) -->
```mermaid
flowchart LR
  W1["Where AI use is weaker"] <--> S["Where AI use is strongest"] <--> W2["Where AI use is weaker"]
  subgraph T["The builder's toolkit"]
    direction LR
    N["AI can help with all six of these capabilities, but it's much stronger at some than others"]
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded opacity:0.4
  class A,I,S faded
```

That's the key insight for this course. AI is the strongest in the middle of the toolkit, and weakest at the edges.

<!-- diagram from video at 03:32 (everything lit, all three labels) -->
```mermaid
flowchart LR
  W1["Where AI use is weaker"] <--> S["Where AI use is strongest"] <--> W2["Where AI use is weaker"]
  subgraph T["The builder's toolkit"]
    direction LR
    N["AI can help with all six of these capabilities, but it's much stronger at some than others"]
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
```

The edges are where the human work lives. The edges are where the value is.

So what does good Delegation look like in practice?

<!-- diagram from video at 03:43 (slide appears, all four statements faded) -->
```mermaid
flowchart TD
  subgraph P["Delegation in practice"]
    A["Getting clear on who you're building for"]
    B["Defining what success means"]
    C["Inspecting the results skeptically"]
    D["Keeping judgment calls in your own hands"]
  end
  classDef faded opacity:0.4
  class A,B,C,D faded
```

It looks like spending real time at the beginning of a project getting clear on who you're building for, and defining what success means.

<!-- diagram from video at 03:46 (first statement lit) -->
```mermaid
flowchart TD
  subgraph P["Delegation in practice"]
    A["Getting clear on who you're building for"]
    B["Defining what success means"]
    C["Inspecting the results skeptically"]
    D["Keeping judgment calls in your own hands"]
  end
  classDef faded opacity:0.4
  class B,C,D faded
```

<!-- diagram from video at 03:48 (second statement lit) -->
```mermaid
flowchart TD
  subgraph P["Delegation in practice"]
    A["Getting clear on who you're building for"]
    B["Defining what success means"]
    C["Inspecting the results skeptically"]
    D["Keeping judgment calls in your own hands"]
  end
  classDef faded opacity:0.4
  class C,D faded
```

It looks like inspecting the results skeptically, and keeping judgment calls in your own hands.

<!-- diagram from video at 03:51 (third statement lit) -->
```mermaid
flowchart TD
  subgraph P["Delegation in practice"]
    A["Getting clear on who you're building for"]
    B["Defining what success means"]
    C["Inspecting the results skeptically"]
    D["Keeping judgment calls in your own hands"]
  end
  classDef faded opacity:0.4
  class D faded
```

<!-- diagram from video at 03:53 (all four lit) -->
```mermaid
flowchart TD
  subgraph P["Delegation in practice"]
    A["Getting clear on who you're building for"]
    B["Defining what success means"]
    C["Inspecting the results skeptically"]
    D["Keeping judgment calls in your own hands"]
  end
```

There's a temptation, once you have a tool that can write code instantly, to skip straight to building, to treat empathy and design work as overhead. Resist that feeling. The faster AI makes implementation, the more your value shifts to everything around it.

The builders who thrive in this era won't be the ones who prompt the fastest. They will be the ones who frame problems clearly, who know what good looks like before they start, and who can tell the difference between code that runs and code that matters. The work starts now.

<!-- visual at 04:32 skipped: end card "Visit anthropic.com/learn" -->

**Summary:** Before you write a single line of code, you make a dozen decisions that shape whether what you build will matter. This lesson reframes delegation: it’s not “should I use AI here?” but “I have a customer problem — how do I break it down, and what role does AI play?”

*(Interactive explorer on the course page. The widget labels below are kept as rendered on the page.)*

Explorer: a clickable six-step walkthrough of the build process, from empathy through shipping, showing how strongly AI handles each stage so learners can see that delegation should vary by stage rather than apply uniformly.

The Builder’s Toolkit

Click any capability to see where AI fits in your build process.

▼ AI is strongest here

Empathy

Design

Architecture

Implementation

Judgment

Shipping

Step 1 of 6

Empathy

AI weak

Understanding who you’re building for. AI can surface data and personas — it can’t feel the gap.

→

*(interactive: all states captured from the page)*

#### Step 2 of 6

Design

AI moderate

Translating user needs into an experience worth having. AI generates patterns quickly; you bring taste and context.

#### Step 3 of 6

Architecture

AI moderate

Structuring a system that holds up under real conditions. AI knows common patterns; your constraints are yours to specify.

#### Step 4 of 6

Implementation

AI strong

Write, debug, and iterate on code. This is where AI genuinely excels — delegate freely here.

#### Step 5 of 6

Judgment

AI weak

Deciding what’s right, good enough, and worth shipping. AI can list options; it can’t own the call.

#### Step 6 of 6

Shipping

AI moderate

Getting it in front of users and iterating. AI automates steps; responsibility is yours.

### Key takeaways

- **Delegation** means decomposing the problem first, then deciding what AI handles at each step.
- **Write acceptance tests** before code. They give you and AI a shared definition of done.
- As AI accelerates implementation, your value shifts to **framing problems** and **raising the bar** .

### Exercise

#### The Clinic Wait Time Project, Part 1

This project threads through the entire course. You'll return to it in every lesson, and by the end you'll have built something real. But in this lesson, you write zero code. That's intentional.

**The scenario:** A community health clinic needs a way for patients to check wait times before coming in. That’s all you’ve been told.

Your job this session is to do the work that comes before building. You’ll produce three deliverables.

#### Deliverable 1: A Problem Brief (one page max)

Answer these questions in plain language:

- Who are the users? Be specific. Patients, yes — but which patients? What about staff? Who else touches this?
- What do they actually need? Not “a wait time checker.” What outcome are they hoping for?
- What does a great solution feel like to use? Describe the experience, not the features.
- What are the real constraints? Think budget, technical skill at the clinic, patient access to devices, privacy requirements.

#### Deliverable 2: A Delegation Plan

Map the build to the six toolkit capabilities. For each one, decide which AI collaboration mode fits best: **Automation** (AI does it, you check), **Augmentation** (you and AI work it together), or **Agency** (AI operates with latitude inside boundaries you set). Make a simple table — six rows, one per capability.

#### Deliverable 3: Acceptance Tests

Write five to seven statements that define “done.” Each must be concrete enough that a stranger could tell you whether the finished product passes or fails.

**Good:** “A patient with a basic smartphone can find the current wait time in under 30 seconds without creating an account.”
**Bad:** “The system is easy to use.”

### Lesson reflection

- Where did you spend most of your time across the six capabilities on a past project? Where should you have spent more?
- If implementation became effectively free tomorrow, where would your value as a builder come from?
