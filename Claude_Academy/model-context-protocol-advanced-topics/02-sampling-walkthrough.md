# Sampling walkthrough

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/sampling-walkthrough · 15 min

Walkthrough: a step-by-step guide through a sample project's code showing how to implement sampling, pairing explanations with a file browser and highlighted code for each stage, from initiating a request to handling the returned result.

#### Tutorial Steps

Let's get a better sense of how to implement this feature by walking through a sample project.

Skip

Next

1. Initiating sampling

▶

On the server, during a tool call, run the `create_message()` method, passing in some messages that you wish to send to a language model.

2. Sampling callbacks

▶

On the client, you must implement a sampling callback. It will receive a list of messages provided by the server.

3. Message formats

▶

The list of messages provided by the server are formatted for communication in MCP. The individual messages aren't guaranteed to be compatible with whatever LLM SDK you are using.

For example, if you're using the Anthropic SDK, you'll have to write a little bit of conversion logic to turn the MCP messages into a format compatible with Anthropic's SDK.

4. Returning generated text

▶

After generating text with the LLM, you'll return a `CreateMessageResult`, which contains the generated text.

5. Connecting the callback

▶

Don't forget: the callback on the client needs to be passed into the `ClientSession` call.

6. Getting the result

▶

After the client has generated and returned some text, it will be sent to the server. You can do anything with this text:

- Use it as part of a workflow in your tool
- Decide to make another sampling call
- Return the generated text

← Previous

Next →

##### Files

📄

.gitignore

📄

client.py

📄

pyproject.toml

📄

README.md

📄

server.py

server.py

×

```python
from mcp.server.fastmcp import FastMCP, Context
from mcp.types import SamplingMessage, TextContent

mcp = FastMCP(name="Demo Server")


@mcp.tool()
async def summarize(text_to_summarize: str, ctx: Context):
    prompt = f"""
        Please summarize the following text:
        {text_to_summarize}
    """

    result = await ctx.session.create_message(
        messages=[
            SamplingMessage(
                role="user", content=TextContent(type="text", text=prompt)
            )
        ],
        max_tokens=4000,
        system_prompt="You are a helpful research assistant.",
    )

    if result.content.type == "text":
        return result.content.text
    else:
        raise ValueError("Sampling failed")


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

*(interactive: all states captured from the page)*

#### Tour step 2 of 3: Navigation Controls

Use these buttons to move between tutorial steps.

#### Tour step 3 of 3: Code Editor

We will be looking at a sample project. We aren't going to run this code! We're just taking a look to understand how it works.

#### Step 1. Initiating sampling: `server.py`, lines 14-22 highlighted

```python
    result = await ctx.session.create_message(
        messages=[
            SamplingMessage(
                role="user", content=TextContent(type="text", text=prompt)
            )
        ],
        max_tokens=4000,
        system_prompt="You are a helpful research assistant.",
    )
```

#### Step 2. Sampling callbacks: `client.py`, lines 50-52 highlighted

```python
async def sampling_callback(
    context: RequestContext, params: CreateMessageRequestParams
):
```

#### Step 3. Message formats: `client.py`, lines 24-38 highlighted

```python
    for msg in input_messages:
        if msg.role == "user" and msg.content.type == "text":
            content = (
                msg.content.text
                if hasattr(msg.content, "text")
                else str(msg.content)
            )
            messages.append({"role": "user", "content": content})
        elif msg.role == "assistant" and msg.content.type == "text":
            content = (
                msg.content.text
                if hasattr(msg.content, "text")
                else str(msg.content)
            )
            messages.append({"role": "assistant", "content": content})
```

#### Step 4. Returning generated text: `client.py`, lines 53-60 highlighted

```python
    # Call Claude using the Anthropic SDK
    text = await chat(params.messages)

    return CreateMessageResult(
        role="assistant",
        model=model,
        content=TextContent(type="text", text=text),
    )
```

#### Step 5. Connecting the callback: `client.py`, lines 66 highlighted

```python
            read, write, sampling_callback=sampling_callback
```

#### Step 6. Getting the result: `server.py`, lines 24-27 highlighted

```python
    if result.content.type == "text":
        return result.content.text
    else:
        raise ValueError("Sampling failed")
```

#### File: .gitignore

```text
# Python-generated files
__pycache__/
*.py[oc]
build/
dist/
wheels/
*.egg-info

# Virtual environments
.venv
.python-version
```

#### File: client.py

```python
import asyncio
from anthropic import AsyncAnthropic
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.session import RequestContext
from mcp.types import (
    CreateMessageRequestParams,
    CreateMessageResult,
    TextContent,
    SamplingMessage,
)

anthropic_client = AsyncAnthropic()
model = "claude-haiku-4-5"

server_params = StdioServerParameters(
    command="uv",
    args=["run", "server.py"],
)


async def chat(input_messages: list[SamplingMessage], max_tokens=4000):
    messages = []
    for msg in input_messages:
        if msg.role == "user" and msg.content.type == "text":
            content = (
                msg.content.text
                if hasattr(msg.content, "text")
                else str(msg.content)
            )
            messages.append({"role": "user", "content": content})
        elif msg.role == "assistant" and msg.content.type == "text":
            content = (
                msg.content.text
                if hasattr(msg.content, "text")
                else str(msg.content)
            )
            messages.append({"role": "assistant", "content": content})

    response = await anthropic_client.messages.create(
        model=model,
        messages=messages,
        max_tokens=max_tokens,
    )

    text = "".join([p.text for p in response.content if p.type == "text"])
    return text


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


async def run():
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(
            read, write, sampling_callback=sampling_callback
        ) as session:
            await session.initialize()

            result = await session.call_tool(
                name="summarize",
                arguments={"text_to_summarize": "lots of text"},
            )
            print(result.content)


if __name__ == "__main__":
    import asyncio

    asyncio.run(run())
```

#### File: pyproject.toml

```toml
[project]
name = "sampling"
version = "0.1.0"
description = "Demonstration of sampling with MCP"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "aioconsole>=0.8.1",
    "anthropic>=0.53.0,<1",
    "mcp[cli]>=1.9.3,<2",
]

[tool.setuptools]
py-modules = ["client", "server"]

[build-system]
requires = ["setuptools>=61.0"]
build-backend = "setuptools.build_meta"
```

#### File: README.md

    # MCP Logging and Progress Demo

    A demonstration of the Model Context Protocol using a STDIO transport.

    ## Setup

    Install dependencies using uv:

    ```bash
    uv sync
    ```

    ## Running the Project

    Run the MCP client:

    ```bash
    uv run client.py
    ```
