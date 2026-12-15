# Accessing resources

> Source: https://academy.claude.com/courses/introduction-to-model-context-protocol/accessing-resources · 7 min

### Video: Accessing resources

We have defined two separate resources inside of our MCP server. So now our client needs the ability to request these resources.

<!-- diagram from video at 00:00 -->
```mermaid
sequenceDiagram
    participant U as User
    participant O as Our Code
    participant C as MCP Client
    participant S as MCP Server
    U->>O: What's in the @...
    O->>C: I need a list of document names to put in the autocomplete
    C->>S: ReadResourceRequest<br/>docs://documents
    S->>C: ReadResourceResult<br/>List of doc names
    C->>O: Great! I'll put these doc names into the autocomplete
```

To do so, we're going to add in a single function inside of our MCP client. And remember, this MCP client is going to have some functionality that we're putting together that is going to be used by the rest of our application.

And I've already put together that code already. So somewhere else inside this project, something is going to try to make use of this function that we're about to add into the MCP client. To get started, I'm going to open up the MCP client file again.

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: `mcp_client.py`, top of the file, lines 1-20)*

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

I'm going to scroll down and find read resource right here.

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: `read_resource` still holds its TODO, lines 55-74)*

```python
        return []

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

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
```

So our goal inside of here is to read a particular resource by making a request off to our MCP server and then parse the contents that come back depending upon its MIME type and then just return whatever data we get. So you'll notice that an argument to it is the URI. This is going to be the URI of the resource that we want to fetch from the server. In order to make a request, just to get all of our types nicely, we're going to add two imports at the very top of the file.

I'm going to add in an import for the JSON module. And from Pydantic, I will import any URL.

<!-- diagram from video at 01:03 -->
*(on screen at 01:03: back at the top of the file, then the two imports are typed)*

```python
import sys
import asyncio
import json
from pydantic import AnyUrl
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
```

Then I'll go back down to our read resource function. I'm going to clear out the comment and the return statement.

<!-- diagram from video at 01:20 -->
*(on screen at 01:20: the TODO comment and `return []` deleted)*

```python
    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

    async def read_resource(self, uri: str) -> Any:


    async def cleanup(self):
        await self._exit_stack.aclose()
        self._session = None
```

Then I'll get a result from calling await self session. I want to read resource.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30)*

```python
    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource()
```

And then again, this is really just to get the types to work out. We're going to put in a, any URL with the input URI.

Then I'm going to take from that result response, or excuse me, result contents at zero.

<!-- diagram from video at 01:47 -->
*(on screen at 01:47)*

```python
    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]
```

And I want to make this clear right here, why we were adding this in. So just a moment ago inside of our inspector, we saw the response we get back.

<!-- diagram from video at 01:48 -->
```mermaid
sequenceDiagram
    participant U as User
    participant O as Our Code
    participant C as MCP Client
    participant S as MCP Server
    U->>O: What's in the @...
    O->>C: I need a list of document names to put in the autocomplete
    C->>S: ReadResourceRequest<br/>docs://documents
    S->>C: ReadResourceResult<br/>List of doc names
    C->>O: Great! I'll put these doc names into the autocomplete
```

<!-- diagram from video at 01:49 -->
*(on screen at 01:49: MCP Inspector v0.10.2, Resources tab; "docs://documents" under Resources, "fetch_doc" under Resource Templates; the result of reading docs://documents/report.pdf; History: "6. resources/read", "5. completion/complete", "4. resources/read", "3. resources/templates/list", "2. resources/list"; Server Notifications: "No notifications yet")*

```text
{
  contents: [
    0: {
      uri: "docs://documents/report.pdf"
      mimeType: "text/plain"
      text: "The report details the state of a 20m condenser tower."
    }
  ]
}
```

So this is essentially that result variable.

The result has a contents list and there's going to be a list of elements inside there. We really only care about the very first one. So I want to get the first dictionary. I want to access the type property and the MIME type.

I want specifically the MIME type because it's going to help me understand what kind of data we got back. If it is JSON, then I want to make sure I parse the text as JSON and return that result. So let me show you how we're going to do that. I'm going to add in a, if is instance.

<!-- diagram from video at 02:17 -->
*(on screen at 02:17: back in the editor, a new empty line opened under the `resource` line)*

```python
    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]



    async def cleanup(self):
        await self._exit_stack.aclose()
        self._session = None
```

Of resource types, text, resource, contents, and inside there, if resource MIME type is equal to application JSON.

<!-- diagram from video at 02:41 -->
*(on screen at 02:41: hover tooltip on `mimeType`: "statement NoneType()", "The MIME type of this resource, if known. Full name: mcp.types.ResourceContents.mimeType", "(variable) mimeType: str | None", "The MIME type of this resource, if known.")*

```python
        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
```

So this is our hint in use. If the server told us that it's giving us back some JSON, we need to make sure that we parse the text content as JSON. So I will return in that case, a JSON loads of resource dot text.

<!-- diagram from video at 02:50 -->
*(on screen at 02:50)*

```python
    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)
```

And then otherwise, if we don't fall into that if statement and return early, I want to just return resource dot text.

<!-- diagram from video at 03:03 -->
*(on screen at 03:03: `return resource.text` typed and selected; on screen it is indented inside the `isinstance` block, at the level of the inner `if`; the file is not saved yet; lines 59-75:)*

```python
    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)

            return resource.text

    async def cleanup(self):
        await self._exit_stack.aclose()
        self._session = None
```

So in this scenario, we'd be returning the text as just plain text. We're not parsing anything.

<!-- diagram from video at 03:04 -->
*(on screen at 03:04: the Inspector again, the whole `contents` result selected; same result as shown above)*

```text
{
  contents: [
    0: {
      uri: "docs://documents/report.pdf"
      mimeType: "text/plain"
      text: "The report details the state of a 20m condenser tower."
    }
  ]
}
```

So this would really be the case in which we get back the contents of a single document.

All right. So that should really be it. We've got our read resource put together.

<!-- diagram from video at 03:13 -->
*(on screen at 03:13: final `read_resource`, file saved)*

```python
    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)

            return resource.text

    async def cleanup(self):
        await self._exit_stack.aclose()
        self._session = None
```

Now, again, I want to remind you, I know I've said this several times, but I just want to remind you because I think it might be a little bit unclear.

<!-- diagram from video at 03:16 -->
*(on screen at 03:16: the Inspector with the browser tab bar visible (tabs "000 - Module ...", "000 - Features", "000 - Agents", "000 - MCP - D...", "MCP Inspector"); same Resources view and result as shown above)*

```text
{
  contents: [
    0: {
      uri: "docs://documents/report.pdf"
      mimeType: "text/plain"
      text: "The report details the state of a 20m condenser tower."
    }
  ]
}
```

<!-- diagram from video at 03:18 -->
```mermaid
sequenceDiagram
    participant U as User
    participant O as Our Code
    participant C as MCP Client
    participant S as MCP Server
    U->>O: What's in the @...
    O->>C: I need a list of document names to put in the autocomplete
    C->>S: ReadResourceRequest<br/>docs://documents
    S->>C: ReadResourceResult<br/>List of doc names
    C->>O: Great! I'll put these doc names into the autocomplete
```

The code that we're writing inside of the MCP client is being used from several other places inside of this code base. So somewhere else in this code base, we're going to be calling that function that we just put together to get the list of document names and then eventually get the contents of a document to put into a prompt.

<!-- diagram from video at 03:36 -->
*(on screen at 03:36: the same frame as 03:13, the final `read_resource` code)*

```python
    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)

            return resource.text

    async def cleanup(self):
        await self._exit_stack.aclose()
        self._session = None
```

So at this point, everything should essentially work because the rest of the work has already been done for us. So with that in mind, let's go back over to our terminal and we're going to test out our CLI application again and see if this mention feature works.

<!-- diagram from video at 03:49 -->
*(on screen at 03:49: the terminal still shows the Inspector's server log)*

```text
/bin","SHELL":"/bin/zsh","TERM":"xterm-256color","USER":"[user]"}'
}
Stdio transport: command=/opt/homebrew/bin/uv, args=run,--with,mcp,mcp,run,mcp_server.py
Spawned stdio transport
Connected MCP client to backing server transport
Created web app transport
Created web app transport
Set up MCP proxy
Received message for sessionId 2433a615-48d4-4462-bf6f-8c5c58a1c4b8
Received message for sessionId 2433a615-48d4-4462-bf6f-8c5c58a1c4b8
Received message for sessionId 2433a615-48d4-4462-bf6f-8c5c58a1c4b8
Received message for sessionId 2433a615-48d4-4462-bf6f-8c5c58a1c4b8
Received message for sessionId 2433a615-48d4-4462-bf6f-8c5c58a1c4b8
Received message for sessionId 2433a615-48d4-4462-bf6f-8c5c58a1c4b8
Received message for sessionId 2433a615-48d4-4462-bf6f-8c5c58a1c4b8
```

Okay. So back over here, I'll do a UV run main dot py. And now I should be able to say something like what's in the at. And there we go.

<!-- diagram from video at 03:59 -->
*(on screen at 03:59: the resource autocomplete)*

```text
(mcp) ➜  mcp uv run main.py
> Whats in the @deposition.md
                deposition.md     Resource
                report.pdf        Resource
                financials.docx   Resource
                outlook.pdf       Resource
                plan.md           Resource
                spec.txt          Resource
```

I see my list of resources and I can use the arrow key to scroll through. Once I am at a resource I like, I'll just hit space and we'll insert that resource. So what's in the report dot PDF document. And now I can tell you that everything is working as expected here.

In other words, the contents of this document is being sent off to Claude inside of a prompt. So if I submit this, I should see an immediate response and it's going to tell me what is inside of report PDF.

<!-- diagram from video at 04:22 -->
*(on screen at 04:22)*

```text
(mcp) ➜  mcp uv run main.py
> Whats in the @report.pdf document?

Response:
The report.pdf document contains details about the state of a 20-meter condenser tower.
>
```

So this time around, Claude did not have to use a tool to read the contents of the document. All right.

So that is resources. Again, we make use of resources to expose some amount of information from our MCP server.

<!-- diagram from video at 04:36, 04:37 -->
*(on screen at 04:36 and 04:37: back in the editor, the final code (lines 59-75), then with a hover tooltip on `str`: "class str(o: object=...)", "class str(o: bytes, encoding: str=..., errors: str=...)", "str(object='') -> str", "str(bytes_or_buffer[, encoding[, errors]]) -> str", "Create a new string object from the given object. If encoding or errors is specified, then the object must expose a data buffer that will be decoded using the given encoding and error handler. Otherwise, returns the result of" (cut off))*

```python
    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)

            return resource.text

    async def cleanup(self):
        await self._exit_stack.aclose()
        self._session = None
```

Resources in MCP allow your server to expose information that can be directly included in prompts, rather than requiring tool calls to access data. This creates a more efficient way to provide context to AI models.

![Sequence diagram of resource access: a user types "What's in the @..." in the CLI, our code sends a ReadResourceRequest to the MCP server, and the server returns a ReadResourceResult containing the resource content](images/f2baa6225bba.png)

The diagram above shows how resources work: when a user types something like "What's in the @..." our code recognizes this as a resource request, sends a ReadResourceRequest to the MCP server, and gets back a ReadResourceResult with the actual content.

### Implementing Resource Reading

To enable resource access in your MCP client, you need to implement a `read_resource` function. First, add the necessary imports:

```python
import json
from pydantic import AnyUrl
```

The core function makes a request to the MCP server and processes the response based on its MIME type:

```python
async def read_resource(self, uri: str) -> Any:
    result = await self.session().read_resource(AnyUrl(uri))
    resource = result.contents[0]

    if isinstance(resource, types.TextResourceContents):
        if resource.mimeType == "application/json":
            return json.loads(resource.text)

    return resource.text
```

### Understanding the Response Structure

When you request a resource, the server returns a result with a `contents` list. We access the first element since we typically only need one resource at a time. The response includes:

- The actual content (text or data)
- A MIME type that tells us how to parse the content
- Other metadata about the resource

### Content Type Handling

The function checks the MIME type to determine how to process the content:

- If it's `application/json`, parse the text as JSON and return the parsed object
- Otherwise, return the raw text content

This approach handles both structured data (like JSON) and plain text documents seamlessly.

### Testing Resource Access

Once implemented, you can test the resource functionality through your CLI application. When you type "@" followed by a resource name, the system will:

1. Show available resources in an autocomplete list
2. Let you select a resource using arrow keys and space
3. Include the resource content directly in your prompt
4. Send everything to the AI model without requiring additional tool calls

This creates a much smoother user experience compared to having the AI model make separate tool calls to access document contents. The resource content becomes part of the initial context, allowing for immediate responses about the data.
