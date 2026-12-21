# Welcome to AI Fluency for builders

> Source: https://academy.claude.com/courses/ai-fluency-for-builders/ai-fluency-for-builders · 15 min

**By the end, you'll be able to:**

- Define AI Fluency and explain how it applies to your role as a builder
- Build a reusable brief that gives AI your values, constraints, and context
- Decide if, when and where to delegate to AI in the builder process

### Introduction to AI Fluency for builders

### Video: Introduction to AI Fluency for builders



If you have ever shipped software, you already know that writing code is only a small part of the job.

<!-- diagram from video at 00:15 (slide cuts in; all four boxes faded) -->
```mermaid
flowchart TD
  subgraph S["Shipping software"]
    A["Writing code is only part of the job"]
    B["What problem is actually worth solving"]
    C["Make decisions about how it should work"]
    D["Ship it and learn from what happens"]
  end
  classDef faded opacity:0.3
  class A,B,C,D faded
```

<!-- diagram from video at 00:17 (first box lit) -->
```mermaid
flowchart TD
  subgraph S["Shipping software"]
    A["Writing code is only part of the job"]
    B["What problem is actually worth solving"]
    C["Make decisions about how it should work"]
    D["Ship it and learn from what happens"]
  end
  classDef faded opacity:0.3
  class B,C,D faded
```

You have to figure out what problem was actually worth solving.

<!-- diagram from video at 00:21 (second box lit too) -->
```mermaid
flowchart TD
  subgraph S["Shipping software"]
    A["Writing code is only part of the job"]
    B["What problem is actually worth solving"]
    C["Make decisions about how it should work"]
    D["Ship it and learn from what happens"]
  end
  classDef faded opacity:0.3
  class C,D faded
```

You have to make hundreds of small decisions about how it should work, and then you have to get it into people's hands and learn from what happened next.

<!-- diagram from video at 00:23 (third box lit too) -->
```mermaid
flowchart TD
  subgraph S["Shipping software"]
    A["Writing code is only part of the job"]
    B["What problem is actually worth solving"]
    C["Make decisions about how it should work"]
    D["Ship it and learn from what happens"]
  end
  classDef faded opacity:0.3
  class D faded
```

<!-- diagram from video at 00:27 (all four boxes lit) -->
```mermaid
flowchart TD
  subgraph S["Shipping software"]
    A["Writing code is only part of the job"]
    B["What problem is actually worth solving"]
    C["Make decisions about how it should work"]
    D["Ship it and learn from what happens"]
  end
```

That full process, from understanding a customer problem to shipping a solution that reaches them, is what we mean by being a builder.

<!-- diagram from video at 00:31 ("Being a builder" slide fades in; both tiles faded) -->
```mermaid
flowchart LR
  U["Understanding problem"] --> S["Shipping a solution"]
  classDef faded opacity:0.3
  class U,S faded
  linkStyle 0 stroke-opacity:0.3
```

<!-- diagram from video at 00:33 ("Understanding problem" tile lit blue; "Shipping a solution" still faded) -->
```mermaid
flowchart LR
  U["Understanding problem"] --> S["Shipping a solution"]
  classDef faded opacity:0.3
  classDef hl fill:#6a8fc0,color:#fff
  class S faded
  class U hl
  linkStyle 0 stroke-opacity:0.3
```

<!-- diagram from video at 00:35 (arrow and "Shipping a solution" tile shown) -->
```mermaid
flowchart LR
  U["Understanding problem"] --> S["Shipping a solution"]
  classDef hl fill:#6a8fc0,color:#fff
  class U hl
```

And AI is changing almost every part of that process right now.

Most of what gets called AI training focuses on one narrow slice, writing better prompts to get better code out of a language model. That's useful, but it's not enough to develop lasting AI Fluency.

<!-- diagram from video at 00:42 (slide cuts in; both boxes faded) -->
```mermaid
flowchart TD
  subgraph L["Developing lasting AI Fluency as a builder"]
    A["Need to know what to build in the first place"]
    B["Need to evaluate if output solved the real customer problem without creating new problems"]
  end
  classDef faded opacity:0.3
  class A,B faded
```

You need to know what to build in the first place.

<!-- diagram from video at 00:54 (first box lit) -->
```mermaid
flowchart TD
  subgraph L["Developing lasting AI Fluency as a builder"]
    A["Need to know what to build in the first place"]
    B["Need to evaluate if output solved the real customer problem without creating new problems"]
  end
  classDef faded opacity:0.3
  class B faded
```

And you need to evaluate whether the thing AI produced is actually right, not just technically functional, but solving the real problem, working with real users, and not creating unexpected new problems.

<!-- diagram from video at 00:57 (both boxes lit) -->
```mermaid
flowchart TD
  subgraph L["Developing lasting AI Fluency as a builder"]
    A["Need to know what to build in the first place"]
    B["Need to evaluate if output solved the real customer problem without creating new problems"]
  end
```

AI Fluency is the ability to work with AI systems in ways that are effective, efficient, ethical, and safe.

<!-- diagram from video at 01:08 -->
```mermaid
flowchart TD
  subgraph F["AI Fluency"]
    A["The ability to work with AI in ways that are effective, efficient, ethical, and safe"]
  end
```

AI Fluency isn't a prompt library. It's a set of interconnected competencies that empower you to make great decisions regardless of the model or feature at your disposal.

At the center of this course is the 4D Framework, developed by professors Joseph Feller and Rick Dakan in collaboration with Anthropic. It consists of four competencies: Delegation, Description, Discernment, and Diligence.

<!-- diagram from video at 01:24 -->
```mermaid
flowchart TD
  %% The 4D Framework
  DEL["Delegation"]
  DES["Description"]
  DIS["Discernment"]
  DIL["Diligence"]
  DEL <--> DIS
  DIS <--> DIL
  DIL <--> DES
  DES <--> DEL
  DEL <--> DIL
  DES <--> DIS
```

Think of them as the operating system underneath every collaboration you have with AI.

Delegation is about decomposing a problem into parts and deciding what role AI plays at each stage.

<!-- diagram from video at 01:41 (slide cuts in; all three statements faded) -->
```mermaid
flowchart TD
  subgraph DEL["Delegation"]
    a1["Deciding what role AI plays at each stage of a problem"]
    a2["Delegating implementation to AI is usually fine"]
    a3["Delegating judgment is usually not advised"]
  end
  classDef faded opacity:0.3
  class a1,a2,a3 faded
```

<!-- diagram from video at 01:44 (first statement lit) -->
```mermaid
flowchart TD
  subgraph DEL["Delegation"]
    a1["Deciding what role AI plays at each stage of a problem"]
    a2["Delegating implementation to AI is usually fine"]
    a3["Delegating judgment is usually not advised"]
  end
  classDef faded opacity:0.3
  class a2,a3 faded
```

Delegating implementation to AI is usually fine.

<!-- diagram from video at 01:48 (second statement lit too) -->
```mermaid
flowchart TD
  subgraph DEL["Delegation"]
    a1["Deciding what role AI plays at each stage of a problem"]
    a2["Delegating implementation to AI is usually fine"]
    a3["Delegating judgment is usually not advised"]
  end
  classDef faded opacity:0.3
  class a3 faded
```

Delegating judgment, the call about whether something is actually good and ready, is usually not advised.

<!-- diagram from video at 01:51 (all three statements lit) -->
```mermaid
flowchart TD
  subgraph DEL["Delegation"]
    a1["Deciding what role AI plays at each stage of a problem"]
    a2["Delegating implementation to AI is usually fine"]
    a3["Delegating judgment is usually not advised"]
  end
```

The best builders know the difference.

Description is a builder's ability to ensure that every input, from user voice to product requirements to technical specs, make it into the implementation.

<!-- diagram from video at 01:58 (slide cuts in; all three statements faded) -->
```mermaid
flowchart TD
  subgraph DES["Description"]
    b1["Ability to ensure every input makes it into the implementation"]
    b2["Understanding that missing context cascades downstream"]
    b3["Builders must own every aspect of description"]
  end
  classDef faded opacity:0.3
  class b1,b2,b3 faded
```

<!-- diagram from video at 02:00 (first statement lit) -->
```mermaid
flowchart TD
  subgraph DES["Description"]
    b1["Ability to ensure every input makes it into the implementation"]
    b2["Understanding that missing context cascades downstream"]
    b3["Builders must own every aspect of description"]
  end
  classDef faded opacity:0.3
  class b2,b3 faded
```

Most AI training hyper-focuses on ensuring code is built where the test passes. That's important, but insufficient. Any missing input or context cascades downstream.

<!-- diagram from video at 02:13 (second statement lit too) -->
```mermaid
flowchart TD
  subgraph DES["Description"]
    b1["Ability to ensure every input makes it into the implementation"]
    b2["Understanding that missing context cascades downstream"]
    b3["Builders must own every aspect of description"]
  end
  classDef faded opacity:0.3
  class b3 faded
```

A user complains that the tool doesn't work for them. You trace it back and discover the issue wasn't in the code. It was in how you understood and described the user problem. Builders must own every aspect of Description.

<!-- diagram from video at 02:24 (all three statements lit) -->
```mermaid
flowchart TD
  subgraph DES["Description"]
    b1["Ability to ensure every input makes it into the implementation"]
    b2["Understanding that missing context cascades downstream"]
    b3["Builders must own every aspect of description"]
  end
```

Discernment is how you evaluate what AI gives you.

<!-- diagram from video at 02:27 (slide cuts in; all three statements faded) -->
```mermaid
flowchart TD
  subgraph DIS["Discernment"]
    c1["How you evaluate what AI gives you"]
    c2["Understanding that AI has blind spots"]
    c3["Catching gaps in AI outputs before users do"]
  end
  classDef faded opacity:0.3
  class c1,c2,c3 faded
```

<!-- diagram from video at 02:28 (first statement lit) -->
```mermaid
flowchart TD
  subgraph DIS["Discernment"]
    c1["How you evaluate what AI gives you"]
    c2["Understanding that AI has blind spots"]
    c3["Catching gaps in AI outputs before users do"]
  end
  classDef faded opacity:0.3
  class c2,c3 faded
```

Not just does it run, but does it run well? Does it solve the right problem? Is it actually good to use and is it responsible? AI has real blind spots.

<!-- diagram from video at 02:39 (second statement lit too) -->
```mermaid
flowchart TD
  subgraph DIS["Discernment"]
    c1["How you evaluate what AI gives you"]
    c2["Understanding that AI has blind spots"]
    c3["Catching gaps in AI outputs before users do"]
  end
  classDef faded opacity:0.3
  class c3 faded
```

It can produce code that's locally correct, but breaks under load. It can generate UX that's functional, but confusing. Discernment is the skill of catching those gaps before your users do.

<!-- diagram from video at 02:48 (all three statements lit) -->
```mermaid
flowchart TD
  subgraph DIS["Discernment"]
    c1["How you evaluate what AI gives you"]
    c2["Understanding that AI has blind spots"]
    c3["Catching gaps in AI outputs before users do"]
  end
```

Diligence is full ownership of the outcome, not just the output.

<!-- diagram from video at 02:52 (slide cuts in; all three statements faded) -->
```mermaid
flowchart TD
  subgraph DIL["Diligence"]
    d1["Full ownership of the outcome, not just the output"]
    d2["Prototype freely, ship selectively"]
    d3["Being willing to scrap something you built when it isn't right"]
  end
  classDef faded opacity:0.3
  class d1,d2,d3 faded
```

<!-- diagram from video at 02:53 (first statement lit) -->
```mermaid
flowchart TD
  subgraph DIL["Diligence"]
    d1["Full ownership of the outcome, not just the output"]
    d2["Prototype freely, ship selectively"]
    d3["Being willing to scrap something you built when it isn't right"]
  end
  classDef faded opacity:0.3
  class d2,d3 faded
```

Shipping is a skill with its own technical realities that AI rarely surfaces proactively. Migrations, rate limiting, monitoring. What happens when something breaks at 2 a.m. and you're the one who built it? Prototype freely, ship selectively.

<!-- diagram from video at 03:06 (second statement lit too) -->
```mermaid
flowchart TD
  subgraph DIL["Diligence"]
    d1["Full ownership of the outcome, not just the output"]
    d2["Prototype freely, ship selectively"]
    d3["Being willing to scrap something you built when it isn't right"]
  end
  classDef faded opacity:0.3
  class d3 faded
```

And be willing to veto something you built when the evidence says it isn't right.

<!-- diagram from video at 03:09 (all three statements lit) -->
```mermaid
flowchart TD
  subgraph DIL["Diligence"]
    d1["Full ownership of the outcome, not just the output"]
    d2["Prototype freely, ship selectively"]
    d3["Being willing to scrap something you built when it isn't right"]
  end
```

Think of AI as a capable but very literal collaborator.

<!-- diagram from video at 03:13 (slide cuts in; all four boxes faded) -->
```mermaid
flowchart TD
  subgraph H["How to think about AI"]
    A["A capable but very literal collaborator"]
    B["Fast, knowledgeable, doesn't get tired"]
    C["Needs clear tasks, context, and feedback"]
    D["Needs to be managed well"]
  end
  classDef faded opacity:0.3
  class A,B,C,D faded
```

<!-- diagram from video at 03:14 (first box lit) -->
```mermaid
flowchart TD
  subgraph H["How to think about AI"]
    A["A capable but very literal collaborator"]
    B["Fast, knowledgeable, doesn't get tired"]
    C["Needs clear tasks, context, and feedback"]
    D["Needs to be managed well"]
  end
  classDef faded opacity:0.3
  class B,C,D faded
```

It's fast, it's knowledgeable, it doesn't get tired, but it needs clear tasks, real context about why you're building something, and specific feedback when it gets something wrong.

<!-- diagram from video at 03:17 (second box lit too) -->
```mermaid
flowchart TD
  subgraph H["How to think about AI"]
    A["A capable but very literal collaborator"]
    B["Fast, knowledgeable, doesn't get tired"]
    C["Needs clear tasks, context, and feedback"]
    D["Needs to be managed well"]
  end
  classDef faded opacity:0.3
  class C,D faded
```

<!-- diagram from video at 03:19 (third box lit too) -->
```mermaid
flowchart TD
  subgraph H["How to think about AI"]
    A["A capable but very literal collaborator"]
    B["Fast, knowledgeable, doesn't get tired"]
    C["Needs clear tasks, context, and feedback"]
    D["Needs to be managed well"]
  end
  classDef faded opacity:0.3
  class D faded
```

Managing that collaborator well, knowing when to step in, when to let it run, how to give it the right brief is the core skill this course develops.

<!-- diagram from video at 03:25 (all four boxes lit) -->
```mermaid
flowchart TD
  subgraph H["How to think about AI"]
    A["A capable but very literal collaborator"]
    B["Fast, knowledgeable, doesn't get tired"]
    C["Needs clear tasks, context, and feedback"]
    D["Needs to be managed well"]
  end
```

By the end of this course, you'll approach AI with confidence and intentionality.

<!-- diagram from video at 03:35 (slide cuts in; all three boxes faded) -->
```mermaid
flowchart TD
  subgraph W["What you'll learn in this course"]
    A["Approach AI with confidence and intentionality"]
    B["Move faster without losing judgment"]
    C["Own the full building process"]
  end
  classDef faded opacity:0.3
  class A,B,C faded
```

<!-- diagram from video at 03:36 (first box lit) -->
```mermaid
flowchart TD
  subgraph W["What you'll learn in this course"]
    A["Approach AI with confidence and intentionality"]
    B["Move faster without losing judgment"]
    C["Own the full building process"]
  end
  classDef faded opacity:0.3
  class B,C faded
```

You'll know how to leverage it to move faster without losing the judgment that makes what you build actually good.

<!-- diagram from video at 03:40 (second box lit too) -->
```mermaid
flowchart TD
  subgraph W["What you'll learn in this course"]
    A["Approach AI with confidence and intentionality"]
    B["Move faster without losing judgment"]
    C["Own the full building process"]
  end
  classDef faded opacity:0.3
  class C faded
```

And you'll own the full building process, not just the coding slice in the middle.

<!-- diagram from video at 03:45 (all three boxes lit) -->
```mermaid
flowchart TD
  subgraph W["What you'll learn in this course"]
    A["Approach AI with confidence and intentionality"]
    B["Move faster without losing judgment"]
    C["Own the full building process"]
  end
```

<!-- visual at 03:53 skipped: end card "Visit anthropic.com/learn" -->

**Summary:** This video introduces builders — product people, designers, and makers — to the course, explains what AI Fluency actually means in practice, and previews the 4D Framework that will anchor every lesson that follows.

Course roadmap

1. **4D Framework for AI Fluency** — Delegation, description, discernment, and diligence—the four competencies behind every productive AI collaboration.
2. **AI capabilities and limitations** — What today's AI can and can't do reliably, and why that shapes how you put it to work as a builder.
3. **Delegation & the Builder's Toolkit** — How to decompose a problem, decide what AI handles at each stage, and define done before you write a line of code.
4. **Discernment for code and UX** — Evaluating AI output against what actually matters: correctness, quality, fit, experience, and responsibility.
5. **Shipping and next steps** — Taking full ownership of what you build with AI, and where to keep building your fluency.

### Key takeaways

- **Builders own the full arc** from customer problem to shipped solution.
- **AI Fluency** means working with AI effectively, efficiently, ethically, and safely.
- The **4D Framework** (Delegation, Description, Discernment, Diligence) anchors every lesson in this course.
- **Delegating implementation** is usually safe. Delegating judgment is usually not.
- **Most AI failures** trace back to description, discernment, or diligence failures made earlier.

### Exercise

#### Build your builder brief

This exercise creates a reusable context document you'll give AI at the start of any project. Think of it as onboarding your AI collaborator — you'll reference it in exercises throughout the course.

#### Part I: Self-Reflection

Before opening any AI tool, write down your answers to these four questions:

- What are you building right now, or planning to build? Name the product, the users, and the problem it solves.
- What’s your role — and what are you personally responsible for shipping?
- Where do you already use AI? Where have you avoided it, and why?
- Complete this sentence: “If AI could handle _______, I could spend more time on _______, which is where the most important decisions get made.”

#### Part II: Build your brief with AI

Open Claude (or any AI assistant). Tell it you’re a builder and you want to create a reusable context document for future AI collaboration. Share your Part I answers and ask it to draft a brief you can paste into future sessions.

Key areas to cover: what you’re building and who it’s for, your role and what you own, your constraints (team size, stack, timelines, non-negotiables), and where you want AI involved — and where you don’t.

Review it together and add anything missing. Request a format that’s easy to copy and reuse. This is your builder brief for the course.

### Lesson reflection

- When you completed the sentence “If AI could handle ___, I could spend more time on ___” — what did that reveal about where your energy is going versus where it should be?
- In your builder brief, what constraints or values did you name that most AI interactions have been missing?
