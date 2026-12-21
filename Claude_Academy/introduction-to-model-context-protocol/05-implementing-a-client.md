# Implementing a client

> Source: https://academy.claude.com/courses/introduction-to-model-context-protocol/implementing-a-client · 10 min

### Video: Implementing a client

Now that our server is in a good place, we're going to shift gears a little bit and start working on our MCP client.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: VS Code with no file open yet, the Explorer of the "mcp" project)*

```text
core
.env
.gitignore
main.py
mcp_client.py
mcp_server.py
README.md
```

The client can be found inside the mcp_client.py file inside the root project directory.

<!-- diagram from video at 00:09 -->
*(on screen at 00:09: VS Code, mcp_client.py, lines 1-20)*

```python
import sys
import asyncio
from typing import Optional, Any
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client


class MCPClient:
    def __init__(
        self,
        command: str,
        args: list[str],
        env: Optional[dict] = None,
    ):
        self._command = command
        self._args = args
        self._env = env
        self._session: Optional[ClientSession] = None
        self._exit_stack: AsyncExitStack = AsyncExitStack()
```

Now before we do anything inside this file, I just want to give you a very quick reminder here. Remember what I told you about earlier.

<!-- diagram from video at 00:14 -->
```mermaid
flowchart LR
    H["Important Note!<br/>Normally a project will implement either an MCP client or an MCP server.<br/>Our project will implement both just so we understand how they work"]
    subgraph S["Our Server"]
        C["MCP Client"]
    end
    C <--> M["MCP Server"]
```

Usually in a typical project, we are either making use of a client or we are implementing a server. It's just in this one particular project that we are working on that we are doing both. Again, just so you can see both sides of the puzzle. Now the MCP client itself inside of this file is consisting of a single class.

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: back in mcp_client.py, the same lines 1-20, with the cursor on line 15 and the breadcrumb "mcp_client.py > Pyright > MCPClient > __init__")*

```python
import sys
import asyncio
from typing import Optional, Any
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client


class MCPClient:
    def __init__(
        self,
        command: str,
        args: list[str],
        env: Optional[dict] = None,
    ):
        self._command = command
        self._args = args
        self._env = env
        self._session: Optional[ClientSession] = None
        self._exit_stack: AsyncExitStack = AsyncExitStack()
```

You'll notice there's a lot of code inside of here and it doesn't look quite as pretty as some of the code we just wrote out inside of the server.

<!-- diagram from video at 00:41 -->
*(on screen at 00:41: scrolled down, lines 9-27)*

```python
class MCPClient:
    def __init__(
        self,
        command: str,
        args: list[str],
        env: Optional[dict] = None,
    ):
        self._command = command
        self._args = args
        self._env = env
        self._session: Optional[ClientSession] = None
        self._exit_stack: AsyncExitStack = AsyncExitStack()

    async def connect(self):
        server_params = StdioServerParameters(
            command=self._command,
            args=self._args,
            env=self._env,
        )
```

So let me tell you exactly what's going on inside this file and exactly why it is so large.

<!-- diagram from video at 00:44 -->
```mermaid
flowchart LR
    subgraph F["mcp_client.py"]
        A["MCP Client"] --- B["Client Session"]
    end
    B --- M["MCP Server"]
    A --- NA["Custom class we are authoring to make using the session easier"]
    B --- NB["Actual connection to the server"]
```

Okay, so inside this file, we are making the MCP client class. This class is going to wrap up something called a client session.

The client session is the actual connection to our MCP server. This client session is a part of the MCP Python SDK. So again, this session is what gives us this connection to the outside server. The session itself requires a little bit of resource cleanup.

In other words, whenever we close down our program or decide that we don't need the server anymore, we have to go through a little bit of a cleanup process. And I have already written out a lot of that cleanup code inside of the MCP client class. So that's really why this class exists at all. Just to make that cleanup a little bit easier.

<!-- diagram from video at 01:21 -->
*(on screen at 01:21: mcp_client.py, lines 9-27 again)*

```python
class MCPClient:
    def __init__(
        self,
        command: str,
        args: list[str],
        env: Optional[dict] = None,
    ):
        self._command = command
        self._args = args
        self._env = env
        self._session: Optional[ClientSession] = None
        self._exit_stack: AsyncExitStack = AsyncExitStack()

    async def connect(self):
        server_params = StdioServerParameters(
            command=self._command,
            args=self._args,
            env=self._env,
        )
```

You can see some of that cleanup code inside of the connect function and down a little bit lower.

<!-- diagram from video at 01:26 -->
*(on screen at 01:26: lines 22-41, `connect` and `session`; line 40 is cut off at the right edge)*

```python
    async def connect(self):
        server_params = StdioServerParameters(
            command=self._command,
            args=self._args,
            env=self._env,
        )
        stdio_transport = await self._exit_stack.enter_async_context(
            stdio_client(server_params)
        )
        _stdio, _write = stdio_transport
        self._session = await self._exit_stack.enter_async_context(
            ClientSession(_stdio, _write)
        )
        await self._session.initialize()

    def session(self) -> ClientSession:
        if self._session is None:
            raise ConnectionError(
                "Client session not initialized or cache not populated. Call connec
            )
```

At the cleanup, async enter and async exit functions as well.

<!-- diagram from video at 01:29 -->
*(on screen at 01:29: lines 48-67, the TODO stubs)*

```python
    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        # TODO: Call a particular tool and return the result
        return None

    async def list_prompts(self) -> list[types.Prompt]:
        # TODO: Return a list of prompts defined by the MCP server
        return []

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

    async def read_resource(self, uri: str) -> Any:
        # TODO: Read a resource, parse the contents and return it
        return []

    async def cleanup(self):
        await self._exit_stack.aclose()
```

<!-- diagram from video at 01:35 -->
*(on screen at 01:35: lines 62-80, `cleanup`, `__aenter__` and `__aexit__`)*

```python
    async def read_resource(self, uri: str) -> Any:
        # TODO: Read a resource, parse the contents and return it
        return []

    async def cleanup(self):
        await self._exit_stack.aclose()
        self._session = None

    async def __aenter__(self):
        await self.connect()
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.cleanup()


# For testing
async def main():
    async with MCPClient(
```

So it's very common practice to not just make use of this client session directly.

<!-- diagram from video at 01:38 -->
```mermaid
flowchart LR
    subgraph F["mcp_client.py"]
        A["MCP Client"] --- B["Client Session"]
    end
    B --- M["MCP Server"]
    A --- NA["Custom class we are authoring to make using the session easier"]
    B --- NB["Actual connection to the server"]
```

Instead, very common to wrap it up inside of a larger class that's going to manage some of this different resource stuff for you.

The next thing I want to clarify is why this client exists at all. So in other words, what is the client really doing for us here? Well, remember this flow that we looked at a little bit ago.

<!-- diagram from video at 01:54 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OC as Our Code
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OC: What repositories do I have?
    OC->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OC: Here are the tools
    OC->>C: Query + Tools
    C->>OC: ToolUse
    OC->>MC: Please run this tool with these args
    MC->>MS: CallToolRequest
    MS->>G: Request to Github
    G->>MS: Response
    MS->>MC: CallToolResult
    MC->>OC: Here's the result of running the tool
    OC->>C: toolResult
    C->>OC: Your repositories are...
    OC->>U: Your repositories are...
```

So we had our code right here.

<!-- diagram from video at 02:09 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OC as Our Code
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OC: What repositories do I have?
    rect rgb(245, 225, 215)
    Note over OC,MS: Our CLI code is using the client to get a list of tools to pass to Claude
    OC->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OC: Here are the tools
    OC->>C: Query + Tools
    end
    C->>OC: ToolUse
    rect rgb(245, 225, 215)
    Note over OC,MS: Our CLI code is using the client to call a tool
    OC->>MC: Please run this tool with these args
    MC->>MS: CallToolRequest
    MS->>G: Request to Github
    G->>MS: Response
    MS->>MC: CallToolResult
    MC->>OC: Here's the result of running the tool
    OC->>C: toolResult
    end
    C->>OC: Your repositories are...
    OC->>U: Your repositories are...
```

And at certain points in time, we needed, say, a list of tools to send off to Claude. And then later on after that, we also needed to run a tool that was requested by Claude. In order to reach out to our MCP server and get this list of tools or to run a tool, that's where we are making use of the MCP client. So we can imagine that this client is exposing some functionality that belongs to the server to the rest of our code base.

<!-- diagram from video at 02:23 -->
*(on screen at 02:23: mcp_client.py zoomed out, lines 4-22; line 3 is cut off at the top)*

```python
from contextlib import AsyncExitStack
from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client


class MCPClient:
    def __init__(
        self,
        command: str,
        args: list[str],
        env: Optional[dict] = None,
    ):
        self._command = command
        self._args = args
        self._env = env
        self._session: Optional[ClientSession] = None
        self._exit_stack: AsyncExitStack = AsyncExitStack()

    async def connect(self):
```

So inside of our code base, inside this project, specifically inside of the core directory, there is a lot of code already inside there that I put together that is making use of this class. So there is some other code that's going to call some of the different functions you see inside of here, like list tools, call tool, list prompts, get prompt, and so on.

<!-- diagram from video at 02:35 -->
*(on screen at 02:35: lines 29-48; line 40 is cut off at the right edge)*

```python
            stdio_client(server_params)
        )
        _stdio, _write = stdio_transport
        self._session = await self._exit_stack.enter_async_context(
            ClientSession(_stdio, _write)
        )
        await self._session.initialize()

    def session(self) -> ClientSession:
        if self._session is None:
            raise ConnectionError(
                "Client session not initialized or cache not populated. Call connec
            )
        return self._session

    async def list_tools(self) -> list[types.Tool]:
        # TODO: Return a list of tools defined by the MCP server
        return []

    async def call_tool(
```

<!-- diagram from video at 02:39 -->
*(on screen at 02:39: lines 44-62)*

```python
    async def list_tools(self) -> list[types.Tool]:
        # TODO: Return a list of tools defined by the MCP server
        return []

    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        # TODO: Call a particular tool and return the result
        return None

    async def list_prompts(self) -> list[types.Prompt]:
        # TODO: Return a list of prompts defined by the MCP server
        return []

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

    async def read_resource(self, uri: str) -> Any:
```

For right now, in this video, we're going to focus on implementing two functions, list tools and call tool.

<!-- diagram from video at 02:44 -->
*(on screen at 02:44: lines 40-59 with the `list_tools` stub selected; line 40 is cut off at the right edge)*

```python
                "Client session not initialized or cache not populated. Call connec
            )
        return self._session

    async def list_tools(self) -> list[types.Tool]:
        # TODO: Return a list of tools defined by the MCP server
        return []

    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        # TODO: Call a particular tool and return the result
        return None

    async def list_prompts(self) -> list[types.Prompt]:
        # TODO: Return a list of prompts defined by the MCP server
        return []

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
```

So as you just saw in the diagram, we looked at a moment ago, these two functions are going to be used in different parts of our code base to get a list of tools to provide off to Claude, and then eventually call a tool whenever Claude requests to call a tool.

<!-- diagram from video at 02:48 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OC as Our Code
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OC: What repositories do I have?
    rect rgb(245, 225, 215)
    Note over OC,MS: Our CLI code is using the client to get a list of tools to pass to Claude
    OC->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OC: Here are the tools
    OC->>C: Query + Tools
    end
    C->>OC: ToolUse
    rect rgb(245, 225, 215)
    Note over OC,MS: Our CLI code is using the client to call a tool
    OC->>MC: Please run this tool with these args
    MC->>MS: CallToolRequest
    MS->>G: Request to Github
    G->>MS: Response
    MS->>MC: CallToolResult
    MC->>OC: Here's the result of running the tool
    OC->>C: toolResult
    end
    C->>OC: Your repositories are...
    OC->>U: Your repositories are...
```

Implementing these two functions is going to be really simple and straightforward.

<!-- diagram from video at 02:58 -->
*(on screen at 02:58: back in the editor, lines 40-59 unchanged, "None" on line 52 selected; line 40 is cut off at the right edge)*

```python
                "Client session not initialized or cache not populated. Call connec
            )
        return self._session

    async def list_tools(self) -> list[types.Tool]:
        # TODO: Return a list of tools defined by the MCP server
        return []

    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        # TODO: Call a particular tool and return the result
        return None

    async def list_prompts(self) -> list[types.Prompt]:
        # TODO: Return a list of prompts defined by the MCP server
        return []

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
```

So let me show you how we're going to do it. We'll first begin with list tools. I'm going to remove the to do inside there and replace it with result is await self dot session.

I'm going to call that like a function list underscore tools, and then I will return result dot tools and that's it.

<!-- diagram from video at 03:23 -->
*(on screen at 03:23: `list_tools` implemented, lines 40-59; line 40 is cut off at the right edge)*

```python
                "Client session not initialized or cache not populated. Call connec
            )
        return self._session

    async def list_tools(self) -> list[types.Tool]:
        result = await self.session().list_tools()
        return result.tools

    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        # TODO: Call a particular tool and return the result
        return None

    async def list_prompts(self) -> list[types.Prompt]:
        # TODO: Return a list of prompts defined by the MCP server
        return []

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
```

So this is going to get access to our session, which is our actual connection to the MCP server. It's going to call a built in function to get a definition or a list of all the different tools that are implemented by that server. I'm going to get back results and then just return the tools and that's it.

Then we can implement call tool right here in a very similar fashion. So this will be. Return await self dot session, call tool tool name and tool input.

<!-- diagram from video at 03:52 -->
*(on screen at 03:52: `call_tool` implemented, lines 40-59; line 40 is cut off at the right edge)*

```python
                "Client session not initialized or cache not populated. Call connec
            )
        return self._session

    async def list_tools(self) -> list[types.Tool]:
        result = await self.session().list_tools()
        return result.tools

    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        return await self.session().call_tool(tool_name, tool_input)

    async def list_prompts(self) -> list[types.Prompt]:
        # TODO: Return a list of prompts defined by the MCP server
        return []

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []
```

Once again, getting access to the session, that is our connection to the server.

And I'm going to attempt to call a very specific tool. The name of the tool will be passed in along with the input parameters or input arguments to it that were provided by Claude. Now at this point in time, I would like to test out these two functions really quickly. To do so, we're going to go down to the bottom of this file where I put together a very small testing harness for us.

<!-- diagram from video at 04:11 -->
*(on screen at 04:11: the end of mcp_client.py, lines 73-88, with the testing block)*

```python
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.cleanup()


# For testing
async def main():
    async with MCPClient(
        command="uv", args=["run", "mcp_server.py"]
    ) as _client:
        pass


if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    asyncio.run(main())
```

So down here, you'll notice I put together this testing block so we can run this MCP client dot py file directly. And if we do so, we're going to form a connection to our MCP server, and then we can just run some commands against it and just see what we get back. Notice that in your version of the code, there's a comment in there about changing the command and args right here in case you are not making use of UV. So if you're not using UV, make sure you take a look at that comment.

Inside of this with block, I'm going to add in a little bit of testing code. So I'll say result is await underscore client list tools. And then I'm going to just print out the result that we get back.

<!-- diagram from video at 04:51 -->
*(on screen at 04:51: the test code in place of `pass`, lines 73-88)*

```python
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.cleanup()


# For testing
async def main():
    async with MCPClient(
        command="uv", args=["run", "mcp_server.py"]
    ) as _client:
        result = await _client.list_tools()
        print(result)


if __name__ == "__main__":
    if sys.platform == "win32":
        asyncio.set_event_loop_policy(asyncio.WindowsProactorEventLoopPolicy())
    asyncio.run(main())
```

So this should start up a copy of our MCP server, then attempt to get a list of all the different tools that are defined by it, and then just print up the result.

To test this out, I will flip back over to my terminal.

<!-- diagram from video at 05:05 -->
*(on screen at 05:05: terminal, the command typed)*

```text
(mcp) ➜  mcp uv run mcp_client.py
```

And do a UV run MCP underscore client dot py. And as usual, if you are not making use of UV, you'll just do a Python MCP client dot py. Okay, so I'll run that.

And there is our list of tool definitions.

<!-- diagram from video at 05:20 -->
*(on screen at 05:20: terminal, the printed list of tools, wrapped by the terminal as shown)*

```text
(mcp) ➜  mcp uv run mcp_client.py
[Tool(name='read_doc_contents', description='Read the contents of a document
 and return it as a string.', inputSchema={'properties': {'doc_id': {'descri
ption': 'Id of the document to read', 'title': 'Doc Id', 'type': 'string'}},
 'required': ['doc_id'], 'title': 'read_documentArguments', 'type': 'object'
}), Tool(name='edit_document', description='Edit a document by replacing a s
tring in the documents content with a new string', inputSchema={'properties'
: {'doc_id': {'description': 'Id of the document that will be edited', 'titl
e': 'Doc Id', 'type': 'string'}, 'old_str': {'description': 'The text to rep
lace. Must match exactly, including whitespace', 'title': 'Old Str', 'type':
 'string'}, 'new_str': {'description': 'The new text to insert in place of t
he old text', 'title': 'New Str', 'type': 'string'}}, 'required': ['doc_id',
 'old_str', 'new_str'], 'title': 'edit_documentArguments', 'type': 'object'}
)]
(mcp) ➜  mcp
```

So I can see inside of here that I have the read doc contents tool, which we put together a little bit ago, and our edit document tool as well. Each one has a description and a input schema as well. So this is our tool definition, which will eventually be passed off to Claude.

Now, before we move on, there's one other thing I want to test.

<!-- diagram from video at 05:37 -->
*(on screen at 05:37: VS Code with the "core" folder expanded in the Explorer, and mcp_client.py lines 41-59)*

```text
core
  __init__.py
  bedrock.py
  chat.py
  cli_chat.py
  cli.py
  tools.py
.env
.gitignore
main.py
mcp_client.py
mcp_server.py
README.md
```

```python
            )
        return self._session

    async def list_tools(self) -> list[types.Tool]:
        result = await self.session().list_tools()
        return result.tools

    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        return await self.session().call_tool(tool_name, tool_input)

    async def list_prompts(self) -> list[types.Prompt]:
        # TODO: Return a list of prompts defined by the MCP server
        return []

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []
```

Remember, we just implemented the function that's going to allow us to list out some tools and pass them off to Claude.

<!-- diagram from video at 05:43 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OC as Our Code
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OC: What repositories do I have?
    rect rgb(245, 225, 215)
    Note over OC,MS: Our CLI code is using the client to get a list of tools to pass to Claude
    OC->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OC: Here are the tools
    OC->>C: Query + Tools
    end
    C->>OC: ToolUse
    rect rgb(245, 225, 215)
    Note over OC,MS: Our CLI code is using the client to call a tool
    OC->>MC: Please run this tool with these args
    MC->>MS: CallToolRequest
    MS->>G: Request to Github
    G->>MS: Response
    MS->>MC: CallToolResult
    MC->>OC: Here's the result of running the tool
    OC->>C: toolResult
    end
    C->>OC: Your repositories are...
    OC->>U: Your repositories are...
```

And the function that's going to allow us to call a tool that is implemented by the MCP server and then pass the result off to Claude as well. I have already implemented the code that is going to call list tools and call tool for us somewhere else inside this project.

<!-- diagram from video at 05:57 -->
*(on screen at 05:57: mcp_client.py, lines 40-58; line 39 is cut off at the top and line 40 at the right edge)*

```python
                "Client session not initialized or cache not populated. Call connec
            )
        return self._session

    async def list_tools(self) -> list[types.Tool]:
        result = await self.session().list_tools()
        return result.tools

    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        return await self.session().call_tool(tool_name, tool_input)

    async def list_prompts(self) -> list[types.Prompt]:
        # TODO: Return a list of prompts defined by the MCP server
        return []

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
```

So now that we have added in this functionality, now that we have defined these tools and the ability to call a particular tool, we can now run our CLI again and attempt to get Claude to make use of these tools. In other words, we can ask Claude to inspect the contents of some particular document and even edit a document. So let me show you how we do that. Inside of my MCP server, I just want to give you a reminder that there is a document with a ID of report.pdf.

<!-- diagram from video at 06:23 -->
*(on screen at 06:23: mcp_server.py, lines 1-20; lines 10, 11 and 13 are cut off at the right edge)*

```python
from pydantic import Field
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditu
    "outlook.pdf": "This document presents the projected future performance of the
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equ
}


@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string.",
)
```

And it has some texture of something like a 20 meter condenser tower. I'm going to go back over to my terminal and I'm going to run my project with a UV run main.py. And then I'm going to ask Claude, what is the contents of the report.pdf document?

<!-- diagram from video at 06:37 -->
*(on screen at 06:37: terminal, the CLI started and the question typed)*

```text
(mcp) ➜  mcp uv run main.py
> What is the contents of the report.pdf document?
```

And make sure you put in exactly report.pdf here.

And when we run this, we're sending off, along with the request, our list of tools. Claude is going to decide to use the read document tool and it's going to get the contents of the document. And then we will see that, yes, Claude was able to get the contents of that document.

<!-- diagram from video at 06:59 -->
*(on screen at 06:59: terminal, Claude's reply)*

```text
(mcp) ➜  mcp uv run main.py
> What is the contents of the report.pdf document?
I'll check the contents of the report.pdf document for you.

Response:
The report.pdf document contains information about the state of a 20m conden
ser tower.
>
```

We are told that the report is something about a 20 meter condenser tower.

All right. So at this point, we have added in some functionality around our client. Remember, the client is what allows us to access some functionality that is implemented inside of the MCP server. At this point in time, we have been able to list out some tools that are created by the server and execute a tool that has been implemented by the server.

Okay.

Now that we have our MCP server working, it's time to build the client side. The client is what allows our application code to communicate with the MCP server and access its functionality.

### Understanding the Client Architecture

In most real-world projects, you'll either implement an MCP client or an MCP server - not both. We're building both in this project just so you can see how they work together.

![Diagram noting that a project normally implements either an MCP client or an MCP server; our project implements both, showing the MCP client inside our server connected to the MCP server](images/e05ff8cc824d.png)

The MCP client consists of two main components:

- **MCP Client** - A custom class we create to make using the session easier
- **Client Session** - The actual connection to the server (part of the MCP Python SDK)

![Diagram of mcp_client.py containing the MCP Client, a custom class we author to make using the session easier, and the Client Session, the actual connection to the MCP server](images/8496bb45df0f.png)

The client session requires careful resource management - we need to properly clean up connections when we're done. That's why we wrap it in our own class that handles all the cleanup automatically.

### How the Client Fits Into Our Application

Remember our application flow diagram? The client is what enables our code to interact with the MCP server at two key points:

![Sequence diagram of the application flow with callouts highlighting where our CLI code uses the client to get a list of tools to pass to Claude and where it uses the client to call a tool](images/abd2d482edca.png)

Our CLI code uses the client to:

- Get a list of available tools to send to Claude
- Execute tools when Claude requests them

### Implementing Core Client Functions

We need to implement two essential functions: `list_tools()` and `call_tool()`.

#### List Tools Function

This function gets all available tools from the MCP server:

```python
async def list_tools(self) -> list[types.Tool]:
    result = await self.session().list_tools()
    return result.tools
```

It's straightforward - we access our session (the connection to the server), call the built-in `list_tools()` method, and return the tools from the result.

#### Call Tool Function

This function executes a specific tool on the server:

```python
async def call_tool(
    self, tool_name: str, tool_input: dict
) -> types.CallToolResult | None:
    return await self.session().call_tool(tool_name, tool_input)
```

We pass the tool name and input parameters (provided by Claude) to the server and return the result.

### Testing the Client

The client file includes a simple test harness at the bottom. Have it call one of your new methods and print the result:

```python
async with MCPClient(
    command="uv", args=["run", "mcp_server.py"]
) as client:
    result = await client.list_tools()
    print(result)
```

Then run the file directly to verify everything works:

uv run mcp_client.py

This will connect to your MCP server and print out the available tools. You should see output showing your tool definitions, including descriptions and input schemas.

### Putting It All Together

Once the client functions are implemented, you can test the complete flow by running your main application:

uv run main.py

Try asking:

What is the contents of the report.pdf document?

Here's what happens behind the scenes:

1. Your application uses the client to get available tools
2. These tools are sent to Claude along with your question
3. Claude decides to use the read_doc_contents tool
4. Your application uses the client to execute that tool
5. The result is returned to Claude, who then responds to you

The client acts as the bridge between your application logic and the MCP server's functionality, making it easy to integrate powerful tools into your AI workflows.
