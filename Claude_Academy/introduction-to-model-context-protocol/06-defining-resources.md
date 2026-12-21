# Defining resources

> Source: https://academy.claude.com/courses/introduction-to-model-context-protocol/defining-resources · 8 min

### Video: Defining resources

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    subgraph OS["Our Server"]
        C["MCP Client"]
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
    C --> S1
    C --> S2
    S1 --> O1["Outside Service"]
    S2 --> O2["Outside Service"]
    classDef orange fill:#c8916d
    class R1,P1,R2,P2 orange
```

To help you understand resources, we're going to be implementing another feature inside of our project.

<!-- diagram from video at 00:09 -->
*(on screen at 00:09: slide "Next Feature": Users can “mention” a document by writing out “@doc_name”; Typing “@” should show a list of all the available documents; When a document is mentioned, its contents should be automatically injected into the prompt. Terminal mock-up:)*

```text
> Can you please summarize the contents
of @
    deposition.md   Resource
    design.md       Resource
    financials.md   Resource
    outlook.md      Resource
    plan.md         Resource
    spec.md         Resource
```

Here's what we're going to add in. I want to allow a user to mention a document by putting in an at symbol and then the name of a document. Whenever they do so, I want to automatically fetch the contents of that document and insert it into the prompt that we send off to Claude.

So in total, there's going to be kind of two aspects to this feature. Whenever a user types out the at symbol inside of a message, we're going to automatically show a list of all the different documents that they can mention inside of a little autocomplete window. Then whenever a user submits a message with a mention inside of it, we're going to automatically get the contents of that document and insert it into the prompt that we send off to Claude.

So for example, if a user says something like what's in the at report.pdf file, I would want to assemble a prompt like this and send it to Claude.

<!-- diagram from video at 00:37 -->
```mermaid
flowchart LR
    Q["> What's in the @report.pdf file?"]
    OC["Our Code"] --> P["Answer the users query:<br/>#lt;query#gt;<br/>What's in the @report.pdf file?<br/>#lt;/query#gt;<br/><br/>The user may have referenced a document.<br/>Here is the content of the document:<br/>#lt;document id=#quot;report.pdf#quot;#gt;<br/>...condition of a 20m condenser tower...<br/>#lt;/document#gt;"] --> CL["Claude"]
```

*(on screen at 00:37: a terminal mock-up above the diagram, and the text of the prompt box between "Our Code" and "Claude")*

```text
> What's in the @report.pdf file?
```

```text
Answer the users query:
<query>
What's in the @report.pdf file?
</query>

The user may have referenced a document.
Here is the content of the document:
<document id="report.pdf">
...condition of a 20m condenser tower...
</document>
```

So we're going to have the query inside there from the user. And then we're also going to tell Claude that the user might have referenced some document and here is the contents of the document. So the approach here, or the idea here is that we will not have to rely upon Claude to go and make use of some tool to figure out what is inside of the report.pdf file.

Instead, the user can just preemptively mention the file and we're going to automatically insert some context ahead of time. Now, one thing I want to clarify here is that we're kind of talking about two separate features.

<!-- diagram from video at 01:20 -->
```mermaid
flowchart LR
    A["When a user types an ‘@’..."] --> TA["> Can you please summarize the contents<br/>of @<br/>deposition.md Resource<br/>design.md Resource<br/>financials.md Resource<br/>outlook.md Resource<br/>plan.md Resource<br/>spec.md Resource"] --> NA["...We need the MCP Server to give us a list of documents"]
    B["When a message contains a document mention..."] --> TB["Answer the users query:<br/>#lt;query#gt;<br/>What's in the @report.pdf file?<br/>#lt;/query#gt;<br/><br/>The user may have referenced a document.<br/>Here is it's contents:<br/>#lt;document id=#quot;report.pdf#quot;#gt;<br/>...condition of a 20m condenser tower...<br/>#lt;/document#gt;"] --> NB["...We need the MCP Server to give us the contents of a single document"]
```

*(on screen at 01:20: the terminal mock-up in the top row, between "When a user types an ‘@’..." and "...We need the MCP Server to give us a list of documents")*

```text
> Can you please summarize the contents
of @
    deposition.md   Resource
    design.md       Resource
    financials.md   Resource
    outlook.md      Resource
    plan.md         Resource
    spec.md         Resource
```

*(on screen at 01:20: the prompt box in the bottom row, between "When a message contains a document mention..." and "...We need the MCP Server to give us the contents of a single document")*

```text
Answer the users query:
<query>
What's in the @report.pdf file?
</query>

The user may have referenced a document.
Here is it's contents:
<document id="report.pdf">
...condition of a 20m condenser tower...
</document>
```

The first feature is that whenever a user types in the at symbol, we really need the MCP server to give us a list of all the different documents that the user can possibly mention. And then the second aspect here is that whenever a user submits a message that contains a mention, then we need the MCP server to give us the contents of a single document.

To get this information out of our MCP server, we are going to be making use of resources.

<!-- diagram from video at 01:44 -->
*(on screen at 01:44: slide "Resources": Allow the MCP Server to expose data to the client; Similar to GET request handlers in a typical HTTP server; Can return any type of data - strings, JSON, binary, etc.; We set the ‘mime_type’ to give the client a hint as to what data we are returning; Two types: direct and templated. Right side, "MCP Server" with two "Resource" cards:)*

```python
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs():
    # Return a list of document names
```

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str):
    # Return the contents of a doc
```

Resources allow our MCP server to expose some amount of data to the client. We usually define one resource for each distinct read operation. So in our example, we need to get a list of documents and read the contents of a single document.

<!-- diagram from video at 01:55 -->
```mermaid
flowchart LR
    A["When a user types an ‘@’..."] --> TA["> Can you please summarize the contents<br/>of @<br/>deposition.md Resource<br/>design.md Resource<br/>financials.md Resource<br/>outlook.md Resource<br/>plan.md Resource<br/>spec.md Resource"] --> NA["...We need the MCP Server to give us a list of documents"]
    B["When a message contains a document mention..."] --> TB["Answer the users query:<br/>#lt;query#gt;<br/>What's in the @report.pdf file?<br/>#lt;/query#gt;<br/><br/>The user may have referenced a document.<br/>Here is it's contents:<br/>#lt;document id=#quot;report.pdf#quot;#gt;<br/>...condition of a 20m condenser tower...<br/>#lt;/document#gt;"] --> NB["...We need the MCP Server to give us the contents of a single document"]
```

*(on screen at 01:55: the terminal mock-up in the top row, between "When a user types an ‘@’..." and "...We need the MCP Server to give us a list of documents")*

```text
> Can you please summarize the contents
of @
    deposition.md   Resource
    design.md       Resource
    financials.md   Resource
    outlook.md      Resource
    plan.md         Resource
    spec.md         Resource
```

*(on screen at 01:55: the prompt box in the bottom row, between "When a message contains a document mention..." and "...We need the MCP Server to give us the contents of a single document")*

```text
Answer the users query:
<query>
What's in the @report.pdf file?
</query>

The user may have referenced a document.
Here is it's contents:
<document id="report.pdf">
...condition of a 20m condenser tower...
</document>
```

So we would probably end up making two separate resources.

<!-- diagram from video at 02:02 -->
*(on screen at 02:02: the "Resources" slide again, same two cards)*

```python
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs():
    # Return a list of document names
```

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str):
    # Return the contents of a doc
```

One resource would be responsible for returning just a list of document names so we can put them inside the autocomplete. And then we would probably make another resource that will expose the contents of a single document based upon its document ID. When we define these resources, they're going to be accessed through our MCP client.

<!-- diagram from video at 02:16 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OC as Our Code
    participant MC as MCP Client
    participant MS as MCP Server
    U->>OC: What’s in the @...
    OC->>MC: I need a list of document names to put in the autocomplete
    MC->>MS: ReadResourceRequest<br/>docs://documents
    MS->>MC: ReadResourceResult<br/>List of doc names
    MC->>OC: Great! I’ll put these doc names into the autocomplete
```

So the entire flow that we're going to eventually put together here, whenever a user types in something like what's in the at, and then presumably they're going to put in something right there. As soon as they type in that at character, we need to display a list of document names to put in the autocomplete. So our code is going to reach out to the MCP client, which in turn is going to send a read resource request off to the MCP server. Inside of that read resource request, we're going to include something called the URI.

That is essentially the address of the resource we want to read. This URI gets defined whenever we put together our resource initially.

<!-- diagram from video at 02:54 -->
*(on screen at 02:54: the "Resources" slide again, same two cards)*

```python
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs():
    # Return a list of document names
```

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str):
    # Return the contents of a doc
```

So the URI is that right there.

<!-- diagram from video at 03:00 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OC as Our Code
    participant MC as MCP Client
    participant MS as MCP Server
    U->>OC: What’s in the @...
    OC->>MC: I need a list of document names to put in the autocomplete
    MC->>MS: ReadResourceRequest<br/>docs://documents
    MS->>MC: ReadResourceResult<br/>List of doc names
    MC->>OC: Great! I’ll put these doc names into the autocomplete
```

When we send off this read resource request, the MCP server is going to look at the exact URI that we put inside of here and then run the function we put together right there, take the result, and send it back to us inside of a read resource result message.

<!-- diagram from video at 03:12 -->
*(on screen at 03:12: the "Resources" slide again, same two cards)*

```python
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs():
    # Return a list of document names
```

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str):
    # Return the contents of a doc
```

We can then take the data inside there and display it inside of our autocomplete or do whatever else we need to do with it. There are two different types of resources, direct and templated.

<!-- diagram from video at 03:23 -->
*(on screen at 03:23: slide with two code cards, "Direct Resource" on the left and "Templated Resource" on the right)*

```python
@mcp.resource(
    "docs://documents", # URI
    mime_type="application/json"
)
def list_docs():
    # Return a list of document names
```

```python
@mcp.resource(
    "docs://documents/{doc_id}", # URI
    mime_type="text/plain"
)
def fetch_doc(doc_id: str):
    # Return the contents of a doc
```

| Direct Resource | Templated Resource |
| --- | --- |
| URI doesn’t contain any params. | URI contains one or more params. The Python SDK parses these and passes them as args to your function. |

You'll also sometimes see direct resources referred to as static resources. A direct resource just has a static URI.

So it's always going to be the exact same thing, such as docs, colon, slash, slash documents. A templated resource will have one or more parameters inside of its URI. So for example, we might have document slash, and then kind of a wild card right here. So we can put in any document ID we want to.

And whenever we ask for this resource, that document ID right there inside the URI will be automatically parsed by the Python MCP SDK and provided as a keyword argument to our function. The keyword argument will have the exact same name of whatever string you put in right there. So doc ID right there will be doc ID right there. As you can probably guess, we'll make use of templated resources anytime that we want to allow a little bit more selection or variety or customization in what someone is asking for out of our MCP server.

Implementing resources is pretty straightforward. So let's go back over to our editor and we're going to add in some resources to our server right away.

<!-- visual at 04:26 skipped: transition from the slides to an empty VS Code window -->

All right. So back over inside my editor, I will find the mcp_server.py file.

<!-- diagram from video at 04:31 -->
*(on screen at 04:31: mcp_server.py, lines 1-20; lines 10, 11 and 13 are cut off at the right edge)*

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

I'm then going to scroll down a little bit and I'm going to find some comments for writing resource to return all document IDs and writing resource to return the contents of a particular document.

<!-- diagram from video at 04:35 -->
*(on screen at 04:35: the end of mcp_server.py, lines 43-57)*

```python
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")

    docs[doc_id] = docs[doc_id].replace(old_str, new_str)


# TODO: Write a resource to return all doc id's
# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Now for this first one right here, I put in the comment document IDs. Remember for us, our document IDs are essentially the name of the document.

<!-- diagram from video at 04:48 -->
*(on screen at 04:48: back at the top of mcp_server.py, lines 1-20, with "deposition.md" selected; lines 10, 11 and 13 are cut off at the right edge)*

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

So for us, we're really just returning these IDs.

They're going to serve the purpose of the name. That means we can put them directly into that autocomplete element. All right. So to make our resource, I'm going to delete that to do, and then I'll add in a MCP dot resource.

The first argument is going to be the URI for accessing this thing. Again, it's kind of equivalent to a route handler. So I will use docs, colon, slash, slash documents. And I'm also going to add in a MIME type of application, slash, JSON.

<!-- diagram from video at 05:21 -->
*(on screen at 05:21: the first decorator typed in place of the first TODO, lines 43-59)*

```python
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")

    docs[doc_id] = docs[doc_id].replace(old_str, new_str)


@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)

# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

A resource can return any type of data. So it can be plain text. It can be JSON. It can be binary data.

Anything. It's up to us to kind of give our client a hint as to what kind of data we are returning. To do so, we're going to define this MIME type. A MIME type of application, slash, JSON is a hint to our client, who's eventually going to ask for this resource right here, that we're going to be sending back a string that contains some structured JSON data.

And so it would be up to our client to deserialize that data. We're essentially turning into some usable data structure. Underneath that decorator, I'll write out my function of list docs, and I'm going to return a list of strings. And then inside there, I will return list docs keys.

<!-- diagram from video at 06:08 -->
*(on screen at 06:08: `list_docs` written under the decorator, lines 43-61; the breadcrumb shows "mcp_server.py > Pyright > list_docs")*

```python
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")

    docs[doc_id] = docs[doc_id].replace(old_str, new_str)


@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())

# TODO: Write a resource to return the contents of a particular doc
# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
```

So just take all the keys out of that dictionary and turn it into a list, and I'm going to return it. Now, you'll notice that we are not returning distinct JSON here. In other words, we're not actually returning a string. The MCP Python SDK is going to automatically take whatever we return and turn it into a string for us.

All right, let's take care of our second resource. So I'm going to delete that comment and then replace it with MCP resource. Docs, colon, slash, slash, documents. And then this time, I want a templated resource because I'm putting in this wildcard right here.

<!-- diagram from video at 06:44 -->
*(on screen at 06:44: a second decorator with the template URI and an empty MIME type, lines 49-67)*

```python
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())


@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type=""
)

# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

And then by my type, this time around, just for a little bit of variety, I'm going to be returning plain text because it's going to be just the contents of the document. And I'm not going to wrap it up in any kind of structure. Now, just so you know, in a real application, something like read a document, I would probably return an entire document record. So some kind of dictionary that contains maybe the ID, the content, the author name, the author ID, and stuff like that.

But just for the sake of an example, I'm going to return just the text of the document to show you how we would normally return plain text. So in this scenario, my MIME type would be text plain.

<!-- diagram from video at 07:17 -->
*(on screen at 07:17: the MIME type filled in, lines 49-67)*

```python
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())


@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)

# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

And then I will make fetch doc. I'm going to take doc ID, which is going to be a string, and I'm going to return a string.

<!-- diagram from video at 07:31 -->
*(on screen at 07:31: the `fetch_doc` signature, lines 51-69; line 50 is cut off at the top)*

```python
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())


@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:


# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Once again, whatever word you put right there, it's going to show up as a keyword argument inside of your function.

<!-- diagram from video at 07:38 -->
*(on screen at 07:38: temporary example, a second parameter in the URI, lines 57-61)*

```python
@mcp.resource(
    "docs://documents/{doc_id}/{doc_type}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:
```

If we added in some additional parameters inside of here, such as maybe doc type or something like that, it would just show up as an additional keyword argument like so.

<!-- diagram from video at 07:42 -->
*(on screen at 07:42: the matching keyword argument added, lines 51-69; line 50 is cut off at the top; breadcrumb "mcp_server.py > Pyright > fetch_doc > doc_type", tab "mcp_server.py 4")*

```python
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())


@mcp.resource(
    "docs://documents/{doc_id}/{doc_type}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str, doc_type:str) -> str:


# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Then inside of here, I'm going to first make sure that the ID that this person is asking for actually exists.

<!-- diagram from video at 07:47 -->
*(on screen at 07:47: the example undone, lines 57-62)*

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:

```

So if doc ID, not in docs, I'm going to raise a value error with a F string that says doc with ID, not found.

<!-- diagram from video at 07:59 -->
*(on screen at 07:59: the body being typed, the f-string half finished, lines 57-63)*

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_i}")
```

And then if we get past that check, I will return docs, doc ID.

<!-- diagram from video at 08:03 -->
*(on screen at 08:03: the `raise` line finished and `return` being typed, lines 57-64)*

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return
```

And that's it.

<!-- diagram from video at 08:08 -->
*(on screen at 08:08: final state after saving, the decorators collapsed onto one line each, lines 46-64)*

```python
    docs[doc_id] = docs[doc_id].replace(old_str, new_str)


@mcp.resource("docs://documents", mime_type="application/json")
def list_docs() -> list[str]:
    return list(docs.keys())


@mcp.resource("docs://documents/{doc_id}", mime_type="text/plain")
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]


# TODO: Write a prompt to rewrite a doc in markdown format
# TODO: Write a prompt to summarize a doc


```

Now let's try testing this stuff out inside of our MCP inspector once again. So remember at our terminal, we can run the command UV run MCP dev mcp_server.py.

<!-- diagram from video at 08:13 -->
*(on screen at 08:13: terminal, the inspector started)*

```text
(mcp) ➜  mcp uv run mcp dev mcp_server.py
Starting MCP inspector...
⚙️ Proxy server listening on port 6277
🔍 MCP Inspector is up and running at http://127.0.0.1:6274 🚀
```

That's going to start up a web server at port 6277 or excuse me, 6274 as the default. So I'm going to make sure I open that up inside my browser.

<!-- visual at 08:28 skipped: transition from the terminal to the browser (a stale "This site can’t be reached" / "localhost refused to connect." / ERR_CONNECTION_REFUSED page shows for a moment) -->

Here we go.

<!-- diagram from video at 08:29 -->
*(on screen at 08:29: MCP Inspector, not connected yet)*

```text
MCP Inspector v0.10.2
Transport Type: STDIO
Command: uv
Arguments: run --with mcp mcp run mcp_serv
Environment Variables
Configuration
Connect
Disconnected
Connect to an MCP server to start inspecting
History: No history yet
Server Notifications: No notifications yet
```

I'll click connect.

<!-- diagram from video at 08:31 -->
*(on screen at 08:31: connected, the Tools tab open)*

```text
Resources | Prompts | Tools | Ping | Sampling | Roots
Tools: List Tools, Clear
Select a tool: Select a tool from the list to view its details and run it
Restart | Disconnect
Connected
History: 1. initialize
```

I'll then find resources and then I should be able to list out all the different resources that are available.

<!-- diagram from video at 08:33 -->
*(on screen at 08:33: the Resources tab)*

```text
Resources | Prompts | Tools | Ping | Sampling | Roots
Resources: List Resources, Clear
Resource Templates: List Templates, Clear
Select a resource or template: Select a resource or template from the list to view its contents
History: 1. initialize
```

Now, when I list out resources, this is going to be specifically static or direct resources. So I'll see only doc slash documents.

<!-- diagram from video at 08:43 -->
*(on screen at 08:43: after "List Resources")*

```text
Resources: docs://documents
History: 2. resources/list
         1. initialize
```

And then I can separately list out all my different resource templates.

And so I'll see that I have one resource template of fetch doc.

<!-- diagram from video at 08:48 -->
*(on screen at 08:48: after "List Templates")*

```text
Resources: docs://documents
Resource Templates: fetch_doc
History: 3. resources/templates/list
         2. resources/list
         1. initialize
```

I'm going to first try to run the slash documents right here. We'll see what we get back.

<!-- diagram from video at 08:56 -->
*(on screen at 08:56: the result panel "docs://documents", wrapped as on screen, and the History list)*

```text
{
  contents: [
    0: {
      uri: "docs://documents"
      mimeType: "application/json"
      text: "["deposition.md", "re
            port.pdf", "financial
            s.docx", "outlook.pd
            f", "plan.md", "spec.t
            xt"]"
    }
  ]
}
```

```text
4. resources/read
3. resources/templates/list
2. resources/list
1. initialize
```

So this is the actual message, the exact structure that gets returned from our MCP server.

You'll notice that it has a text property. And inside there is all the data that we are returning serialized as a JSON string. So again, it would be up to us inside of our CLI application to take this text right here and deserialize it from this JSON string into a usable list of strings.

Then we can also test out fetch doc. So I'll click on that.

<!-- diagram from video at 09:24 -->
*(on screen at 09:24: the "fetch_doc" form and its "doc_id" dropdown)*

```text
fetch_doc
doc_id
Enter doc_id
No results found.
```

I have to enter a doc ID. So I'm going to put it in.

<!-- diagram from video at 09:30 -->
*(on screen at 09:30: the field filled in, with the "Read Resource" button)*

```text
fetch_doc
doc_id
report.pdf
Read Resource
```

I want to read the report dot PDF file and I'll read the resource.

<!-- diagram from video at 09:32 -->
*(on screen at 09:32: the result panel "docs://documents/report....", wrapped as on screen, and the History list)*

```text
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
```

```text
6. resources/read
5. completion/complete
4. resources/read
3. resources/templates/list
2. resources/list
```

And now I should see the contents of that particular document. And you'll notice this time around, once again, I get a text plain. So that's a hint to me that this is plain text and I should not attempt to deserialize it from JSON in any way.

Resources in MCP servers allow you to expose data to clients, similar to GET request handlers in a typical HTTP server. They're perfect for scenarios where you need to fetch information rather than perform actions.

### Understanding Resources Through an Example

Let's say you want to build a document mention feature where users can type `@document_name` to reference files. This requires two operations:

- Getting a list of all available documents (for autocomplete)
- Fetching the contents of a specific document (when mentioned)

![Feature slide: users can mention a document by writing out @doc_name; typing @ shows a list of all available documents in an autocomplete, and a mentioned document's contents are automatically injected into the prompt](images/23bc7e478d6c.png)

When a user mentions a document, your system automatically injects the document's contents into the prompt sent to Claude, eliminating the need for Claude to use tools to fetch the information.

![Diagram of a user asking "What's in the @report.pdf file?" — our code wraps the query in a prompt for Claude with the referenced document's contents injected inside a document tag](images/49dbdb150ca9.png)

### How Resources Work

Resources follow a request-response pattern. When your client needs data, it sends a `ReadResourceRequest` with a URI to identify which resource it wants. The MCP server processes this request and returns the data in a `ReadResourceResult`.

![Sequence diagram: the user types "What's in the @…", our code asks the MCP client for a list of document names for the autocomplete, and the client sends a ReadResourceRequest with the docs://documents URI to the MCP server](images/8530241c3b0e.png)

The flow looks like this: your code requests a resource from the MCP client, which forwards the request to the MCP server. The server processes the URI, runs the appropriate function, and returns the result.

![Sequence diagram continued: the MCP server returns a ReadResourceResult containing the list of doc names, which the MCP client passes back to our code to put into the autocomplete](images/90c43206eae4.png)

### Types of Resources

There are two types of resources:

#### Direct Resources

Direct resources have static URIs that never change. They're perfect for operations that don't need parameters.

```python
@mcp.resource(
    "docs://documents",
    mime_type="application/json"
)
def list_docs() -> list[str]:
    return list(docs.keys())
```

#### Templated Resources

Templated resources include parameters in their URIs. The Python SDK automatically parses these parameters and passes them as keyword arguments to your function.

```python
@mcp.resource(
    "docs://documents/{doc_id}",
    mime_type="text/plain"
)
def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Doc with id {doc_id} not found")
    return docs[doc_id]
```

![Side-by-side comparison: a Direct Resource whose URI doesn't contain any params, and a Templated Resource whose URI contains one or more params that the Python SDK parses and passes as args to your function](images/7fa0c5f6bafc.png)

### Implementation Details

Resources can return any type of data - strings, JSON, binary data, etc. Use the `mime_type` parameter to give clients a hint about what kind of data you're returning:

- `"application/json"` for structured data
- `"text/plain"` for plain text
- `"application/pdf"` for binary files

The MCP Python SDK automatically serializes your return values. You don't need to manually convert objects to JSON strings - just return the data structure and let the SDK handle serialization.

### Testing Your Resources

You can test resources using the MCP Inspector. Start your server with:

uv run mcp dev mcp_server.py

If you set up without uv, activate your Python environment and run this instead:

npx @modelcontextprotocol/inspector mcp run mcp_server.py

Then connect to your server in the inspector and open the **Resources** tab. You'll see two sections:

- **URIs** - Lists your direct/static resources
- **Templates** - Lists your templated resources

![MCP Inspector with the Resources tab open, showing the docs://documents direct resource under Resources, the fetch_doc template under Resource Templates, and the JSON response for docs://documents with its URI, mimeType, and serialized list of document names](images/aaba6fbd4b95.png)

Click on any resource to test it. For templated resources, you'll need to provide values for the parameters. The inspector shows you the exact response structure your client will receive, including the MIME type and serialized data.

Resources provide a clean way to expose read-only data from your MCP server, making it easy for clients to fetch information without the complexity of tool calls.
