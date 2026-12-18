# The 4D Framework

> Source: https://academy.claude.com/courses/ai-fluency-for-creative-work/the-4d-framework · 25 min

**By the end, you'll be able to:**

- Describe the four AI Fluency competencies
- Recognize the Two Nested Loops and how both loops work in action
- Understand how this course uses the loops differently: the inner loop to articulate your own practice, the outer loop to make decisions about AI's role in it

*Already taken AI Fluency: Framework and Foundations? The video will be familiar and you are welcome to skim it. The exercise is new and specific to creative practice, and we recommend doing it even if you skip the video, as the next lessons build directly on it.*

### The 4D Framework

### Video: The 4D Framework

We want you to build lasting AI Fluency. That means giving you the tools to use AI efficiently, ethically, and safely, no matter what challenges you might face. In this video, we'll walk through the 4D Framework.

<!-- diagram from video at 00:16 ("The 4D Framework" slide) -->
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

Four interconnected competencies that, when combined, transform how you work with AI.

To help you apply this framework, we'll look at two modes of interaction with AI.

<!-- diagram from video at 00:24 (both boxes lit) -->
```mermaid
flowchart TD
  subgraph M["Two modes of interaction with AI"]
    A["How to engage with AI effectively on a day-to-day basis"]
    B["Everything that happens in your workplace, community, and life, around the use of AI"]
  end
```

The first mode is likely the one you're familiar with. How to engage with AI effectively on a day-to-day basis.

<!-- diagram from video at 00:29 (second box faded) -->
```mermaid
flowchart TD
  subgraph M["Two modes of interaction with AI"]
    A["How to engage with AI effectively on a day-to-day basis"]
    B["Everything that happens in your workplace, community, and life, around the use of AI"]
  end
  classDef faded opacity:0.4
  class B faded
```

This is the inner loop of Description and Discernment.

<!-- diagram from video at 00:36 (4D pills; Description and Discernment highlighted, Delegation and Diligence faded) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,D faded
```

You describe what you want AI to help you with, and then you discern if it meets your expectations. This is a critically important skill set when learning AI, but it's not sufficient on its own.

In addition to everything that happens within your interactions with AI, there's also an outer loop of Delegation and Diligence.

<!-- diagram from video at 00:51 (4D pills; Delegation and Diligence highlighted, Description and Discernment faded) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class B,C faded
```

This is everything that happens in your workplace, community, and life around the use of AI.

<!-- diagram from video at 00:58 (first box faded, second box lit) -->
```mermaid
flowchart TD
  subgraph M["Two modes of interaction with AI"]
    A["How to engage with AI effectively on a day-to-day basis"]
    B["Everything that happens in your workplace, community, and life, around the use of AI"]
  end
  classDef faded opacity:0.4
  class A faded
```

Should you be using AI at all? And if you do, what are your ethical responsibilities to ensure you're proceeding intentionally and responsibly? We'll be doing a brief overview of all of this today. But if you'd like a deeper understanding, check out the AI Fluency Framework & Foundations course on Anthropic Academy.

<!-- diagram from video at 01:15 (screenshot of the Anthropic Academy web page) -->
*(on screen at 01:15: web page screenshot captioned "anthropic.com/learn", with the course-card sections "Featured courses", "Build with Claude", "Claude for work", "Claude for personal")*

Let's begin with a close look at the inner loop of Description and Discernment.

<!-- diagram from video at 01:23 (4D pills over the speaker shot; Description and Discernment highlighted, Delegation and Diligence faded) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,D faded
```

Again, this happens during your day-to-day interactions with AI. Description just means communicating effectively with AI systems.

<!-- diagram from video at 01:30 (4D pills over the speaker shot, Description highlighted and the other three faded; lower-third on the left) -->
```mermaid
flowchart TD
  L["Description<br/>Communicating effectively with AI systems"]
  subgraph P[" "]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  classDef faded opacity:0.4
  class A,C,D faded
```

This goes beyond writing good prompts. It starts with defining what you want, your outputs, format, audience, and style. Instead of "Write a summary of this report", try getting specific.

<!-- diagram from video at 01:40 (Claude UI, a PDF attached to the prompt box) -->
*(on screen at 01:40: Claude UI, a PDF attached above the prompt)*

> Good afternoon, Kristen

> Write a summary of the report.

"Summarize this report for a non-technical executive audience focusing on the three highest impact findings in under 300 words."

But you can also define how the AI approaches your request.

<!-- diagram from video at 01:52 (same Claude UI, new prompt) -->
*(on screen at 01:52: Claude UI)*

> Summarize this report for a non-technical, executive audience, focusing on the three highest impact findings in under 300 words.

Think of it like giving instructions to a collaborator, specifying the steps, the order of operations, or the reasoning approach you want the AI to follow. And you can shape the AI's behavior during your collaboration as well.

<!-- diagram from video at 02:04 (icon list; all three labels still faded) -->
```mermaid
flowchart TD
  subgraph S["Shape AI behavior by asking for"]
    A["Critical reviewer"]
    B["Brainstorming partner"]
    C["Fact checker"]
  end
  classDef faded opacity:0.4
  class A,B,C faded
```

Do you need a critical reviewer who pushes back on weak arguments?

<!-- diagram from video at 02:09 (same list; "Critical reviewer" lit) -->
```mermaid
flowchart TD
  subgraph S["Shape AI behavior by asking for"]
    A["Critical reviewer"]
    B["Brainstorming partner"]
    C["Fact checker"]
  end
  classDef faded opacity:0.4
  class B,C faded
```

A brainstorming partner who builds on every idea?

<!-- diagram from video at 02:13 (same list; "Brainstorming partner" lit too) -->
```mermaid
flowchart TD
  subgraph S["Shape AI behavior by asking for"]
    A["Critical reviewer"]
    B["Brainstorming partner"]
    C["Fact checker"]
  end
  classDef faded opacity:0.4
  class C faded
```

A fact checker who flags uncertainty?

<!-- diagram from video at 02:16 (same list; all three lit) -->
```mermaid
flowchart TD
  subgraph S["Shape AI behavior by asking for"]
    A["Critical reviewer"]
    B["Brainstorming partner"]
    C["Fact checker"]
  end
```

You can ask for all of it.

In our research, we found that Description skills are the ones people pick up most naturally.

<!-- diagram from video at 02:19 (bar chart, all bars in their legend colours) -->
*(on screen at 02:19: "Behavioral indicator prevalence" bar chart)*

| Behavior | Value | Competency |
|---|---|---|
| Iterates and refines | 85.7% | Description |
| Clarifies goal before asking for help | 51.1% | Delegation |
| Provides examples of what good looks like | 41.1% | Description |
| Specifies format and structure needed | 30% | Description |
| Sets interaction mode | 30% | Description |
| Communicates tone and style preferences | 22.7% | Description |
| Identifies when AI might be missing context | 20.3% | Discernment |
| Defines audience for the output | 17.6% | Description |
| Questions when AI reasoning doesn't hold up | 15.8% | Discernment |
| Consults AI on approach before execution | 10.1% | Delegation |
| Checks facts and claims that matter | 8.7% | Discernment |

<!-- diagram from video at 02:22 (same bar chart; only the green Description bars stay coloured, the others are greyed out) -->
```mermaid
flowchart TD
  subgraph C["Behavioral indicator prevalence"]
    a["Iterates and refines 85.7%"]
    g["Clarifies goal before asking for help 51.1%"]
    b["Provides examples of what good looks like 41.1%"]
    c["Specifies format and structure needed 30%"]
    d["Sets interaction mode 30%"]
    e["Communicates tone and style preferences 22.7%"]
    i["Identifies when AI might be missing context 20.3%"]
    f["Defines audience for the output 17.6%"]
    j["Questions when AI reasoning doesn't hold up 15.8%"]
    h["Consults AI on approach before execution 10.1%"]
    k["Checks facts and claims that matter 8.7%"]
  end
  classDef description fill:#2e8b6a,color:#fff
  classDef faded opacity:0.3
  class a,b,c,d,e,f description
  class g,h,i,j,k faded
```

Things like specifying what you want, giving examples, and refining your requests. Most people are already doing some version of these, and that's a great starting point. As you iterate and collaborate with AI, it's likely you'll get more comfortable and effective at Description.

<!-- diagram from video at 02:35 (4D pills over the speaker shot; Description alone lit, the other three faded; no lower-third) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,C,D faded
```

Discernment, the companion to Description, asks you to thoughtfully and critically evaluate your AI collaborator.

<!-- diagram from video at 02:41 (4D pills over the speaker shot, Discernment highlighted and the other three faded; lower-third on the left) -->
```mermaid
flowchart TD
  L["Discernment<br/>Thoughtfully and critically evaluating your AI collaborator"]
  subgraph P[" "]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  classDef faded opacity:0.4
  class A,B,D faded
```

Start with the output itself. Are these statistics accurate?

<!-- diagram from video at 02:50 ("Evaluating your AI collaborator" list; first box lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph E["Evaluating your AI collaborator"]
    A["Is it accurate?"]
    B["Does the language resonate?"]
    C["How did AI get there?"]
  end
  classDef faded opacity:0.4
  class B,C faded
```

Does this language reflect how your audience actually talks about this topic?

<!-- diagram from video at 02:52 (same list; the second box is lit too) -->
```mermaid
flowchart TD
  subgraph E["Evaluating your AI collaborator"]
    A["Is it accurate?"]
    B["Does the language resonate?"]
    C["How did AI get there?"]
  end
  classDef faded opacity:0.4
  class C faded
```

Then look at how AI got there.

<!-- diagram from video at 02:56 (same list; all three boxes lit) -->
```mermaid
flowchart TD
  subgraph E["Evaluating your AI collaborator"]
    A["Is it accurate?"]
    B["Does the language resonate?"]
    C["How did AI get there?"]
  end
```

Did it consider all relevant factors? Importantly, Discernment doesn't just mean accepting or rejecting AI outputs, it involves iteration to get where you want to go.

And while most people describe what they want fairly naturally, Discernment is much rarer. In our research, skills like questioning AI's reasoning, checking facts, and identifying missing context were among the least common behaviors we observed.

<!-- diagram from video at 03:14 (the same bar chart with all bars in their legend colours) -->
*(on screen at 03:14: "Behavioral indicator prevalence" bar chart)*

| Behavior | Value | Competency |
|---|---|---|
| Iterates and refines | 85.7% | Description |
| Clarifies goal before asking for help | 51.1% | Delegation |
| Provides examples of what good looks like | 41.1% | Description |
| Specifies format and structure needed | 30% | Description |
| Sets interaction mode | 30% | Description |
| Communicates tone and style preferences | 22.7% | Description |
| Identifies when AI might be missing context | 20.3% | Discernment |
| Defines audience for the output | 17.6% | Description |
| Questions when AI reasoning doesn't hold up | 15.8% | Discernment |
| Consults AI on approach before execution | 10.1% | Delegation |
| Checks facts and claims that matter | 8.7% | Discernment |

<!-- diagram from video at 03:16 (same bar chart; only the pink Discernment bars and their labels stay coloured, the others are greyed out) -->
```mermaid
flowchart TD
  subgraph C["Behavioral indicator prevalence"]
    a["Iterates and refines 85.7%"]
    g["Clarifies goal before asking for help 51.1%"]
    b["Provides examples of what good looks like 41.1%"]
    c["Specifies format and structure needed 30%"]
    d["Sets interaction mode 30%"]
    e["Communicates tone and style preferences 22.7%"]
    i["Identifies when AI might be missing context 20.3%"]
    f["Defines audience for the output 17.6%"]
    j["Questions when AI reasoning doesn't hold up 15.8%"]
    h["Consults AI on approach before execution 10.1%"]
    k["Checks facts and claims that matter 8.7%"]
  end
  classDef discernment fill:#e39ab5,color:#000
  classDef faded opacity:0.3
  class i,j,k discernment
  class a,b,c,d,e,f,g,h faded
```

And that's where there's room to grow. It can be an easy step to miss, but it's critically important. It's what drives true AI collaboration.

That's why Description and Discernment work together in a loop.

<!-- diagram from video at 03:32 (4D pills; Description and Discernment highlighted, Delegation and Diligence faded) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,D faded
```

You describe what you need, evaluate what you get, and then refine your Description based on that evaluation.

<!-- diagram from video at 03:37 (4D pills; Description alone lit) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,C,D faded
```

<!-- diagram from video at 03:38 (4D pills; Discernment alone lit) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,B,D faded
```

<!-- diagram from video at 03:40 (4D pills; Description and Discernment lit again) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,D faded
```

It's like working with a human teammate. You build a shared understanding through conversation.

Using AI well in day-to-day interactions is only one piece of the puzzle. It's critical to understand all the ethical and social implications of AI use in your context. This is where the Delegation-Diligence loop comes in.

<!-- diagram from video at 03:57 (4D pills over the speaker shot; Delegation and Diligence highlighted, Description and Discernment faded) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class B,C faded
```

Delegation is deciding what work should be done by humans, what work should be done by AI, and how to distribute tasks between them.

<!-- diagram from video at 04:01 (4D pills over the speaker shot, Delegation highlighted and the other three faded; lower-third on the left) -->
```mermaid
flowchart TD
  L["Delegation<br/>Distributing work between humans and AI"]
  subgraph P[" "]
    A["Delegation"]
    B["Description"]
    C["Discernment"]
    D["Diligence"]
  end
  classDef faded opacity:0.4
  class B,C,D faded
```

Good Delegation starts with understanding the work itself. Before drafting an email, ask yourself, "Is this a routine status update where AI can handle a first draft?"

<!-- diagram from video at 04:12 ("Delegation questions" list; all three boxes still faded) -->
```mermaid
flowchart TD
  subgraph Q["Delegation questions"]
    A["Is the task routine?"]
    B["Is human nuance required?"]
    C["Is confidential data involved?"]
  end
  classDef faded opacity:0.4
  class A,B,C faded
```

<!-- diagram from video at 04:14 (same list; first box lit) -->
```mermaid
flowchart TD
  subgraph Q["Delegation questions"]
    A["Is the task routine?"]
    B["Is human nuance required?"]
    C["Is confidential data involved?"]
  end
  classDef faded opacity:0.4
  class B,C faded
```

Or is this a sensitive negotiation where tone and nuance need to come directly from you?

<!-- diagram from video at 04:18 (same list; the second box is lit too) -->
```mermaid
flowchart TD
  subgraph Q["Delegation questions"]
    A["Is the task routine?"]
    B["Is human nuance required?"]
    C["Is confidential data involved?"]
  end
  classDef faded opacity:0.4
  class C faded
```

You need to understand your tools as well. If you're working with confidential data, for example, you'd want to consider the privacy and security features of the AI system you're using.

<!-- diagram from video at 04:25 (same list; all three boxes lit) -->
```mermaid
flowchart TD
  subgraph Q["Delegation questions"]
    A["Is the task routine?"]
    B["Is human nuance required?"]
    C["Is confidential data involved?"]
  end
```

When you understand both the work and the tools, you can thoughtfully split tasks to leverage the strengths of each.

<!-- diagram from video at 04:39 (4D pills over the speaker shot, Delegation highlighted and the other three faded; no lower-third) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class B,C,D faded
```

We pair Delegation with Diligence, taking responsibility for how you use AI.

<!-- diagram from video at 04:46 (4D pills; Diligence highlighted, the other three faded; lower-third "Diligence / Taking responsibility for how you use AI") -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,B,C faded
```

*(on screen at 04:46, lower-third)* "Diligence" / "Taking responsibility for how you use AI"

That means being thoughtful about which AI systems you use and how you interact with them. Maybe you use AI to draft a project proposal, but you're intentional about which sections it works on and which require your own expertise.

<!-- diagram from video at 04:51, 04:54 ("Diligence practices" list; first box lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph P["Diligence practices"]
    A["Be intentional about AI assistance"]
    B["Be honest about AI's role in your work"]
    C["Verify accuracy of AI outputs"]
  end
  classDef faded opacity:0.4
  class B,C faded
```

It means being honest about AI's role in your work with the people who need to know. Your colleagues and stakeholders deserve to understand when and how AI has been involved.

<!-- diagram from video at 05:00 (same list; the second box is lit too) -->
```mermaid
flowchart TD
  subgraph P["Diligence practices"]
    A["Be intentional about AI assistance"]
    B["Be honest about AI's role in your work"]
    C["Verify accuracy of AI outputs"]
  end
  classDef faded opacity:0.4
  class C faded
```

And it means taking responsibility for verifying and vouching for the outputs you use or share. You check every claim, confirm accuracy, and make sure any final deliverable generally represents your goals and standards. You're always accountable for the final result.

<!-- diagram from video at 05:12 (same list; all three boxes lit) -->
```mermaid
flowchart TD
  subgraph P["Diligence practices"]
    A["Be intentional about AI assistance"]
    B["Be honest about AI's role in your work"]
    C["Verify accuracy of AI outputs"]
  end
```

Delegation and Diligence work together as a loop.

<!-- diagram from video at 05:25 (4D pills; Delegation and Diligence highlighted, Description and Discernment faded) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class B,C faded
```

The thoughtful choices you make about what to delegate to AI must be matched by ongoing responsibility for how you use it. And your Diligent practices inform smarter Delegation decisions over time.

<!-- diagram from video at 05:30 (4D pills; Delegation alone lit) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class B,C,D faded
```

<!-- diagram from video at 05:35 (4D pills; Diligence alone lit) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,B,C faded
```

<!-- diagram from video at 05:40 (4D pills; Delegation and Diligence lit again) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class B,C faded
```

The 4Ds come alive when you use them together.

<!-- diagram from video at 05:43 (4D pills; all four faded) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,B,C,D faded
```

Writing a strategic plan? Use Delegation to decide what AI handles versus what you bring yourself.

<!-- diagram from video at 05:49 (4D pills; Delegation lit) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class B,C,D faded
```

Use strong Description to guide the AI's work.

<!-- diagram from video at 05:52 (4D pills; Delegation and Description lit) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class C,D faded
```

Apply Discernment to evaluate the results.

<!-- diagram from video at 05:55 (4D pills; Delegation, Description and Discernment lit, Diligence faded) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class D faded
```

And practice Diligence throughout by choosing appropriate tools, being transparent about AI's role, and taking responsibility for accuracy.

<!-- diagram from video at 05:58 (4D pills; all four lit) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
```

This framework is about making you more effective at the work that matters. Work that requires human judgment, creativity, and deep understanding of your context.

<!-- diagram from video at 06:04 -->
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

Throughout this course, you'll apply these competencies to real challenges. Drafting communications, analyzing complex information, automating routine tasks, and building sustainable AI workflows.

<!-- diagram from video at 06:12 -->
```mermaid
flowchart TD
  A["Drafting communications"]
  B["Analyzing complex information"]
  C["Automating routine tasks"]
  D["Building sustainable AI workflows"]
```

The skills you take away will serve you as AI continues to evolve.

You can learn more about AI Fluency in Anthropic Academy, and we'll continue to share our research on this topic on Anthropic's blog.

<!-- diagram from video at 06:29 (screenshot of the Anthropic Research web page) -->
*(on screen at 06:29: web page screenshot captioned "anthropic.com/research")*
<!-- visual at 06:40 skipped: end card "Visit anthropic.com/learn" -->

**Summary:** This video introduces the AI Fluency Framework: the ability to interact with AI systems in ways that are effective, efficient, ethical, and safe. The framework breaks fluency into four interconnected competencies: Delegation, Description, Discernment, and Diligence. It examines each competency and demonstrates how they form the Two Nested Loops.

### Key takeaways

- AI Fluency is interacting with AI systems in ways that are effective, efficient, ethical, and safe.
- The 4D Framework is four interlocking competencies: Delegation, Description, Discernment, and Diligence.
- The competencies form Two Nested Loops: Description and Discernment run inside the work; Delegation and Diligence run around it.

### Exercises

#### Part I: The Loops in Motion

Watch the Two Nested Loops play out in a real creative project. Step through six moments with Maya as she develops a mini-comic, name the competency each one shows and then see how the inner and outer loops nest. Finish by finding the same loops in a collaboration of your own.

Exercise: Step through six moments of a sample creative AI collaboration, choosing from a short set of competencies for each one, then reveal how they map onto the Two Nested Loops model.

Your map: 0 of 6 placed

Before you start

Quick reminders. The **inner loop** is *Description ↔ Discernment* : describing the behaviors and outputs you want and evaluating what comes back. The **outer loop** is *Delegation ↔ Diligence* : defining goals, deciding how work should be distributed and owning the result. Fluent AI use involves constant engagements at both levels of decision making.

Start →

*(interactive: all states captured from the page)*

#### Move 1 of 6

Maya decides AI can help her explore page-layout options at the thumbnail stage, but that all final line art stays hand-drawn.

Which competency is this?

- Inner Loop (Description)
- Outer Loop (Delegation)

#### Move 1 of 6 — feedback: Inner Loop (Description)

This is the Outer Loop: Delegation. Deciding what to hand off, and what stays hers, is where the outer loop begins. It isn't describing a request yet (that comes next).

#### Move 1 of 6 — feedback: Outer Loop (Delegation)

Right. Outer Loop, Delegation. Deciding what to hand off and what stays hers opens the outer loop.

#### Move 2 of 6

She asks for five thumbnail layouts: “panel-heavy, quiet pacing, no splash pages.”

Which competency is this?

- Inner Loop (Description)
- Outer Loop (Delegation)

#### Move 2 of 6 — feedback: Inner Loop (Description)

Right. Inner Loop, Description. Turning her vision into specific terms the model can act on.

#### Move 2 of 6 — feedback: Outer Loop (Delegation)

This is the Inner Loop: Description, turning her vision into specific terms the model can act on. The handoff decision (Delegation) already happened in Move 1.

#### Move 3 of 6

She reads the outputs and rejects three for defaulting to action-comic pacing that doesn't fit her book, keeping only the ones that match her slice-of-life rhythm.

Which competency is this?

- Inner Loop (Discernment)
- Outer Loop (Diligence)

#### Move 3 of 6 — feedback: Inner Loop (Discernment)

Right. Inner Loop, Discernment. Judging what came back against her own standards. (Her next, sharper prompt would swing back to Description, and that's the loop cycling.)

#### Move 3 of 6 — feedback: Outer Loop (Diligence)

This is the Inner Loop: Discernment, judging the model's output against her standards. Diligence is about owning the final product, which comes later.

#### Move 4 of 6

She notices the tool keeps steering her toward a nine-panel grid, and stops to ask whether that structure is her idea or the tool's framing.

Which competencies are at work here? Select all that apply.

- Inner Loop (Description)
- Inner Loop (Discernment)
- Outer Loop (Delegation)

[Check]

#### Move 4 of 6 — feedback: Inner Loop (Discernment) + Outer Loop (Delegation)

Right — both, and not Description. Judging whether the grid actually fits her book is inner-loop Discernment; in the same beat it reopens an outer-loop Delegation question, whether this decision should be the tool's at all. One moment can engage both loops, and that interdependence is the point.

#### Move 4 of 6 — feedback: any other selection

Look again. She isn't writing a prompt here, so this isn't Description. She's judging the tool's influence on the output (inner-loop Discernment) and, in the same moment, reopening the outer-loop Delegation decision about what to hand off. Select both of those.

#### Move 5 of 6

She drafts a short process note for her newsletter describing exactly where AI was involved.

Which competency is this?

- Inner Loop (Description)
- Outer Loop (Diligence)

#### Move 5 of 6 — feedback: Inner Loop (Description)

This is the Outer Loop: Diligence. She's not describing a request to the model here. She's disclosing AI's role, which is how she takes responsibility for the finished work.

#### Move 5 of 6 — feedback: Outer Loop (Diligence)

Right. Outer Loop, Diligence. Being transparent about where AI was involved is part of owning the result.

#### Move 6 of 6

Before sending files to the printer, she checks the finished pages against her standards one last time and signs off.

Which competency is this?

- Inner Loop (Discernment)
- Outer Loop (Diligence)

#### Move 6 of 6 — feedback: Inner Loop (Discernment)

Close, but this is the Outer Loop: Diligence, not Discernment. Discernment judges the model's output mid-process; this is the final sign-off where she takes responsibility for the whole finished piece.

#### Move 6 of 6 — feedback: Outer Loop (Diligence)

Right. Outer Loop, Diligence. The final check and sign-off closes the loop she opened in Move 1.

#### See your map (Your map: 6 of 6 placed)

Maya's project, mapped

Outer loop: runs around the whole project

- **Delegation** — Sets the boundary: AI for thumbnails, final art stays hers.
- **Description** — Asks for five specific layouts.
- **Discernment** — Rejects the layouts that don't fit her rhythm, keeps the ones that do.
- **Both loops** — “Is the nine-panel grid my idea or the tool's?” — inner-loop judgment reopening an outer-loop decision.
- **Diligence** — Discloses where AI was used.
- **Diligence** — Checks against her standards and signs off.

Notice the shape: the outer loop **brackets** the project (Delegation opens it, Diligence closes it), while the inner loop sits **nested inside** the work. The two hand off to each other constantly, and some moments sit in both at once.

The two loops are interdependent, not separate. Some moments engage both at once — like Maya asking whether the grid is her idea or the tool's. Fluent AI use means moving constantly between them.

[← Back] [Start over]

#### Part II: Now find your own loops

This is the part you do. Think of a collaboration of your own: with an AI system, with a human (an editor, printer, contractor, co-writer), or one of each.

1. Where do you run the inner loop: describing what you want, evaluating what comes back, refining? Where does that loop break down?
2. Where does the outer loop operate: the decisions about what gets handed over and what stays yours, and the responsibilities you carry when the work goes into the world?
3. How do the two loops interact in your practice?
4. If you compared a human collaboration with an AI one, what did the human collaborator do that you had to do yourself?

### Lesson reflection

- In your own collaboration, which loop runs more deliberately, and which mostly runs on instinct?
