# Agents and tools

> Source: https://academy.claude.com/courses/building-with-the-claude-api/agents-and-tools · 3 min

### Video: Agents and tools

Now that we have taken a look at several different workflows, we are going to pivot and start to discuss agents.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart TB
    subgraph A["Agents"]
        B1["We give Claude a goal and a reasonably abstract set of tools"]
        B2["Claude formulates a goal (stated or unstated) on how to use those tools to achieve the goal"]
        B3["Our goal is to reliably and economically complete tasks: this is often harder to do with agents"]
        B4["Agent flexibility allows for more flexible UX"]
    end
    G["Goal"] --> C["Claude"]
    T["Tools"] --> C
    C --> P["Plan to that will use the<br/>provided the tools to achieve<br/>the goal"]
```

Understanding agents is easiest if you think back to workflows, specifically when we would actually use them. Workflows were most effective when we knew the precise series of steps required to complete a given task. Agents, on the other hand, are more effective when we don't really know exactly what steps are required.

So in these scenarios, we give Claude a task and a set of tools, and then we rely upon Claude to create a plan to complete the task using the given tools. This flexibility around agents is what makes them really attractive for building. The thought process is that you can make an agent, make sure it works reasonably well, and then the agent can solve a wide variety of different tasks. However, there are some major drawbacks to this approach, which we will discuss in a little bit.

A key aspect of agents is their ability to make use of tools in different combinations. So to help you understand this, I want to think back to an earlier example that we went through earlier on inside this course, where we put together three different tools.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: slide "Tools make the agent", subtitle "We are relying upon Claude’s abilities to combine different tools", with this table)*

| Name | Description |
| --- | --- |
| get_current_datetime | Get the current datetime as a string |
| add_duration_to_datetime | Add a specified duration to a provided datetime string and return the result |
| set_reminder | Set a reminder at a particular datetime |

We created tools like get current date time, add duration to date time, and set reminder. Each of these tools were rather simple in nature, but Claude was able to combine them in different kind of surprising ways to achieve a wide variety of different tasks that we might not really have planned out ahead of time.

Let me show you some examples.

<!-- diagram from video at 01:18 -->
```mermaid
flowchart LR
    subgraph TK["Task"]
        T1["What’s the time?"]
        T2["What day of the week is it<br/>in 11 days?"]
        T3["Set a reminder for March<br/>21, 2030 at 8AM"]
        T4["What day will my 1000th<br/>birthday be on?"]
        T5["Set a reminder to go to the<br/>gym next Wednesday"]
        T6["When does my 90-day<br/>warranty expire?"]
    end
    subgraph TC["Tool Calls"]
        A1["get_current_datetime"]
        B1["get_current_datetime"] --> B2["add_duration_to_datetime"]
        C1["set_reminder"]
        D1["add_duration_to_datetime"]
        E1["get_current_datetime"] --> E2["add_duration_to_datetime"] --> E3["set_reminder"]
        F1["Claude: When did you<br/>obtain the warranty?"] --> F2["add_duration_to_datetime"]
    end
    T1 --> A1
    T2 --> B1
    T3 --> C1
    T4 --> D1
    T5 --> E1
    T6 --> F1
```

So on the left-hand side of this diagram, I've got some example tasks that we could feed into Claude along with those three different tools. And then on the right-hand portion is a series of different tool calls that Claude might make to complete the given task. So for example, if we ask Claude what's the given time, easy enough, Claude can just call the get current date time tool by itself and answer the question.

If we ask Claude what day of the week is in 11 days, it could first call get current date time and then add duration to date time. If we ask Claude to say, set a reminder to go to the gym next Wednesday, Claude could first figure out the current day of the week, add a duration onto it, and then set a reminder for that particular day. Finally, Claude can also figure out when it needs some extra information in order to successfully call a tool. So if a user asked, when does my 90-day warranty expire, well, there's really no guarantee that the user got the warranty today.

So Claude might first ask the user for a bit of extra information, particularly when they actually obtained the warranty. And once the user gives them that information, then Claude can call add duration to date time and figure out when the warranty will expire. These are all examples of ways in which Claude can take a set of tools and combine them together in an interesting fashion in order to solve a given task. And this is going to lead us into our first big lesson or understanding around agents.

And that is that the set of tools that we provide to an agent need to be reasonably abstract.

<!-- diagram from video at 02:34 -->
```mermaid
flowchart LR
    HD["Tools should be abstract"]
    subgraph H["Tools available to Claude Code"]
        direction TB
        T1["Bash<br/>Run commands"]
        T2["Glob<br/>Find files"]
        T3["Grep<br/>Search file contents"]
        T4["LS<br/>List files"]
        T5["Read<br/>Read a file"]
        T6["Write<br/>Create a file"]
        T7["Edit<br/>Edit a file"]
        T8["WebFetch<br/>Fetch a URL"]
    end
    subgraph N["Tools that Claude Code does not have"]
        direction TB
        N1["Refactor<br/>Refactor the given file, extracting reusable code where possible"]
        N2["Run Tests<br/>Discover and execute tests in the project"]
        N3["Create Migration<br/>Creates a database migration with the specified schema"]
        N4["Install Dependencies<br/>Installs all dependencies for the project based on the environment"]
    end
```

And a great example of this, and to help you understand what I really mean here by abstract, is to go back and look at Claude Code and specifically some of the tools that are provided to it. Claude Code gets access to a very small set of abstract tools. And when I say abstract, I mean generic or general or kind of vague in purpose.

They are not hyper-specialized in any way. So Claude Code gets access to tools like Bash in order to run commands, webfetch to fetch a URL, write to create a file, and so on. And Claude Code can figure out how to modify and add features to an existing code base in really amazing ways by combining together these different tools. Claude Code does not have access to hyper-specialized tools that just fulfill one very specific task in one specific scenario.

So, for example, on the right-hand side of this diagram, these are all tools that Claude Code notably does not have. So there is no refactor tool that will just magically refactor a file. Instead, Claude Code should figure out how to make use of the tools on the left-hand side in order to refactor something. Likewise, there is no install dependencies tool.

Instead, Claude Code needs to read files to understand the project configuration and then run the Bash tool to run the appropriate command to install the dependencies. The lesson that we can take from this is that whenever we create an agent, we want to make sure that we provide reasonably abstract tools that Claude can somehow figure out how to piece together in order to achieve some goal.

<!-- diagram from video at 03:52 -->
*(on screen at 03:52: slide "Best practice: Provide reasonably abstract tools that Claude can combine together", with a table captioned "Tools for a Social Media Video Agent")*

| Name | Description |
| --- | --- |
| bash | Provides access to FFMPEG, a CLI tool that can stitch together images and sound to form a video |
| generate_image | Generate an image based upon a prompt |
| text_to_speech | Converts written text into spoken audio |
| post_media | Posts text, images, or videos to a social media account |

So, for example, if we go back to our example of building some kind of social media video creation agent, we might provide four different tools. One might be Bash, which would give it access to FF Impeg.

That's a commonly used CLI tool that you can use to generate videos, given some input images or videos or text or audio and so on. We might also give it a generate image tool, a text-to-speech tool just to augment the video generation process, and then finally a post media tool so that it can take the generate content, whatever it made, and post that content to a social media account. Claude can use that set of tools in rather unexpected ways.

<!-- diagram from video at 04:34 -->
*(on screen at 04:34: two browser-window mock-ups side by side, both titled "Marketing Agent", each with chat bubbles, an empty input field and a "Send" button; left window in the first column, right window in the second)*

| Marketing Agent | Marketing Agent |
| --- | --- |
| **You**: Create and post a video on Python programming | **You**: I want you to make a video on Python, but first I want to pick out an initial image for the video. |
| **AI**: OK, I will create and post the video | **AI**: Sure! Does this one work? *(a small picture of code on a dark screen)* |

So, for example, it would enable a flow like what you see on the left-hand side, where a user might chat with our agent and ask it to create and post a video on Python programming.

But this set of tools might also allow for more dynamic interactions with the user. For example, on the right-hand side, a user might ask for a video, but first ask the agent to generate a sample cover image to use in the video. Then our agent could first generate an image, show it to the user, get the user's approval, and then go into the video generation process.

### Lesson notes

Agents represent a shift from the structured workflows we've been working with. While workflows are perfect when you know the exact steps needed to complete a task, agents shine when you're not sure what those steps should be. Instead of defining a rigid sequence, you give Claude a goal and a set of tools, then let it figure out how to combine those tools to achieve the objective.

![Goal and tools feed into Claude, which plans to use them; reliable, economical task completion is often harder with agents.](images/8478d80427e9.jpg)

This flexibility makes agents attractive for building applications that need to handle varied, unpredictable tasks. You can create an agent once, ensure it works reasonably well, and then deploy it to solve a wide range of problems. However, this flexibility comes with trade-offs in reliability and cost that we'll explore later.

### How Tools Make the Agent

The real power of agents lies in their ability to combine simple tools in unexpected ways. Consider a basic set of datetime tools:

![Table of the three datetime tools listed below, under the point that we rely on Claude to combine different tools.](images/7d814984b14a.jpg)

- `get_current_datetime` - Gets the current date and time
- `add_duration_to_datetime` - Adds time to a given date
- `set_reminder` - Creates a reminder for a specific time

These tools seem simple individually, but Claude can chain them together to handle surprisingly complex requests:

![Six tasks mapped to tool chains, such as a dated reminder to set_reminder and a 1000th birthday to add_duration_to_datetime.](images/7c1d89fa8e71.jpg)

For "What's the time?", Claude simply calls `get_current_datetime`. But for "What day of the week is it in 11 days?", it chains `get_current_datetime` followed by `add_duration_to_datetime`. For setting a gym reminder next Wednesday, it might use all three tools in sequence.

Claude can even recognize when it needs more information. If you ask "When does my 90-day warranty expire?", it knows to ask when you purchased the item before calculating the expiration date.

### Tools Should Be Abstract

The key insight for building effective agents is providing reasonably abstract tools rather than hyper-specialized ones. Claude Code demonstrates this principle perfectly.

![Tools Claude Code has, including LS and WebFetch, versus tools it does not have such as Run Tests and Create Migration.](images/4f6caa40d08b.jpg)

Claude Code has access to generic, flexible tools like:

- `bash` - Run any command
- `read` - Read any file
- `write` - Create any file
- `edit` - Modify files
- `glob` - Find files
- `grep` - Search file contents

It notably doesn't have specialized tools like "refactor code" or "install dependencies." Instead, Claude figures out how to use the basic tools to accomplish these complex tasks. This abstraction allows it to handle countless programming scenarios that the developers never explicitly planned for.

### Best Practice: Combinable Tools

When designing agents, provide tools that Claude can combine in creative ways. For example, a social media video agent might include:

![The four tools for a social media video agent: bash, generate_image, text_to_speech and post_media, listed below.](images/39ba419929e6.jpg)

- `bash` - Access to FFMPEG for video processing
- `generate_image` - Create images from prompts
- `text_to_speech` - Convert text to audio
- `post_media` - Upload content to social platforms

This tool set enables both simple workflows (create and post a video) and more interactive experiences where the agent might generate a sample image first, get user approval, then proceed with video creation.

![Two Marketing Agent chats: one to create and post a Python video, one where the agent offers an image and asks if it works.](images/0980bf9ff221.jpg)

The agent can adapt its approach based on user feedback and preferences, something that would be difficult to achieve with a rigid workflow. This flexibility is what makes agents powerful for building dynamic, user-responsive applications.
