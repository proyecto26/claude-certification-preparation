# The server inspector

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/the-server-inspector · 4 min

### Video: The server inspector

We have put together some functionality inside of our MCP server, but we have no idea if it works, so it would be really great if we could test this out somehow.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: VS Code, the finished and formatted mcp_server.py, lines 17-35; line 32 is cut off at the right edge)*

```python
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
    description="Edit a document by replacing a string in the documents content with a new strin
)
def edit_document(
    doc_id: str = Field(description="Id of the document that will be edited"),
```

It turns out that by using this Python SDK, we automatically get access to an in-browser debugger, so we can make sure that this server is working as expected. Let me show you how to use it really quickly. Back inside my terminal, I'm going to make sure that I have my Python environment activated.

<!-- diagram from video at 00:20 -->
*(on screen at 00:20: terminal (window title "..s/prod/11/mcp (-zsh)"), the activated environment prompt)*

```text
(mcp) ➜  mcp
```

Remember, the README document goes into detail on the exact command to run to make sure that you have activated that environment. Once you are sure that it is activated, we'll run MCP, dev, and then the name of the file that contains our server. In this case, it is mcp_server.py.

<!-- diagram from video at 00:42 -->
*(on screen at 00:42: the terminal after running the command (window title "mcp (node)"); first "6277", then the URL are highlighted)*

```text
(mcp) ➜  mcp mcp dev mcp_server.py
Starting MCP inspector...
⚙️ Proxy server listening on port 6277
🔍 MCP Inspector is up and running at http://127.0.0.1:6274 🚀
```

Once I run that, I'll then be told that I have a server listening on port 6277, and I'll be given a direct address to actually access it.

I'm going to open up that address inside of my browser, and once you go there, you'll see something that looks like this.

<!-- diagram from video at 00:52 -->
*(on screen at 00:52: the MCP Inspector in the browser, not connected yet)*

```text
MCP Inspector v0.10.2
Transport Type
STDIO
Command
uv
Arguments
run --with mcp mcp run mcp_serv
Environment Variables
Configuration
Connect
Disconnected

Connect to an MCP server to start inspecting

History
No history yet
Server Notifications
No notifications yet
Light
```

This is the MCP inspector. Now, right away, there's something important I want you to understand here. This inspector is in active development, so by the time you are watching this video, what you see on the screen right now might be very, very different than what I am showing.

Nonetheless, it's probably still going to have some very similar functionality. On the left-hand side, you'll see a connect button. That is going to start up your MCP server, so that file that we just edited. I'm going to click on connect, and then right away, we'll see a couple of different things on the screen up here.

<!-- diagram from video at 01:24 -->
*(on screen at 01:24: after clicking Connect: top tab bar, the Tools tab open, and the sidebar now showing Restart / Disconnect and "Connected")*

```text
Resources  Prompts  Tools  Ping  Sampling  Roots

Tools
List Tools
Clear

Select a tool
Select a tool from the list to view its details and run it

Restart  Disconnect
Connected

History
1. initialize
```

I first want you to notice the top menu bar up here. It lists out resources, prompts, tools, and some other stuff.

<!-- diagram from video at 01:26 -->
*(on screen at 01:26: the Resources tab)*

```text
Resources  Prompts  Tools  Ping  Sampling  Roots

Resources
List Resources
Clear

Resource Templates
List Templates
Clear

Select a resource or template
Select a resource or template from the list to view its contents
```

Again, the UI might change by the time you watch this video, so if you do not see this menu bar up here, all we are really looking for here is some tools section.

<!-- diagram from video at 01:32 -->
*(on screen at 01:32: back on the Tools tab)*

```text
Resources  Prompts  Tools  Ping  Sampling  Roots

Tools
List Tools
Clear

Select a tool
Select a tool from the list to view its details and run it

Restart  Disconnect
Connected

History
1. initialize
```

Once I click on tools, I will click on list tools, and I will see the name of the tools that we just put together.

<!-- diagram from video at 01:46 -->
*(on screen at 01:46: after clicking List Tools)*

```text
Tools
List Tools
Clear
read_doc_contents   Read the contents of a document and return it as a string.
edit_document       Edit a document by replacing a string in the documents content with a new string

Select a tool
Select a tool from the list to view its details and run it

History
2. tools/list
1. initialize
```

If I click on one, the right-hand panel is then going to change, and I can use this panel over here to manually invoke one of my tools to make sure that it is working as expected.

<!-- diagram from video at 01:50 -->
*(on screen at 01:50: read_doc_contents selected; the right-hand panel shows its form (the input shows the placeholder text))*

```text
read_doc_contents
Read the contents of a document and return it as a string.
doc_id
Id of the document to read
Run Tool
```

So this is how we can do some live development on our MCP server without actually having to wire it up to a real application. In order to use the read doc contents tool, all we have to do is put in a document ID.

<!-- diagram from video at 02:14 -->
*(on screen at 02:14: brief cut to the terminal running the inspector (window title "mcp (python3)"))*

```text
}
Stdio transport: command=/opt/homebrew/bin/uv, args=run,--with,mc
p,mcp,run,mcp_server.py
Spawned stdio transport
Connected MCP client to backing server transport
Created web app transport
Created web app transport
Set up MCP proxy
Received message for sessionId 48ceb819-9518-4caf-9aea-fc44ccdbd4
42
Received message for sessionId 48ceb819-9518-4caf-9aea-fc44ccdbd4
42
Received message for sessionId 48ceb819-9518-4caf-9aea-fc44ccdbd4
42
```

If I go back over to my editor, and go up to the docs dictionary right here, I can copy one of these document IDs.

<!-- diagram from video at 02:16 -->
*(on screen at 02:16: VS Code, mcp_server.py lines 1-20; the key "deposition.md" is highlighted)*

```python
from pydantic import Field
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string.",
)
```

So I will take out deposition.md.

<!-- diagram from video at 02:26 -->
*(on screen at 02:26: back in the inspector, "deposition.md" entered as doc_id)*

```text
read_doc_contents
Read the contents of a document and return it as a string.
doc_id
deposition.md
Run Tool
```

I will put it in as the doc ID, and then click on run tool. I should then see run tool of success with the contents of the document.

<!-- diagram from video at 02:28 -->
*(on screen at 02:28: after Run Tool)*

```text
read_doc_contents
Read the contents of a document and return it as a string.
doc_id
deposition.md
Run Tool
Tool Result: Success
"This deposition covers the testimony of Angela Smith, P.E."

History
3. tools/call
2. tools/list
1. initialize
```

That is it right there.

I can verify it. It's the same exact string as what I see right there.

<!-- diagram from video at 02:36 -->
*(on screen at 02:36: VS Code again, lines 1-20; the document text "This deposition covers the testimony of Angela" is highlighted)*

```python
from pydantic import Field
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string.",
)
```

We can use this same exact technique to test out the other tool as well.

<!-- visual at 02:42 skipped: transition (wipe from the editor back to the inspector, which still shows the same result) -->

So I will change over to the edit document tool.

<!-- diagram from video at 02:46 -->
*(on screen at 02:46: edit_document selected (inputs show their placeholder texts))*

```text
edit_document
Edit a document by replacing a string in the documents content with a new string
doc_id
deposition.md
old_str
The text to replace. Must match exactly, including whitespace
new_str
The new text to insert in place of the old text
Run Tool
```

Now I'll put in my document ID. My old string that I want to replace, how about we replace the word deposition?

<!-- diagram from video at 02:52 -->
*(on screen at 02:52: VS Code again, lines 1-20; "deposition" and then "This" are highlighted)*

```python
from pydantic import Field
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document and return it as a string.",
)
```

Actually, how about an easier word to type out? How about just this?

That'll be a little bit easier.

<!-- diagram from video at 02:58 -->
*(on screen at 02:58: back on the edit_document form)*

```text
edit_document
Edit a document by replacing a string in the documents content with a new string
doc_id
deposition.md
old_str
The text to replace. Must match exactly, including whitespace
new_str
The new text to insert in place of the old text
Run Tool
```

So my old string is this. Remember, that is going to be capital sensitive, and I'm going to replace it with a report. And if I run the tool, I'll then be given a success.

<!-- diagram from video at 03:02 -->
*(on screen at 03:02: "This" typed as old_str, "A report" as new_str, then Run Tool)*

```text
edit_document
Edit a document by replacing a string in the documents content with a new string
doc_id
deposition.md
old_str
This
new_str
A report
Run Tool
Tool Result: Success

History
4. tools/call
3. tools/call
2. tools/list
1. initialize
```

Remember, that tool does not actually return the document's contents. It just edits the document. So now to verify that the edit was done correctly, I can go back over to the read doc contents tool, run that one again with the same document ID, and I should see a report deposition, and then blah, blah, blah.

<!-- diagram from video at 03:20 -->
*(on screen at 03:20: read_doc_contents selected again)*

```text
read_doc_contents
Read the contents of a document and return it as a string.
doc_id
Id of the document to read
Run Tool
```

<!-- diagram from video at 03:24 -->
*(on screen at 03:24: read_doc_contents run again with "deposition.md"; the copy icon covers part of the result ("P."))*

```text
read_doc_contents
Read the contents of a document and return it as a string.
doc_id
deposition.md
Run Tool
Tool Result: Success
"A report deposition covers the testimony of Angela Smith,
E."

History
5. tools/call
4. tools/call
3. tools/call
2. tools/list
1. initialize
```

All right, so as you can see, this MCP inspector allows us to very easily debug a MCP server that we are implementing without actually having to wire the server up to an actual application.

As you start building your own MCP servers, I expect you'll be using this inspector tool quite a bit, and we'll probably use it a little bit more inside of this module just to make sure that our server development is going along pretty well.

<!-- visual at 03:52 skipped: end card (black frame) -->

### Lesson notes

When building MCP servers, you need a way to test your functionality without connecting to a full application. The Python MCP SDK includes a built-in browser-based inspector that lets you debug and test your server in real-time.

### Starting the Inspector

First, make sure your Python environment is activated (check your project's README for the exact command). Then run the inspector with:

```bash
# If using uv (recommended)
mcp dev mcp_server.py

# If using pip, without uv
npx @modelcontextprotocol/inspector mcp run mcp_server.py
```

This starts a development server and gives you a local URL (typically on port 6277) to access the inspector in your browser.

![Terminal output: proxy server listening on port 6277 and MCP Inspector is up and running at http://127.0.0.1:6274.](images/19b987b5529b.png)

### Using the Inspector Interface

The pictures here and the video show version 1 of the inspector, but `mcp dev` now starts version 2, which needs Node.js 22.19 or later. In version 2, you turn on the switch on your server's card instead of clicking "Connect", the **Tools** tab lists your tools without a "List Tools" button, and "Run Tool" is called "Execute Tool".

![The MCP inspector before connecting, with standard input/output transport, a "Connect" button and status "Disconnected".](images/b71855041936.png)

After clicking "Connect" to start your MCP server, you'll see a navigation bar with sections for:

- Resources
- Prompts
- Tools
- Other server capabilities

### Testing Your Tools

The Tools section is where you'll spend most of your debugging time. Click "List Tools" to see all the tools your server provides.

![MCP Inspector Tools tab after clicking "List Tools", listing read_doc_contents and edit_document with a description of each.](images/f52575beb9b6.png)

When you select a tool, the right panel shows its details and provides input fields for testing. For example, to test the `read_doc_contents` tool:

1. Select the tool from the list
2. Enter a document ID (like "deposition.md")
3. Click "Run Tool"
4. Check the results for success and expected output

![MCP Inspector Tools tab listing the read_doc_contents and edit_document tools, with a doc_id field and Run Tool button.](images/cb9b3c821130.png)

### Testing Tool Interactions

You can test multiple tools in sequence to verify they work together correctly. For instance, after using the `edit_document` tool to modify content:

![MCP Inspector edit_document form with doc_id deposition.md, old_str "This" and new_str "A report", and Tool Result: Success.](images/768ecb1a50bb.png)

Run the `read_doc_contents` tool again with the same document ID to confirm your changes were applied:

![MCP inspector: read_doc_contents on "deposition.md" shows Tool Result Success and text starting "A report deposition covers".](images/14cce52c5277.png)

### Development Workflow

The inspector creates an efficient development loop:

- Make changes to your MCP server code
- Test individual tools with various inputs
- Verify tool interactions work as expected
- Debug issues without needing a full application setup

This browser-based testing environment is essential for MCP server development. It saves time by letting you catch issues early and verify functionality before integrating with Claude or other applications.
