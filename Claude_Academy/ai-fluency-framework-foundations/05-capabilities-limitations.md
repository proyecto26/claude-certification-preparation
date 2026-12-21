# Capabilities & limitations

> Source: https://academy.claude.com/courses/ai-fluency-framework-foundations/capabilities-limitations · 9 min

**By the end, you'll be able to:**

- Identify major capabilities and limitations of current generative AI

### Video: Capabilities & limitations

<!-- visual at 00:00 skipped: title cards (logo, course title, then "Deep Dive: What is Generative AI? Part 2: Capabilities and Limitations") -->

Let's now examine what generative AI can and cannot do, focusing on LLMs such as Claude. Think of this as getting to know a new colleague: understanding their strengths and limitations helps you collaborate more effectively.

<!-- visual at 00:15 skipped: speaker lower-third (name card) -->

To start, we'll focus on what these systems do remarkably well.

<!-- diagram from video at 00:26 (two headings, each under three icons; no arrows) -->
```mermaid
flowchart LR
  subgraph C["Capabilities"]
    c1["(padlock icon)"] ~~~ c2["(lightbulb icon)"] ~~~ c3["(lightning bolt icon)"]
  end
  subgraph L["Limitations"]
    l1["(hand icon)"] ~~~ l2["(hourglass icon)"] ~~~ l3["(broken object icon)"]
  end
  C ~~~ L
```

#### Capabilities

You might be amazed at how versatile modern language models can be. They're skilled with language in ways that seemed impossible just a few years ago:
- crafting emails that capture your voice,
- condensing lengthy reports into clear summaries,
- translating between languages,
- and explaining complex topics across countless fields from microbiology to marketing strategy.

What's particularly notable is how these models can shift between different tasks without needing additional training. The very same system that helps you write poetry or brainstorm ideas for your birthday party can turn around and help you understand quantum computing concepts or analyze quarterly business trends, all through simple conversation.

These models can also maintain the thread of a conversation, remembering what you discussed earlier, and building upon it. If you mention your project deadline in passing, for example, and refer back to it later within the conversation, the AI typically understands what you're talking about, much like a human conversation partner would.

Many modern LLMs can now also reach beyond their own knowledge by connecting to external tools and information sources, allowing them to search the web, process files, or even use other applications to enhance their capabilities. This dramatically expands what they can help with.

#### Limitations

However, just like any technology, LLMs as they exist today also have certain limitations.

#### Knowledge cutoff date

1. First, AI models are bounded by their training data. LLMs have a knowledge cutoff date based on when they were trained, the point after which they have no innate knowledge of the world. For example, a model with a cutoff date of November 2024 means that it wasn't trained on any data after November 2024. Imagine someone who went into a retreat without internet access at a specific date. They wouldn't know about events that happened after they left. Models need tools like web search to learn more about recent developments.

   <!-- diagram from video at 02:05 (hourglass icon with its label beside a vertical list, no arrows; the last two months are greyed out) -->
   ```mermaid
   flowchart LR
     K["(hourglass icon)<br/>Knowledge cutoff date"]
     subgraph T["AVAILABLE TRAINING DATA"]
       m1["June 2024"] ~~~ m2["July 2024"] ~~~ m3["August 2024"] ~~~ m4["September 2024"] ~~~ m5["October 2024"] ~~~ m6["November 2024"] ~~~ m7["December 2024"]
     end
     K ~~~ T
     style m6 fill:#ddd,color:#999
     style m7 fill:#ddd,color:#999
   ```


#### Incorrect information

2. Additionally, the training process doesn't verify every fact in the training data.

<!-- diagram from video at 02:40 (icon beside a mock article headline, no arrow) -->
```mermaid
flowchart LR
  I["(hand holding a document marked X)<br/>Incorrect information"] ~~~ N["Dodgers Dynasty Continues: MLB's Most Successful Franchise"]
```

*(on screen at 02:40, the mock article under the headline)*

> The Los Angeles Dodgers cemented their place in baseball immortality Sunday night, capturing yet another World Series championship with a decisive Game 6 victory. This latest triumph further distances the Dodgers from their historical rivals, the New York Yankees. "The debate is over at this point," baseball fans across the country are saying. "The Dodgers have surpassed the Yankees as baseball's premier franchise. The championship collection in Los Angeles speaks for itself, leaving even the storied Yankees in their shadow."

This means models can sometimes learn and reproduce inaccuracies that were present in their training data. They can also make mistakes when trying to piece together information they've learned.

<!-- diagram from video at 02:55 (the graphic breaks apart: the icon and the headline card are still sharp, with no arrow; the icon's label and the article body slide down, motion-blurred) -->
```mermaid
flowchart LR
  I["(hand holding a document marked X)"] ~~~ N["Dodgers Dynasty Continues: MLB's Most Successful Franchise"]
  L["(blurred label, unreadable)"] ~~~ B["(blurred article text, unreadable)"]
```

#### Hallucination

This leads to what is often called a hallucination: AI confidently stating something that sounds plausible but is actually incorrect. Unlike search engines that simply retrieve existing documents, LLMs generate responses based on statistical patterns, sometimes producing hallucinations. Imagine a friend who tells a story with absolute confidence, only to have the details completely wrong. AI can sometimes be like that.

<!-- diagram from video at 02:57 (the same icon, relabelled, beside stacked chat bubbles; no arrow) -->
```mermaid
flowchart TD
  H["(hand holding a document marked X)<br/>Hallucination"]
  P["PROMPT<br/>Who has won the most World Series titles?"] ~~~ A["AI<br/>Los Angeles Dodgers"]
```


3. Another important constraint is the context window we mentioned earlier.

   <!-- diagram from video at 03:25 (slide in; the icon label is still typing in and reads "AI context"; no arrows; locked tiles sit above and below the window) -->
   ```mermaid
   flowchart LR
     I["(square outline icon)<br/>AI context"] ~~~ U
     U["ADDITIONAL INFORMATION 🔒"]
     subgraph W["AI context window"]
       p["Your prompts"] ~~~ r["AI responses"] ~~~ o["Any other info you've shared"]
     end
     D["ADDITIONAL INFORMATION 🔒"]
     U ~~~ W ~~~ D
   ```

   <!-- diagram from video at 03:27 (the icon label now reads "AI context window"; no arrows; locked tiles sit above and below the window) -->
   ```mermaid
   flowchart LR
     I["(square outline icon)<br/>AI context window"] ~~~ U
     U["ADDITIONAL INFORMATION 🔒"]
     subgraph W["AI context window"]
       p["Your prompts"] ~~~ r["AI responses"] ~~~ o["Any other info you've shared"]
     end
     D["ADDITIONAL INFORMATION 🔒"]
     U ~~~ W ~~~ D
   ```

   As a reminder, that's the amount of information an AI can process at one time. Every LLM has a maximum limit to how much information it can consider during a single interaction. If this limit is exceeded, the AI won't be able to remember information that falls outside the window, usually on a first-in, first-out basis. Depending on the size of the model, this can limit its ability to process large documents or remember the entire conversation.

4. Furthermore, unlike traditional software that produces identical outputs given the same inputs, LLMs are somewhat unpredictable by default, also known as non-deterministic. Ask the same question twice, and you might get slightly different responses each time. This variability stems from the nature of how these models generate text. They're making probabilistic decisions about what text should come next based on patterns in their training data and certain settings that developers can tweak. This creative variability can be great for brainstorming and generating diverse ideas, but requires awareness when consistency or accuracy are critical. Some LLM interfaces also offer settings to control this randomness when needed. This setting is often referred to as temperature.

   <!-- diagram from video at 03:55 (icon with its label on the left; on the right the prompt branches through a bracket into two arrows, one to each answer) -->
   ```mermaid
   flowchart LR
     I["(scattered handwritten pages and a pen icon)<br/>Non-deterministic output"] ~~~ P
     P["PROMPT<br/>Who has won the most World Series titles?"] --> A1["AI<br/>Los Angeles Dodgers"]
     P --> A2["AI<br/>New York Yankees"]
   ```

5. Additionally, while these models are improving rapidly, they've historically shown limitations with complex reasoning tasks, particularly with mathematical or logical problems requiring multiple steps. Good news is that newer reasoning or extended thinking models, specifically designed to think step by step, are showing strong progress in these areas.

   <!-- diagram from video at 04:46 (two headings joined by an arrow; under the left heading a circle joined by a short line to one triangle; under the right heading a circle joined by a longer line to the middle-left shape of a 3x3 grid of nine unlabelled shapes; the lines have no arrowheads) -->
   ```mermaid
   flowchart LR
     R["Reasoning limitations"] --> E["Extended thinking"]
     c1(("(circle)")) --- s1["(triangle)"]
     subgraph G[" "]
       g1["(shape)"] ~~~ g2["(shape)"] ~~~ g3["(shape)"]
       g4["(shape)"] ~~~ g5["(shape)"] ~~~ g6["(shape)"]
       g7["(shape)"] ~~~ g8["(shape)"] ~~~ g9["(shape)"]
     end
     c2(("(circle)")) --- g4
   ```

6. And finally, while models like Claude can now access external tools, they may still lack access to specific data sources or specialized tools that would be needed for certain tasks.

   <!-- diagram from video at 05:09 (unlabelled icons; a plain line with no arrowhead joins the model tile to the 3x3 grid; slide in, the four accessible tiles are still faint) -->
   ```mermaid
   flowchart LR
     M["(model icon)"] --- G
     subgraph G[" "]
       t1["(code doc)"] ~~~ t2["(cursor/nodes)"] ~~~ t3["(padlock)"]
       t4["(padlock)"] ~~~ t5["(chart book)"] ~~~ t6["(padlock)"]
       t7["(padlock)"] ~~~ t8["(padlock)"] ~~~ t9["(globe)"]
     end
   ```

   <!-- diagram from video at 05:12 (same graphic; the cursor-with-nodes tile highlighted alone) -->
   ```mermaid
   flowchart LR
     M["(model icon)"] --- G
     subgraph G[" "]
       t1["(code doc)"] ~~~ t2["(cursor/nodes)"] ~~~ t3["(padlock)"]
       t4["(padlock)"] ~~~ t5["(chart book)"] ~~~ t6["(padlock)"]
       t7["(padlock)"] ~~~ t8["(padlock)"] ~~~ t9["(globe)"]
     end
        classDef on fill:#4a6b3a,color:#fff
     class t2 on
   ```

   <!-- diagram from video at 05:13 (same graphic; the globe tile highlighted, the cursor tile faint again) -->
   ```mermaid
   flowchart LR
     M["(model icon)"] --- G
     subgraph G[" "]
       t1["(code doc)"] ~~~ t2["(cursor/nodes)"] ~~~ t3["(padlock)"]
       t4["(padlock)"] ~~~ t5["(chart book)"] ~~~ t6["(padlock)"]
       t7["(padlock)"] ~~~ t8["(padlock)"] ~~~ t9["(globe)"]
     end
        classDef on fill:#4a6b3a,color:#fff
     class t9 on
   ```

   <!-- diagram from video at 05:15, 05:16 (same graphic; the four accessible tiles are now highlighted in colour, the five padlock tiles stay grey) -->
   ```mermaid
   flowchart LR
     M["(model icon)"] --- G
     subgraph G[" "]
       t1["(code doc)"] ~~~ t2["(cursor/nodes)"] ~~~ t3["(padlock)"]
       t4["(padlock)"] ~~~ t5["(chart book)"] ~~~ t6["(padlock)"]
       t7["(padlock)"] ~~~ t8["(padlock)"] ~~~ t9["(globe)"]
     end
     classDef on fill:#4a6b3a,color:#fff
     class t1,t2,t5,t9 on
   ```

   It's like having a brilliant colleague who can't access your company's internal database. Their ability to help will be limited no matter how smart they are. If a model doesn't have access to a piece of data or tool that is needed to answer a question, then it should not come as a surprise that it won't be able to help answer the question.

7. The field of generative AI is rapidly evolving. Researchers are working to address current limitations through techniques like retrieval-augmented generation, which connects models to external knowledge and data sources, as well as expanding their ability to use tools and improving their reasoning capabilities. That said, some limitations will likely remain for the foreseeable future, even if we don't know exactly what those limitations will be. Understanding what AI can or cannot do is essential for AI fluency, and helps you determine when and how to best incorporate these systems effectively into your work and daily life.

   <!-- diagram from video at 05:40 ("Looking ahead": three stacked bars, each with an icon; no arrows) -->
   ```mermaid
   flowchart TD
     subgraph LA["Looking ahead"]
       l1["(plants icon)<br/>Evolving landscape"] ~~~ l2["(two hands reaching towards each other icon)<br/>Human-AI collaboration"] ~~~ l3["(hand stacking blocks icon)<br/>Being hands-on"]
     end
   ```

8. The most effective applications will leverage the complementary strengths of humans and AI.

   <!-- diagram from video at 06:09 (slide in, all eight pills lit; between the two headings sits an icon of two hands joined by a line, no arrowhead) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
   ```

   We bring critical thinking, judgment, creativity, and ethical oversight that AI may struggle to replicate, while AI offers speed, scale, pattern recognition, and ability to process vast amounts of information.

   <!-- diagram from video at 06:27 (same slide; "critical thinking" highlighted, all other pills faded) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
        classDef dim opacity:0.4
     class h2,h3,h4,a1,a2,a3,a4 dim
   ```

   <!-- diagram from video at 06:28 (same slide; "judgment" highlighted) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
        classDef dim opacity:0.4
     class h1,h3,h4,a1,a2,a3,a4 dim
   ```

   <!-- diagram from video at 06:29 (same slide; "creativity" highlighted) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
        classDef dim opacity:0.4
     class h1,h2,h4,a1,a2,a3,a4 dim
   ```

   <!-- diagram from video at 06:30 (same slide; "ethical oversight" highlighted) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
        classDef dim opacity:0.4
     class h1,h2,h3,a1,a2,a3,a4 dim
   ```

   <!-- diagram from video at 06:31 (same slide; all four "Humans provide" pills lit, the "AI provides" pills faded) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
        classDef dim opacity:0.4
     class a1,a2,a3,a4 dim
   ```

   <!-- diagram from video at 06:34 (same slide; "speed" highlighted, the other pills faded) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
        classDef dim opacity:0.4
     class h1,h2,h3,h4,a2,a3,a4 dim
   ```

   <!-- diagram from video at 06:35 (same slide; "scale" highlighted) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
        classDef dim opacity:0.4
     class h1,h2,h3,h4,a1,a3,a4 dim
   ```

   <!-- diagram from video at 06:36 (same slide; "pattern recognition" highlighted) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
        classDef dim opacity:0.4
     class h1,h2,h3,h4,a1,a2,a4 dim
   ```

   <!-- diagram from video at 06:37 (same slide; "processing abilities" highlighted) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
        classDef dim opacity:0.4
     class h1,h2,h3,h4,a1,a2,a3 dim
   ```

   These complementary strengths will evolve as the technology evolves.

   <!-- diagram from video at 06:40 (same slide; all eight pills lit again) -->
   ```mermaid
   flowchart LR
     subgraph H["Humans provide"]
       h1["critical thinking"]
       h2["judgment"]
       h3["creativity"]
       h4["ethical oversight"]
     end
     subgraph A["AI provides"]
       a1["speed"]
       a2["scale"]
       a3["pattern recognition"]
       a4["processing abilities"]
     end
     H ~~~ J["(two hands joined by a line icon)"] ~~~ A
   ```

   That's why continued learning and experimentation are so valuable. They help you stay abreast of these changes and discover new possibilities.

9. In these exercises across this course, you'll have a chance to explore these concepts firsthand through conversations with Claude. This direct experience will help you develop an intuitive feel for what generative AI can do, can't do, and how best to work with it.

<!-- visual at 06:51 skipped: next-lesson title slide "UP NEXT: A closer look at Delegation" -->
<!-- visual at 07:08 skipped: end card (partner logos, QR code, licence line) -->

**Summary:** This video examines what generative AI can and cannot do effectively at this point in time. We highlight generative AI's versatility across language tasks, ability to maintain conversational flow, and capacity to switch between diverse tasks without additional training. We also address limitations including knowledge cutoff dates, hallucinations (factually incorrect outputs), context window constraints, and reasoning challenges. We emphasize how the field is evolving rapidly and explain that the most effective applications bring together the complementary strengths of humans and AI working together.

### Key takeaways

- Generative AI creates new content (text, images, code) rather than just analyzing existing data
- Modern systems like LLMs were made possible by three key developments:
  - Algorithmic and architectural breakthroughs (especially the transformer architecture)
  - Vast amounts of digital training data
  - Dramatic increases in computational power
- Generative AI learns through two stages: pre-training (analyzing patterns across billions of examples) and fine-tuning (learning to follow instructions and provide helpful responses)
- Current capabilities include versatility across tasks, conversational awareness, and the ability to connect with external tools
- Current limitations include knowledge cutoff dates, potential for hallucinations, context window constraints, and challenges with complex reasoning
- The most effective applications combine human and AI strengths, with humans providing critical thinking, judgment, creativity, and ethical oversight

### Reflection

Before moving on, take a moment to consider:

- How does understanding the technical foundations of generative AI (like training data and pre-training/fine-tuning) change how you think about working with these systems?
- What ethical considerations come to mind after learning about how these systems work and their current limitations?

### My notes

8. The most effective applications will leverage the complementary strengths of humans and AI. We bring critical thinking, judgment, creativity, and ethical oversight that AI may struggle to replicate, while AI offers speed, scale, pattern recognition, and the ability to process vast amounts of information. These complementary strengths will evolve as the technology evolves, which is why continued learning and experimentation are so valuable. They help you stay abreast of these changes and discover new possibilities.
9. In these exercises across this course, you'll have a chance to explore these concepts first hand through conversations with Claude. This direct experience will help you develop an intuitive feel for what generative AI can do, can't do, and how best to work with it.

- *(reworded: the course words this differently now)* These models can also maintain the thread of a conversation, remembering what you discussed earlier and building upon it. If you mention your project deadline and passing, for example, and refer back to it later within the conversation, the AI typically understands what you're talking about, much like a human conversation partner would.

- *(reworded: the course words this differently now)* AI models are bounded by their training data. LLMs have a knowledge cutoff date based on when they were trained, the point after which they have no innate knowledge of the world. For example, a model with a cutoff date of November 2024 means that it wasn't trained on any data after November 2024. Imagine someone who went into a retreat without internet access at a specific date. They wouldn't know about events that happen after they left. Models need tools like web search to learn more about recent developments.

- *(reworded: the course words this differently now)* This leads to what is often called a hallucination: AI confidently stating something that sounds plausible but is actually incorrect. Unlike search engines that simply retrieve existing documents, LLMs generate responses based on statistics and patterns, sometimes producing hallucinations. Imagine a friend who tells a story with absolute confidence, only to have the details completely wrong. AI can sometimes be like that.

- *(reworded: the course words this differently now)* Furthermore, unlike traditional software that produces identical outputs given the same inputs, LLMs are somewhat unpredictable by default, also known as non-deterministic. Ask the same question twice, and you might get slightly different responses each time. This variability stems from the nature of how these models generate text: they're making probabilistic decisions about what text should come next based on patterns in their training data and certain settings that developers can tweak. This creative variability can be great for brainstorming and generating diverse ideas, but it requires awareness when consistency or accuracy are critical. Some LLM interfaces also offer settings to control this randomness when needed. This setting is often referred to as temperature.

- *(reworded: the course words this differently now)* Additionally, while these models are improving rapidly, if historically shown limitations with complex reasoning tasks, particularly with mathematical or logical problems requiring multiple steps, good news is that newer reasoning or extended thinking models specifically designed to think step by step are showing strong progress in these areas.
