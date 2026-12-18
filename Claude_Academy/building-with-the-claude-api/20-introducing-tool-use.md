# Introducing tool use

> Source: https://academy.claude.com/courses/building-with-the-claude-api/introducing-tool-use · 2 min

### Video: Introducing tool use

Tools allow Claude to access information from the outside world.

<!-- visual at 00:00 skipped: title card "Tool use" on a dark background with the Anthropic wordmark, on screen for the first 18 seconds -->

Now, understanding tool use can be a little bit challenging, so in this video, I'm going to give you a really soft introduction. We are going to walk through the entire flow of tool use and understand what it's all about. I want to first begin by giving you an example of where Claude can, unfortunately, sometimes hit its limits.

Remember, by default, Claude only has access to information that it was actually trained on. So, in general, it doesn't really have any information about very recent current events.

<!-- diagram from video at 00:18 -->
```mermaid
flowchart LR
    subgraph APP[" "]
        Y["You<br/>What’s the weather in San Francisco, California?"]
        AI["AI<br/>Claude is thinking..."]
        SEND["Send"]
    end
    APP -- "What’s the weather in San Francisco, California?" --> C["Claude"]
```

As an example of this, if we had a user making use of our chatbot ask a question of something like, what's the weather in San Francisco, California right now, and sent that off to Claude, we would probably get a response back of something like, I'm sorry, but I don't have access to up-to-date weather information like that.

<!-- diagram from video at 00:48 -->
```mermaid
flowchart LR
    subgraph APP[" "]
        Y["You<br/>What’s the weather in San Francisco, California?"]
        AI["AI<br/>I’m sorry, but I don’t have access to up-to-date weather information."]
        SEND["Send"]
    end
    APP -- "Request" --> C["Claude"]
    C -- "Response" --> APP
```

To fix this and give the user a better response, we can make use of tools. Let me show you a diagram that's going to break down tools with really simple terminology. And then I'll show you another one that's going to give you an example of how we would solve this specific weather problem. Okay, so here's the entire flow that we're going to eventually implement when we start to make use of tools.

<!-- diagram from video at 01:04 -->
```mermaid
flowchart LR
    subgraph OS["Our Server"]
        RUN["We run code<br/>to get that<br/>extra data"]
    end
    OS -- "Ask a question, include instructions<br/>on how to get extra data" --> C["Claude"]
    C -- "Ask for extra data, providing specific<br/>details on what is needed" --> RUN
    RUN -- "Respond with extra requested data" --> C
    C -- "Provide a final response, augmented by<br/>the extra data" --> OS
```

We're going to send off an initial request to Claude. We're going to ask a question or maybe give Claude a task. And along with that, we're going to include instructions on how Claude can get some extra data from the outside world. Claude will then take a look at whatever question it was asked or whatever task it was given.

And it might decide that it needs to ask for some extra data. So it'll send a response back to us where it asked for some extra data. And it's going to give us some details on exactly what information it needs. Then on our server, we are going to run a little bit of code that will go and get the information that Claude asked for and then respond with that on a follow-up request back to Claude.

Now Claude has all the information it needs, in theory, to give us a response. So it will generate a final response that will be hopefully augmented or improved by that extra data. Now I'm going to show you the same exact flow, but I'm going to customize each of these little steps for this scenario where a user asks us for some current weather in a particular location. So here's what would happen.

<!-- diagram from video at 02:06 -->
```mermaid
flowchart LR
    subgraph OS["Our Server"]
        RUN["We run code<br/>that reaches<br/>out to a<br/>weather API"]
    end
    OS -- "User asks about weather. We include<br/>details on how to retrieve current<br/>weather data" --> C["Claude"]
    C -- "Claude decides to ask us to get current<br/>weather data" --> RUN
    RUN -- "Respond with current weather data" --> C
    C -- "Claude provides a final response using<br/>the weather data" --> OS
```

We would send an initial query off to Claude, and it would include a prompt where the user asks about the weather. And inside of that initial request, we're going to include details on specifically how to retrieve current weather data. Claude would take a look at the prompt and decide, hey, to answer this question, I need to get some current weather data. It sent a response back to us where we would then run some code that would reach out to some maybe third-party weather API and actually get some live details on what the current weather is for a particular location.

Once we have those details from that outside API, we would then make a follow-up request to Claude with that current weather data. And now Claude has all the information it needs. It has the original prompt along with the up-to-date weather data so it can generate a final response and send it back to us.

### Lesson notes

Tools allow Claude to access information from the outside world, extending its capabilities beyond what it learned during training. By default, Claude only knows information from its training data and can't access current events, real-time data, or external systems. Tool use solves this limitation by creating a structured way for Claude to request and receive fresh information.

### The Problem Without Tools

When users ask Claude for current information, it hits a wall. For example, if someone asks "What's the weather in San Francisco, California?" Claude has to respond with something like "I'm sorry, but I don't have access to up-to-date weather information."

![A chat app asks Claude about the weather in San Francisco, and Claude replies that it has no up-to-date weather information.](images/7a5609785587.png)

This creates a frustrating user experience when people need real-time data that Claude could theoretically help with if it just had access to current information.

### How Tool Use Works

Tool use follows a specific back-and-forth pattern between your application and Claude. Here's the complete flow:

![Diagram of the four messages exchanged between our server and Claude during tool use, described step by step below.](images/8d6e5b5237ac.png)

1. **Initial Request:** You send Claude a question along with instructions on how to get extra data from external sources
2. **Tool Request:** Claude analyzes the question and decides it needs additional information, then asks for specific details about what data it needs
3. **Data Retrieval:** Your server runs code to fetch the requested information from external APIs or databases
4. **Final Response:** You send the retrieved data back to Claude, which then generates a complete response using both the original question and the fresh data

### Weather Example in Practice

Let's see how this works with the weather question. The process becomes much more specific:

![Diagram of the four messages between our server and Claude for a weather query, described step by step below.](images/b2048973b52d.png)

When a user asks about current weather, you include instructions in your prompt about how to retrieve weather data. Claude recognizes it needs current information and requests weather data for the specific location. Your server then calls a weather API to get real-time conditions and sends that data back to Claude. Finally, Claude combines the fresh weather data with the user's question to provide an accurate, current response.

### Key Benefits

- **Real-time Information:** Access current data that wasn't available during Claude's training
- **External System Integration:** Connect Claude to databases, APIs, and other services
- **Dynamic Responses:** Provide answers based on the latest available information
- **Structured Interaction:** Claude knows exactly what information it needs and how to ask for it

Tool use transforms Claude from a static knowledge base into a dynamic assistant that can work with live data. This opens up possibilities for building applications that need current information, whether that's weather data, stock prices, database queries, or any other real-time information your users might need.
