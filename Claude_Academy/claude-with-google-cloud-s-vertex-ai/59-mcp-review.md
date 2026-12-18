# MCP review

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/mcp-review · 2 min

### Video: MCP review

We are all done with our project, but before we move on, I want to do a quick recap on the three server primitives that we learned about. So tools, resources, and prompts.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide titled "MCP Server Primitives", three cards side by side)*

| Tools | Resources | Prompts |
|---|---|---|
| Model-controlled: Claude decides when to call these. Results are used by Claude | App-controlled: Our app decides when to call these. Results are used primarily by our app. | User-controlled: The user decides when to use these. |
| Used for:<br>• Giving additional functionality to Claude | Used for:<br>• Getting data into our app<br>• Adding context to messages | Used for:<br>• Workflows to run based on user input, like a slash command, button click, or menu option |

In particular, I want to highlight something interesting about each of these, namely what part of an app is really responsible for running each. In other words, in a typical application, who is really running each of these things and who benefits from them?

Well, we would say that tools are model controlled. This means that Claude alone is really responsible for deciding when to run a given tool. Resources are app controlled. In other words, some code running inside of your app is going to decide that it needs some data provided by a resource.

It will be your app's code that decides to execute a resource and use the return data in some way, maybe by using that data in the UI or something like that. In our case, we fetch a resource and then use that data inside the UI to provide a list of autocomplete options. We also fetch a resource to augment a prompt. Both those things were really application-related code that was authored by you and I to put together.

And finally, prompts are really user-controlled. So a user decides when a prompt is going to run. A user might start the invocation of a prompt by clicking on some UI element, like a button or a menu option, or they might make use of a slash command, which is what we did. The reason I highlight what is controlling each of these is to give you some idea of their purpose.

So if you ever need to add capabilities to Claude, you're probably going to want to look at implementing some tools inside of your MCP server or consuming some server's tools through your MCP client. If you ever want to get some data into your app for the purposes of showing content in the UI or something similar, then you probably want to use a resource. And if you ever want to implement some kind of predefined workflow, you probably want to look at prompts. Now you can see examples of all these ideas inside of the official Claude interface at Claude.ai.

So here's what it currently looks like for me.

<!-- diagram from video at 01:58 -->
*(on screen at 01:58: Claude home page at claude.ai/new)*

```text
Back at it, Stephen
How can I help you today?
+   Research BETA                Claude 3.7 Sonnet
Write   Learn   Code   Career chat   Connect apps
```

You'll notice that underneath the main chat input are some buttons right here. If I click on one and then click on one of these examples, you'll see that I immediately dive into a chat.

<!-- diagram from video at 02:06 -->
*(on screen at 02:06: suggestions panel after clicking "Write")*

```text
Write
Compare my writing style to famous authors
Reimagine a piece of my writing as an edge-of-your-seat thriller
Create a piece that blends two completely different writing styles
Develop instructional content
Create persuasive arguments
```

<!-- diagram from video at 02:09 -->
*(on screen at 02:09: prefilled message sent after clicking the first suggestion)*

```text
Hi Claude! Could you compare my writing style to famous authors? If you need more information from me, ask me 1-2 key questions right away. If you think I should upload any documents that would help you do a better job, let me know. You can use the tools you have access to — like Google Drive, web search, etc. — if they’ll help you better accomplish this task. Do not use analysis tool. Please keep your responses friendly, brief and conversational.

Please execute the task as soon as you can - an artifact would be great if it makes sense. If using an artifact, consider what kind of artifact (interactive, visual, checklist, etc.) might be most helpful for this specific task. Thanks for your help!
```

<!-- diagram from video at 02:20 -->
*(on screen at 02:20: Claude's reply, chat renamed "Comparing Your Writing Style to Famous Authors")*

```text
Hi there! I'd be happy to compare your writing style to famous authors. To do this effectively, I'll need to see some samples of your writing.

Could you please share a few paragraphs or pages of your writing that you feel represent your style well? Ideally, I'd like to see a mix of narrative, descriptive, and dialogue elements if possible.

It would be most helpful if you could upload a document with your writing - perhaps a short story, essay, blog post, or even part of a longer work you've written. This would give me the best basis for comparison.

Once I have your writing sample, I can create an artifact that compares your stylistic traits to those of well-known authors!
```

So this was a user controlled action.

I, as the user, decided to start up this particular workflow and I'm making use of a prompt that was probably already written ahead of time and probably has been optimized in some way. So to implement that list of buttons right there, we would probably want to put together a series of different prompts inside of a MCP server. Likewise, if I go back and maybe click on this little tab right here, the plus button, you'll notice that I have a add from Google drive button.

<!-- diagram from video at 02:32 -->
*(on screen at 02:32: new chat)*

```text
Back at it, Stephen
How can I help you today?
+   Research BETA                Claude 3.7 Sonnet
Write   Learn   Code   Career chat   Connect apps
```

<!-- diagram from video at 02:35 -->
*(on screen at 02:35: menu opened with the "+" button)*

```text
Search menu
Upload a file
Take a screenshot
Add from Google Drive  >
Use a project  >
```

Now I'm not going to click on it because it's going to show some of my internal documents, but if I click on that button, I'm going to see some documents that I can add into this chat as some context.

Knowing what documents to actually render in that list. And then whenever I click on one automatically injecting its contents into the context of this chat, that is all application related code. So it is solely the application that needs to know the list of documents to render here. And that's again, specifically UI related elements.

So to implement that listing of documents from Google drive, I would probably look at implementing a resource inside of a MCP server. And then finally, if I enter in a message to this chat of something like what is square root of three, use JavaScript to calculate the value and send it off.

<!-- diagram from video at 03:18 -->
*(on screen at 03:18: message typed into the input)*

```text
What is sqrt(3)? Use Javascript to calculate the value.
```

I'm clearly expecting Claude to somehow execute some JavaScript code, which would likely be done through the use of a tool.

<!-- diagram from video at 03:27 -->
*(on screen at 03:27: Claude answers "I'll help you calculate the square root of 3 using JavaScript. Let me use the analysis tool to compute this value precisely." and an "Analyzing data" panel streams in: code block labeled "javascript"; last line cut off at the bottom edge)*

```javascript
// Calculate square root of 3
const sqrtThree = Math.sqrt(3);
console.log("Square root of 3 =", sqrtThree);

// Let's also calculate it with more precision
console.log("Square root of 3 with more precision =", sqrtThree.toFixed(15));

// We can also verify by squaring the result
console.log("Square of the square root of 3 =", sqrtThree * sqrtThree);
```

In this case, the decision to use a tool was 100% model controlled.

<!-- diagram from video at 03:36 -->
*(on screen at 03:36: "Analyzed data" (collapsed), chat renamed "Calculating the Square Root of 3"; answer below)*

```text
The square root of 3 is approximately 1.7320508075688772.

As you can see from the JavaScript calculation:

• √3 ≈ 1.7320508075688772
• When displayed with 15 decimal places: 1.732050807568877
• When squared: 2.9999999999999996 (extremely close to 3, with the tiny difference due to floating-point precision limitations)

A common fraction approximation for √3 is 97/56, which equals approximately 1.732142857... (this is accurate to about 0.0001).

In mathematical notation, √3 is an irrational number, meaning it cannot be expressed exactly as a simple fraction or with a finite number of decimal places.

Would you like me to explain any part of this calculation in more detail?
```

It is the model that decided to use some JavaScript tool execution. To implement something like this inside of a MCP server, we'd likely want to, you guessed it, provide a tool. So in total, that's our three different server primitives.

<!-- diagram from video at 03:45 -->
*(on screen at 03:45: back on the "MCP Server Primitives" slide, same cards as above)*

| Tools | Resources | Prompts |
|---|---|---|
| Model-controlled: Claude decides when to call these. Results are used by Claude | App-controlled: Our app decides when to call these. Results are used primarily by our app. | User-controlled: The user decides when to use these. |
| Used for:<br>• Giving additional functionality to Claude | Used for:<br>• Getting data into our app<br>• Adding context to messages | Used for:<br>• Workflows to run based on user input, like a slash command, button click, or menu option |

And each one is really intended to be used by a different portion of your overall application.

So we've got tools, which are generally going to serve your model resources, which are generally going to serve your app and prompts, which are going to serve your users. And once again, these are high level guidelines. And the only reason I mentioned them is to just give you a sense of when you should use each of these primitives, depending upon what you are trying to put together. Okay.

### Lesson notes

Now that we've built our MCP server, let's review the three core primitives and understand when to use each one. The key insight is understanding who controls each primitive and what purpose they serve in your application.

![Tools, resources and prompts compared: Claude controls tools, our app controls resources, the user controls prompts.](images/bc7ee5fac91b.png)

### Tools: Model-Controlled

Tools are controlled entirely by Claude. The AI model decides when to call these functions, and the results are used directly by Claude to accomplish tasks.

Use tools when you want to give Claude additional capabilities. For example, if you ask Claude to calculate the square root of 3 using JavaScript, Claude will automatically decide to use a JavaScript execution tool to provide an accurate answer.

### Resources: App-Controlled

Resources are controlled by your application code. Your app decides when to fetch resource data and how to use it, typically for UI purposes or to add context to conversations.

Use resources when you need to get data into your app. Common examples include:

- Populating autocomplete options in your UI
- Adding context to messages before sending them to Claude
- Displaying lists of available documents or files

In our project, we used resources to fetch autocomplete suggestions and to augment prompts with additional context.

### Prompts: User-Controlled

Prompts are triggered by user actions. Users decide when to run these predefined workflows through UI interactions like button clicks, menu selections, or slash commands.

Use prompts for workflows that users should be able to trigger on demand. These are perfect for:

- Predefined conversation starters
- Common task templates
- Specialized workflows optimized for specific use cases

### Real-World Examples

You can see all three primitives in action on Claude's official interface. The conversation starter buttons below the chat input are examples of prompts - user-controlled workflows that begin predefined interactions.

![Claude chat input with "Career chat" and "Connect apps" starter buttons and an open menu including "Add from Google Drive".](images/f4ab47cd26e0.png)

The "Add from Google Drive" option demonstrates resources in action. When you click this button, the application fetches a list of your documents and displays them in the UI. This is app-controlled behavior that serves the interface.

When you ask Claude to perform calculations or execute code, you're seeing tools at work. Claude automatically decides to use available tools like JavaScript execution to provide accurate results.

![The three MCP server primitives compared: Claude controls tools, our app controls resources and the user controls prompts.](images/776ea69dbffa.png)

### Choosing the Right Primitive

Here's a quick decision guide:

- **Need to extend Claude's capabilities?** Use tools
- **Need data for your app's UI or context?** Use resources
- **Want to offer predefined workflows to users?** Use prompts

Remember, these are high-level guidelines to help you choose the right approach for your specific needs. Each primitive serves a different part of your application ecosystem - tools serve the model, resources serve your app, and prompts serve your users.
