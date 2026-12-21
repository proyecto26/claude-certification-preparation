# Description & building great things

> Source: https://academy.claude.com/courses/ai-fluency-for-builders/description-building-great-things · 15 min

**By the end, you'll be able to:**

- Translate a user need to precise AI instruction using the Description Chain
- Spot when a description failure cascades and trace it back to the link that broke
- Express intent through tests that tell AI exactly what success looks like

### Describing what users need

### Video: Describing what users need

So in the last module, you spent real time understanding the problem before touching any tools. You wrote the problem brief. You wrote acceptance tests. You decided what you keep, and then what you delegate to AI. But now, you have to turn all of that into something, something that AI can actually act on.

Most AI training treats 'Description' as prompt engineering.

<!-- diagram from video at 00:22 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph H["How we approach Description"]
    A["Consider all aspects of solving a clearly defined problem"]
    B["Understanding Description as a high-level competency"]
    C["Guidelines to outlast changes from model to model"]
  end
  classDef faded opacity:0.3
  class A,B,C faded
```

We're going to approach this task differently by considering all the aspects of Description that will help you solve the problem you've clearly defined.

<!-- diagram from video at 00:27 (first statement lit) -->
```mermaid
flowchart TD
  subgraph H["How we approach Description"]
    A["Consider all aspects of solving a clearly defined problem"]
    B["Understanding Description as a high-level competency"]
    C["Guidelines to outlast changes from model to model"]
  end
  classDef faded opacity:0.3
  class B,C faded
```

Description is a high-level competency that will remain relevant, outlasting tips and tricks that may change from model to model.

<!-- diagram from video at 00:33 (second statement lit) -->
```mermaid
flowchart TD
  subgraph H["How we approach Description"]
    A["Consider all aspects of solving a clearly defined problem"]
    B["Understanding Description as a high-level competency"]
    C["Guidelines to outlast changes from model to model"]
  end
  classDef faded opacity:0.3
  class C faded
```

<!-- diagram from video at 00:36 (all three lit) -->
```mermaid
flowchart TD
  subgraph H["How we approach Description"]
    A["Consider all aspects of solving a clearly defined problem"]
    B["Understanding Description as a high-level competency"]
    C["Guidelines to outlast changes from model to model"]
  end
```

<!-- visual at 00:40 skipped: section title card "The four steps toward good Description" -->

Recall the six capabilities in the builder's toolkit.

<!-- diagram from video at 00:43 (all six tiles lit) -->
```mermaid
flowchart LR
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"] ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ S["Shipping"]
  end
```

Before implementation, we have to define the user need.

<!-- diagram from video at 00:46 (a bracket labelled "Defining the user need" spans the first three tiles; the last three fade) -->
```mermaid
flowchart LR
  subgraph T["The builder's toolkit<br/>AI can help with all six of these capabilities, but it's much stronger at some than others"]
    direction LR
    subgraph U["Defining the user need"]
      direction LR
      E["Empathy"] ~~~ D["Design"] ~~~ A["Architecture"]
    end
    A ~~~ I["Implementation"] ~~~ J["Judgment"] ~~~ S["Shipping"]
  end
  classDef faded opacity:0.3
  class I,J,S faded
```

Here's the full picture. Four steps directly tied to the capabilities in your toolkit, with the builder as the translator and the heart of each step.

<!-- diagram from video at 00:51 -->
```mermaid
flowchart LR
  subgraph F["Four steps toward good Description"]
    direction LR
    A["User voice"] --> B["Product requirement"] --> C["Technical spec"] --> D["AI instruction"]
  end
```

Let's use the project you're already working on.

The first step is user voice.

<!-- diagram from video at 00:59 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph UV["User voice"]
    u1["What a real person actually says"]
    u2["Notice tone, emotion, and context not said out loud"]
    u3["Use empathy to connect and define the real user need"]
    u4["User voice is raw and not yet buildable"]
  end
  classDef faded opacity:0.3
  class u1,u2,u3,u4 faded
```

This is what a real person actually says.

<!-- diagram from video at 01:02 (first statement lit) -->
```mermaid
flowchart TD
  subgraph UV["User voice"]
    u1["What a real person actually says"]
    u2["Notice tone, emotion, and context not said out loud"]
    u3["Use empathy to connect and define the real user need"]
    u4["User voice is raw and not yet buildable"]
  end
  classDef faded opacity:0.3
  class u2,u3,u4 faded
```

For example, "I want to see wait times before I go to the clinic." Notice the tone, the emotion.

<!-- diagram from video at 01:08 (second statement lit) -->
```mermaid
flowchart TD
  subgraph UV["User voice"]
    u1["What a real person actually says"]
    u2["Notice tone, emotion, and context not said out loud"]
    u3["Use empathy to connect and define the real user need"]
    u4["User voice is raw and not yet buildable"]
  end
  classDef faded opacity:0.3
  class u3,u4 faded
```

It carries context the speaker didn't say out loud. That it's been two hours already. They have a kid in the car, and they're deciding between this clinic and urgent care across town. Use your own empathy to connect and observe with what goes unsaid by the user.

<!-- diagram from video at 01:19 (third statement lit) -->
```mermaid
flowchart TD
  subgraph UV["User voice"]
    u1["What a real person actually says"]
    u2["Notice tone, emotion, and context not said out loud"]
    u3["Use empathy to connect and define the real user need"]
    u4["User voice is raw and not yet buildable"]
  end
  classDef faded opacity:0.3
  class u4 faded
```

User voice is just raw material. It's true, and it's not yet buildable.

<!-- diagram from video at 01:24 (all lit) -->
```mermaid
flowchart TD
  subgraph UV["User voice"]
    u1["What a real person actually says"]
    u2["Notice tone, emotion, and context not said out loud"]
    u3["Use empathy to connect and define the real user need"]
    u4["User voice is raw and not yet buildable"]
  end
```

So the second part is product requirement.

<!-- diagram from video at 01:29 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph PR["Product requirement"]
    p1["Take raw user need and scope into measurable requirements"]
    p2["Make decisions based on judgment and what you learn in your empathy work"]
    p3["Ensure clear concrete product criteria to guide AI's work"]
  end
  classDef faded opacity:0.3
  class p1,p2,p3 faded
```

This is where you take that raw user need, and you scope it into something measurable.

<!-- diagram from video at 01:31 (first statement lit) -->
```mermaid
flowchart TD
  subgraph PR["Product requirement"]
    p1["Take raw user need and scope into measurable requirements"]
    p2["Make decisions based on judgment and what you learn in your empathy work"]
    p3["Ensure clear concrete product criteria to guide AI's work"]
  end
  classDef faded opacity:0.3
  class p2,p3 faded
```

Patients, for example, can view estimated wait times via a mobile-friendly webpage, perhaps updated every five minutes. You see what you did there? You've made decisions.

<!-- diagram from video at 01:42 (second statement lit) -->
```mermaid
flowchart TD
  subgraph PR["Product requirement"]
    p1["Take raw user need and scope into measurable requirements"]
    p2["Make decisions based on judgment and what you learn in your empathy work"]
    p3["Ensure clear concrete product criteria to guide AI's work"]
  end
  classDef faded opacity:0.3
  class p3 faded
```

Mobile-friendly, not an app. Estimated, not exact. Every five minutes, not real time. Each is a key judgment call that you made based on what you learned in your own empathy work. Ensuring that there are very clear, concrete criteria helps the AI do its job better when it gets to the implementation step.

<!-- diagram from video at 01:56 (all lit) -->
```mermaid
flowchart TD
  subgraph PR["Product requirement"]
    p1["Take raw user need and scope into measurable requirements"]
    p2["Make decisions based on judgment and what you learn in your empathy work"]
    p3["Ensure clear concrete product criteria to guide AI's work"]
  end
```

The third piece is the technical spec.

<!-- diagram from video at 02:03 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph TS["Technical spec"]
    t1["Clear instructions on what and how to build"]
    t2["The more specific the better"]
    t3["Assumptions like which stack to use and how to handle errors need to be called out for AI"]
  end
  classDef faded opacity:0.3
  class t1,t2,t3 faded
```

Now you're getting into the real building.

<!-- diagram from video at 02:06 (first statement lit) -->
```mermaid
flowchart TD
  subgraph TS["Technical spec"]
    t1["Clear instructions on what and how to build"]
    t2["The more specific the better"]
    t3["Assumptions like which stack to use and how to handle errors need to be called out for AI"]
  end
  classDef faded opacity:0.3
  class t2,t3 faded
```

A web app, for example, that pulls a clinic API for wait data and displays it with a responsive UI, refreshing on a five minute interval. That is implementable.

<!-- diagram from video at 02:15 (second statement lit) -->
```mermaid
flowchart TD
  subgraph TS["Technical spec"]
    t1["Clear instructions on what and how to build"]
    t2["The more specific the better"]
    t3["Assumptions like which stack to use and how to handle errors need to be called out for AI"]
  end
  classDef faded opacity:0.3
  class t3 faded
```

An engineer could actually read that and start building. So could an AI. But notice it still leaves room. Which stack?

<!-- diagram from video at 02:22 (all lit) -->
```mermaid
flowchart TD
  subgraph TS["Technical spec"]
    t1["Clear instructions on what and how to build"]
    t2["The more specific the better"]
    t3["Assumptions like which stack to use and how to handle errors need to be called out for AI"]
  end
```

How errors get handled? What happens when the API goes down?

The fourth step is AI instruction.

<!-- diagram from video at 02:27 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph AI["AI instruction"]
    a1["Specific, contextualized instructions"]
    a2["Clearly defined edge cases"]
    a3["Define all assumptions such as which stack to use"]
    a4["Tests and success checkpoints that must be passed"]
  end
  classDef faded opacity:0.3
  class a1,a2,a3,a4 faded
```

Specific, contextualized with constraints, and edge cases clearly defined.

<!-- diagram from video at 02:29 (first statement lit) -->
```mermaid
flowchart TD
  subgraph AI["AI instruction"]
    a1["Specific, contextualized instructions"]
    a2["Clearly defined edge cases"]
    a3["Define all assumptions such as which stack to use"]
    a4["Tests and success checkpoints that must be passed"]
  end
  classDef faded opacity:0.3
  class a2,a3,a4 faded
```

<!-- diagram from video at 02:32 (second statement lit) -->
```mermaid
flowchart TD
  subgraph AI["AI instruction"]
    a1["Specific, contextualized instructions"]
    a2["Clearly defined edge cases"]
    a3["Define all assumptions such as which stack to use"]
    a4["Tests and success checkpoints that must be passed"]
  end
  classDef faded opacity:0.3
  class a3,a4 faded
```

The stack you're using and the shape of the data.

<!-- diagram from video at 02:34 (third statement lit) -->
```mermaid
flowchart TD
  subgraph AI["AI instruction"]
    a1["Specific, contextualized instructions"]
    a2["Clearly defined edge cases"]
    a3["Define all assumptions such as which stack to use"]
    a4["Tests and success checkpoints that must be passed"]
  end
  classDef faded opacity:0.3
  class a4 faded
```

What to do when there's no data. The test that it has to pass.

<!-- diagram from video at 02:38 (all lit) -->
```mermaid
flowchart TD
  subgraph AI["AI instruction"]
    a1["Specific, contextualized instructions"]
    a2["Clearly defined edge cases"]
    a3["Define all assumptions such as which stack to use"]
    a4["Tests and success checkpoints that must be passed"]
  end
```

It's critical that you give the AI specific things it can verify. This helps it work more effectively, and for longer.

So here's why this matters. Builders who think about carefully describing all aspects of the problem get the best results with AI. The more thoughtful the Description, the better the output.

<!-- on-screen at 02:54 -->
*(on screen at 02:54, pull quote over the speaker shot)*

> The more thoughtful the description, the better the output

AI can't hear what the user didn't say. AI can't decide that estimated is the right requirement, because exact times would make the clinic staff anxious about being held to them. It can't know that responsiveness matters because patients are checking wait times while they're en route. You know those things. Your job is to carry them intact as you describe what you need to the AI.

Sometimes the translation breaks, and when it does, you get a specific type of failure.

<!-- diagram from video at 03:20 (slide appears, statements faded) -->
```mermaid
flowchart TD
  subgraph W["When user need is not translated well"]
    A["Code works, but the product doesn't"]
    B["Tests that pass but don't solve the real problem"]
    C["Description failure that lives upstream of the prompt"]
  end
  classDef faded opacity:0.3
  class A,B,C faded
```

Code that works, but the product doesn't.

<!-- diagram from video at 03:25 (first statement lit) -->
```mermaid
flowchart TD
  subgraph W["When user need is not translated well"]
    A["Code works, but the product doesn't"]
    B["Tests that pass but don't solve the real problem"]
    C["Description failure that lives upstream of the prompt"]
  end
  classDef faded opacity:0.3
  class B,C faded
```

The test might pass, but the user is still frustrated.

<!-- diagram from video at 03:28 (second statement lit) -->
```mermaid
flowchart TD
  subgraph W["When user need is not translated well"]
    A["Code works, but the product doesn't"]
    B["Tests that pass but don't solve the real problem"]
    C["Description failure that lives upstream of the prompt"]
  end
  classDef faded opacity:0.3
  class C faded
```

That's not a bug, that's a Description failure, and it usually lives upstream of the prompt.

<!-- diagram from video at 03:31 (all three lit) -->
```mermaid
flowchart TD
  subgraph W["When user need is not translated well"]
    A["Code works, but the product doesn't"]
    B["Tests that pass but don't solve the real problem"]
    C["Description failure that lives upstream of the prompt"]
  end
```

So a big part of your job as a builder is actually forensic. When the thing you built misses the mark, you trace it back.

<!-- diagram from video at 03:37 (all four steps faded) -->
```mermaid
flowchart LR
  subgraph I["Identifying the cause of a Description failure"]
    direction LR
    A["User voice<br/>Was it a user understanding failure?"] --> B["Product requirement<br/>Was it a requirement failure?"] --> C["Technical spec<br/>Was it a spec failure?"] --> D["AI instruction<br/>Was it a prompt failure?"]
  end
  classDef faded opacity:0.3
  class A,B,C,D faded
```

Was it a user understanding failure, where you never really heard what they needed in the first place?

<!-- diagram from video at 03:44 (User voice lit) -->
```mermaid
flowchart LR
  subgraph I["Identifying the cause of a Description failure"]
    direction LR
    A["User voice<br/>Was it a user understanding failure?"] --> B["Product requirement<br/>Was it a requirement failure?"] --> C["Technical spec<br/>Was it a spec failure?"] --> D["AI instruction<br/>Was it a prompt failure?"]
  end
  classDef faded opacity:0.3
  class B,C,D faded
```

Was it a requirement failure, where you heard them, but then you scoped it wrong?

<!-- diagram from video at 03:49 (Product requirement also lit) -->
```mermaid
flowchart LR
  subgraph I["Identifying the cause of a Description failure"]
    direction LR
    A["User voice<br/>Was it a user understanding failure?"] --> B["Product requirement<br/>Was it a requirement failure?"] --> C["Technical spec<br/>Was it a spec failure?"] --> D["AI instruction<br/>Was it a prompt failure?"]
  end
  classDef faded opacity:0.3
  class C,D faded
```

Was it a spec failure, where the requirement was actually right, but the technical translation lost something?

<!-- diagram from video at 03:53 (Technical spec also lit) -->
```mermaid
flowchart LR
  subgraph I["Identifying the cause of a Description failure"]
    direction LR
    A["User voice<br/>Was it a user understanding failure?"] --> B["Product requirement<br/>Was it a requirement failure?"] --> C["Technical spec<br/>Was it a spec failure?"] --> D["AI instruction<br/>Was it a prompt failure?"]
  end
  classDef faded opacity:0.3
  class D faded
```

Or a prompt failure, where everything upstream was solid, and you just instructed the AI poorly?

<!-- diagram from video at 04:00 (all four lit) -->
```mermaid
flowchart LR
  subgraph I["Identifying the cause of a Description failure"]
    direction LR
    A["User voice<br/>Was it a user understanding failure?"] --> B["Product requirement<br/>Was it a requirement failure?"] --> C["Technical spec<br/>Was it a spec failure?"] --> D["AI instruction<br/>Was it a prompt failure?"]
  end
```

So one more idea before we build. Your acceptance tests from the last module are a form of Description too, maybe the most powerful kind. A well-written test is a description of intent that can't be misread because it either passes, or it doesn't. When you hand AI a set of tests alongside your prompt, you're not just telling it what to build, you're telling it how you'll know if it succeeded. That changes what you get back.

So in this module, you're going to write detailed descriptions for AI with your clinic project. Product requirements, technical specs, tests, prompts, and then for the first time in this course, we're going to build.

<!-- diagram from video at 04:34 (only Product requirements lit, the other three faded) -->
```mermaid
flowchart TD
  subgraph W["Writing detailed descriptions for AI"]
    A["Product requirements"]
    B["Technical specs"]
    C["Tests"]
    D["Prompts"]
  end
  classDef faded opacity:0.3
  class B,C,D faded
```

<!-- diagram from video at 04:36 (Technical specs also lit) -->
```mermaid
flowchart TD
  subgraph W["Writing detailed descriptions for AI"]
    A["Product requirements"]
    B["Technical specs"]
    C["Tests"]
    D["Prompts"]
  end
  classDef faded opacity:0.3
  class C,D faded
```

<!-- diagram from video at 04:37 (Tests also lit) -->
```mermaid
flowchart TD
  subgraph W["Writing detailed descriptions for AI"]
    A["Product requirements"]
    B["Technical specs"]
    C["Tests"]
    D["Prompts"]
  end
  classDef faded opacity:0.3
  class D faded
```

<!-- diagram from video at 04:38 (all four lit) -->
```mermaid
flowchart TD
  subgraph W["Writing detailed descriptions for AI"]
    A["Product requirements"]
    B["Technical specs"]
    C["Tests"]
    D["Prompts"]
  end
```

You'll demo what you build to someone playing a clinic patient, and you'll ask two questions.

<!-- diagram from video at 04:46 (both tiles faded) -->
```mermaid
flowchart LR
  subgraph Q["Questions for the demo"]
    A["Did the test pass?"]
    B["Is the user satisfied?"]
  end
  classDef faded opacity:0.3
  class A,B faded
```

First, did the test pass?

<!-- diagram from video at 04:47 ("Did the test pass?" lit) -->
```mermaid
flowchart LR
  subgraph Q["Questions for the demo"]
    A["Did the test pass?"]
    B["Is the user satisfied?"]
  end
  classDef faded opacity:0.3
  class B faded
```

And second, is the user satisfied?

<!-- diagram from video at 04:50 (both lit) -->
```mermaid
flowchart LR
  subgraph Q["Questions for the demo"]
    A["Did the test pass?"]
    B["Is the user satisfied?"]
  end
```

If the answer to the first is yes and the second is no, that's not a failure. That's the most useful thing that can happen to you in this module. It means your test described the wrong thing, and now you know exactly where in the chain to look.

<!-- visual at 05:11 skipped: end card "Visit anthropic.com/learn" -->

**Summary:** Most AI training teaches you to write better prompts. That’s necessary but not sufficient for building great products. This lesson maps the full Description Chain: the path from a messy human need to a precise instruction AI can act on, with the builder as the translator at every step.

### Key takeaways

- The **Description Chain** connects user voice to requirement to technical spec to AI instruction. Prompt engineering is only one link.
- **The builder is the translator** at every step. AI cannot hear what the user did not say.
- **Code that works but the product doesn’t** is a description failure. Find which link broke upstream.
- **Tests are the most precise form of description.** A passing test with an unhappy user means you described the wrong intent.
- Every step involves **judgment calls** the previous phase did not make for you.

### Exercise

#### The Clinic Wait Time Project, Part 2

You're picking up exactly where the last lesson left off. Pull out your problem brief, your delegation plan, and your acceptance tests.

#### Step 1: Write the product requirement

One paragraph. Take the user need from your problem brief and scope it into something measurable. Every adjective should be a decision you can defend. If you write “fast,” write how fast. If you write “simple,” describe what simple means for a patient checking from a phone in a parking lot.

#### Step 2: Write the technical spec

Half a page. Describe what gets built and how it’s structured. Name the pieces. Name how they talk to each other. Use AI in augmentation mode here: share your product requirement, ask it to propose a technical approach, then push back on anything that doesn’t fit your constraints.

#### Step 3: Tighten your tests

Revisit your acceptance tests from the previous lesson. Rewrite them so each one is something code could pass or fail. Add at least two edge cases: what happens when the clinic is closed, when there’s no data, when the wait time is zero.

#### Step 4: Write your AI prompts and build

Write the instructions that turn your spec into working code. Include your constraints, your stack choices, and your tests. Build the first version.

#### Step 5: Demo it

Find a partner. They play a clinic patient — they’ve got a sick kid and ten minutes. Hand them your build and watch them use it. Don’t explain anything. Don’t help.

Did the tests pass? Is the patient satisfied? If those answers don’t match, which link in the chain would you go back to?

### Lesson reflection

- Which translation in the Description Chain feels most natural? Which do you tend to rush through?
- In your Clinic demo, where was the biggest gap between what you intended and what your partner experienced?
