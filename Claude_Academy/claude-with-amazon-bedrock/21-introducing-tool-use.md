# Introducing tool use

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/introducing-tool-use · 2 min

### Video: Introducing tool use

Tools allow Claude to access information from the outside world. Now, understanding tool use can be a little bit challenging, so in this video, I'm going to give you a really soft introduction. We are going to walk through the entire flow of tool use and understand what it's all about. I want to first begin by giving you an example of where Claude can, unfortunately, sometimes hit its limits.

Remember, by default, Claude only has access to information that it was actually trained on. So, in general, it doesn't really have any information about very recent current events. As an example of this, if we had a user making use of our chatbot ask a question of something like, what's the weather in San Francisco, California right now, and sent that off to Claude, we would probably get a response back of something like, I'm sorry, but I don't have access to up-to-date weather information like that.

To fix this and give the user a better response, we can make use of tools. Let me show you a diagram that's going to break down tools with really simple terminology. And then I'll show you another one that's going to give you an example of how we would solve this specific weather problem. Okay, so here's the entire flow that we're going to eventually implement when we start to make use of tools.

We're going to send off an initial request to Claude. We're going to ask a question or maybe give Claude a task. And along with that, we're going to include instructions on how Claude can get some extra data from the outside world. Claude will then take a look at whatever question it was asked or whatever task it was given, and it might decide that it needs to ask for some extra data.

So it'll send a response back to us where it asked for some extra data, and it's going to give us some details on exactly what information it needs. Then on our server, we are going to run a little bit of code that will go and get the information that Claude asked for, and then respond with that on a follow-up request back to Claude. Now Claude has all the information it needs, in theory, to give us a response. So it will generate a final response that will be hopefully augmented or improved by that extra data.

Now I'm going to show you the same exact flow, but I'm going to customize each of these little steps for this scenario where a user asks us for some current weather in a particular location. So here's what would happen. We would send an initial query off to Claude, and it would include a prompt where the user asks about the weather. And inside of that initial request, we're going to include details on specifically how to retrieve current weather data.

Claude would take a look at the prompt and decide, hey, to answer this question, I need to get some current weather data. It sent a response back to us where we would then run some code that would reach out to some maybe third-party weather API and actually get some live details on what the current weather is for a particular location. Once we have those details from that outside API, we would then make a follow-up request to Claude with that current weather data. And now Claude has all the information it needs.

It has the original prompt along with the up-to-date weather data so it can generate a final response and send it back to us. Now, if this entire process seems really simple, that's fantastic. And if it seems really confusing, that's totally fine as well. As I mentioned earlier, understanding tool use can be a little bit challenging.

And I think one of the reasons for that is that there's a really big disconnect between the order in which things actually occur, so like this diagram you see right here, and the actual code that we write to implement this process. You see, each of these different steps needs to be implemented with some actual code that you and I write. And it turns out that the way we actually often structure our code inside of real projects doesn't quite match this flow. So we end up kind of jumping all over the place.

We very often start off by first writing a tool function, and then we go up to writing out the JSON schema spec, and then we might actually handle the actual tool use part in a tool result, and then actually go back and make sure that we include the original JSON schema spec with a request. So very often we end up jumping all around as we implement this stuff, and that tends to be a big reason on why this ends up being complicated. So in the coming videos, when we start to implement tool use ourself in a Jupyter notebook, I'm going to do my best to come back to this diagram rather frequently and make sure it's really clear what piece of the puzzle we are currently implementing.

### Lesson notes

Tools allow Claude to access information from the outside world, solving one of its key limitations. By default, Claude only has access to information it was trained on, which means it can't provide current information like today's weather or recent news.

![A chat app asks Claude about the weather in San Francisco, and Claude replies that it has no up-to-date weather information.](images/7692955293ff.png)

When a user asks "What's the weather in San Francisco, California?" Claude will typically respond with "I'm sorry, but I don't have access to up-to-date weather information." Tools fix this problem by creating a bridge between Claude and external data sources.

### How Tool Use Works

The tool use process follows a specific flow that involves multiple back-and-forth communications between your server and Claude:

![Diagram of the four messages exchanged between our server and Claude during tool use, described step by step below.](images/8d6e5b5237ac.png)

1. **Initial Request:** You send Claude a question along with instructions on how to get extra data
2. **Tool Request:** Claude analyzes the question and asks for specific external data it needs
3. **Data Retrieval:** Your server runs code to fetch the requested information
4. **Final Response:** Claude uses the external data to provide a complete, informed answer

### Weather Example in Practice

Here's how the tool use flow works for a weather query:

![Diagram of the four messages between our server and Claude for a weather query, described step by step below.](images/4e315ccb2014.png)

When a user asks about weather, you include details on how to retrieve current weather data in your initial request to Claude. Claude recognizes it needs current weather information and asks your server to get it. Your server calls a weather API, retrieves the live data, and sends it back to Claude. Finally, Claude combines the original question with the fresh weather data to provide an accurate, current response.

### Implementation Challenges

Tool use can feel confusing because there's a disconnect between the logical flow and how you actually write the code. The implementation doesn't follow the same order as the conceptual steps:

![Tool use flow marked with the code for each step, in order: JSON schema, ToolUse part, tool function, ToolResult part.](images/ce61ec2a1c32.png)

In practice, you often need to:

- Write the tool function first
- Create a JSON schema specification
- Handle the ToolUse and ToolResult parts
- Include the schema with your request

This jumping around between different parts of the implementation is why tool use initially seems complex. The key is understanding that each step in the logical flow requires specific code components that you'll build in a different order than they execute.

In the following videos, we'll implement tool use step by step, frequently referencing this flow diagram to keep track of which piece we're currently building.
