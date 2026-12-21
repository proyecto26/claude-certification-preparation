# Defining prompts

> Source: https://academy.claude.com/courses/introduction-to-model-context-protocol/defining-prompts · 5 min

### Video: Defining prompts

The last major focus we're going to have inside of our MCP server is going to be on prompts.

<!-- diagram from video at 00:00 -->

```mermaid
flowchart LR
    subgraph OS["Our Server"]
        MC["MCP Client"]
    end
    subgraph S1["MCP Server"]
        T1["Tools"]
        R1["Resources"]
        P1["Prompts"]
    end
    subgraph S2["MCP Server"]
        T2["Tools"]
        R2["Resources"]
        P2["Prompts"]
    end
    MC --> S1
    MC --> S2
    S1 --> O1["Outside Service"]
    S2 --> O2["Outside Service"]
    style P1 fill:#c8906e
    style P2 fill:#c8906e
```

Once again, just like we did with resources, we're going to implement a small feature inside of our project, and we're going to use this feature to understand what prompts are all about, just like we did with resources a moment ago. Let me tell you about the feature we're going to add into our program. We're going to add in support for slash commands.

So, for example, I want to have a format command. I've got some screenshots over here of how it's going to work.

<!-- diagram from video at 00:16 -->

*(on screen at 00:16: slide "Next Feature")*

- Users can ask Claude to ‘format’ a document as markdown
- User will initiate the process by typing a “/” to list out possible commands
- User will specify the ID of the document to format
- Claude should read the document’s contents, then print a markdown-formatted version

```text
> /
 /format  Rewrites the conten...
```

```text
> /format doc_id
          deposition.md
          report.pdf
          financials.docx
          outlook.pdf
```

```text
> /format report.pdf
I'll help you reformat the document
with markdown syntax. First, let me
read the current content of the docu
ment.
Now I'll reformat the document using
 markdown syntax:

Response:
# Condenser Tower Assessment Report
```

Whenever a user types in a slash, we're going to list out some number of commands that are supported by our application. For right now, we're going to have just one command called format.

So, if I type in just slash, I should see a little autocomplete right here, and the only autocomplete option should be format. If I then select format, I should be prompted to add in some document ID after it. So, one of our different document names like report.pdf or whatever else. Then, whenever a user runs this command, the goal is to get Claude to reformat this document using Markdown syntax.

So, in other words, take the plain string that we have without any special formatting tied to it inside of each of our documents right now.

<!-- diagram from video at 01:05 -->

*(on screen at 01:05: the terminal from the previous lesson)*

```text
(mcp) ➜  mcp uv run main.py
> Whats in the @report.pdf document?

Response:
The report.pdf document contains details about the state of a 20-meter condenser tower.
>
```

Remember, inside of our MCP server, our current document content is just plain text.

<!-- diagram from video at 01:08 -->

*(on screen at 01:08: the `docs` dictionary in `mcp_server.py`, scrolled sideways so the left edge is cut off)*

```text
ic import Field
rver.fastmcp import FastMCP

CP("DocumentMCP", log_level="ERROR")



tion.md": "This deposition covers the testimony of Angela Smith, P.E.",
.pdf": "The report details the state of a 20m condenser tower.",
ials.docx": "These financials outline the project's budget and expenditures.",
k.pdf": "This document presents the projected future performance of the system.",
d": "The plan outlines the steps for the project's implementation.",
xt": "These specifications define the technical requirements for the equipment.",




ead_doc_contents",
tion="Read the contents of a document and return it as a string.",
```

<!-- diagram from video at 01:15 -->
*(on screen at 01:15: the same frame as 00:16, the slide "Next Feature", until the cut to the terminal)*

- Users can ask Claude to ‘format’ a document as markdown
- User will initiate the process by typing a “/” to list out possible commands
- User will specify the ID of the document to format
- Claude should read the document’s contents, then print a markdown-formatted version

```text
> /
 /format  Rewrites the conten...
```

```text
> /format doc_id
          deposition.md
          report.pdf
          financials.docx
          outlook.pdf
```

```text
> /format report.pdf
I'll help you reformat the document
with markdown syntax. First, let me
read the current content of the docu
ment.
Now I'll reformat the document using
 markdown syntax:

Response:
# Condenser Tower Assessment Report
```

We want to feed this into Claude and somehow get Claude to rewrite it using Markdown syntax. So, I would expect to see some output like this.

Something that says, I'll help you reformat the document. Claude is then going to use a tool to read the contents of the document. And then, finally, inside the final response, I want to see the content of that document rewritten down here in Markdown syntax. Now, there is something interesting about this feature that I want to point out.

The real core of this feature, like the real goal here, is to allow a user to reformat a document into Markdown syntax. And that is an operation that actually doesn't require you and I, the developers, to write out any code to implement. What do I mean by that? Well, a user can already launch our CLI and say something like, reformat the report.pdf file in Markdown syntax.

<!-- diagram from video at 01:58 -->

*(on screen at 01:58)*

```text
(mcp) ➜  mcp uv run main.py
> reformat the @
                deposition.md     Resource
                report.pdf        Resource
                financials.docx   Resource
                outlook.pdf       Resource
                plan.md           Resource
                spec.txt          Resource
```

<!-- diagram from video at 02:04 -->

*(on screen at 02:04)*

```text
(mcp) ➜  mcp uv run main.py
> reformat the @report.pdf in markdpown syntax
```

A user can already do this. No issue whatsoever. And Claude is going to do a reasonable job of it.

<!-- diagram from video at 02:07 -->

*(on screen at 02:07: the response)*

<pre>
Response:
Here's the report reformatted in Markdown:

&#96;&#96;&#96;markdown
&#35; Condenser Tower Report

The report details the state of a 20m condenser tower.
&#96;&#96;&#96;
&gt;
</pre>

It's going to take the contents of our document and reformat it into Markdown.

And as you can see right here, it worked entirely perfectly. So, what are we really doing with this feature?

<!-- diagram from video at 02:17 -->

*(on screen at 02:17: left "If we left this process up to a user, here’s what they’d write:" / "Convert report.pdf to markdown" / "Yes, it’d work, but the user might get a better result with some strong prompt engineering"; right "User might have more luck if they use our thoroughly-eval’d prompt instead!" above this prompt)*

<pre>
You are a document conversion specialist tasked with rewriting documents in Markdown
format. Your goal is to take the content of a given document and convert it into
well-structured Markdown, preserving the original meaning and enhancing readability.
Here is the identifier of the document you need to convert:
&lt;document id&gt;
{{doc id}}
&lt;/document id&gt;
Instructions:
1. Retrieve the content of the document associated with the given document_id.
2. Analyze the structure and content of the document.
3. Convert the document to Markdown format, following these guidelines:
- Use appropriate header levels (# for main titles, ## for subtitles, etc.)
- Properly format lists (both ordered and unordered)
- Use emphasis (*italic* or **bold**) where appropriate
- Add links and images using Markdown syntax if present in the original document
- Preserve any special formatting or structure that's important to the document's
meaning
Before providing the final Markdown output, in &lt;document analysis&gt; tags:
- Identify the main sections and subsections of the document
- Count the number of sections and subsections to ensure proper nesting of headers
This will help ensure a thorough and well-organized conversion.
After your analysis, present the converted document in Markdown format. Use &#96;&#96;&#96;
markers to denote the beginning and end of the Markdown content.
Example output structure:
&lt;document analysis&gt;
[Your analysis of the document structure and conversion plan]
&lt;/document analysis&gt;
&#96;&#96;&#96;markdown
&#35; Document Title
&#35;&#35; Section 1
Content of section 1...
&#35;&#35; Section 2
Content of section 2...
- List item 1
- List item 2
[Link text](https://example.com)
![Image description](image-url.jpg)
&#96;&#96;&#96;
Please proceed with your analysis and conversion of the document.
</pre>

Well, the thought process here is that if we just left this up to users and allowed them to manually type in something like, convert this to Markdown, they might get a okay result. But they might get much better result if they had a really strong prompt that is custom tailored for this particular scenario of converting a document into Markdown.

So, a user might be a lot happier if you and I sat down as the MCP server authors and wrote out and tested and evaled and went through the entire process of developing our really thorough, fantastic prompts, like the one you see on the right-hand side. So, again, just to repeat, yes, a user can execute this entire workflow on their own, but if they use this fancy prompt over here instead, well, I think they would be all the better. This is the real goal of the prompts feature inside of MCP servers.

<!-- diagram from video at 03:05 -->

*(on screen at 03:05: slide "Prompts", with a box "MCP Server" / "Prompt" holding the code)*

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

The thought here is that ahead of time, we can define a set of prompts inside of our server that are custom tailored to whatever our server is really specialized to do.

In our case, our server is all about managing documents, reading documents, editing documents, and so on. So, we might decide to add in a set of prompts that are very high quality, that have been evaled and tested, and we know that they work in a wide variety of different scenarios. We can then expose these prompts for use inside of any client application, like the CLI app that we are putting together right now. Now, one thing I want to point out here is that we could develop this prompt and just put it directly into our CLI code base.

<!-- diagram from video at 03:38 -->
*(on screen at 03:38: the same frame as 02:17, the slide comparing what a user would write with the thoroughly-eval’d prompt, until the cut back to the Prompts slide)*

<pre>
You are a document conversion specialist tasked with rewriting documents in Markdown
format. Your goal is to take the content of a given document and convert it into
well-structured Markdown, preserving the original meaning and enhancing readability.
Here is the identifier of the document you need to convert:
&lt;document id&gt;
{{doc id}}
&lt;/document id&gt;
Instructions:
1. Retrieve the content of the document associated with the given document_id.
2. Analyze the structure and content of the document.
3. Convert the document to Markdown format, following these guidelines:
- Use appropriate header levels (# for main titles, ## for subtitles, etc.)
- Properly format lists (both ordered and unordered)
- Use emphasis (*italic* or **bold**) where appropriate
- Add links and images using Markdown syntax if present in the original document
- Preserve any special formatting or structure that's important to the document's
meaning
Before providing the final Markdown output, in &lt;document analysis&gt; tags:
- Identify the main sections and subsections of the document
- Count the number of sections and subsections to ensure proper nesting of headers
This will help ensure a thorough and well-organized conversion.
After your analysis, present the converted document in Markdown format. Use &#96;&#96;&#96;
markers to denote the beginning and end of the Markdown content.
Example output structure:
&lt;document analysis&gt;
[Your analysis of the document structure and conversion plan]
&lt;/document analysis&gt;
&#96;&#96;&#96;markdown
&#35; Document Title
&#35;&#35; Section 1
Content of section 1...
&#35;&#35; Section 2
Content of section 2...
- List item 1
- List item 2
[Link text](https://example.com)
![Image description](image-url.jpg)
&#96;&#96;&#96;
Please proceed with your analysis and conversion of the document.
</pre>

That is totally possible, we could do that, obviously, but again, the thought here is that your MCP server that might specialize in some particular task might expose some number of prompts that people can just come and use without having to worry about developing them ahead of time.

<!-- diagram from video at 03:45 -->
*(on screen at 03:45: the same frame as 03:05, the slide "Prompts", until the cut to the terminal)*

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

To define a prompt inside of our MCP server, we're going to write out a little bit of syntax, very similar to the tools and resources we have already put together. We will use the prompt decorator, we will add a name to the prompt, and optionally a description as well. Then, whenever the client asks for this prompt, we'll send back a list of messages.

These are actual user and assistant messages. So, we can take the messages and send them off to CLI directly. Alright, so let's go over to our server, and we're going to try putting together our own prompt. And just like you see right here, it's going to be all about taking the contents of a document and somehow rewriting it in Markdown format.

<!-- diagram from video at 04:29 -->
*(on screen at 04:29: the same frame as 02:07, the response, just before the cut to the editor)*

<pre>
Response:
Here's the report reformatted in Markdown:

&#96;&#96;&#96;markdown
&#35; Condenser Tower Report

The report details the state of a 20m condenser tower.
&#96;&#96;&#96;
&gt;
</pre>

Okay, so back inside my editor. I'm going to find my MCP server file.

<!-- diagram from video at 04:35 -->

*(on screen at 04:35: scrolling through `mcp_server.py`, right edge cut off)*

```python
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
```

I'm going to go down a little bit to the comment about rewriting a document in Markdown format.

<!-- diagram from video at 04:39 -->

*(on screen at 04:39)*

```python
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]


# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

I'll delete that to do, and then I'll add in a MCP prompt, the name of format, and a description of rewrites the contents of the document in Markdown format.

<!-- diagram from video at 04:45 -->

*(on screen at 04:45)*

```python
@mcp.prompt

# TODO: Write a prompt to summarize a doc
```

<!-- diagram from video at 05:00 -->

*(on screen at 05:00)*

```python
@mcp.prompt(
    name="format",
    description="Rewrites the contents of the document in Markdown format."
)
```

I'll then add in an actual implementation. So format document, I'm going to receive as an argument a doc ID, and then optionally we can add in a field description here as well, just like we did with our tool earlier on.

<!-- diagram from video at 05:13 -->

*(on screen at 05:13)*

```python
def format_document(
    doc_id=
)
```

So I can optionally add in a field with a description of ID of the document to format. And I'm also going to add in a type annotation of string, just to make sure that's really clear as well.

<!-- diagram from video at 05:27 -->

*(on screen at 05:27)*

```python
def format_document(
    doc_id: str=Field(description="Id of the document to format")
) -> L
```

From this function, we are going to return a list of messages.

<!-- diagram from video at 05:33 -->

*(on screen at 05:33)*

```python
@mcp.prompt(
    name="format",
    description="Rewrites the contents of the document in Markdown format."
)
def format_document(
    doc_id: str=Field(description="Id of the document to format")
) -> list[base.Message]:
```

I'm going to make sure I add in an import for this base thing at the top right away.

<!-- diagram from video at 05:37 -->

*(on screen at 05:37: top of `mcp_server.py`, right edge cut off)*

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
```

So right underneath the existing MCP server import, I will add in from MCP server, fast MCP prompts, import base.

<!-- diagram from video at 05:45 -->

*(on screen at 05:45)*

```python
from pydantic import Field
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base

mcp = FastMCP("DocumentMCP", log_level="ERROR")
```

Then back down at the bottom inside of here, we're going to define our very well-tested, very well-evaled prompt.

I wrote a prompt out ahead of time. I'm going to paste it in like so.

<!-- diagram from video at 05:57 -->

*(on screen at 05:57: lines 77-78 run past the right edge)*

```python
def format_document(
    doc_id: str=Field(description="Id of the document to format")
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

So this prompt is just asking Claude to take in a document ID. Implicitly, we are kind of asking Claude to fetch the document ID's contents using the readdocument tool.

And then after getting that document, just go ahead and rewrite it with markdown syntax. And finally, after rewriting it, edit the document as well to save those updates inside of our server. Now, after defining this prompt, we're then going to return a list of messages. So down here, I'm going to return a list with base user message, and I'm going to feed in our prompt that we just wrote out to it like so.

<!-- diagram from video at 06:26 -->

*(on screen at 06:26)*

```python
    return [
        base.
    ]
```

<!-- diagram from video at 06:31 -->

*(on screen at 06:31)*

```python
    return [
        base.UserMessage(prompt)
    ]
```

Now I'm going to save this file, and then let's go start up our MCP development inspector and test out this prompt from that interface.

<!-- diagram from video at 06:36 -->

*(on screen at 06:36: after saving, the formatter puts the return on one line)*

```python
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

So at my terminal, I'll run that same command again, and then navigate to that address inside my browser.

<!-- diagram from video at 06:41 -->

*(on screen at 06:41)*

```text
(mcp) ➜  mcp uv run mcp dev mcp_server.py
```

I'll make sure I connect to my server.

<!-- diagram from video at 06:45 -->

*(on screen at 06:45: the Inspector still on the Resources tab from the previous lesson; the Arguments field and the result are cut off / wrapped as shown)*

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
Restart    Disconnect
Connected

Resources | Prompts | Tools | Ping | Sampling | Roots

Resources
List Resources
Clear
docs://documents

Resource Templates
List Templates
Clear
fetch_doc

docs://documents/report....    Refresh
{
  contents: [
    0: {
      uri: "docs://documents/repor
           t.pdf"
      mimeType: "text/plain"
      text: "The report details th
             e state of a 20m conde
             nser tower."
    }
  ]
}

History
6. resources/read
5. completion/complete
4. resources/read
3. resources/templates/list
2. resources/list

Server Notifications
No notifications yet
```

I'll then find the prompts section.

I'm going to list out all the different prompts that are available to us, and at this point in time, we have one prompt, just format.

<!-- diagram from video at 06:55 -->

*(on screen at 06:55: Prompts tab; "format" — "Rewrites the contents of the document in Markdown format."; right panel "Select a prompt" / "Select a prompt from the list to view and use it"; History "2. prompts/list", "1. initialize")*

So I'll click on format, and then I have to enter in a document ID right here.

<!-- diagram from video at 06:58 -->

*(on screen at 06:58: field "doc_id" with an empty dropdown "Enter doc_id" / "No results found.", button "Get Prompt")*

Let's, this time around, maybe we'll put in a document ID of, how about outlook.pdf.

<!-- diagram from video at 07:02 -->

*(on screen at 07:02: a terminal clip with the Inspector's server log)*

```text
in:/var/run/com.apple.security.cryptexd/codex.system/bootstrap/usr/local/bin
:/var/run/com.apple.security.cryptexd/codex.system/bootstrap/usr/bin:/var/ru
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
```

<!-- diagram from video at 07:04 -->

*(on screen at 07:04: an editor clip of the `edit_document` tool, right edge cut off)*

```python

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

<!-- diagram from video at 07:07 -->

*(on screen at 07:07: "outlook.pdf" selected in the `docs` dictionary)*

```python
from pydantic import Field
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base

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
```

So I'll put that in, and then get prompt, and then here is our list of messages.

<!-- diagram from video at 07:14 -->

*(on screen at 07:14: doc_id "outlook.pdf" ("Id of the document to format (Required)"), "Get Prompt"; History "4. prompts/get", "3. completion/complete", "2. prompts/list", "1. initialize")*

```text
{
  messages: [
    0: {
      role: "user"
      content: { ... } 2 items
    }
  ]
}
```

So these have been put together ahead of time. I've got one message part here, so a text part with our full prompt right there.

<!-- diagram from video at 07:18 -->

*(on screen at 07:18)*

```text
{
  messages: [
    0: {
      role: "user"
      content: {
        type: "text"
        text: "
            Your goal is to reformat a document to
        be written with markdown syntax.

            The id of the docu..."
      }
    }
  ]
}
```

We can see that the document ID was interpolated into it.

<!-- diagram from video at 07:25 -->

*(on screen at 07:25: the text value expanded, soft-wrapped in the panel)*

```text
text: "
    Your goal is to reformat a document to
be written with markdown syntax.

    The id of the document you need to refo
rmat is:
    <document_id>
    outlook.pdf
    </document_id>

    Add in headers, bullet points, tables,
etc as necessary. Feel free to add in extra
text, but don't change the meaning of the r
eport.
    Use the 'edit_document' tool to edit th
```

Now that we have these messages, we can send them off to Claude.

And hopefully we're going to get back some appropriate kind of response. So once again, the entire idea here behind these prompts that we might implement inside of our MCP server is that the prompts we are defining are going to be well-tested, well-evaled, really specialized to one particular use case.

<!-- diagram from video at 07:38 -->

*(on screen at 07:38: back in the editor, final `format_document`, right edge cut off)*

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

Prompts in MCP servers let you define pre-built, high-quality instructions that clients can use instead of writing their own prompts from scratch. Think of them as carefully crafted templates that give better results than what users might come up with on their own.

![Diagram of an MCP client connecting to two MCP servers, each exposing Tools, Resources, and Prompts — with Prompts highlighted — in front of outside services](images/2dfd2f9fcdfe.png)

### Why Use Prompts?

Here's the key insight: users can already ask Claude to do most tasks directly. For example, a user could type "reformat the report.pdf in markdown" and get decent results. But they'll get much better results if you provide a thoroughly tested, specialized prompt that handles edge cases and follows best practices.

As the MCP server author, you can spend time crafting, testing, and evaluating prompts that work consistently across different scenarios. Users benefit from this expertise without having to become prompt engineering experts themselves.

![Side-by-side comparison of the short prompt a user would write — "Convert report.pdf to markdown" — versus the much longer, thoroughly evaluated prompt an MCP server author can provide instead](images/6ab55d7162ce.png)

### Building a Format Command

Let's implement a practical example: a format command that converts documents to markdown. Users will type `/format doc_id` and get back a professionally formatted markdown version of their document.

The workflow looks like this:

- User types `/` to see available commands
- They select `format` and specify a document ID
- Claude uses your pre-built prompt to read and reformat the document
- The result is clean markdown with proper headers, lists, and formatting

### Defining Prompts

Prompts use a similar decorator pattern to tools and resources:

```python
from mcp.server.fastmcp.prompts import base

@mcp.prompt(
    name="format",
    description="Rewrites the contents of the document in Markdown format."
)
def format_document(
    doc_id: str = Field(description="Id of the document to format")
) -> list[base.Message]:
    prompt = f"""
Your goal is to reformat a document to be written with markdown syntax.

The id of the document you need to reformat is:
<document_id>
{doc_id}
</document_id>

Add in headers, bullet points, tables, etc as necessary. Feel free to add in structure.
Use the 'edit_document' tool to edit the document. After the document has been edited, respond with the final version of the doc. Don't explain your changes.
"""

    return [
        base.UserMessage(prompt)
    ]
```

The function returns a list of messages that get sent directly to Claude. You can include multiple user and assistant messages to create more complex conversation flows.

### Testing Your Prompts

Use the MCP Inspector to test your prompts before deploying them:

![The MCP Inspector with the format prompt selected, showing the doc_id argument and the interpolated message that will be sent to Claude](images/fd582104701b.png)

The inspector shows you exactly what messages will be sent to Claude, including how variables get interpolated into your prompt template. This lets you verify the prompt looks correct before users start relying on it.

### Key Benefits

- **Consistency** - Users get reliable results every time
- **Expertise** - You can encode domain knowledge into prompts
- **Reusability** - Multiple client applications can use the same prompts
- **Maintenance** - Update prompts in one place to improve all clients

Prompts work best when they're specialized for your MCP server's domain. A document management server might have prompts for formatting, summarizing, or analyzing documents. A data analysis server might have prompts for generating reports or visualizations.

The goal is to provide prompts that are so well-crafted and tested that users prefer them over writing their own instructions from scratch.
