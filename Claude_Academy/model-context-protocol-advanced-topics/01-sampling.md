# Sampling

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/sampling · 9 min

This course teaches MCP as it worked before the [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) of the specification. That revision deprecates sampling, logging, and roots. It also drops the initialize handshake and session IDs that the transport lessons describe. Everything in this course still runs on version 1 of the MCP Python SDK, which the walkthrough projects install.

### Video: Sampling

<!-- visual at 00:00 skipped: title card "Sampling" on a dark background -->

Sampling allows a server to access a language model like Claude through a connected MCP client. To help you understand what that means and what sampling is all about, I want to show you a quick demo application. So here we go.

<!-- diagram from video at 00:13 -->
*(on screen at 00:13: browser at localhost:3000, start screen of the demo chat app, with an empty input field "Type a command or ask a question..." at the bottom)*

```text
Wikipedia Research Assistant

Ask me to research any topic on Wikipedia. I'll gather information, analyze content, and create comprehensive reports for you.

Try commands like:
"Research and write a report on geotechnical engineering"
"What are the key discoveries in quantum computing?"
"Explain the history and impact of the Renaissance"

Press Enter to send, Shift + Enter for new line.
```

This is a chat application that is powered by Claude, so I can ask it, what's 1 plus 1?

And I'll get a response back.

<!-- diagram from video at 00:19 -->
*(on screen at 00:19: the chat app, user message and the assistant's streamed answer; "You:" and "Assistant:" below stand for the two avatar icons)*

```text
You: Whats 1+1?

Assistant: 1 + 1 = 2

This is a basic arithmetic operation where adding one unit to another unit results in two units total.
```

This chat application is also connected to a single MCP server that implements one tool, called the Research Tool. I can use this tool to ask Claude to maybe write a report on archaeology.

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: the chat app after the second user message; the assistant bubble shows a tool card with a spinner while the tool runs; "You:" and "Assistant:" stand for the avatar icons, "[tool card]" for the card outline)*

```text
You: write a report on archaeology

Assistant: [tool card] research  call
           > Show details
```

And when I do so, Claude is going to decide to use that Research Tool.

So I'm going to go and do some research, synthesize all the results, and then present a report back to me.

<!-- diagram from video at 00:46 -->
*(on screen at 00:46: the tool card turned green with a check mark and the label "result", and the report is printed below it)*

```text
Assistant: [tool card] research  result
           > Show details

Archaeology Report

Archaeology is the scientific study of human activity through material remains left by past civilizations, evolving from 18th-century antiquarianism into a sophisticated discipline that combines empirical excavation with theoretical frameworks to understand human history beyond written records. The field encompasses diverse specialized branches including historical archaeology (which integrates material and documentary evidence), queer archaeology (which challenges heteronormative assumptions about past societies), and even software archaeology (which applies archaeological principles to understand legacy computer code), demonstrating its continued relevance and adaptability in revealing insights about human diversity across time and cultures.
```

Now that you have seen this Research Tool run, I'd like to show you what is going on behind the scenes in this application and how the Research Tool actually works. Alright, so here's a high-level overview of what's going on.

<!-- diagram from video at 00:50 -->
```mermaid
sequenceDiagram
    participant C as Claude
    participant N as Next JS + MCP Client
    participant S as MCP Server
    participant W as Wikipedia
    N->>C: Research a topic
    C->>N: Run the ‘research’ tool
    N->>S: Tool Call Request
    S->>W: Research...
    S->>W: Research...
    S->>W: Research...
    Note over S: Research complete!
```

First, at the very top left, I've got a Next.js application.

That's what's actually rendering some content inside the browser, and that's got an integrated MCP client inside of it. A user, at some point in time, is going to ask us to research a topic like archaeology. We're going to send that query off to Claude, and Claude is going to decide to run the Research Tool that it has been provided ahead of time. Our MCP client on the Next.js application is going to translate that into a Tool Call Request and send it over to the MCP server.

Then, on the MCP server, the Research Tool is going to run. It's going to make a number of requests off to Wikipedia, and try to find some articles around archaeology, and then some related content, and so on. Once the Research Tool has fetched some number of pages from Wikipedia, we need to take all that content and synthesize it into a final report that can be displayed to the user. And there's more than one way that we could do that.

Let me show you two different options we have. In option number one, we could have the MCP server reach out directly to Claude, or some similar LLM, and ask it to summarize all the results that found from the Wikipedia searches.

<!-- diagram from video at 01:44 -->
```mermaid
sequenceDiagram
    participant C as Claude
    participant N as Next JS + MCP Client
    participant S as MCP Server
    participant W as Wikipedia
    N->>C: Research a topic
    C->>N: Run the ‘research’ tool
    N->>S: Tool Call Request
    S->>W: Research...
    S->>W: Research...
    S->>W: Research...
    Note over S: Research complete!
    Note over S: I need to use Claude to summarize the results!
    S->>C: Please summarize this...
    Note over C,W: Option #1<br/>Give the MCP server access to Claude, have the research tool generate the summary itself
```

So in this case, we would be giving our MCP server direct access to a language model. And this would absolutely work.

It is definitely something we could do. However, this adds a lot of complexity to our MCP server. We would have to write in some amount of code to allow the MCP server to make a request off to Claude, get the response back, extract the generated text, and so on. We would also have to make sure that the MCP server has an API key to access Claude or whatever other language model we were using.

So again, option number one would work, but it adds a decent amount of complexity. So on to option two. In option two, we're going to have our MCP server make use of a technique referred to as sampling. With sampling, we're going to have our MCP server ask the client to run a prompt on its behalf.

So in short, the MCP server is going to write up a prompt, send it off to the MCP client, and say, hey, could you feed this into Claude for me? The MCP client that we've put together is then going to take that prompt and send it off to Claude. It will get a response back and then send the result of that text generation back to the MCP server, where it can then do whatever it wants to do with that generated text.

<!-- diagram from video at 02:26 -->
```mermaid
sequenceDiagram
    participant C as Claude
    participant N as Next JS + MCP Client
    participant S as MCP Server
    participant W as Wikipedia
    N->>C: Research a topic
    C->>N: Run the ‘research’ tool
    N->>S: Tool Call Request
    S->>W: Research...
    S->>W: Research...
    S->>W: Research...
    Note over S: I need to use Claude to summarize the results!
    S->>N: Could you call Claude for me?
    N->>C: Call to Claude on behalf of the server
    C->>N: Claude responds to the client
    N->>S: Here’s the results of the call you asked for
    Note over C,W: Option #2<br/>Server generates a prompt, then asks the client to send it to Claude and report back
```

This approach moves the complexity over to the MCP client.

And in this case, it's kind of okay, because as you saw, our MCP client, or that Next.js application, already has an existing connection to Claude. It is already making requests off to Claude. So it's not that much more to just run one additional request on behalf of the MCP server. The other obvious benefit here is that the MCP server does not need a API key to access Claude at all.

And if this is a publicly accessible MCP server, now it doesn't need to worry about paying for tokens generated on behalf of someone else making use of the server. So this technique is referred to as sampling.

<!-- diagram from video at 03:38 -->
*(on screen at 03:38: slide "Sampling", four bullets on the left and a code panel on the right)*

- Allows the **server** to request the **client** to run Claude (or any LLM)
- Server can request a LLM call by using the ‘create_message()’ function on the context
- Reduces the amount of configuration we need to provide to the server
- Shifts the cost and config burden to the client

<!-- visual at 03:38 skipped: code panel of the slide titled "Sampling" (the `summarize` tool): same code as the page block "Server Side" below -->

It allows a MCP server to ask the client to run Claude or any other language model to generate some amount of text. You can really think of sampling as moving the responsibility of calling Claude from a server off to the client.

Sampling is most useful anytime you are putting together a publicly accessible MCP server. You don't want to have a MCP server that is publicly available for anyone to use that is just going to allow anyone to come and generate some text. For your publicly accessible server, you would want to make use of sampling and move the responsibility of generating text from your server off to whatever client is connecting to it. Making use of sampling requires a little bit of setup on both the server and the client.

First off on the server inside of a tool function, you will call the create message function, and you're going to pass into that a list of messages that you want to be eventually handed off to Claude. This list of messages is going to be formulated into a request that gets sent down to the client. Then on the client, you have to write out a little bit more code, specifically something called a sampling callback.

<!-- diagram from video at 04:36 -->
*(on screen at 04:36: four callout boxes on the left, each with an arrow to one line of the client code on the right)*

| Callout | Points to the line |
| --- | --- |
| Called when the server sends a sampling request | `async def sampling_callback(` |
| Call a LLM of your choice | `text = await chat(params.messages)` |
| Return the generated text in a CreateMessageResult | `return CreateMessageResult(` |
| Pass the sampling callback to the ClientSession | `sampling_callback=sampling_callback` |

<!-- diagram from video at 04:36 -->
*(on screen at 04:36: the second half of the same code panel, the `run` function that passes the callback to the session and calls the tool)*

```python
async def run():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(
            read,
            write,
            sampling_callback=sampling_callback
        ) as session:
            await session.initialize()

            result = await session.call_tool(
                name="summarize",
                arguments={"text_to_summarize": "lots of text"},
            )
            print(result.content)
```

<!-- visual at 04:36 skipped: top half of the code illustration on this slide (`sampling_callback`): same code as the page block "Client Side" below -->

I've got an example sampling callback at the top of this code snippet on the right hand side.

Your sampling callback is going to receive the messages that were sent from the server. Then inside this callback, it is up to you to call Claude or whatever other language model you are making use of, generate some text, and then return a create message result. All right, so that is sampling. As you can see, it's not terribly complicated.

It's really just this concept or this idea of shifting the burden of generating some text from the server back over to the client. And again, this is a technique you're definitely going to want to look at anytime you are putting together a publicly accessible MCP server.

<!-- visual at 05:14 skipped: the slide "Sampling" from 03:38 is shown again, unchanged (slide title "Sampling") -->

### Lesson notes

Sampling allows a server to access a language model like Claude through a connected MCP client. Instead of the server directly calling Claude, it asks the client to make the call on its behalf. This shifts the responsibility and cost of text generation from the server to the client.

### The Problem Sampling Solves

Imagine you have an MCP server with a research tool that fetches information from Wikipedia. After gathering all that data, you need to summarize it into a coherent report. You have two options:

![Sequence diagram of Option 1: the MCP server is given direct access to Claude, so after the research tool fetches Wikipedia results the server itself asks Claude to summarize them](images/cb728a616db6.png)

**Option 1:** Give the MCP server direct access to Claude. The server would need its own API key, handle authentication, manage costs, and implement all the Claude integration code. This works but adds significant complexity.

![Sequence diagram of Option 2: the MCP server generates a prompt and asks the MCP client "Could you call Claude for me?", the client calls Claude on the server's behalf and returns the results of the call](images/1d73e4eb39a5.png)

**Option 2:** Use sampling. The server generates a prompt and asks the client "Could you call Claude for me?" The client, which already has a connection to Claude, makes the call and returns the results.

### How Sampling Works

The flow is straightforward:

- Server completes its work (like fetching Wikipedia articles)
- Server creates a prompt asking for text generation
- Server sends a sampling request to the client
- Client calls Claude with the provided prompt
- Client returns the generated text to the server
- Server uses the generated text in its response

### Benefits of Sampling

- **Reduces server complexity:** The server doesn't need to integrate with language models directly
- **Shifts cost burden:** The client pays for token usage, not the server
- **No API keys needed:** The server doesn't need credentials for Claude
- **Perfect for public servers:** You don't want a public server racking up AI costs for every user

### Implementation

Setting up sampling requires code on both sides:

#### Server Side

In your tool function, use the `create_message` function to request text generation:

```python
@mcp.tool()
async def summarize(text_to_summarize: str, ctx: Context):
    prompt = f"""
    Please summarize the following text:
    {text_to_summarize}
    """

    result = await ctx.session.create_message(
        messages=[
            SamplingMessage(
                role="user",
                content=TextContent(
                    type="text",
                    text=prompt
                )
            )
        ],
        max_tokens=4000,
        system_prompt="You are a helpful research assistant",
    )

    if result.content.type == "text":
        return result.content.text
    else:
        raise ValueError("Sampling failed")
```

#### Client Side

Create a sampling callback that handles the server's requests:

```python
async def sampling_callback(
    context: RequestContext, params: CreateMessageRequestParams
):
    # Call Claude using the Anthropic SDK
    text = await chat(params.messages)

    return CreateMessageResult(
        role="assistant",
        model=model,
        content=TextContent(type="text", text=text),
    )
```

Then pass this callback when initializing your client session:

```python
async with ClientSession(
    read,
    write,
    sampling_callback=sampling_callback
) as session:
    await session.initialize()
```

This callback accepts every request, and each one is billed to your API key. Before you connect to a server you don't control, let the user review and deny requests, and limit how often the server can ask.

### When to Use Sampling

Sampling is most valuable when building publicly accessible MCP servers. You don't want random users generating unlimited text at your expense. By using sampling, each client pays for their own AI usage while still benefiting from your server's functionality.

The technique essentially moves the AI integration complexity from your server to the client, which often already has the necessary connections and credentials in place.
