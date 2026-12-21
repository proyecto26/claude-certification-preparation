# Defining tools with MCP

> Source: https://academy.claude.com/courses/introduction-to-model-context-protocol/defining-tools-with-mcp · 10 min

### Video: Defining tools with MCP

Let's start to make an MCP server for our CLI chatbot. As you saw, the CLI itself already works, and we can already chat with Claude, but there's no additional functionality around the MCP server tied to it just yet. So we're going to work on adding in this MCP server that is going to have two tools in it for right now. It is going to have one tool to read a document, and one tool to update the contents of a document.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    subgraph S["Our<br/>MCP Server"]
        R["Tool to read a doc"]
        U["Tool to update a doc"]
    end
    S --- D1["document.pdf"]
    S --- D2["spreadsheet.xlsx"]
    S --- D3["report.txt"]
    S --- D4["spec.md"]
```

The implementation of the server is going to be placed into the mcp_server.py file inside of the root project directory.

<!-- visual at 00:22 skipped: transition (empty VS Code window with no file open, before mcp_server.py appears) -->

Inside of here, I've already gone through a little bit of work to set up a basic MCP server.

<!-- diagram from video at 00:26 -->
*(on screen at 00:26: VS Code, mcp_server.py as provided in the project, lines 1-20; long lines are cut off at the right edge of the window)*

```python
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

# TODO: Write a tool to read a doc
# TODO: Write a tool to edit a doc
# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc
```

And then I defined a collection of documents that are going to exist only in memory. And then finally, I put together some different to-do items.

<!-- diagram from video at 00:38 -->
*(on screen at 00:38: the same file scrolled down, lines 13-24)*

```python
}

# TODO: Write a tool to read a doc
# TODO: Write a tool to edit a doc
# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

So these are different tasks that you and I are going to complete inside of this file. For right now, as I just mentioned, we're going to be working only on these first two items, writing out two tools. Now we have authored tools in the past, and we saw that, well, there's a lot of syntax there. There's those big JSON schemas.

<!-- diagram from video at 00:54 -->
```mermaid
flowchart LR
    subgraph S["Our<br/>MCP Server"]
        R["Tool to read a doc"]
        U["Tool to update a doc"]
    end
    S --- D1["document.pdf"]
    S --- D2["spreadsheet.xlsx"]
    S --- D3["report.txt"]
    S --- D4["spec.md"]
```

But I got good news for you here. In this project, we're making use of the official MCP Python SDK.

<!-- diagram from video at 00:55 -->
*(on screen at 00:55: slide "MCP SDK": "The MCP project provides SDK’s for building servers and clients in a variety of languages" · "Our project is using the Python MCP SDK" · "The Python SDK makes it very easy to declare tools")*

```python
@mcp.tool(
   name="add_ints",
   description="Add two integers together",
)
def tool_fn(
   a=Field(description="First number to add"),
   b=Field(description="Second number to add"),
) -> int:
   return a + b
```

So that's what this MCP package is that we're making use of inside of here. This MCP package is going to create our MCP server for us with just one line of code, like what you see right there.

<!-- diagram from video at 01:06 -->
*(on screen at 01:06: back in mcp_server.py, lines 1-20; the `mcp` import on line 1 and then line 3 `mcp = FastMCP(...)` are highlighted)*

```python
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

# TODO: Write a tool to read a doc
# TODO: Write a tool to edit a doc
# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc
```

This SDK also makes it really easy to define tools. To define a tool, all we have to do is write out what you see on the right-hand side over here.

<!-- diagram from video at 01:18 -->
*(on screen at 01:18: slide "MCP SDK": "The MCP project provides SDK’s for building servers and clients in a variety of languages" · "Our project is using the Python MCP SDK" · "The Python SDK makes it very easy to declare tools")*

```python
@mcp.tool(
   name="add_ints",
   description="Add two integers together",
)
def tool_fn(
   a=Field(description="First number to add"),
   b=Field(description="Second number to add"),
) -> int:
   return a + b
```

This will make a tool named add integers with this description and two arguments that are going to be required to be passed into it. Once we write out a tool definition like this, behind the scenes, MCP is going to generate a tool JSON schema for us, which we can take and pass off to Claude.

So right away, as you can see, it starts to get a lot easier to do some basic things like define tools. Now, as I mentioned, our first task is going to be to implement these two different tools.

<!-- diagram from video at 01:50 -->
```mermaid
flowchart LR
    subgraph S["Our<br/>MCP Server"]
        R["Tool to read a doc"]
        U["Tool to update a doc"]
    end
    S --- D1["document.pdf"]
    S --- D2["spreadsheet.xlsx"]
    S --- D3["report.txt"]
    S --- D4["spec.md"]
```

So let's go back over to our mcp_server.py file right away. And we're going to start to implement the first tool of reading a document.

<!-- diagram from video at 01:58 -->
```mermaid
flowchart LR
    subgraph S["Our<br/>MCP Server"]
        R["Tool to read a doc"]
        U["Tool to update a doc"]
    end
    S --- D1["document.pdf"]
    S --- D2["spreadsheet.xlsx"]
    S --- D3["report.txt"]
    S --- D4["spec.md"]
    style R stroke:#2563eb,stroke-width:3px
```

So the only goal here is to take in the name of some document and return the contents of it. All of our documents are already placed inside of this docs dictionary.

<!-- diagram from video at 02:04 -->
*(on screen at 02:04: back in mcp_server.py, lines 1-20; the document IDs in the docs dictionary are highlighted one after another)*

```python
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

# TODO: Write a tool to read a doc
# TODO: Write a tool to edit a doc
# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc
```

The keys are the IDs or essentially names of a document. And the value is a document's contents.

So our tool is really simple. We're going to take in one of these strings, look up the appropriate value inside this docs dictionary, and then return it. That's all we need to do. So to implement this, I'm going to find the first to-do, and right underneath it, I'm going to define a new tool by writing out at mcp.tool.

<!-- diagram from video at 02:32 -->
*(on screen at 02:32: a new line under the first TODO, `@mcp.tool` being typed)*

```python
# TODO: Write a tool to read a doc
@mcp.tool
```

I'm going to give this tool a name of read doc contents and a description of read the contents of a document and return it as a string.

<!-- diagram from video at 02:46 -->
*(on screen at 02:46: the decorator for the first tool, lines 15-19)*

```python
# TODO: Write a tool to read a doc
@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
```

And remember, in a perfect world, we would put in a really fleshed out description right here to make sure it's super clear to Claude exactly when to use this tool. But for right now, just as usual, to save a little bit of time and keep you from having to type out a bunch of text here, I'm just going to leave in a very simple description. Then I will define my actual tool function.

So this is the function to run whenever we decide to run this tool. I will call it read document. It's going to take in an argument of doc ID that is going to be a string. I'm going to set that to a field with a description of ID of the document to read.

<!-- diagram from video at 03:24 -->
*(on screen at 03:24: the tool function `read_document` with its `doc_id` argument, lines 15-22)*

```python
# TODO: Write a tool to read a doc
@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
```

And then we need to make sure that we import this field class at the top. So I'm going to go up to the top and add an import from Pydantic import field.

<!-- diagram from video at 03:34 -->
*(on screen at 03:34: the top of the file with the new import, lines 1-4)*

```python
from pydantic import Field
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")
```

Then back down here, inside of the function body, I'm going to put in my actual implementation. So the first thing I'm going to do is just make sure I handle the case in which Claude asked for a document that doesn't actually exist.

So I'll say if doc ID not in docs. So in other words, if the provided document ID is not found as a key inside of this dictionary, then I'm going to raise a value error with a F string of doc with ID, doc ID not found.

<!-- diagram from video at 04:08 -->
*(on screen at 04:08: the missing-document check, lines 21-25)*

```python
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
```

And then if we get past that check, I'll go ahead and return the actual document.

So I'll return docs at doc ID.

<!-- diagram from video at 04:22 -->
*(on screen at 04:22: the finished read tool, lines 16-27)*

```python
# TODO: Write a tool to read a doc
@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")

    return docs[doc_id]
```

And that's it. That's all it takes to define a tool. So we've specified the name of the tool, its description, the argument that is expected, its type, and a description for that argument as well.

All these different decorators and field types and whatnot are all going to be taken together by this Python MCP SDK, and it's going to generate a JSON schema for us. Now that we've implemented this first tool, I'm going to remove the to do right there.

<!-- diagram from video at 04:40 -->
*(on screen at 04:40: the first TODO comment removed, lines 14-28)*

```python
}

@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")

    return docs[doc_id]

# TODO: Write a tool to edit a doc
```

And then we will implement our other tool, the one to edit a document.

So we're going to repeat the exact same process. I'll say MCP dot tool. I'll give it a name of edit document with a description of. Edit a document by replacing a string in the document's context, or excuse me, content with a new string.

<!-- diagram from video at 05:06 -->
*(on screen at 05:06: the decorator for the edit tool, lines 28-32; the description line is cut off at the right edge)*

```python
# TODO: Write a tool to edit a doc
@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the documents content wit
)
```

Then for the implementation, I'll call this function edit doc. Actually, we'll be consistent, call it edit document. And then we're going to take in a couple of different arguments here. First is going to be a document ID, and then a old string to find, and then a new string to replace the old string with.

So let's write this all out. We're going to have a doc ID. That will be a string with a description of ID of the document. That will be edited.

Old string will be a string. With a description of the text to replace must match exactly, including white space. And then our new string. The new text to insert in place of the old text.

<!-- diagram from video at 06:06 -->
*(on screen at 06:06: the `edit_document` function header with its three arguments, lines 28-37; long lines are cut off at the right edge)*

```python
# TODO: Write a tool to edit a doc
@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the documents content wit
)
def edit_document(
    doc_id:str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, incl
    new_str: str = Field(description="The new text to insert in place of the old te
):
```

So our document editing here is just a very simple find and replace. That's it. Once again, inside of here, I'm going to make sure that Claude is asking for a document that actually exists. So if doc ID, not in docs, raise value error.

With a F string of doc with ID, not found.

<!-- diagram from video at 06:26 -->
*(on screen at 06:26: the missing-document check added to `edit_document`, lines 33-39)*

```python
def edit_document(
    doc_id:str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, incl
    new_str: str = Field(description="The new text to insert in place of the old te
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
```

And then if we do find the correct document, here's how we will do our edit. We'll say docs at doc ID is docs at doc ID. Replace old string with the new string.

<!-- diagram from video at 06:38 -->
*(on screen at 06:38: the replace line added, lines 33-41)*

```python
def edit_document(
    doc_id:str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, incl
    new_str: str = Field(description="The new text to insert in place of the old te
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")

    docs[doc_id] = docs[doc_id].replace(old_str, new_str)
```

And that's it. All right. So just like that, we have put together two tool implementations really, really quickly. I can't repeat it enough.

Defining tools with this MCP Python SDK is a lot easier than writing out the schema definition manually. Now that we've got both tools put together, I'm going to delete the to-do right there.

<!-- diagram from video at 06:55 -->
*(on screen at 06:55: the second TODO comment removed, lines 26-44)*

```python
    return docs[doc_id]


@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the documents content wit
)
def edit_document(
    doc_id:str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, incl
    new_str: str = Field(description="The new text to insert in place of the old te
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")

    docs[doc_id] = docs[doc_id].replace(old_str, new_str)

# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
```

Okay. So this is a good start.

<!-- diagram from video at 06:56 -->
*(on screen at 06:56: jump cut to the saved, auto-formatted file, scrolled from line 26 up to line 6; shown here as lines 7-44)*

```python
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
def read_document(
    doc_id: str = Field(description="Id of the document to read"),
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")

    return docs[doc_id]


@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the documents content wit
)
def edit_document(
    doc_id: str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(
        description="The text to replace. Must match exactly, including whitespace"
    ),
    new_str: str = Field(
        description="The new text to insert in place of the old text"
    ),
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
```

We have put together our MCP server and we've implemented two tools inside of it.

<!-- diagram from video at 07:02 -->
```mermaid
flowchart LR
    subgraph S["Our<br/>MCP Server"]
        R["Tool to read a doc"]
        U["Tool to update a doc"]
    end
    S --- D1["document.pdf"]
    S --- D2["spreadsheet.xlsx"]
    S --- D3["report.txt"]
    S --- D4["spec.md"]
    style R stroke:#2563eb,stroke-width:3px
```

Building an MCP server becomes much simpler when you use the official Python SDK. Instead of writing complex JSON schemas by hand, you can define tools with decorators and let the SDK handle the heavy lifting.

![Our MCP server's read and update tools connected to four files: document.pdf, spreadsheet.xlsx, report.txt and spec.md.](images/19aefa6bde86.png)

In this example, we're creating a document management server with two core tools: one to read documents and another to update them. All documents exist in memory as a simple dictionary where keys are document IDs and values are the content.

### Getting the Project

The lessons in this course build on a small starter project, a command-line chatbot with an MCP client and an MCP server. Download `cli_project.zip` from the Downloads section at the end of this lesson and extract it to your preferred development directory. Open your code editor in the project folder.

The project includes a README file with setup instructions. Add your Anthropic API key to the `.env` file. Then install dependencies using either uv (recommended) or pip. The project uses version 1 of the MCP Python SDK, and its setup installs that version for you. If you set up your own project, install `"mcp[cli]<2"`. Version 2 renamed `FastMCP` to `MCPServer`, so the import below fails on it.

### Setting Up the MCP Server

The MCP Python SDK makes server creation straightforward. Open `mcp_server.py`. It already initializes a server with just one line. The tools below also need the `Field` import:

```python
from mcp.server.fastmcp import FastMCP
from pydantic import Field

mcp = FastMCP("DocumentMCP", log_level="ERROR")
```

Your documents can be stored in a simple dictionary structure:

```python
docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures",
    "outlook.pdf": "This document presents the projected future performance of the system",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment"
}
```

### Tool Definition with Decorators

The SDK uses decorators to define tools. Instead of writing JSON schemas manually, you can use Python type hints and field descriptions. The SDK automatically generates the proper schema that Claude can understand.

### Creating a Document Reader Tool

The first tool reads document contents by ID. Here's the complete implementation:

```python
@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string."
)
def read_document(
    doc_id: str = Field(description="Id of the document to read")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    
    return docs[doc_id]
```

The decorator specifies the tool name and description, while the function parameters define the required arguments. The `Field` class from Pydantic provides argument descriptions that help Claude understand what each parameter expects.

### Building a Document Editor Tool

The second tool performs simple find-and-replace operations on documents:

```python
@mcp.tool(
    name="edit_document",
    description="Edit a document by replacing a string in the documents content with a new string."
)
def edit_document(
    doc_id: str = Field(description="Id of the document that will be edited"),
    old_str: str = Field(description="The text to replace. Must match exactly, including whitespace."),
    new_str: str = Field(description="The new text to insert in place of the old text.")
):
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)
```

This tool takes three parameters: the document ID, the text to find, and the replacement text. The implementation includes error handling for missing documents and performs a straightforward string replacement.

### Key Benefits of the SDK Approach

- No manual JSON schema writing required
- Type hints provide automatic validation
- Clear parameter descriptions help Claude understand tool usage
- Error handling integrates naturally with Python exceptions
- Tool registration happens automatically through decorators

The MCP Python SDK transforms tool creation from a complex schema-writing exercise into simple Python function definitions. This approach makes it much easier to build and maintain MCP servers while ensuring Claude receives properly formatted tool specifications.

### Downloads

- Starter project (cli_project.zip)The chatbot project you build on for the rest of this course.[Download](https://academy.claude.com/assets/v1/cli_project-nyyqxfy9.zip)
- Completed project (cli_project_COMPLETE.zip)The finished version, for checking your work.[Download](https://academy.claude.com/assets/v1/cli_project_COMPLETE-b23twvys.zip)
