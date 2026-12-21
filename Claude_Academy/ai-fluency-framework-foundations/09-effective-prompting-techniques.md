# Effective prompting techniques

> Source: https://academy.claude.com/courses/ai-fluency-framework-foundations/effective-prompting-techniques · 15 min

**By the end, you'll be able to:**

- Understand what prompt engineering is and why it matters for productive AI collaboration
- Apply six foundational prompting techniques to improve your AI interactions
- Identify common patterns that lead to successful AI interactions
- Troubleshoot and refine prompts when AI responses don't meet your needs

### Video: Effective Prompting Techniques

Let's explore one of the most practical skills when working with AI: crafting effective prompts. This might sound technical or complicated, and some guides certainly make it seem that way.

<!-- visual at 00:15 skipped: speaker lower-third (name card) -->

But at its heart, it's surprisingly straightforward. Prompting is simply how we apply this course's description competency in practice, clearly communicating what we want, how we want it done, and how we want to interact with our AI assistant throughout the entire process.

<!-- diagram from video at 00:30 ("Communicating to AI:" three stacked boxes, first lit, no arrows) -->
```mermaid
flowchart TD
  subgraph C["Communicating to AI:"]
    c1["What we want"] ~~~ c2["How we want it done"] ~~~ c3["How we want to interact with the AI"]
  end
  classDef faded opacity:0.4
  class c2,c3 faded
```

<!-- diagram from video at 00:32 (second box lit, others dimmed) -->
```mermaid
flowchart TD
  subgraph C["Communicating to AI:"]
    c1["What we want"] ~~~ c2["How we want it done"] ~~~ c3["How we want to interact with the AI"]
  end
  classDef faded opacity:0.4
  class c1,c3 faded
```

<!-- diagram from video at 00:33 (third box lit, others dimmed) -->
```mermaid
flowchart TD
  subgraph C["Communicating to AI:"]
    c1["What we want"] ~~~ c2["How we want it done"] ~~~ c3["How we want to interact with the AI"]
  end
  classDef faded opacity:0.4
  class c1,c2 faded
```

<!-- diagram from video at 00:36 (all three boxes lit) -->
```mermaid
flowchart TD
  subgraph C["Communicating to AI:"]
    c1["What we want"] ~~~ c2["How we want it done"] ~~~ c3["How we want to interact with the AI"]
  end
```

Think of prompting like explaining a task to a helpful new colleague who's eager to assist, but needs clear directions and expectation setting to do their best work. We'll be using Claude throughout this section, but these tips can be carried over to many other AI systems.

You might have heard the term prompt engineering tossed around. Prompt engineering is simply the practice of designing effective instructions for AI systems like Claude. It's about crafting your questions and providing context in ways that help AI assistants understand exactly what you want.

<!-- diagram from video at 00:51 (quote slide, single text box) -->
```mermaid
flowchart TD
  Q["Prompt engineering is simply the practice of designing effective instructions for AI systems like Claude. It's about crafting your questions and providing context in ways that help AI assistants understand exactly what you want."]
```

What's fascinating is that effective prompting blends familiar human communication skills with a few considerations specific to AI. Many principles that make for good human conversations, such as being clear, providing relevant context, and giving concrete examples, also apply when working with AI. Yet there are differences, such as being more explicit about things humans could naturally infer, and accommodating the AI's limited context window, and sometimes, depending on the AI you're working with, using specific formatting that machines can easily process. As AI assistants continue to evolve, prompting best practices evolve too. What works with today's AI systems may be different from what works with tomorrow's. Experimentation is key to discovering what works best for your specific needs.

In this video, we'll mainly explore six foundational prompting tips that will go a long way toward helping you effectively communicate and collaborate with Claude and other AI systems. They are: give Claude context, show examples of what good looks like, specify output constraints, break complex tasks into steps, ask Claude to think first, and define Claude's role, style, or tone.

<!-- diagram from video at 02:02 (2x3 grid of tiles, "Provide context" lit, others dimmed, no arrows) -->
```mermaid
flowchart LR
  subgraph G["Foundational prompting tips"]
    direction TB
    t1["Provide context"] ~~~ t4["Break down complex tasks"]
    t2["Offer examples"] ~~~ t5["Give the AI space to think"]
    t3["Specify output constraints"] ~~~ t6["Define roles"]
  end
  classDef faded opacity:0.4
  class t2,t3,t4,t5,t6 faded
```

<!-- diagram from video at 02:04 ("Offer examples" lit, others dimmed) -->
```mermaid
flowchart LR
  subgraph G["Foundational prompting tips"]
    direction TB
    t1["Provide context"] ~~~ t4["Break down complex tasks"]
    t2["Offer examples"] ~~~ t5["Give the AI space to think"]
    t3["Specify output constraints"] ~~~ t6["Define roles"]
  end
  classDef faded opacity:0.4
  class t1,t3,t4,t5,t6 faded
```

<!-- diagram from video at 02:07 ("Specify output constraints" lit, others dimmed) -->
```mermaid
flowchart LR
  subgraph G["Foundational prompting tips"]
    direction TB
    t1["Provide context"] ~~~ t4["Break down complex tasks"]
    t2["Offer examples"] ~~~ t5["Give the AI space to think"]
    t3["Specify output constraints"] ~~~ t6["Define roles"]
  end
  classDef faded opacity:0.4
  class t1,t2,t4,t5,t6 faded
```

<!-- diagram from video at 02:09 ("Break down complex tasks" lit, others dimmed) -->
```mermaid
flowchart LR
  subgraph G["Foundational prompting tips"]
    direction TB
    t1["Provide context"] ~~~ t4["Break down complex tasks"]
    t2["Offer examples"] ~~~ t5["Give the AI space to think"]
    t3["Specify output constraints"] ~~~ t6["Define roles"]
  end
  classDef faded opacity:0.4
  class t1,t2,t3,t5,t6 faded
```

<!-- diagram from video at 02:11 ("Give the AI space to think" lit, others dimmed) -->
```mermaid
flowchart LR
  subgraph G["Foundational prompting tips"]
    direction TB
    t1["Provide context"] ~~~ t4["Break down complex tasks"]
    t2["Offer examples"] ~~~ t5["Give the AI space to think"]
    t3["Specify output constraints"] ~~~ t6["Define roles"]
  end
  classDef faded opacity:0.4
  class t1,t2,t3,t4,t6 faded
```

<!-- diagram from video at 02:13 ("Define roles" lit, others dimmed) -->
```mermaid
flowchart LR
  subgraph G["Foundational prompting tips"]
    direction TB
    t1["Provide context"] ~~~ t4["Break down complex tasks"]
    t2["Offer examples"] ~~~ t5["Give the AI space to think"]
    t3["Specify output constraints"] ~~~ t6["Define roles"]
  end
  classDef faded opacity:0.4
  class t1,t2,t3,t4,t5 faded
```

#### Provide context

The first principle is simple but powerful. Be specific and clear about what you want, why you want it, and perhaps most surprisingly, who you are.

<!-- diagram from video at 02:16 ("Provide context": three side-by-side columns, all lit, no arrows) -->
*(on screen at 02:16, all three columns lit)*
| VAGUE | SPECIFIC | MOST SPECIFIC |
|---|---|---|
| Tell me about climate change. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. I'm preparing for a job interview at an agricultural research lab in Indonesia. I have a degree in ecology but no specific knowledge on climate change. Write a summary of key concepts that would help me speak intelligently in the interview. |

Let's take a simple prompt: "Tell me about climate change." How can we improve this by giving Claude more context?

<!-- diagram from video at 02:26 (VAGUE column lit, others dimmed) -->
*(on screen at 02:26, "VAGUE" column highlighted, the other two dimmed)*
| VAGUE | SPECIFIC | MOST SPECIFIC |
|---|---|---|
| Tell me about climate change. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. I'm preparing for a job interview at an agricultural research lab in Indonesia. I have a degree in ecology but no specific knowledge on climate change. Write a summary of key concepts that would help me speak intelligently in the interview. |

A more specific, context-rich version could look like: "Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade." Our baseline prompt was vague and leaves Claude guessing about our interests, level of knowledge, and the depth of detail we're looking for, such as geography and time span.

<!-- diagram from video at 02:32 (SPECIFIC column lit, others dimmed) -->
*(on screen at 02:32, "SPECIFIC" column highlighted, the other two dimmed)*
| VAGUE | SPECIFIC | MOST SPECIFIC |
|---|---|---|
| Tell me about climate change. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. I'm preparing for a job interview at an agricultural research lab in Indonesia. I have a degree in ecology but no specific knowledge on climate change. Write a summary of key concepts that would help me speak intelligently in the interview. |

We can even add more context by providing information not just about what we're looking for, but why we're asking and how we'll be using that information that Claude gives us. Now our prompt looks like this: "Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. I'm preparing for a job interview at an agricultural research lab in Indonesia. I have a degree in ecology, but no specific knowledge on climate change. Write a summary of key concepts that would help me speak intelligently in the interview." All this added context helps tailor Claude's response to your specific situation and knowledge level.

<!-- diagram from video at 02:59 (MOST SPECIFIC column lit, others dimmed) -->
*(on screen at 02:59, "MOST SPECIFIC" column highlighted, the other two dimmed)*
| VAGUE | SPECIFIC | MOST SPECIFIC |
|---|---|---|
| Tell me about climate change. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. I'm preparing for a job interview at an agricultural research lab in Indonesia. I have a degree in ecology but no specific knowledge on climate change. Write a summary of key concepts that would help me speak intelligently in the interview. |

This kind of background information is something we naturally provide in human conversations, but might forget to include when talking with Claude.

<!-- diagram from video at 03:26 (all three columns lit again) -->
*(on screen at 03:26, all three columns lit again)*
| VAGUE | SPECIFIC | MOST SPECIFIC |
|---|---|---|
| Tell me about climate change. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. | Explain three major impacts of climate change on agriculture in tropical regions, with examples from the past decade. I'm preparing for a job interview at an agricultural research lab in Indonesia. I have a degree in ecology but no specific knowledge on climate change. Write a summary of key concepts that would help me speak intelligently in the interview. |

#### Offer examples of what "good" looks like

Sometimes showing is better than telling. Providing examples of the kind of output you're looking for can be incredibly effective. This is sometimes called few-shot prompting or n-shot prompting in technical circles, where n is the number of examples given. But it's really just about showing the AI examples for it to emulate. For instance, take the following prompt: "Please convert this technical statement to plain language. The platform implements end-to-end encryption protocols to safeguard data integrity." Claude may already be able to do this to your satisfaction, so we definitely recommend you just try first without examples and see where it leads you.

<!-- diagram from video at 03:34 ("Offer examples of what "good" looks like": one panel, first labelled NO EXAMPLES) -->
*(on screen at 03:34, panel "NO EXAMPLES")*

> Please convert this technical statement to plain language: 'The platform implements end-to-end encryption protocols to safeguard data integrity.'

But let's say you have a very specific style you want Claude to follow, and it's harder to explain than to give examples. Your refresh prompt could look something like this: "Here are two examples of how to convert technical jargon into plain language. Original: the quantum algorithm exhibits quadratic speedup. Plain: the new method solves problems roughly twice as fast as previous methods. Original: the interface leverages intuitive design paradigms. Plain: the design is easy to understand and use. Now, please convert this complex technical manual to plain language." When providing examples, aim to cover the full diversity of possible prompts, such as examples that cover different cases or styles.

<!-- diagram from video at 04:17 (the same panel turns green and shows WITH TWO EXAMPLES in place of NO EXAMPLES) -->
*(on screen at 04:17, panel "WITH TWO EXAMPLES")*

> Here are two examples of how to convert technical jargon into plain language:
>
> 1. Original: 'The quantum algorithm exhibits quadratic speedup.'
>    - a. Plain: 'The new method solves problems roughly twice as fast as previous methods.'
> 2. Original: 'The interface leverages intuitive design paradigms.'
>    - b. Plain: 'The design is easy to understand and use.'
>
> Now, please convert this technical statement to plain language: "The platform implements end-to-end encryption protocols to safeguard data integrity."

This helps Claude better understand the broad range of the pattern you want it to follow.

#### Specify output constraints

Being clear about output constraints, such as the desired format and length of Claude's response, or the language you want Claude to code in, or the color of the buttons on the web page you want Claude to design, also helps ensure you get exactly what you need.

<!-- diagram from video at 05:08 ("Specify output constraints": two columns, both lit) -->
*(on screen at 05:08, both columns lit)*
| WITHOUT OUTPUT SPECIFICATION | WITH OUTPUT SPECIFICATION |
|---|---|
| Design me a personal art portfolio website. | Create a clean, modern single-page portfolio website design with smooth scrolling between sections. Include these main sections: Hero, About Me, Skills, Portfolio/Projects, Experience, and Contact. Make the navigation menu sticky and responsive, with hamburger menu on mobile. Use a sunset color palette and add a dark / light mode toggle in the navigation. |

Here's a good example of clear and detailed description to ensure Claude delivers exactly what you're looking for: "Create a clean, modern, single-page art portfolio website. Include these main sections: Hero, About Me, Skills, Portfolio and Projects, Experience, and Contact. Make the navigation menu sticky and responsive with a hamburger menu on mobile. Use a sunset color palette and add a dark/light mode toggle in the navigation." Guidance like this helps Claude structure its response to match your expectations.

<!-- diagram from video at 05:14 (WITH column lit, WITHOUT column dimmed) -->
*(on screen at 05:14, "WITH OUTPUT SPECIFICATION" column highlighted, "WITHOUT OUTPUT SPECIFICATION" dimmed)*
| WITHOUT OUTPUT SPECIFICATION | WITH OUTPUT SPECIFICATION |
|---|---|
| Design me a personal art portfolio website. | Create a clean, modern single-page portfolio website design with smooth scrolling between sections. Include these main sections: Hero, About Me, Skills, Portfolio/Projects, Experience, and Contact. Make the navigation menu sticky and responsive, with hamburger menu on mobile. Use a sunset color palette and add a dark / light mode toggle in the navigation. |

<!-- diagram from video at 05:32 (both columns lit again) -->
*(on screen at 05:32, both columns lit again)*
| WITHOUT OUTPUT SPECIFICATION | WITH OUTPUT SPECIFICATION |
|---|---|
| Design me a personal art portfolio website. | Create a clean, modern single-page portfolio website design with smooth scrolling between sections. Include these main sections: Hero, About Me, Skills, Portfolio/Projects, Experience, and Contact. Make the navigation menu sticky and responsive, with hamburger menu on mobile. Use a sunset color palette and add a dark / light mode toggle in the navigation. |

#### Break complex tasks into steps

When you have a complicated request, breaking it down into smaller steps helps Claude follow your thinking and deliver better results. Think about it this way. If you ask a friend to do something for you without specifying how, there's a chance that they may not do it the way you intended them to. We've all been there. Listing out task steps ensures that Claude follows the process you want it to in order to accomplish its task. This is sometimes called chain of thought prompting. For example, instead of asking Claude to "analyze this quarterly sales data," you might say, "I'd like to analyze this quarterly sales data. Please approach this by looking through our sales records to identify the top performing products, comparing current quarter results to the previous quarter, highlighting any unusual trends or patterns, and then suggesting possible reasons for these trends." By default, you may not need to do this, especially for tasks that are relatively straightforward.

<!-- diagram from video at 06:02 ("Break complex tasks into steps": two columns, both lit) -->
*(on screen at 06:02, both columns lit)*
| NO STEPS | WITH STEPS |
|---|---|
| Analyze this quarterly sales data. | I'd like to analyze this quarterly sales data. Please approach this by: 1. Looking through our sales records to identify the top-performing products 2. Comparing current quarter results to the previous quarter 3. Highlighting any unusual patterns or trends 4. Suggesting possible reasons for these trends |

<!-- diagram from video at 06:04 (NO STEPS lit, WITH STEPS dimmed) -->
*(on screen at 06:04, "NO STEPS" column highlighted, "WITH STEPS" dimmed)*
| NO STEPS | WITH STEPS |
|---|---|
| Analyze this quarterly sales data. | I'd like to analyze this quarterly sales data. Please approach this by: 1. Looking through our sales records to identify the top-performing products 2. Comparing current quarter results to the previous quarter 3. Highlighting any unusual patterns or trends 4. Suggesting possible reasons for these trends |

<!-- diagram from video at 06:06 (WITH STEPS lit, NO STEPS dimmed) -->
*(on screen at 06:06, "WITH STEPS" column highlighted, "NO STEPS" dimmed)*
| NO STEPS | WITH STEPS |
|---|---|
| Analyze this quarterly sales data. | I'd like to analyze this quarterly sales data. Please approach this by: 1. Looking through our sales records to identify the top-performing products 2. Comparing current quarter results to the previous quarter 3. Highlighting any unusual patterns or trends 4. Suggesting possible reasons for these trends |

<!-- diagram from video at 06:21 (both columns lit again) -->
*(on screen at 06:21, both columns lit again)*
| NO STEPS | WITH STEPS |
|---|---|
| Analyze this quarterly sales data. | I'd like to analyze this quarterly sales data. Please approach this by: 1. Looking through our sales records to identify the top-performing products 2. Comparing current quarter results to the previous quarter 3. Highlighting any unusual patterns or trends 4. Suggesting possible reasons for these trends |

Furthermore, modern reasoning models or extended thinking models are increasingly capable of performing step-by-step reasoning on their own. But you can still guide this process to ensure it aligns with your needs. The more variance there is in ways to execute the task well, or the more that proper task execution relies on experience and knowledge you've gained as a domain expert, the more you should consider taking the time to translate that knowledge into Claude.

#### Ask the AI to think first

Relatedly, sometimes it can be helpful to explicitly give AI assistants like Claude space to work through its process first before executing its task. This approach helps Claude produce more thorough and well-considered responses. For example, you can add this to your prompt: "Before answering, please think through this problem carefully. Consider the different factors involved, potential constraints, and various approaches before recommending the best solution." As I mentioned, modern reasoning or extended thinking models by default think before acting.

<!-- diagram from video at 07:05 ("Ask the AI to think first": single text panel) -->
```mermaid
flowchart TD
  subgraph T["GIVING THE AI THINKING SPACE"]
    t1["Before answering, please think through this problem carefully. Consider the different factors involved, potential constraints, and various approaches before recommending the best solution."]
  end
```

But if you're working with an AI assistant that does not think first by default, you can still prompt the AI to do so. I want to note the importance of giving the AI assistant space to think before doing its task, not after, if you want that thinking to increase the quality of the AI's work, just like how having space to think before you act is different than acting first, then being asked to explain your thinking afterwards. As a side benefit, this also allows you to better see where the AI assistant might be going astray, and thus where you could hone your description competency further by providing more guidance.

#### Define role, style, or tone

Specifying how you want Claude to communicate and behave can significantly change how it approaches a task. By specifying the level of expected expertise, the perspective you want it to take, or its communication style, you can guide both Claude's interaction with you and the final result of what it produces. Simply put, who do you want the AI to act as?

<!-- diagram from video at 08:16 ("Define role, style, or tone": two columns, both lit) -->
*(on screen at 08:16, both columns lit)*
| FOR EXPLANATIONS | FOR BRAINSTORMING & FEEDBACK |
|---|---|
| Please explain how rainbows form from the perspective of an experienced science teacher speaking to a bright 10-year-old who's interested in science. | As a UX design expert, review this website wireframe and suggest three improvements focusing on user navigation and accessibility. |

For example, take this prompt: "Please explain how rainbows form from the perspective of an experienced science teacher speaking to a bright 10-year-old who's interested in science." This is also a good way to brainstorm or get feedback.

<!-- diagram from video at 08:18 (FOR EXPLANATIONS lit, other column dimmed) -->
*(on screen at 08:18, "FOR EXPLANATIONS" column highlighted, "FOR BRAINSTORMING & FEEDBACK" dimmed)*
| FOR EXPLANATIONS | FOR BRAINSTORMING & FEEDBACK |
|---|---|
| Please explain how rainbows form from the perspective of an experienced science teacher speaking to a bright 10-year-old who's interested in science. | As a UX design expert, review this website wireframe and suggest three improvements focusing on user navigation and accessibility. |

You can specify a general role or even ask Claude to take on the persona of a specific figure, such as Richard Feynman, when asking for physics explanations. Here's another example: "As a UX design expert, review this website wireframe and suggest three improvements focusing on user navigation and accessibility."

<!-- diagram from video at 08:37 (FOR BRAINSTORMING & FEEDBACK lit, other column dimmed) -->
*(on screen at 08:37, "FOR BRAINSTORMING & FEEDBACK" column highlighted, "FOR EXPLANATIONS" dimmed)*
| FOR EXPLANATIONS | FOR BRAINSTORMING & FEEDBACK |
|---|---|
| Please explain how rainbows form from the perspective of an experienced science teacher speaking to a bright 10-year-old who's interested in science. | As a UX design expert, review this website wireframe and suggest three improvements focusing on user navigation and accessibility. |

<!-- diagram from video at 08:45 (both columns lit again) -->
*(on screen at 08:45, both columns lit again)*
| FOR EXPLANATIONS | FOR BRAINSTORMING & FEEDBACK |
|---|---|
| Please explain how rainbows form from the perspective of an experienced science teacher speaking to a bright 10-year-old who's interested in science. | As a UX design expert, review this website wireframe and suggest three improvements focusing on user navigation and accessibility. |

#### Secret weapon: ask the AI for help with prompting

Perhaps the most powerful technique is asking Claude to help improve your prompt. When you're not sure how to ask for something or how to improve your prompt, describe to Claude your issue or situation and ask it to make your prompt better or write your prompt for you. "I'm trying to get you, Claude, to help me with [goal]. I'm not sure how to phrase my request to get the best results. Can you help me craft an effective prompt for this?" Here's where Claude and other AI assistants may vary most in terms of performance.

<!-- diagram from video at 08:49 ("Secret weapon: ask the AI for help with prompting": single text panel) -->
```mermaid
flowchart TD
  subgraph H["ASK THE AI FOR HELP"]
    h1["I'm trying to get you, Claude, to help me with [goal]. I'm not sure how to phrase my request to get the best results. Can you help me craft an effective prompt for this?"]
  end
```

So we suggest you experiment with different models as part of practicing delegation.

#### The iterative process

Effective prompting is iterative and experimental.

<!-- diagram from video at 09:17 ("The iterative process" loop) -->
```mermaid
flowchart LR
  A["Create preliminary prompt"] --> B["The AI's response"]
  B --> C["Refine prompt"]
  C --> B
  C --> D["Final ideal output"]
```

AI systems and best practices are constantly evolving, so what works today may change tomorrow. Your first attempt won't always yield the perfect result, and that's expected. When a response isn't quite what you need, try refining your approach by playing around with any of the techniques we mentioned, such as: add more specificity or context, provide examples of your desired output, break the task into smaller steps, and try a different technique or combination of techniques.

<!-- diagram from video at 09:37 (list beside the shrunken loop diagram, first item lit, no arrows) -->
```mermaid
flowchart TD
  subgraph W["Some ways to refine your prompt:"]
    w1["Add more specificity or context"] ~~~ w2["Provide examples of your desired output"] ~~~ w3["Break the task into smaller steps"] ~~~ w4["Try a different technique or combination of techniques"]
  end
  classDef faded opacity:0.4
  class w2,w3,w4 faded
```

<!-- diagram from video at 09:40 (second item lit, others dimmed) -->
```mermaid
flowchart TD
  subgraph W["Some ways to refine your prompt:"]
    w1["Add more specificity or context"] ~~~ w2["Provide examples of your desired output"] ~~~ w3["Break the task into smaller steps"] ~~~ w4["Try a different technique or combination of techniques"]
  end
  classDef faded opacity:0.4
  class w1,w3,w4 faded
```

<!-- diagram from video at 09:43 (third item lit, others dimmed) -->
```mermaid
flowchart TD
  subgraph W["Some ways to refine your prompt:"]
    w1["Add more specificity or context"] ~~~ w2["Provide examples of your desired output"] ~~~ w3["Break the task into smaller steps"] ~~~ w4["Try a different technique or combination of techniques"]
  end
  classDef faded opacity:0.4
  class w1,w2,w4 faded
```

<!-- diagram from video at 09:45 (fourth item lit, others dimmed) -->
```mermaid
flowchart TD
  subgraph W["Some ways to refine your prompt:"]
    w1["Add more specificity or context"] ~~~ w2["Provide examples of your desired output"] ~~~ w3["Break the task into smaller steps"] ~~~ w4["Try a different technique or combination of techniques"]
  end
  classDef faded opacity:0.4
  class w1,w2,w3 faded
```

You can also ask for variations, such as, "Can you give me three different versions of this?" You can request different formats, such as, "Instead of a paragraph, could you present this in an interactive artifact?" Note that artifacts are a unique way that Claude can create outputs that may be easier to understand or more interesting to digest.

<!-- diagram from video at 09:49 (slide titled "Other techniques to try"; two columns headed TECHNIQUE and EXAMPLE; each row joined by a right arrow; first row lit, others dimmed) -->
```mermaid
flowchart LR
  subgraph OT["Other techniques to try"]
    direction LR
    subgraph TC["TECHNIQUE"]
      t1["Ask for variations"]
      t2["Request different formats"]
      t3["Check Claude's confidence"]
      t4["Reset the conversation"]
    end
    subgraph EX["EXAMPLE"]
      e1
      e2
      e3
      e4
    end
  end
  t1 --> e1["&quot;Can you give me three different versions of this?&quot;"]
  t2["Request different formats"] --> e2["&quot;Instead of a paragraph, could you present this as an interactive artifact?&quot;"]
  t3["Check Claude's confidence"] --> e3["For factual questions, ask, &quot;How confident are you about this answer?&quot;"]
  t4["Reset the conversation"] --> e4["Sometimes starting fresh gives better results than trying to correct a conversation that's gone off track"]
  classDef faded opacity:0.4
  class t2,e2,t3,e3,t4,e4 faded
```

<!-- diagram from video at 09:53 (second row lit, others dimmed) -->
```mermaid
flowchart LR
  subgraph OT["Other techniques to try"]
    direction LR
    subgraph TC["TECHNIQUE"]
      t1["Ask for variations"]
      t2["Request different formats"]
      t3["Check Claude's confidence"]
      t4["Reset the conversation"]
    end
    subgraph EX["EXAMPLE"]
      e1
      e2
      e3
      e4
    end
  end
  t1 --> e1["&quot;Can you give me three different versions of this?&quot;"]
  t2["Request different formats"] --> e2["&quot;Instead of a paragraph, could you present this as an interactive artifact?&quot;"]
  t3["Check Claude's confidence"] --> e3["For factual questions, ask, &quot;How confident are you about this answer?&quot;"]
  t4["Reset the conversation"] --> e4["Sometimes starting fresh gives better results than trying to correct a conversation that's gone off track"]
  classDef faded opacity:0.4
  class t1,e1,t3,e3,t4,e4 faded
```

You can also check confidence, such as, for factual questions, you can ask, "How confident are you about this answer?" You can also reset the conversation entirely.

<!-- diagram from video at 10:06 (third row lit, others dimmed) -->
```mermaid
flowchart LR
  subgraph OT["Other techniques to try"]
    direction LR
    subgraph TC["TECHNIQUE"]
      t1["Ask for variations"]
      t2["Request different formats"]
      t3["Check Claude's confidence"]
      t4["Reset the conversation"]
    end
    subgraph EX["EXAMPLE"]
      e1
      e2
      e3
      e4
    end
  end
  t1 --> e1["&quot;Can you give me three different versions of this?&quot;"]
  t2["Request different formats"] --> e2["&quot;Instead of a paragraph, could you present this as an interactive artifact?&quot;"]
  t3["Check Claude's confidence"] --> e3["For factual questions, ask, &quot;How confident are you about this answer?&quot;"]
  t4["Reset the conversation"] --> e4["Sometimes starting fresh gives better results than trying to correct a conversation that's gone off track"]
  classDef faded opacity:0.4
  class t1,e1,t2,e2,t4,e4 faded
```

<!-- diagram from video at 10:13 (fourth row lit, others dimmed) -->
```mermaid
flowchart LR
  subgraph OT["Other techniques to try"]
    direction LR
    subgraph TC["TECHNIQUE"]
      t1["Ask for variations"]
      t2["Request different formats"]
      t3["Check Claude's confidence"]
      t4["Reset the conversation"]
    end
    subgraph EX["EXAMPLE"]
      e1
      e2
      e3
      e4
    end
  end
  t1 --> e1["&quot;Can you give me three different versions of this?&quot;"]
  t2["Request different formats"] --> e2["&quot;Instead of a paragraph, could you present this as an interactive artifact?&quot;"]
  t3["Check Claude's confidence"] --> e3["For factual questions, ask, &quot;How confident are you about this answer?&quot;"]
  t4["Reset the conversation"] --> e4["Sometimes starting fresh gives better results than trying to correct a conversation that's gone off track"]
  classDef faded opacity:0.4
  class t1,e1,t2,e2,t3,e3 faded
```

Sometimes starting a fresh conversation gives better results than trying to correct the conversation that's gone off track.

Use each interaction as feedback to improve your next prompt.

<!-- diagram from video at 10:21 (all four rows lit) -->
```mermaid
flowchart LR
  subgraph OT["Other techniques to try"]
    direction LR
    subgraph TC["TECHNIQUE"]
      t1["Ask for variations"]
      t2["Request different formats"]
      t3["Check Claude's confidence"]
      t4["Reset the conversation"]
    end
    subgraph EX["EXAMPLE"]
      e1
      e2
      e3
      e4
    end
  end
  t1 --> e1["&quot;Can you give me three different versions of this?&quot;"]
  t2["Request different formats"] --> e2["&quot;Instead of a paragraph, could you present this as an interactive artifact?&quot;"]
  t3["Check Claude's confidence"] --> e3["For factual questions, ask, &quot;How confident are you about this answer?&quot;"]
  t4["Reset the conversation"] --> e4["Sometimes starting fresh gives better results than trying to correct a conversation that's gone off track"]
```

Over time, you'll develop an intuition for how to communicate effectively with all AI systems.

#### What works and what doesn't

As you apply these techniques in practice, here's some guidance to recap.

<!-- diagram from video at 10:32 ("What works and what doesn't": two columns, all cells lit, no arrows) -->
*(on screen at 10:32, all eight cells lit)*
| PATTERNS THAT WORK WELL | COMMON MISTAKES TO AVOID |
|---|---|
| Starting with a clear task overview statement | Assuming Claude can read your mind |
| Including output format specifications and examples | Overloading a single prompt or conversation with multiple unrelated tasks |
| Detailing specific task constraints or requirements | Being too vague about what success looks like |
| Providing rich and relevant background information | Not providing feedback on previous responses |

Some patterns consistently work well: starting with a clear task overview statement, including format specifications and examples, setting explicit constraints or requirements, and providing rich and relevant background information.

<!-- diagram from video at 10:36 (one cell lit, others dimmed) -->
*(on screen at 10:36, "Starting with a clear task overview statement" highlighted, all other cells dimmed)*
| PATTERNS THAT WORK WELL | COMMON MISTAKES TO AVOID |
|---|---|
| Starting with a clear task overview statement | Assuming Claude can read your mind |
| Including output format specifications and examples | Overloading a single prompt or conversation with multiple unrelated tasks |
| Detailing specific task constraints or requirements | Being too vague about what success looks like |
| Providing rich and relevant background information | Not providing feedback on previous responses |

<!-- diagram from video at 10:39 (one cell lit, others dimmed) -->
*(on screen at 10:39, "Including output format specifications and examples" highlighted, all other cells dimmed)*
| PATTERNS THAT WORK WELL | COMMON MISTAKES TO AVOID |
|---|---|
| Starting with a clear task overview statement | Assuming Claude can read your mind |
| Including output format specifications and examples | Overloading a single prompt or conversation with multiple unrelated tasks |
| Detailing specific task constraints or requirements | Being too vague about what success looks like |
| Providing rich and relevant background information | Not providing feedback on previous responses |

<!-- diagram from video at 10:42 (one cell lit, others dimmed) -->
*(on screen at 10:42, "Detailing specific task constraints or requirements" highlighted, all other cells dimmed)*
| PATTERNS THAT WORK WELL | COMMON MISTAKES TO AVOID |
|---|---|
| Starting with a clear task overview statement | Assuming Claude can read your mind |
| Including output format specifications and examples | Overloading a single prompt or conversation with multiple unrelated tasks |
| Detailing specific task constraints or requirements | Being too vague about what success looks like |
| Providing rich and relevant background information | Not providing feedback on previous responses |

<!-- diagram from video at 10:44 (one cell lit, others dimmed) -->
*(on screen at 10:44, "Providing rich and relevant background information" highlighted, all other cells dimmed)*
| PATTERNS THAT WORK WELL | COMMON MISTAKES TO AVOID |
|---|---|
| Starting with a clear task overview statement | Assuming Claude can read your mind |
| Including output format specifications and examples | Overloading a single prompt or conversation with multiple unrelated tasks |
| Detailing specific task constraints or requirements | Being too vague about what success looks like |
| Providing rich and relevant background information | Not providing feedback on previous responses |

And common mistakes to avoid are: assuming that Claude can read your mind, or overloading a single prompt or conversation with multiple unrelated tasks, being too vague about what success looks like, and not providing feedback on previous responses.

<!-- diagram from video at 10:49 (one cell lit, others dimmed) -->
*(on screen at 10:49, "Assuming Claude can read your mind" highlighted, all other cells dimmed)*
| PATTERNS THAT WORK WELL | COMMON MISTAKES TO AVOID |
|---|---|
| Starting with a clear task overview statement | Assuming Claude can read your mind |
| Including output format specifications and examples | Overloading a single prompt or conversation with multiple unrelated tasks |
| Detailing specific task constraints or requirements | Being too vague about what success looks like |
| Providing rich and relevant background information | Not providing feedback on previous responses |

<!-- diagram from video at 10:52 (one cell lit, others dimmed) -->
*(on screen at 10:52, "Overloading a single prompt or conversation with multiple unrelated tasks" highlighted, all other cells dimmed)*
| PATTERNS THAT WORK WELL | COMMON MISTAKES TO AVOID |
|---|---|
| Starting with a clear task overview statement | Assuming Claude can read your mind |
| Including output format specifications and examples | Overloading a single prompt or conversation with multiple unrelated tasks |
| Detailing specific task constraints or requirements | Being too vague about what success looks like |
| Providing rich and relevant background information | Not providing feedback on previous responses |

<!-- diagram from video at 10:56 (one cell lit, others dimmed) -->
*(on screen at 10:56, "Being too vague about what success looks like" highlighted, all other cells dimmed)*
| PATTERNS THAT WORK WELL | COMMON MISTAKES TO AVOID |
|---|---|
| Starting with a clear task overview statement | Assuming Claude can read your mind |
| Including output format specifications and examples | Overloading a single prompt or conversation with multiple unrelated tasks |
| Detailing specific task constraints or requirements | Being too vague about what success looks like |
| Providing rich and relevant background information | Not providing feedback on previous responses |

<!-- diagram from video at 10:58 (one cell lit, others dimmed) -->
*(on screen at 10:58, "Not providing feedback on previous responses" highlighted, all other cells dimmed)*
| PATTERNS THAT WORK WELL | COMMON MISTAKES TO AVOID |
|---|---|
| Starting with a clear task overview statement | Assuming Claude can read your mind |
| Including output format specifications and examples | Overloading a single prompt or conversation with multiple unrelated tasks |
| Detailing specific task constraints or requirements | Being too vague about what success looks like |
| Providing rich and relevant background information | Not providing feedback on previous responses |

#### Recap

To recap, effective communication with AI systems like Claude combines timeless human communication principles with AI-specific techniques.

<!-- diagram from video at 11:00 ("Key takeaways": 2x3 grid of tiles, no arrows) -->
```mermaid
flowchart LR
  subgraph K["Effective communication with AI combines human communication principles with AI-specific techniques such as:"]
    direction TB
    k1["Providing context"] ~~~ k4["Breaking down complex tasks"]
    k2["Offering examples"] ~~~ k5["Giving the AI space to think"]
    k3["Specifying output constraints"] ~~~ k6["Defining roles"]
  end
```

The approaches we've covered will serve you well across different AI systems. These six principles, together with the secret weapon of asking Claude for help, form a solid toolkit for applying the description competency to your AI interactions. Iteration and practice here is the key to swift improvement and mastery. Remember that prompt engineering is an evolving practice. As models improve, some specific techniques become less necessary. However, these principles of good communication are still relevant even if the way we apply them changes. Maintain a spirit of experimentation and adapt your approach based on your results.

<!-- visual at 11:25 skipped: next-lesson title slide "UP NEXT: A closer look at Discernment" beside the speaker -->
<!-- visual at 11:43 skipped: end card (partner logos, QR code, licence line) -->

**Summary:** This video explores practical skills for crafting effective prompts when working with AI assistants like Claude. We explain that prompt engineering is simply the practice of designing effective instructions for AI systems, combining familiar human communication principles with AI-specific considerations. We introduce six foundational techniques: giving context, showing examples of desired outputs, specifying constraints, breaking complex tasks into steps, asking the AI to think first, and defining the AI's role or tone. We also share troubleshooting strategies for when responses aren't quite right and highlight common patterns that lead to successful interactions.

### Key takeaways

- Effective prompting combines clear communication principles with AI-specific techniques
- Six foundational prompting techniques:
  - Give context: Be specific about what you want, why you want it, and relevant background
  - Show examples: Demonstrate the output style or format you're looking for
  - Specify constraints: Clearly define format, length, and other output requirements
  - Break complex tasks into steps: Guide the AI through multi-step reasoning
  - Ask the AI to think first: Give space for the AI to work through its process
  - Define the AI's role or tone: Specify how you want the AI to communicate
- The "secret weapon": Ask the AI itself to help improve your prompt
- Successful prompting is iterative (and perhaps also collaborative with the AI!). Expect to refine your approach based on results
- Common successful patterns include providing clear task overviews, format specifications, explicit constraints, and relevant background information

### Exercises

#### Reflection

Before moving on, take a moment to consider:

- Which of the six prompting techniques do you think would most enhance your current AI interactions?
- Think of a recent AI interaction that didn't meet your needs. Which techniques might have improved the outcome?
- How does understanding these prompting techniques connect to the Description competency from the AI Fluency Framework?

If you like, revisit Bad Prompt Makeover from the previous lesson to give these prompting principles a workout.
