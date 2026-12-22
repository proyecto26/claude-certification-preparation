# Routing workflows

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/routing-workflows · 2 min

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

When building AI applications, you'll often need different approaches for different types of user requests. A routing workflow solves this by categorizing user input first, then directing it to specialized processing pipelines.

### The Problem with One-Size-Fits-All Prompts

Consider a social media marketing tool that generates video scripts from user topics. If someone enters "programming" versus "surfing", you'd want very different outputs:

- **Programming topic** - Educational script with clear definitions, examples, and structured explanations
- **Surfing topic** - Entertainment-focused script with engaging hooks and trendy language, not technical definitions

![Video scripts for the topics Programming and Surfing, each in five timed segments from 0-3 to 25-35 seconds.](images/1580d7544598.png)

Using the same generic prompt for both topics would produce mediocre results that don't match the content's natural style.

### Setting Up Content Categories

Start by defining the different types of content your application might need to handle. For video scripts, you might use categories like:

- Entertainment
- Educational
- Comedy
- Personal vlog
- Reviews
- Storytelling

![Table giving a script generation prompt for each of the six video genres, including comedy, reviews and storytelling.](images/1fa6e445c825.png)

### Creating Specialized Prompts

For each category, write a specific prompt that captures the right tone and approach. Here's what the educational prompt might look like:

`Develop a clear, engaging script about [TOPIC] that transforms complex information into digestible insights using relatable examples and thought-provoking questions.`

Compare that to an entertainment prompt:

`Write a high-energy, culturally-relevant script about [TOPIC] using trendy language and engaging hooks that balance entertainment value with insider insights.`

### The Two-Step Process

A routing workflow uses two separate calls to Claude:

#### Step 1: Categorization

Send the user's topic to Claude with a categorization prompt asking it to classify the content type.

![User message asking Claude to categorize the video topic "Python functions", and the assistant message reply "Educational".](images/bb151a9f0e4b.png)

For example, "Python functions" would likely be categorized as "Educational".

#### Step 2: Specialized Processing

Based on Claude's categorization, use the appropriate specialized prompt to generate the actual content.

![Server sends Claude the educational prompt with Python functions as the topic, and Claude replies with a placeholder script.](images/8568c4c90e85.png)

### Routing Workflow Architecture

The general pattern looks like this:

![Routing diagram: a router sends user input to only one of three pipelines of workflow, prompt, tools, etc, described below.](images/2f9761cde059.png)

1. User provides input
2. Router (usually Claude) categorizes the request
3. Input gets forwarded to exactly one specialized pipeline
4. Each pipeline has its own workflow, prompts, or tools

### Key Benefits

- **Better output quality** - Each category gets prompts designed for that specific use case
- **Specialized tools** - Different categories can use different APIs, databases, or processing steps
- **Scalable design** - Easy to add new categories without affecting existing ones
- **Cost efficiency** - Only run the processing that's actually needed

### When to Use Routing

Routing workflows work best when:

- Your application handles distinctly different types of requests
- Different request types need different processing approaches
- You want to optimize for quality over simplicity
- You can clearly define 3-10 meaningful categories

The upfront complexity of building multiple specialized pipelines pays off with significantly better results than trying to handle everything with a single generic approach.
