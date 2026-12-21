# Closure & looking forward

> Source: https://academy.claude.com/courses/ai-fluency-for-builders/closure-looking-forward · 15 min

**By the end, you'll be able to:**

- Find resources to continue building your AI fluency after this course
- Share what you learned with colleagues who could benefit from the 4D Framework
- Collect your completion badge

### Looking forward

### Video: Looking forward

You've made it to the final lesson. Now let's talk about what happens next, the ways you can put AI Fluency to work when you build.

You have real work waiting for you.

<!-- diagram from video at 00:12 (all three boxes faded) -->
```mermaid
flowchart TD
  subgraph P["Putting AI Fluency to work"]
    A["A feature that users have been requesting"]
    B["A prototype you've been meaning to realize"]
    C["User feedback you haven't synthesized"]
  end
  classDef faded opacity:0.3
  class A,B,C faded
```

Maybe it's a feature that users have been requesting for three months.

<!-- diagram from video at 00:22 (first box lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph P["Putting AI Fluency to work"]
    A["A feature that users have been requesting"]
    B["A prototype you've been meaning to realize"]
    C["User feedback you haven't synthesized"]
  end
  classDef faded opacity:0.3
  class B,C faded
```

Maybe it's a prototype you've been meaning to turn into something real.

<!-- diagram from video at 00:27 (the first two boxes lit, the third still faded) -->
```mermaid
flowchart TD
  subgraph P["Putting AI Fluency to work"]
    A["A feature that users have been requesting"]
    B["A prototype you've been meaning to realize"]
    C["User feedback you haven't synthesized"]
  end
  classDef faded opacity:0.3
  class C faded
```

Or maybe it's that pile of user feedback sitting in a spreadsheet that you haven't had time to synthesize.

<!-- diagram from video at 00:29 (all three boxes lit) -->
```mermaid
flowchart TD
  subgraph P["Putting AI Fluency to work"]
    A["A feature that users have been requesting"]
    B["A prototype you've been meaning to realize"]
    C["User feedback you haven't synthesized"]
  end
```

So here's your final assignment. Pick one of those things and use what you've learned in this course to tackle it with AI support this week.

Start with Delegation.

<!-- diagram from video at 00:45 (Delegation icon beside the list; all three boxes faded) -->
```mermaid
flowchart TD
  subgraph D["Delegation"]
    A["Deciding what role AI plays at each stage of a problem"]
    B["Delegating implementation to AI is usually fine"]
    C["Delegating judgment is usually not advised"]
  end
  classDef faded opacity:0.3
  class A,B,C faded
```

Before you even open your laptop, think about what's actually in front of you. Break the problem down.

<!-- diagram from video at 00:49 (Delegation icon beside the list; first box lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph D["Delegation"]
    A["Deciding what role AI plays at each stage of a problem"]
    B["Delegating implementation to AI is usually fine"]
    C["Delegating judgment is usually not advised"]
  end
  classDef faded opacity:0.3
  class B,C faded
```

What parts of this work genuinely benefit from AI? Implementation, scaffolding, boilerplate, first drafts of specs, these are strong candidates.

<!-- diagram from video at 00:54 (Delegation icon beside the list; first two boxes lit, the third faded) -->
```mermaid
flowchart TD
  subgraph D["Delegation"]
    A["Deciding what role AI plays at each stage of a problem"]
    B["Delegating implementation to AI is usually fine"]
    C["Delegating judgment is usually not advised"]
  end
  classDef faded opacity:0.3
  class C faded
```

But what parts need you? The judgment calls, the understanding of who your user actually is, and what they might be struggling with.

<!-- diagram from video at 01:02 (Delegation icon beside the list; all three boxes lit) -->
```mermaid
flowchart TD
  subgraph D["Delegation"]
    A["Deciding what role AI plays at each stage of a problem"]
    B["Delegating implementation to AI is usually fine"]
    C["Delegating judgment is usually not advised"]
  end
```

The decision about whether the thing you built is actually the right thing. Those belong to you.

Remember the builder's toolkit.

<!-- diagram from video at 01:16 (all six tiles faded; faint line above them, no labels) -->
```mermaid
flowchart LR
  L1["(arrowhead)"] <--> L2["(arrowhead)"]
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class L1,L2,E,D,A,I,J,SH faded
```

You have six instruments. Empathy, design, architecture, implementation, judgment, and shipping.

<!-- diagram from video at 01:19 ("Empathy" lit; line not yet labelled) -->
```mermaid
flowchart LR
  L1["(arrowhead)"] <--> L2["(arrowhead)"]
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class D,A,I,J,SH faded
```

<!-- diagram from video at 01:20 ("Design" lit too; line not yet labelled) -->
```mermaid
flowchart LR
  L1["(arrowhead)"] <--> L2["(arrowhead)"]
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class A,I,J,SH faded
```

<!-- diagram from video at 01:21 ("Architecture" lit too; line not yet labelled) -->
```mermaid
flowchart LR
  L1["(arrowhead)"] <--> L2["(arrowhead)"]
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class I,J,SH faded
```

<!-- diagram from video at 01:22 ("Implementation" lit too; line not yet labelled) -->
```mermaid
flowchart LR
  L1["(arrowhead)"] <--> L2["(arrowhead)"]
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class J,SH faded
```

<!-- diagram from video at 01:23 ("Judgment" lit too; line not yet labelled) -->
```mermaid
flowchart LR
  L1["(arrowhead)"] <--> L2["(arrowhead)"]
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class SH faded
```

<!-- diagram from video at 01:24 (all six tiles lit; line not yet labelled) -->
```mermaid
flowchart LR
  L1["(arrowhead)"] <--> L2["(arrowhead)"]
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
```

AI is strongest in the middle at implementation and parts of architecture.

<!-- diagram from video at 01:25 ("Where AI use is strongest" label appears; only Architecture and Implementation lit) -->
```mermaid
flowchart LR
  L1["(arrowhead)"] <--> S["Where AI use is strongest"] <--> L2["(arrowhead)"]
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class E,D,J,SH faded
```

It's weakest at the edges.

<!-- diagram from video at 01:30 -->
```mermaid
flowchart LR
  W1["Where AI use is weaker"] <--> S["Where AI use is strongest"] <--> W2["Where AI use is weaker"]
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ SH["Shipping"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class S,A,I faded
```

It can't feel what your user feels. It can't tell whether what you shipped actually made a difference. That's your job.

Once you've made your Delegation decisions, move into Description. This includes so much more than just what to code. It includes everything from user voice to product requirement to technical spec to AI instruction to tests.

<!-- diagram from video at 01:44 -->
```mermaid
flowchart LR
  subgraph F["Four steps toward good Description"]
    direction LR
    A["User voice"] --> B["Product requirement"] --> C["Technical spec"] --> D["AI instruction"]
  end
```

So before you write a single prompt, be clear about what problem you're solving and for whom.

<!-- diagram from video at 01:51 (all three boxes faded) -->
```mermaid
flowchart TD
  subgraph B["Before writing a prompt, be clear about"]
    A["What problem you are solving and for whom"]
    B["What does done look like?"]
    C["What does a success test measure?"]
  end
  classDef faded opacity:0.3
  class A,B,C faded
```

<!-- diagram from video at 01:53 (first box lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph B["Before writing a prompt, be clear about"]
    A["What problem you are solving and for whom"]
    B["What does done look like?"]
    C["What does a success test measure?"]
  end
  classDef faded opacity:0.3
  class B,C faded
```

What does done look like?

<!-- diagram from video at 01:55 (first two boxes lit, the third faded) -->
```mermaid
flowchart TD
  subgraph B["Before writing a prompt, be clear about"]
    A["What problem you are solving and for whom"]
    B["What does done look like?"]
    C["What does a success test measure?"]
  end
  classDef faded opacity:0.3
  class C faded
```

What would a test for success actually measure?

<!-- diagram from video at 01:57 (all three boxes lit) -->
```mermaid
flowchart TD
  subgraph B["Before writing a prompt, be clear about"]
    A["What problem you are solving and for whom"]
    B["What does done look like?"]
    C["What does a success test measure?"]
  end
```

When you give AI a well-described task with clear acceptance criteria, you're treating it like a capable junior collaborator with a clear brief.

And of course, as you work, apply Discernment. Does it work? Does it work well? Is it the right thing? Is it good? Is it responsible?

<!-- diagram from video at 02:10 -->
```mermaid
flowchart TD
  subgraph F["Five lenses of Discernment"]
    A["Does it work?"]
    B["Does it work well?"]
    C["Is it the right thing?"]
    D["Is it good?"]
    E["Is it responsible?"]
  end
```

Sometimes AI builds the thing you describe, but not the thing that solves the problem. Or it builds the thing that works, but one that people don't want to use. Find that out.

Finally, practice Diligence. Prototype freely. That's how you learn. But ship selectively. Before anything goes to users, ask, "Do I understand what this does?"

<!-- diagram from video at 02:32 (all three boxes faded) -->
```mermaid
flowchart TD
  subgraph D["Diligence"]
    A["Do I understand what this does?"]
    B["Can I explain it?"]
    C["Is there a way to know if it's working?"]
  end
  classDef faded opacity:0.3
  class A,B,C faded
```

<!-- diagram from video at 02:35 (first box lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph D["Diligence"]
    A["Do I understand what this does?"]
    B["Can I explain it?"]
    C["Is there a way to know if it's working?"]
  end
  classDef faded opacity:0.3
  class B,C faded
```

Can I explain it?

<!-- diagram from video at 02:37 (first two boxes lit, the third faded) -->
```mermaid
flowchart TD
  subgraph D["Diligence"]
    A["Do I understand what this does?"]
    B["Can I explain it?"]
    C["Is there a way to know if it's working?"]
  end
  classDef faded opacity:0.3
  class C faded
```

And is there a way to know if it's working?

<!-- diagram from video at 02:39 (all three boxes lit) -->
```mermaid
flowchart TD
  subgraph D["Diligence"]
    A["Do I understand what this does?"]
    B["Can I explain it?"]
    C["Is there a way to know if it's working?"]
  end
```

And of course, be willing to veto something you built when the evidence says it isn't working. Sunk effort is one of the hardest things to walk away from. But the builder's job isn't to defend the software. It's to serve the user.

<!-- diagram from video at 02:41 (pull-quote slide) -->
```mermaid
flowchart TD
  A["Be willing to veto something that isn't working"]
  B["The builder's job isn't to defend software — it's to serve the user"]
```

The 4Ds are dynamic.

<!-- diagram from video at 02:56 (speaker inset right; all four boxes lit) -->
```mermaid
flowchart TD
  subgraph T["The 4D Framework"]
  DEL["Delegation"]
  DES["Description"]
  DIS["Discernment"]
  DIL["Diligence"]
  end
  DEL <--> DIS
  DIS <--> DIL
  DIL <--> DES
  DES <--> DEL
  DEL <--> DIL
  DES <--> DIS
```

You'll move from Delegation to Description, back to Discernment, and realize you want to delegate differently. That's your AI fluency developing through practice.

<!-- diagram from video at 03:07 (screenshot of the Anthropic Research web page beside the speaker; not mentioned in the narration) -->
*(on screen at 03:07: web page screenshot captioned "anthropic.com/research"; a video thumbnail sits left of the three article teasers and the page is cut off below the third title)*

> ANTHROPIC · Research · Economic Futures · Commitments · Learn · News · Try Claude
>
> **Research**
>
> Our research teams investigate the safety, inner workings, and societal impacts of AI models – so that artificial intelligence has a positive impact as it becomes increasingly capable.
>
> Research teams: Alignment · Economic Research · Interpretability · Societal Impacts
>
> **Interpretability**
> The mission of the Interpretability team is to discover and understand how large language models work internally, as a foundation for AI safety and positive outcomes.
>
> **Alignment**
> The Alignment team works to understand the risks of AI models and develop ways to ensure that future ones remain helpful, honest, and harmless.
>
> **Societal Impacts**
> Working closely with the Anthropic Policy and Safeguards teams, Societal Impacts is a technical research team that explores how AI is used in the real world.
>
> **Frontier Red Team**
> The Frontier Red Team analyzes the implications of frontier AI models for cybersecurity, biosecurity, and autonomous systems.
>
> Interpretability · Oct 29, 2025
> **Signs of introspection in large language models**
> Can Claude access and report on its own internal states? This research finds evidence for a limited but functional ability to introspect—a step toward understanding what's actually happening inside these models.
>
> Interpretability · Mar 27, 2025
> **Tracing the thoughts of a large language model**
> Circuit tracing lets us watch Claude think, uncovering a shared conceptual space where reasoning happens before being translated into language—suggesting the model can learn something in one language and apply it in another.
>
> Alignment · Feb 3, 2025
> **Constitutional Classifiers: Defending against universal jailbreaks**

In the resources section below, you'll find blueprints covering common builder tasks, from writing technical specs to structuring a build measure learn cycle with AI assistance. Use these as your starting points, adapt them to your needs, and then reflect on what you learned. You can also take a short quiz to earn your certificate of completion. Now that's something worth sharing with your other builders in your network to start a conversation about what this kind of fluency looks like on a team.

Congratulations on completing this course. The builders who will do the most interesting things with AI in the next few years aren't the ones who automate the most. It's the ones who know when to delegate, and when to stay in the loop. These are the ones who care enough about their users to not just ship something because it compiles. That's who you are.

<!-- visual at 03:56 skipped: end card (Anthropic logo, then "Visit anthropic.com/learn") -->

**Summary:** This closing video brings together everything you've learned across the course and challenges you to put it into practice immediately with real work that's already waiting for you.

### Key takeaways

- **AI is strongest in the middle of the toolkit.** Delegate implementation freely. Keep empathy, judgment, and shipping in your hands.
- **Robust description** means following the full chain: user voice to requirement to spec to AI instruction to tests. A failure at any link cascades downstream.
- **Prototype freely, ship selectively.** Be willing to veto something you built when the evidence says it is not working.
- **Apply discernment before shipping.** AI output often passes “Does it work?” but stumbles on “Is it the right thing?” Those gaps are where your judgment matters most.
- **The 4Ds are dynamic, not a sequence.** Moving fluidly between them as you build is what fluency looks like in practice.

### Exercise

#### Your next build

Before completing this course, choose one real task from your current work to tackle with AI support this week. Pick something concrete and already waiting — not a hypothetical.

Good candidates:

- A feature request you've been putting off
- User research or feedback that hasn't been synthesized
- A technical spec that needs to be written before work can begin
- A part of your codebase with no tests that makes you nervous to touch

Work through it using all four competencies:

- **Delegation** — Which stages are safe to delegate? Which require your judgment?
- **Description** — Write the full chain: user need → requirement → spec → AI instruction → tests.
- **Discernment** — Evaluate output through all five lenses.
- **Diligence** — Before shipping: Do I understand what this does? Is there a feedback loop? Would I stand behind it?

### Lesson reflection

- What task are you committing to this week — and which part of the 4D Framework will matter most?
- What did you believe about working with AI at the start of this course that you now see differently?
- Who on your team would benefit from the 4D Framework?
