# Routing workflows

> Source: https://academy.claude.com/courses/building-with-the-claude-api/routing-workflows · 5 min

### Video: Routing workflows

Our next workflow is going to show us one way of improving this social media marketing tool. So once again, we'll imagine that a user is going to enter in a topic, we're then going to produce some videos somehow, and post them to a user's social media account.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: browser-window mock-up titled "Social Media Marketing": the text below, an input field with the placeholder "Topic" and a button "Start")*

> Enter a topic and we’ll create and post videos to your social media accounts

Now, there's something I really want you to think about, about the script generation process. In other words, the actual tone and language used in these different videos.

Given two different topics, such as programming on the left-hand side, and maybe surfing on the right-hand side, we would really expect to get video scripts that are very, very different in nature.

<!-- diagram from video at 00:24 -->
```mermaid
flowchart TB
    P["Programming<br/>topic"] --> PS["Video Script<br/>(0-3 seconds)<br/>Need to organize your Python code? Avoid repetition?<br/>(3-8 seconds)<br/>Mastering Python functions is fundamental. They are reusable blocks of code designed to perform a specific task.<br/>(8-13 seconds)<br/>Functions encapsulate logic, promoting modularity and making your code easier to read, test, and maintain.<br/>(13-25 seconds)<br/>Defining a function starts with the def keyword, followed by the function name, parentheses, and a colon. The function body is indented. To execute the code inside, you simply call the function by its name.<br/>(25-35 seconds)<br/>Functions can accept inputs called parameters, defined within the parentheses. They can also return values using the return keyword. This enables them to process data and produce results"]
    S["Surfing<br/>topic"] --> SS["Video Script<br/>(0-3 seconds)<br/>Ever wondered what it feels like to ride the ocean?<br/>(3-8 seconds)<br/>To glide across the water, powered by pure nature? That's the magic of surfing.<br/>(8-13 seconds)<br/>It's more than just a sport. It's about connecting with the sea. Feeling the rhythm of the waves.<br/>(13-25 seconds)<br/>Yeah, it takes a little practice. Learning to paddle... getting a feel for the board... and timing that perfect moment to stand up.<br/>(25-35 seconds)<br/>But when you catch that wave... that feeling is incredible! Pure exhilaration."]
```

So on the left-hand side, with programming, we would want to get a lot of information, carefully explained definitions, and probably just overall a video that is meant to be educational in nature.

And if a user entered in surfing as a topic, we would probably want to get back a very different video script. Probably something that is much less educational in nature, and doesn't have a long definition on what surfing is, or anything like that. So let me show you a workflow that we could use to make sure that a given topic will result in a video script that fits the nature of that topic really well. First, we would sit down and think about all the different possible genres of videos that users might ask us to create.

So we might decide that the topics that users are going to give to us are going to fit into one of six different genres.

<!-- diagram from video at 01:05 -->
*(on screen at 01:05: slide with a two-column table)*

| Genre of Video | Script Generation Prompt |
| --- | --- |
| Entertainment | Write a high-energy, culturally-relevant script about [TOPIC] using trendy language and engaging hooks that balance entertainment value with insider insights. |
| Educational | Develop a clear, engaging script about [TOPIC] that transforms complex information into digestible insights using relatable examples and thought-provoking questions. |
| Comedy | Create a sharp, unexpected script about [TOPIC] that subverts expectations with clever observations, perfect timing, and relatable scenarios that build to satisfying punchlines. |
| Personal vlog | Write an authentic, intimate script about [TOPIC] that balances vulnerability with relatable insights, using conversational storytelling that invites viewers into your personal experience. |
| Reviews | Create a decisive, experience-based script about [TOPIC] highlighting key strengths and weaknesses with specific examples that support your clear final verdict |
| Storytelling | Write an immersive script about [TOPIC] using vivid details and strategic pacing that builds emotional connection through authentic storytelling. |

Entertainment, educational, comedy, and so on. So in our example back over here, programming might be educational, and surfing might be entertainment.

<!-- diagram from video at 01:20 -->
*(on screen at 01:20: the diagram with the "Programming" and "Surfing" video scripts is shown again for a few seconds, unchanged)*

Then for each of these different genres, we might write out a script generation prompt.

<!-- diagram from video at 01:25 -->
*(on screen at 01:25: the table "Genre of Video" / "Script Generation Prompt" is shown again, unchanged; the narrator highlights the "Educational" prompt with the mouse and later the "Entertainment" prompt)*

So if someone asks for a topic that we categorize as being educational in nature, we would ask Claude to write a script using this prompt right here. And the prompt is asking Claude to make a clear, engaging script that has some interesting examples and interesting questions and so on. If a user gives us a topic of surfing, we might categorize that as being entertainment. So then we would take this prompt right here, put in the topic as surfing and feed the whole prompt into Claude and ask Claude to write a script about surfing that maybe has some trendy language and engaging hooks and so on.

So let me show you what this entire flow would look like in practice.

<!-- diagram from video at 02:04 -->
```mermaid
flowchart LR
    S["Server"] -->|"User Message<br/>Categorize the topic of a video into one of the listed categories:<br/>&lt;topic&gt;Python functions&lt;/topic&gt;<br/><br/>&lt;categories&gt;<br/>- Educational<br/>- Entertainment<br/>- Comedy<br/>- Personal vlog<br/>- Reviews<br/>- Storytelling<br/>&lt;/categories&gt;"| C["Claude"]
    C -->|"Assistant Message<br/>Educational"| S
```

We would initially send a request off to Claude that contained just the topic that the user had entered, maybe something like Python functions, and ask Claude to categorize this topic into one of our different categories that we just came up with. In this scenario, Python functions might be most closely related to the category of educational. So then we would take this response from Claude and then make a follow-up request asking Claude to write a script that has some clear, engaging information about Python functions that has thought provoking examples.

<!-- diagram from video at 02:25 -->
```mermaid
flowchart LR
    S["Server"] -->|"User Message<br/>Develop a clear, engaging script about Python functions that transforms complex information into digestible insights using relatable examples and thought-provoking questions."| C["Claude"]
    C -->|"Assistant Message<br/>&lt;Script with a tone appropriate for an educational video about Python functions&gt;"| S
```

And then presumably we would get back some script with those different qualities and a tone appropriate for an educational video. This is an example of a routing workflow.

<!-- diagram from video at 02:40 -->
```mermaid
flowchart TB
    subgraph T["Workflow Type:<br/>Routing"]
        B1["Use an initial call to categorize the user query/task"]
        B2["Forward the query/task on to a dedicated pipeline for handling that category"]
        B3["The chosen path can be a workflow, prompt, set of tools, etc"]
    end
    U["User Input"] --> R["Router"]
    R --> W1["Workflow,<br/>Prompt,<br/>Tools, etc"]
    R --> W2["Workflow,<br/>Prompt,<br/>Tools, etc"]
    R --> W3["Workflow,<br/>Prompt,<br/>Tools, etc"]
    N["User input only sent to one"]
```

In a routing workflow, we are going to take the user's original input and feed it into a routing step. This routing step will probably be a call to Claude itself, asking Claude to categorize the user input or task in some way.

Then, depending upon Claude's answer, we are going to forward the user's input onto some very particular follow-up processing pipeline. So maybe this one right here, or this one right here, or this one right here, and so on. But probably only one of these different three. Each of these different routing options might have a different workflow implemented inside of it, or a customized prompt, or a customized set of tools that are specialized for handling the exact task that the user is asking for.

### Lesson notes

Routing workflows solve a common problem in AI applications: different types of user requests need different handling approaches. Instead of using a one-size-fits-all prompt, you can categorize incoming requests and route them to specialized processing pipelines.

### The Problem with Generic Prompts

Consider a social media marketing tool that generates video scripts from user topics. A user might enter "programming" or "surfing" as their topic, but these should produce very different types of content:

![Timed video scripts for the topics Programming and Surfing: one explains Python functions, the other celebrates surfing.](images/c861b4e4c23f.jpg)

Programming topics call for educational content with clear explanations and definitions. Surfing topics work better with entertainment-focused scripts that emphasize excitement and visual appeal. A single generic prompt can't handle both effectively.

### Setting Up Content Categories

The first step is defining the different types of content your application might need to generate. You might categorize requests into genres like:

- Entertainment - High-energy, culturally relevant content with trendy language
- Educational - Clear, engaging explanations with relatable examples
- Comedy - Sharp, unexpected content with clever observations and timing
- Personal vlog - Authentic, intimate content with conversational storytelling
- Reviews - Decisive, experience-based content highlighting strengths and weaknesses
- Storytelling - Immersive content using vivid details and emotional connection

![Table pairing each of the six video genres above with a full script generation prompt containing a "TOPIC" placeholder.](images/b0c1eaf72ed5.jpg)

Each category gets its own specialized prompt template. For example, the educational prompt might ask Claude to "develop a clear, engaging script that transforms complex information into digestible insights using relatable examples and thought-provoking questions."

### How Routing Works in Practice

The routing process happens in two steps:

1. **Categorization** - Send the user's topic to Claude with a request to categorize it into one of your predefined genres
2. **Specialized Processing** - Use the category result to select the appropriate prompt template and generate content

![The server sends the categorization prompt below as a user message and Claude returns the assistant message "Educational".](images/9e2cd80ddfae.jpg)

For example, if a user enters "Python functions" as their topic, you'd first ask Claude to categorize it:

```
Categorize the topic of a video into one of the listed categories:
<topic>Python functions</topic>

<categories>
- Educational
- Entertainment  
- Comedy
- Personal vlog
- Reviews
- Storytelling
</categories>
```



Claude responds with "Educational", so you then use the educational prompt template to generate the actual script content.

![Server sends the educational prompt about Python functions to Claude, which replies with a placeholder educational script.](images/d59a1066f096.jpg)

### Routing Workflow Architecture

A routing workflow follows this pattern:

![Diagram of a router that sends the user input to only one of three paths, each a workflow, prompt, set of tools, etc.](images/0b78f406652d.jpg)

- User input goes to a router component first
- The router categorizes the request using an initial Claude call
- Based on the category, the input gets forwarded to one specific processing pipeline
- Each pipeline can have its own workflow, prompts, or tools optimized for that category

The key insight is that user input only goes to one specialized pipeline, not all of them. This allows each pipeline to be highly optimized for its specific use case.

### When to Use Routing

Routing workflows work well when:

- Your application handles diverse types of requests that need different approaches
- You can clearly define categories that cover your use cases
- The categorization step can be handled reliably by Claude
- The performance benefit of specialized processing outweighs the overhead of the routing step

This pattern is especially valuable for customer service bots, content generation tools, and any application where the "right" response depends heavily on understanding the type of request being made.
