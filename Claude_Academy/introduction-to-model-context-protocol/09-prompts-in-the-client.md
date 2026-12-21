# Prompts in the client

> Source: https://academy.claude.com/courses/introduction-to-model-context-protocol/prompts-in-the-client · 7 min

### Video: Prompts in the client

Our last major task is to implement some functionality inside of our MCP client and allow us to list out all the different prompts that are defined inside the MCP server and also get a particular prompt with some variables interpolated into it.

<!-- visual at 00:00 skipped: transition (empty VS Code window with the faded logo, before the file opens) -->

So let's first implement list prompts.

<!-- diagram from video at 00:03 -->

*(on screen at 00:03: `mcp_client.py`, lines 50-69)*

```python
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

    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)
```

I will delete the comment and replace it with a result is await self session list prompts and then I will return result dot prompts and that's pretty much it.

<!-- diagram from video at 00:26 -->

*(on screen at 00:26)*

```python
    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        return await self.session().call_tool(tool_name, tool_input)

    async def list_prompts(self) -> list[types.Prompt]:
        result = await self.session().list_prompts()
        return result.prompts

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)
```

And then get prompt.

<!-- diagram from video at 00:28 -->

*(on screen at 00:28: hover tooltip on `get_prompt`)*

```text
def get_prompt(self, prompt_name, args: dict[str, str])
Full name: mcp_client.MCPClient.get_prompt
(method) async def get_prompt(
    self: Self@MCPClient,
    prompt_name: Unknown,
    args: dict[str, str]
) -> list[Unknown]
```

Now, to be clear, when we get a individual prompt, we're going to be given some number of arguments.

<!-- diagram from video at 00:33 -->

*(on screen at 00:33: `args: dict[str, str]` selected in the `get_prompt` signature; `mcp_client.py`, lines 50-69)*

```python
    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        return await self.session().call_tool(tool_name, tool_input)

    async def list_prompts(self) -> list[types.Prompt]:
        result = await self.session().list_prompts()
        return result.prompts

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        # TODO: Get a particular prompt defined by the MCP server
        return []

    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)
```

These arguments will eventually show up inside of our prompt function. So for example, inside a format document right here, we expect to receive a document ID.

<!-- diagram from video at 00:52 -->

*(on screen at 00:52: `mcp_server.py`, `doc_id` selected in `format_document`, with a hover tooltip on `str`: "class str(o: object=...)", "class str(o: bytes, encoding: str=..., errors: str=...)", "str(object='') -> str", "str(bytes_or_buffer[, encoding[, errors]]) -> str", "Create a new string object from the given object. If encoding or errors is specified, then the object must expose a data buffer that will be decoded using the given encoding and error handler. Otherwise, returns the result of"; the code behind the tooltip, lines 62-79, right edge cut off:)*

```python
@mcp.prompt(
    name="format",
    description="Rewrites the contents of the document in Markdown format.",
)
def format_document(
    doc_id: str = Field(description="Id of the document to format"),
) -> list[base.Message]:
    prompt = f"""
    Your goal is to reformat a document to be written with markdown syntax.

    The id of the document you need to reformat is:
    <document_id>
    {doc_id}
    </document_id>

    Add in headers, bullet points, tables, etc as necessary. Feel free to add in ex
    Use the 'edit_document' tool to edit the document. After the document has been
    """
```

<!-- diagram from video at 00:55 -->

*(on screen at 00:55: the `format_document` prompt, right edge cut off)*

```python
    name="format",
    description="Rewrites the contents of the document in Markdown format.",
)
def format_document(
    doc_id: str = Field(description="Id of the document to format"),
) -> list[base.Message]:
    prompt = f"""
    Your goal is to reformat a document to be written with markdown syntax.

    The id of the document you need to reformat is:
    <document_id>
    {doc_id}
    </document_id>

    Add in headers, bullet points, tables, etc as necessary. Feel free to add in ex
    Use the 'edit_document' tool to edit the document. After the document has been
    """

    return [base.UserMessage(prompt)]
```

Inside of this args dictionary, the expectation is that there will be a document ID key and that will be passed in to the appropriate function over here.

And then we will get that value interpolated into the prompt itself.

<!-- diagram from video at 00:58 -->

*(on screen at 00:58: back in `mcp_client.py`, the TODO and `return []` deleted)*

```python
    async def get_prompt(self, prompt_name, args: dict[str, str]):
        res
```

So inside of the get prompt function, I will get a result from self session, get prompt.

<!-- diagram from video at 01:02 -->

*(on screen at 01:02)*

```python
    async def get_prompt(self, prompt_name, args: dict[str, str]):
        result = await self.session
```

I'm going to pass in the prompt name. That's the name of the prompt I want to retrieve.

And then I'll pass in the arguments and then I will return result dot messages.

<!-- diagram from video at 01:24 -->

*(on screen at 01:24: final state, saved)*

```python
    async def call_tool(
        self, tool_name: str, tool_input: dict
    ) -> types.CallToolResult | None:
        return await self.session().call_tool(tool_name, tool_input)

    async def list_prompts(self) -> list[types.Prompt]:
        result = await self.session().list_prompts()
        return result.prompts

    async def get_prompt(self, prompt_name, args: dict[str, str]):
        result = await self.session().get_prompt(prompt_name, args)
        return result.messages

    async def read_resource(self, uri: str) -> Any:
        result = await self.session().read_resource(AnyUrl(uri))
        resource = result.contents[0]

        if isinstance(resource, types.TextResourceContents):
            if resource.mimeType == "application/json":
                return json.loads(resource.text)
```

So those are the messages coming back. They form some kind of conversation that we want to feed directly into Claude. And that's it.

That's all we have to do for our client. So now we can test this out inside of the CLI itself. I'll flip back over, run the project again.

<!-- diagram from video at 01:26 -->

*(on screen at 01:26: the terminal still shows the Inspector's server log)*

```text
n/com.apple.security.cryptexd/codex.system/bootstrap/usr/appleinternal/bin:/
Applications/iTerm.app/Contents/Resources/utilities:/Users/[user]/.orbstack
/bin","SHELL":"/bin/zsh","TERM":"xterm-256color","USER":"[user]"}'
}
Stdio transport: command=/opt/homebrew/bin/uv, args=run,--with,mcp,mcp,run,m
cp_server.py
Spawned stdio transport
Connected MCP client to backing server transport
Created web app transport
Created web app transport
Set up MCP proxy
Received message for sessionId a3f4e9c8-8544-4d4d-8e82-2644d4ee3967
Received message for sessionId a3f4e9c8-8544-4d4d-8e82-2644d4ee3967
Received message for sessionId a3f4e9c8-8544-4d4d-8e82-2644d4ee3967
Received message for sessionId a3f4e9c8-8544-4d4d-8e82-2644d4ee3967
Received message for sessionId a3f4e9c8-8544-4d4d-8e82-2644d4ee3967
(mcp) ➜  mcp
```

And now if I put in a slash right here, I'll see that I can access this format command.

<!-- diagram from video at 01:32 -->

*(on screen at 01:32)*

```text
(mcp) ➜  mcp uv run main.py
> /
   /format  Rewrites the contents of the document in Markdown format.
```

Now format is really just the name of the prompt that we're going to invoke. So if I select that and then hit space, I'll then be asked to select one of the different documents and you'll go with plan.md.

<!-- diagram from video at 01:41 -->

*(on screen at 01:41)*

```text
(mcp) ➜  mcp uv run main.py
> /format doc_id
         deposition.md
         report.pdf
         financials.docx
         outlook.pdf
         plan.md
         spec.txt
```

I'll hit enter.

<!-- diagram from video at 01:47 -->

*(on screen at 01:47)*

```text
(mcp) ➜  mcp uv run main.py
> /format plan.md
```

<!-- diagram from video at 01:50 -->

*(on screen at 01:50)*

```text
(mcp) ➜  mcp uv run main.py
> /format plan.md
I'll help you reformat the document with markdown syntax. Let me first read
the current content of the document to understand what I'm working with.
```

And then we're taking that entire prompt, really just that single user message and feeding it directly into Claude.

So Claude now has the instructions to go and reformat a document into Markdown syntax. And it has also been given the ID of the document that we want to reformat. So the first thing it needs to do here is go and fetch that document's contents. And it will do so by using the get document tool.

<!-- diagram from video at 02:07 -->

*(on screen at 02:07)*

```text
(mcp) ➜  mcp uv run main.py
> /format plan.md
I'll help you reformat the document with markdown syntax. Let me first read
the current content of the document to understand what I'm working with.
Now I'll reformat the document with markdown syntax to enhance its presentat
ion:
```

And then finally, Claude is going to respond with the Markdown version of this document.

<!-- diagram from video at 02:11 -->

*(on screen at 02:11)*

```text
Response:
# Project Implementation Plan

## Overview
The plan outlines the steps for the project's implementation. This document
serves as a roadmap for all team members to follow throughout the project li
fecycle.

## Implementation Phases
```

So here is the document with a bunch of Markdown syntax inside of it.

<!-- diagram from video at 02:17 -->

*(on screen at 02:17: scrolling through the response)*

```text
## Implementation Phases

### Phase 1: Planning & Requirements Gathering
- **Requirements Analysis**: Identify all functional and non-functional requ
irements
- **Scope Definition**: Clearly define project boundaries and deliverables
- **Timeline Development**: Create detailed project timeline with milestones

### Phase 2: Design & Architecture
- **System Architecture**: Develop the technical blueprint
- **UI/UX Design**: Create wireframes and user experience flows
- **Data Modeling**: Design database schemas and relationships
```

<!-- diagram from video at 02:18 -->

*(on screen at 02:18)*

```text
### Phase 3: Development
- **Environment Setup**: Configure development, testing, and production envi
ronments
- **Core Functionality**: Implement primary features
- **Integration Points**: Develop connections to external systems

### Phase 4: Testing
- **Unit Testing**: Verify individual components
- **Integration Testing**: Ensure components work together
- **User Acceptance Testing**: Validate with stakeholders

### Phase 5: Deployment & Maintenance
- **Deployment Strategy**: Plan for smooth transition to production
- **Training**: Prepare users for the new system
- **Support**: Establish ongoing maintenance procedures

## Resource Allocation
```

<!-- diagram from video at 02:19 -->

*(on screen at 02:19)*

```text
| Resource Type | Allocation | Timeline |
|--------------|------------|----------|
| Development Team | 5 FTE | Phases 1-5 |
| QA Engineers | 2 FTE | Phases 3-4 |
| Project Management | 1 FTE | All Phases |
| Infrastructure | Cloud-based | Continuous |

## Risk Management

- **Identified Risks**:
  - Timeline delays
  - Scope creep
  - Technical challenges
  - Resource constraints

- **Mitigation Strategies**:
  - Weekly progress reviews
```

All right. Since it looked like this worked as fine, let's do a quick recap on prompts and make sure we understand what they are all about.

<!-- diagram from video at 02:24 -->

*(on screen at 02:24: slide "Prompts", with a box "MCP Server" / "Prompt" holding the code)*

- Defines a set of User and Assistant messages that can be used by the client
- These prompts should be high quality, well-tested, and relevant to the overall purpose of the MCP

```python
@mcp.prompt(
   name="format",
   description="Rewrites the contents of
a document in Markdown format",
)
def format_document(
   doc_id: str,
) -> list[base.Message]:
   # Return a list of messages
```

We begin by writing out and evaling a prompt that has some relevancy to our MCP server's purpose. In our case, we were making a document server. So having some functionality or something about rewriting a document in a different style, I think it kind of makes sense. Once we have put our prompt together, we'll define a prompt inside the MCP server, and then our client can ask for that prompt at any point in time.

When we ask for the prompt, we will put in some number of arguments that will be provided to this prompting function right here as keyword arguments.

<!-- diagram from video at 02:57 -->

*(on screen at 02:57: the same slide with `doc_id: str,` selected)*

- Defines a set of User and Assistant messages that can be used by the client
- These prompts should be high quality, well-tested, and relevant to the overall purpose of the MCP

```python
@mcp.prompt(
   name="format",
   description="Rewrites the contents of
a document in Markdown format",
)
def format_document(
   doc_id: str,
) -> list[base.Message]:
   # Return a list of messages
```

And then our function can make use of those keyword arguments inside the prompt itself.

The final step in building our MCP client is implementing prompt functionality. This allows us to list all available prompts from the server and retrieve specific prompts with variables filled in.

### Implementing List Prompts

The `list_prompts` method is straightforward. It calls the session's list prompts function and returns the prompts:

```python
async def list_prompts(self) -> list[types.Prompt]:
    result = await self.session().list_prompts()
    return result.prompts
```

### Getting Individual Prompts

The `get_prompt` method is more interesting because it handles variable interpolation. When you request a prompt, you provide arguments that get passed to the prompt function as keyword arguments:

```python
async def get_prompt(self, prompt_name, args: dict[str, str]):
    result = await self.session().get_prompt(prompt_name, args)
    return result.messages
```

For example, if your server has a `format_document` prompt that expects a `doc_id` parameter, the arguments dictionary would contain `{"doc_id": "plan.md"}`. This value gets interpolated into the prompt template.

### Testing Prompts in Action

Once implemented, you can test prompts through the CLI. When you type a slash (`/`), available prompts appear as commands. Highlight a prompt like "format" with the arrow keys, then press the space bar, not Enter, to list the documents. Enter crashes the app until you pick one, so highlight a document first and then press Enter.

![The CLI after typing "/format plan.md", showing a dropdown of available documents — deposition.md, report.pdf, financials.docx, outlook.pdf, plan.md, and spec.txt — with plan.md highlighted](images/d4db71aadca3.png)

After selecting a document, the system sends the complete prompt to Claude. The AI receives both the formatting instructions and the document ID, then uses available tools to fetch and process the content.

### How Prompts Work

![Slide explaining prompts: they define a set of user and assistant messages clients can use and should be high quality, well-tested, and relevant to the MCP's purpose — alongside an MCP server code snippet defining a "format" prompt with the @mcp.prompt decorator](images/746dff951e80.png)

Prompts define a set of user and assistant messages that clients can use. They should be high-quality, well-tested, and relevant to your MCP server's purpose. The workflow is:

- Write and evaluate a prompt relevant to your server's functionality
- Define the prompt in your MCP server using the `@mcp.prompt` decorator
- Clients can request the prompt at any time
- Arguments provided by the client become keyword arguments in your prompt function
- The function returns formatted messages ready for the AI model

This system creates reusable, parameterized prompts that maintain consistency while allowing customization through variables. It's particularly useful for complex workflows where you want to ensure the AI receives properly structured instructions every time.
