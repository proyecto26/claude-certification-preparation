# Log and progress notifications

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/log-and-progress-notifications · 7 min

The [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) of the MCP specification deprecates logging. It still works on version 1 of the MCP Python SDK, which this course uses.

### Video: Log and progress notifications

<!-- visual at 00:00 skipped: title card "Logging and progress notifications" on a dark background -->

Next up is logging and progress notifications. These notifications are really easy to set up and greatly improve the user experience around your MCP server. So let me show you once again a quick demonstration.

<!-- diagram from video at 00:12 -->
*(on screen at 00:12: browser at localhost:3000, start screen of the research chat app, with an empty input field "Type a command or ask a question..." at the bottom)*

```text
Wikipedia Research Assistant

Ask me to research any topic on Wikipedia. I'll gather information, analyze content, and create comprehensive reports for you.

Try commands like:
"Research and write a report on geotechnical engineering"
"What are the key discoveries in quantum computing?"
"Explain the history and impact of the Renaissance"
```

You might recall the app I showed you just a moment ago, this research application, and if I ask Claude to generate a report on archaeology, it is going to make a tool call through that MCP server that we discussed a moment ago. It's going to call specifically the research function.

<!-- diagram from video at 00:26 -->
*(on screen at 00:26: the chat app without notifications; "You:" and "Assistant:" stand for the two avatar icons, "[tool card]" for a blue card with a spinner)*

```text
You: Write a report about archaeology

Assistant: I'll research archaeology for you and write a report based on the findings.
           [tool card] research  call
           > Show details
```

Now it takes a while for this research function to complete, and as it is running, a user is not really getting any feedback. So as far as the user knows, this tool call might have actually failed, and it might just be in a stalled state or something like that.

<!-- diagram from video at 00:42 -->
*(on screen at 00:42: the same chat; the tool card has turned green with a check mark, and nothing else was shown while the tool ran)*

```text
Assistant: I'll research archaeology for you and write a report based on the findings.
           [tool card] research  result
           > Show details
```

So it would be really nice if we could give users a little bit more insight into what is going on behind the scenes. To do so, we can make use of logging and notifications. So let me show you what that exact same query would look like if I turn on logging and notifications, which I did when I just refreshed the page right now.

<!-- visual at 00:50 skipped: transition, the page was reloaded and shows the blank start screen of the app again -->

So I'm going to ask the same query again, and now I'm going to get the same research tool call, but now I'm going to get a progress meter and some log statements to go along with it.

<!-- diagram from video at 01:03 -->
*(on screen at 01:03: the same query with notifications on; inside the tool card there is now a progress bar labeled "Progress" with "30/100" at its right end and a dark log panel with the three latest log lines)*

```text
You: Write a report about archaeology

Assistant: I'll research archaeology for you and write a report based on the findings.
           [tool card] research  call
           Progress                                  30/100
           >_ Found 10 potential articles
           >_ 2. Fetching and filtering content ...
           >_ Processed: Archaeology
           > Show details
```

The progress and the log meter is not fake data. These are log and progress statements that are being emitted inside of the tool call inside of the research tool.

<!-- diagram from video at 01:08 -->
*(on screen at 01:08: the same tool card a few seconds later; the progress bar is at "80/100" and the log panel shows three newer lines)*

```text
           [tool card] research  call
           Progress                                  80/100
           >_ Total content size: 6940 characters
           >_ 3. Generating LLM summary ...
           >_ Estimated tokens being sent to LLM: 1152
           > Show details
```

So let me show you a little bit of code and help you understand how this works.

<!-- diagram from video at 01:18 -->
*(on screen at 01:18: slide "Logging and Progress Notifications", three bullets on the left and a code panel on the right)*

- Notifications emitted from the server to help the client track the status of long-running tasks
- In the Python MCP SDK, logging and progress are done through the Context argument provided to tools
- It’s up to the client to decide how (if at all) to present these to the user

<!-- diagram from video at 01:18 -->
*(on screen at 01:18: the code panel of that slide is the `research` tool from the page block under "How It Works" below, with one extra line above the decorator, followed by an empty line)*

```python
from mcp.server.fastmcp import Context
```

To get started with logging and progress notifications inside of a tool function on our server, we'll receive the context argument, which is automatically included as the last argument to our tool function.

On that context object are a variety of different methods that allow us to either log information or report the progress of this tool run back over to the client. So we get methods like info and report progress. Anytime you call these functions, a message will be automatically sent back to the client to make use of the log statements and the progress updates on the client.

<!-- diagram from video at 01:45 -->
*(on screen at 01:45: four callout boxes on the left, each with an arrow to one line of the client code on the right)*

| Callout | Points to the line |
| --- | --- |
| Called whenever the server emits a **log statement** | `async def logging_callback(params: LoggingMessageNotificationParams):` |
| Called whenever the server emits a **progress update** | `async def print_progress_callback(` |
| Provide the logging callback to the client session | `logging_callback=logging_callback` |
| Provide the progress callback to the tool call | `progress_callback=print_progress_callback,` |

<!-- visual at 01:45 skipped: code illustration on the right of this slide: same code as the page block under "Client-Side Implementation" below -->

We'll write out a little bit of code similar to what we saw just a moment ago around sampling.

So we'll put together a callback function that'll be called whenever we receive a logging statement from the server. We'll also make a separate callback that will receive updates on progress from the server. We'll then take the logging callback and pass it off to our client session and the progress callback. And that gets passed off to the call tool function.

Inside of these callbacks, it is up to you on how you're going to report these log statements and the progress to your user. You can just print them out at the terminal. If you're making a CLI application, if you're making a web app, you'll have to come up with a little bit more clever solution to get that information down to the browser. You of course also do not have to actually include any of these log statements or progress statements.

You don't have to show them to the user at all. If you do not want to, these are just user experience enhancements. Once again, to give your user a better idea of what is going on.

### Lesson notes

Logging and progress notifications are simple to implement but make a huge difference in user experience when working with MCP servers. They help users understand what's happening during long-running operations instead of wondering if something has broken.

When Claude calls a tool that takes time to complete - like researching a topic or processing data - users typically see nothing until the operation finishes. This can be frustrating because they don't know if the tool is working or has stalled.

With logging and progress notifications enabled, users get real-time feedback showing exactly what's happening behind the scenes. They can see progress bars, status messages, and detailed logs as the operation runs.

### How It Works

In the Python MCP SDK, logging and progress notifications work through the Context argument that's automatically provided to your tool functions. This context object gives you methods to communicate back to the client during execution.

```python
@mcp.tool(
    name="research",
    description="Research a given topic"
)
async def research(
    topic: str = Field(description="Topic to research"),
    *,
    context: Context
):
    await context.info("About to do research...")
    await context.report_progress(20, 100)
    sources = await do_research(topic)

    await context.info("Writing report...")
    await context.report_progress(70, 100)
    results = await generate_report(sources)

    return results
```

The key methods you'll use are:

- `context.info()` - Send log messages to the client
- `context.report_progress()` - Update progress with current and total values

### Client-Side Implementation

On the client side, you need to set up callback functions to handle these notifications. The server emits these messages, but it's up to your client application to decide how to present them to users.

```python
async def logging_callback(params: LoggingMessageNotificationParams):
    print(params.data)

async def print_progress_callback(
    progress: float, total: float | None, message: str | None
):
    if total is not None:
        percentage = (progress / total) * 100
        print(f"Progress: {progress}/{total} ({percentage:.1f}%)")
    else:
        print(f"Progress: {progress}")

async def run():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(
            read,
            write,
            logging_callback=logging_callback
        ) as session:
            await session.initialize()

            await session.call_tool(
                name="add",
                arguments={"a": 1, "b": 3},
                progress_callback=print_progress_callback,
            )
```

You provide the logging callback when creating the client session, and the progress callback when making individual tool calls. This gives you flexibility to handle different types of notifications appropriately.

### Presentation Options

How you present these notifications depends on your application type:

- **CLI applications** - Simply print messages and progress to the terminal
- **Web applications** - Use WebSockets, server-sent events, or polling to push updates to the browser
- **Desktop applications** - Update progress bars and status displays in your UI

Remember that implementing these notifications is entirely optional. You can choose to ignore them completely, show only certain types, or present them however makes sense for your application. They're purely user experience enhancements to help users understand what's happening during long-running operations.
