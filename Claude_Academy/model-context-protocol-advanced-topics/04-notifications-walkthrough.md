# Notifications walkthrough

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/notifications-walkthrough · 15 min

Walkthrough: a stepped tour of sample MCP code showing how tool functions log and report progress via a Context object, and how clients define callbacks to display these updates, with a read-only code viewer highlighting relevant lines per step.

#### Tutorial Steps

Let's get a better sense of how to implement this feature by walking through a sample project.

Skip

Next

1. Tool function receives Context argument

▶

Tool functions automatically receive 'Context' as their last argument. This object has methods for logging and reporting progress to the client.

2. Create logs and progress with context

▶

Throughout your tool function, call the `info()`, `warning()`, `debug()`, or `error()` methods to log different types of messages for the client. Also call the `report_progress()` method to estimate the amount of remaining work for the tool call.

3. Define callbacks on the client

▶

The client needs to define logging and progress callbacks, which will automatically be called whenever the server emits log or progress messages. These callbacks should try to display the provided logging and progress data to the user.

4. Pass callbacks to appropriate functions

▶

Make sure you provide the logging callback to the `ClientSession` and the progress callback to the `call_tool()` function.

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
import asyncio

mcp = FastMCP(name="Demo Server")


@mcp.tool()
async def add(a: int, b: int, ctx: Context) -> int:
    await ctx.info("Preparing to add...")
    await ctx.report_progress(20, 100)

    await asyncio.sleep(2)

    await ctx.info("OK, adding...")
    await ctx.report_progress(80, 100)

    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

*(interactive: all states captured from the page)*

#### Tour step 2 of 3: Navigation Controls

Use these buttons to move between tutorial steps.

#### Tour step 3 of 3: Code Editor

We will be looking at a sample project. We aren't going to run this code! We're just taking a look to understand how it works.

#### Step 1. Tool function receives Context argument: `server.py`, lines 8 highlighted

```python
async def add(a: int, b: int, ctx: Context) -> int:
```

#### Step 2. Create logs and progress with context: `server.py`, lines 9-15 highlighted

```python
    await ctx.info("Preparing to add...")
    await ctx.report_progress(20, 100)

    await asyncio.sleep(2)

    await ctx.info("OK, adding...")
    await ctx.report_progress(80, 100)
```

#### Step 3. Define callbacks on the client: `client.py`, lines 11-22 highlighted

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
```

#### Step 4. Pass callbacks to appropriate functions: `client.py`, lines 27-36 highlighted

```python
        async with ClientSession(
            read, write, logging_callback=logging_callback
        ) as session:
            await session.initialize()

            await session.call_tool(
                name="add",
                arguments={"a": 1, "b": 3},
                progress_callback=print_progress_callback,
            )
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
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.types import LoggingMessageNotificationParams

server_params = StdioServerParameters(
    command="uv",
    args=["run", "server.py"],
)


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
            read, write, logging_callback=logging_callback
        ) as session:
            await session.initialize()

            await session.call_tool(
                name="add",
                arguments={"a": 1, "b": 3},
                progress_callback=print_progress_callback,
            )


if __name__ == "__main__":
    import asyncio

    asyncio.run(run())
```

#### File: pyproject.toml

```toml
[project]
name = "notifications"
version = "0.1.0"
description = "Demonstration of notifications with MCP"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "aioconsole>=0.8.1",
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
