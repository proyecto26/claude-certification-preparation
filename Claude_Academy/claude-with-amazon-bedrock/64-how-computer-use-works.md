# How Computer Use works

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/how-computer-use-works · 3 min

### Video: How Computer Use works

Now that we have seen a demonstration of computer use, let's get a better understanding of how computer use actually works behind the scenes. To help you understand computer use, we're going to first get a quick reminder on how tool use works with Claude. So whenever we want to use a tool, we will make a request off to Claude, including a user message and some tool schema. This tool schema describes some additional functionality that we want to expose to Claude.

So in this example, I might send across a tool schema of something like git weather that would presumably allow Claude to fetch some weather in a particular location, like maybe San Francisco. Claude is going to take a look at the user's message and realize that it can't really answer the question by itself. So it's going to decide to use that git weather tool. To use the tool, Claude will respond with a tool use part.

So this will have a tool use ID, a name, and some input that it wants to feed into the tool. In this case, it would probably be a location of San Francisco. Then our server is going to have some amount of code, written by you and me, that will receive that location and then return the current weather at that spot. We're then going to take that result and send it back to Claude inside of a tool result part.

So we can summarize this entire process in a diagram like this. We initially send Claude some kind of question and a list of tools. Claude decides to use a tool. We run some code or do something on Claude's behalf and then send the result back to Claude.

It turns out that computer use follows the exact same flow because computer use itself is actually implemented with this exact same tool system. So here's how computer use actually works. We send a request off to Claude that includes a very special tool schema. The schema we send is very small.

It's exactly what you see on the left-hand side. And it doesn't match the typical structure of a tool schema. Behind the scenes, this schema will be expanded into a much, much larger structure like the one you see on the right. And this larger structure is what actually gets fed into Claude.

This large schema tells Claude that it can call an action function and that the action function takes arguments like mouse move, left click, screenshot, and more. Claude might then decide to make use of that tool in some way. So it will send a tool use part back to us. Remember what we saw a moment ago with the get weather function.

Whenever Claude decides to use a tool, it is up to us, the developers, to actually fulfill Claude's tool use request in some way. So to simulate a computing environment for Claude, we can set up a Docker container running some program that can programmatically execute key presses and mouse movements. Once we execute the requested key press or mouse movement, we then send a response back to Claude. So to summarize, this is exactly what's going on behind the scenes with computer use.

Claude isn't actually directly manipulating a computer. Instead, computer use is implemented using the tool system. And it is up to us to provide the actual computing environment. The last thing I'd like to do is tell you how you can get started with computer use on your own.

Luckily, you do not have to create that Docker container from scratch on your own. Anthropik has already implemented a reference implementation. This is a Docker container that already contains code to receive tool requests from Claude and execute programmatic mouse movements and key presses inside of the container. I've provided a link to the reference implementation on the left-hand side.

Setting up this implementation is really easy. All you need to do is get a Docker implementation. You might already have one installed. You then also need a local AWS profile.

And once you have both of those, you'll execute a simple Docker command, and that's going to give you access to the same interface I showed you just a moment ago. You can then chat directly with Claude on the left-hand side of the screen and test out Claude's computer use functionality.

### Lesson notes

Computer use in Claude works exactly like regular tool use - it's built on the same foundation you're already familiar with. The key difference is that instead of calling a weather API or database function, Claude is making requests to control a computer interface.

### Tool Use Refresher

Before diving into computer use, let's quickly review how standard tool use works. When you want Claude to use a tool, you send a request that includes both a user message and a tool schema. The tool schema describes the additional functionality you want to expose to Claude.

![Our server sends Claude the message "What's the weather in San Francisco?" and the get_weather_schema tool schema.](images/f4d077c8292d.png)

Here's the typical flow:

1. You send Claude a question along with available tool schemas
2. Claude analyzes the request and decides it needs to use a tool
3. Claude responds with a tool use request containing the tool name and required inputs
4. Your server executes the tool function and returns the result
5. You send the tool result back to Claude

![Our server sends get_weather_schema; Claude replies with a toolUse naming get_weather, and our function returns "Sunny".](images/d9d83a605631.png)

For example, if you ask about weather in San Francisco, Claude might call a `get_weather` function with the location parameter, your server fetches the weather data, and you return the result to Claude.

![Our server asks Claude a question with a list of tools, Claude decides to use a tool, we run code and send the result back.](images/b58e95288655.png)

### Computer Use: Same Flow, Different Tool

Computer use follows this exact same pattern. The difference is in what the "tool" actually does - instead of fetching weather data, it simulates computer interactions like mouse clicks and keyboard input.

![Three messages between our server and Claude for a tool that operates a computer, run in a Docker container with Firefox.](images/7c359ef8d771.png)

When you enable computer use, you send Claude a special tool schema that gets automatically expanded behind the scenes. What starts as a simple schema on your end becomes a comprehensive interface that tells Claude it can perform actions like:

- Mouse movements and clicks
- Keyboard input and key combinations
- Taking screenshots
- Scrolling and other interface interactions

![Our small computer_20250124 schema expands into a long one with action, coordinate, duration and text properties.](images/3cb7af73c4a2.png)

The tool schema you send is minimal, but it automatically converts into a detailed specification that includes all the computer interaction capabilities Claude needs.

![Minimal computer tool schema with display size, expanded into "action", "coordinate", "duration" and "text" properties.](images/106668c3e02c.png)

### The Technical Implementation

To make computer use work, you need a computing environment that can programmatically execute the actions Claude requests. The reference implementation uses a Docker container running Firefox, along with code that can simulate keypresses and mouse movements.

When Claude decides to interact with the computer, it sends a tool use request just like any other tool. Your server receives this request and executes the corresponding action in the containerized environment - whether that's clicking a button, typing text, or taking a screenshot.

The important thing to understand is that Claude isn't directly controlling a computer. It's making tool requests, and your infrastructure translates those requests into actual computer interactions.

### Getting Started

You don't need to build this infrastructure from scratch. Anthropic provides a reference implementation that handles all the complex parts for you.

To set up computer use, you need:

1. A Docker runtime installed on your system
2. An AWS access key that can only call Claude on Bedrock
3. The reference implementation from the Anthropic quickstarts repository

Set it up with the guide's [access key command](https://github.com/anthropics/claude-quickstarts/tree/main/computer-use-demo#option-2-use-an-access-key-and-secret) and a Bedrock-only key, because Claude can read any key you pass in.

Before you run the command:

- If your key has no session token, delete both `AWS_SESSION_TOKEN` lines.
- Add `127.0.0.1:` to all four ports to keep them local, as in `-p 127.0.0.1:5900:5900`.

Once you have these prerequisites, you can start the Docker container with a single command. This gives you access to the same interface shown in the demonstrations - a chat interface on the left where you can talk to Claude, and a browser environment on the right where Claude can interact with web pages and applications.

![Claude Computer Use Demo: a chat panel warning never to give access to sensitive accounts or data, beside Firefox.](images/95ea027141ba.png)

The setup process is straightforward, and the full setup guide is available in the Anthropic quickstarts repository on GitHub. This reference implementation provides everything you need to start experimenting with Claude's computer use capabilities.
