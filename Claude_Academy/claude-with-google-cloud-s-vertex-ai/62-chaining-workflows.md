# Chaining workflows

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/chaining-workflows · 3 min

### Video: Chaining workflows

The next workflow that we're going to take a look at is going to seem a little bit obvious and simple, but trust me, this actually ends up being one of the most useful workflows around, specifically in one particular situation that you're going to run into very often. Let's change up our application a little bit once again. We'll imagine that we are building a social media marketing tool.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: browser-window mock-up titled "Social Media Marketing": the text below, an input field with the placeholder "Topic" and a button "Start")*

> Enter a topic and we’ll create and post videos to your social media accounts

Users will be asked to enter a topic for when their social media accounts, kind of what the focus of their account is. Then the goal of our application is to generate and post some videos to their account. So here's how we might actually implement this.

<!-- diagram from video at 00:40 -->
```mermaid
flowchart TB
    T["Workflow to automate<br/>the creation and posting<br/>of videos to social media"]
    S1["Find related trending topics on Twitter"]
    S2["Select the most interesting topic"]
    S3["Research the topic"]
    S4["Write a script for a short format video"]
    S5["Use an AI avatar and text to speech to create a video"]
    S6["Post the video to social media"]
    S1 ~~~ S2 ~~~ S3 ~~~ S4 ~~~ S5 ~~~ S6
    S2 ~~~ N2["Use Claude<br/>here"]
    S3 ~~~ N3["Use Claude<br/>here"]
    S4 ~~~ N4["Use Claude<br/>here"]
```

*(on screen: the steps are stacked boxes with one arrow running down beside them, first to last; there are no arrows between consecutive boxes)*

We don't really need a fancy agent with a ton of fancy tools to implement this.

We can build out a workflow that will just go through a series of predefined steps one by one. So in step one, we might take whatever topic the user entered into that form and do a search for trending topics on Twitter. We could then take the list of topics and feed them all into Claude and ask Claude to select the most interesting topic. Then we could do a follow-up request to Claude, asking it to do some web research on the topic.

Then once the research is complete, we could ask Claude to write a script for a short format video. Once we have the script, we could then use an AI avatar and some text-to-speech program to create an actual video, and finally post that video off to social media. This is an example of a chaining workflow.

<!-- diagram from video at 01:17 -->
```mermaid
flowchart TB
    subgraph T["Workflow Type:<br/>Chaining"]
        B1["Split a large task into smaller non-parallelizable subtasks"]
        B2["Optionally, do non-LLM processing in between each task"]
        B3["Useful for keeping Claude focused on one aspect of the overall task"]
    end
    I["Input"] --> P1["Processing Task #35;1"] --> P2["Processing Task #35;2"] --> P3["Processing Task #35;3"] --> O["Output"]
```

In a chaining workflow, we take one large task, which was initially to generate some videos and post them to social media, and we break it up into a series of distinct steps.

In our case, the subtasks were the individual calls that we sent off to Claude.

<!-- diagram from video at 01:21 -->
*(on screen at 01:21: the timeline slide "Workflow to automate the creation and posting of videos to social media" is shown again, unchanged; the narrator selects the three steps marked "Use Claude here" with the mouse)*

We could have attempted to accomplish all three of these tasks inside of a single call off to Claude. So we could have just fed in a list of topics to Claude, asked it to select the most interesting topic, and research the topic, and write a script inside of a single prompt. But by breaking this up into three separate calls, we allow Claude to focus on just one individual task at a time.

Now, like I said, this probably seems like a kind of simple and obvious workflow, maybe not even worth discussing, because it might be something you've already implemented in the past. But there's one very particular reason that I point out this workflow in particular, because it actually ends up being one of the most important workflows to understand to get quality outputs out of Claude consistently when using rather large prompts.

<!-- diagram from video at 02:06 -->
*(on screen at 02:06: the slide "Workflow Type: Chaining" is shown again, unchanged)*

So let me walk you through a little scenario. You might not have encountered this before, but I can almost guarantee you that you will at some point in time.

Let's imagine that you are making use of Claude to write a article on some given topic.

<!-- diagram from video at 02:21 -->
*(on screen at 02:21: sequence diagram; the text of the "User Message" is given in full below it; its last three constraints are in bold on the slide)*

```mermaid
flowchart LR
    S["Server"] -->|"User Message"| C["Claude"]
```

```text
Write a comprehensive, high-quality article on a particular programming
technique, suitable for publication on a reputable technical blog or
documentation platform.

The programming technique you are required to write about is:
<article_subject>
${article_subject}
</article_subject>

CONSTRAINTS (ABSOLUTELY DO NOT DO THE FOLLOWING):
● DO NOT simply define the term and stop. The article must be
  comprehensive and cover all sections of the required structure.
● DO NOT use overly simplistic language throughout; while explaining basic
  concepts is necessary, the article should also cater to more experienced
  readers.
● DO NOT use a condescending or overly technical tone that alienates
  readers.
● DO NOT include personal opinions or anecdotes that are not directly
  relevant to explaining the technique.
● DO NOT mention or discuss the fact that you are an AI or a language
  model. Write as if you are a human expert technical writer.
● DO NOT use emojis!
● DO NOT use cliched or cringey writing!
```

You might initially just send in a very simple prompt to Claude and ask it to write an article, and then you might get back some results. And although it might be okay, there might be some aspects to it that you don't like. So you might initially find that Claude might be mentioning the fact that it is an AI authoring the article, which you probably don't want.

It might make excessive use of emojis, which you might not want. And it might use a little bit cliched language all over the place, which again, you might not want. And so over time, as you start to develop this prompt, you might eventually set up a big long list of things that you tell Claude to just not do it all. But inevitably, Claude might eventually, no matter how many times you repeat these items, Claude might give you back a response that seems to somehow always use emojis, mention the fact that it has been written by an AI, and just generally have kind of a cringy, non-professional tone to it.

<!-- diagram from video at 03:06 -->
*(on screen at 03:06: the same diagram with the answer; the text of the "Assistant Message" is given in full below it (emojis as far as they can be read in the frame); the video then switches a few times between this diagram and the long-prompt diagram)*

```mermaid
flowchart LR
    S["Server"] -->|"User Message<br/>&lt;Long Prompt&gt;"| C["Claude"]
    C -->|"Assistant Message"| S
```

```text
🤖✨ Unleashing the Magic of Python Functions! ✨🐍

Hello, future coders and curious minds! 👋 It's your friendly neighborhood AI
assistant here, ready to guide you through one of the most fundamental and powerful
concepts in Python: Functions! 🎉 I've processed countless lines of code and
documentation, and trust me, understanding functions is like unlocking a superpower!
💪 Let's dive in! 🚀

Intro: What's the Deal with Functions Anyway? 🤔

Ever found yourself writing the same lines of code over and over? 😩 Maybe
calculating a discount, formatting a date, or validating user input? Copy-pasting code
is messy, hard to update, and makes your programs look like a spaghetti monster! 🍝
That's where functions come to the rescue! ✨ They are like mini-programs or
reusable blocks of code that perform a specific task. Think of them as tools in your
coding toolkit! 🛠️ My AI brain sees patterns everywhere, and functions are the
ultimate pattern-recognition-and-reuse mechanism! 🧠
```

And Claude might persist in writing an article like this, no matter how many times you repeat these constraints or things that Claude should not do. So to address this problem, you can use a very simple prompt chaining workflow. Here's what you might do. You might feed in that initial long prompt that has all these constraints in it, and then just accept that you are going to get back some initial article that doesn't really fit the bill of what you're looking for.

Claude might inevitably decide to violate some of those different constraints that you laid out. To fix those issues, you could then make a follow-up request back to Claude, providing the article that Claude just wrote.

<!-- diagram from video at 03:50 -->
```mermaid
flowchart LR
    S["Server"] -->|"User Message<br/>&lt;Long Prompt&gt;"| C["Claude"]
    C -->|"Assistant Message<br/>&lt;Response that violates many constraints from the original message&gt;"| S
    S -->|"User Message<br/>Revise the article provided below.<br/>&lt;article&gt;<br/>{article}<br/>&lt;/article&gt;<br/>Follow these steps to rewrite the article:<br/>1. Identify any location where the text identifies the author as an AI and remove them.<br/>2. Find and remove all emojis<br/>3. Locate any cringey writing and replace it with text that would be written by a technical writer"| C
```

And underneath the article, you could ask Claude to rewrite the article in some particular way. So you could say, find any location where the author identifies as an AI and remove that mention, find and remove all emojis, and then write the text in a way that a professional technical writer would do it.

By using this chaining workflow and breaking the task up into multiple steps, you allow Claude to focus much more on each individual task presented to it. So even though it might not really satisfy all the requirements you put into the long prompt originally, the follow-up prompt allows Claude to focus on just the restrictions that you really care about. And it will hopefully rewrite the article in a style that you are really looking for. So once again, even though prompt chaining seems like something kind of obvious and simple, this does end up being something that you're going to use rather often.

Anytime that you have a task for Claude with many constraints and Claude doesn't seem to be always following those constraints as much as you might expect.

<!-- diagram from video at 04:36 -->
*(on screen at 04:36: the slide "Workflow Type: Chaining" is shown once more, unchanged, to the end of the video)*

### Lesson notes

Chaining workflows might seem obvious at first, but they're actually one of the most useful patterns you'll encounter when working with Claude. This approach becomes especially valuable when dealing with complex tasks or when Claude isn't consistently following all your constraints.

### What is Chaining?

A chaining workflow breaks down one large task into smaller, sequential subtasks. Instead of asking Claude to handle everything at once, you split the work across multiple focused requests.

![Timeline of six ordered steps to create and post a video to social media, three of them using Claude, listed below.](images/960cab5fe28e.png)

Here's a practical example: imagine building a social media marketing tool that creates and posts videos. Rather than one massive prompt, you could chain together these steps:

- Find related trending topics on Twitter
- Select the most interesting topic (using Claude)
- Research the topic (using Claude)
- Write a script for a short format video (using Claude)
- Use an AI avatar and text-to-speech to create a video
- Post the video to social media

![Chaining diagram in which "Input" flows through "Processing Task 1", "Processing Task 2" and "Processing Task 3" to "Output".](images/8ca072ea4c77.png)

The key benefits of this approach:

- Split large tasks into smaller, non-parallelizable subtasks
- Optionally do non-LLM processing between each task
- Keep Claude focused on one aspect of the overall task

![Chaining diagram in which "Input" flows through "Processing Task 1", "Processing Task 2" and "Processing Task 3" to "Output".](images/0fb97ecea57e.png)

### The Real-World Problem Chaining Solves

Here's where chaining becomes invaluable: dealing with constraint violations in complex prompts.

Picture this scenario: you're using Claude to write technical articles. You start with a simple prompt, but the output isn't quite right. Claude might mention it's an AI, use too many emojis, or write in a cringey tone. So you add constraints to your prompt.

![User message to Claude: write an article on a programming technique, plus DO NOT constraints such as no condescending tone.](images/0f5e3145bbaf.png)

Over time, your prompt grows into a long list of "DO NOT" instructions. But no matter how many constraints you add, Claude sometimes still violates them - using emojis, mentioning it's an AI, or maintaining that unprofessional tone.

![User message passed from the server to Claude: write an article on a programming technique, then seven "DO NOT" constraints.](images/0e81d5ce6ea3.png)

### The Chaining Solution

Instead of fighting this in one massive prompt, use a two-step chaining approach:

1. **First request:** Send your original prompt with all constraints, accepting that you'll get an imperfect article
2. **Second request:** Ask Claude to revise the article with specific, focused instructions

![Server sends a long prompt, Claude replies violating many constraints, then the server sends the revise prompt shown below.](images/147398a37e72.png)

Your follow-up prompt might look like:

`Revise the article provided below. Follow these steps to rewrite the article: 1. Identify any location where the text identifies the author as an AI and remove them 2. Find and remove all emojis 3. Locate any cringey writing and replace it with text that would be written by a technical writer`

This approach works because it allows Claude to focus on one specific aspect at a time. Even if the initial response doesn't satisfy all your requirements, the follow-up prompt gives Claude a clear, focused task for improvement.

### When to Use Chaining

Chaining workflows are particularly useful when:

- You have a complex task with many constraints
- Claude isn't consistently following all your requirements
- You want to process or validate outputs between steps
- You need to maintain focus on specific aspects of a larger task

While it might seem like extra work, chaining often produces more reliable results than trying to cram everything into a single, complex prompt. It's a pattern you'll find yourself reaching for regularly as you build more sophisticated Claude-powered applications.
