# The StreamableHTTP transport

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/the-streamablehttp-transport · 2 min

This lesson describes the streamable HTTP transport as it worked before the [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) of the MCP specification. In that revision each request stands alone, with no initialize handshake and no session ID. Servers and clients built on version 1 of the MCP Python SDK, which this course uses, still work the way this lesson describes.

### Video: The StreamableHTTP transport

Time to discuss the streamable HTTP transport. This transport allows us to send messages between a client and a server over an HTTP connection. The nice thing about this transport is that it really enables remotely hosted MCP servers. So whereas with the standard IO transport, we always had to run the client and the server on the same machine, with the streamable HTTP transport, we can remotely host our server.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    subgraph YC["Your Computer"]
        C["MCP<br/>Client"]
    end
    subgraph RM["Remote Machine"]
        S["MCP<br/>Server"]
    end
    C <-->|"Streamable HTTP<br/>Transport"| S
```

So our remote server might be hosted at mcpserver.com or something like that.

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: the same diagram; the heading "Remote Machine" over the right box is replaced by a URL)*

```mermaid
flowchart LR
    subgraph YC["Your Computer"]
        C["MCP<br/>Client"]
    end
    subgraph RM["https://mcp-server.com/mcp"]
        S["MCP<br/>Server"]
    end
    C <-->|"Streamable HTTP<br/>Transport"| S
```

This really opens the door to a much wider range of possibilities around MCP servers because you can make a public server that anyone can connect to. However, as I've hinted at over the last couple of videos, there are some settings that you might need to apply to this transport that will limit the functionality of your MCP server, specifically limit the types of messages that you can send from the server back over to the client.

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: slide "Streamable HTTP transport", two bullets on the left and a diagram on the right; the second bullet is bold, and bold italic from "because" on)*

- Allows a client to access a remotely hosted MCP server
- **Some configuration settings can apply limitations to the MCP server’s functionality *because implementing all four communication patterns is challenging with HTTP!***

<!-- diagram from video at 00:45 -->
```mermaid
flowchart TB
    subgraph YC["Your Computer"]
        C["MCP Client"]
    end
    J["JSON<br/>Message"]
    subgraph H["Hosted at<br/>https://mcp-server.com/mcp"]
        S["MCP Server"]
    end
    C <--> J
    J <--> S
    HC["HTTP<br/>Connection"] --> J
```

So that is the big issue that I want you to be aware of. There are some settings that are going to restrict the functionality of the server when you are using this particular transport. So if you are ever developing an application on your local machine and everything is working just fine with the standard IO transport, and then you deploy and you start to use the HTTP transport and things aren't working quite so well, this is the video you want to come back to to understand what is going on.

To get started, I would like to give you a quick demonstration of an app that I showed you previously inside of this course.

<!-- diagram from video at 01:20 -->
*(on screen at 01:20: split screen. Left, a browser tab "Create Next App" at localhost:3001 showing the app: heading "Wikipedia Research Assistant", the text "Ask me to research any topic on Wikipedia. I'll gather information, analyze content, and create comprehensive reports for you.", three suggestions under "Try commands like:" and the input field filled with "Write a report on archaeology". Right, VS Code with `server.py` (research-server > mcp_server > server.py), the whole file:)*

```python
from mcp.server.fastmcp import FastMCP
from mcp_server.tools.research import research

mcp = FastMCP(
    "mcp-server",
    # stateless_http=True,
    # json_response=True
)

mcp.add_tool(research)


def run():
    mcp.run(transport="streamable-http")
```

You might recall this Wikipedia research assistant. It makes use of a Next.js application that is connected to an MCP server that implements a research tool. This server is using the streamable HTTP transport.

So I will be able to use this application to show you a couple of scenarios where the streamable HTTP transport doesn't quite work as expected. First, I'm going to send off a request here. It's going to ask for a report on archaeology just to remind you what this application looks like. So usually when I send in a query like this, I'm going to see a call tool request here and I get a nice progress bar.

I get status updates, and eventually if I wait just a little bit, I will get a full response.

<!-- diagram from video at 02:01 -->
*(on screen at 02:01: the app after the query was sent with both settings still commented out: the tool call shows a progress bar and three log lines)*

```text
Write a report on archaeology

I'll research archaeology for you and write a report based on the findings.

research  call
Progress                                                        80/100
>_ Total content size: 8417 characters
>_ 3. Generating LLM summary...
>_ Estimated tokens being sent to LLM: 1583
> Show details
```

Now over here inside the source code for the MCP server, you'll notice that there are two settings that I have commented out. Stateless HTTP and JSON response. By default, these settings are set to false.

But there are going to be some scenarios where you very much have to enable them or set them to true.

<!-- diagram from video at 02:16 -->
*(on screen at 02:16: the same run finished: the tool chip reads "result", the progress bar is full and the report follows; in the editor lines 6-7, the two commented-out settings, are selected)*

```text
research  result
Progress                                                        100/100
>_ Total content size: 8417 characters
>_ 3. Generating LLM summary...
>_ Estimated tokens being sent to LLM: 1583
> Show details

Based on my research, here is a report on archaeology:

Archaeology is the scientific study of human activity through the analysis of material remains left behind by past civilizations, serving as humanity's primary method for understanding pre-literate societies and providing crucial insights into cultural development throughout history. The field evolved from antiquarianism during the Enlightenment with early systematic excavations at sites like Stonehenge and the Roman cities of Pompeii and Herculaneum, and has since expanded to include specialized approaches such as queer archaeology and software archaeology, while employing modern detection methods like LIDAR technology and Geographic Information Systems to uncover and analyze archaeological features including earthworks, burial mounds, and defensive structures.
```

And we'll go into more details on what those scenarios are a little bit later on. Changing these settings to true is going to impact the functionality of your MCP server. And in some cases, it might even break how your client works.

So let me show you an example of this right away. I'm going to change stateless HTTP to be true. I'm going to save the file. Then I'm going to reload the page and run the exact same query again.

And now you're not going to see a big difference here, but there is something you'll notice right away. You'll notice that now I don't get a progress bar anymore. So no progress bar whatsoever above the log statements. In addition, if I let this just sit here for a while and I'm going to speed the video up, we will see that eventually the request fails entirely without generating any text.

<!-- diagram from video at 03:01 -->
*(on screen at 03:01: `server.py` with line 6 uncommented, and the same query run again: log lines but no progress bar, then an error banner and a red "1 Issue" badge)*

```python
mcp = FastMCP(
    "mcp-server",
    stateless_http=True,
    # json_response=True
)
```

```text
Write a report on archaeology

I'll research archaeology for you and write a report based on the findings.

research  call
>_ Total content size: 8518 characters
>_ 3. Generating LLM summary...
>_ Estimated tokens being sent to LLM: 1587
> Show details

Error executing tool research: MCP error -32001: Request timed out
```

Now I'm going to refresh the page. I'm going to turn on JSON response to be true, save the file, and then run the exact same query again. Now we'll see that with both these settings set to true, we get some even more surprising results. Now I don't see any progress bar.

<!-- diagram from video at 03:16 -->
*(on screen at 03:16: `server.py` with line 7 uncommented as well, and the same query run again: neither progress bar nor log lines)*

```python
mcp = FastMCP(
    "mcp-server",
    stateless_http=True,
    json_response=True
)
```

```text
Write a report on archaeology

I'll research archaeology for you and write a report based on the findings.

research  call
> Show details
```

I don't get any log statements and take my word for it. If we let this just sit here, the request is going to fail again. So right away, we can see that these two settings, although seemingly innocuous, have a big impact on our MCP server.

So the rest of this video is all about helping you understand what these settings are talking about, why we might set them to true, and exactly what's going on here.

<!-- diagram from video at 03:36 -->
*(on screen at 03:36: the slide from the previous video again, with the heading "How can we implement each of these with stdio?" above four boxes on the left and the stdio diagram on the right)*

- **Initial request** from **Client** → Server
- **Response** from **Server** → Client
- **Initial request** from **Server** → Client
- **Response** from **Client** → Server

<!-- diagram from video at 03:36 -->
```mermaid
flowchart TB
    C["MCP Client"]
    subgraph S["MCP Server"]
        IN["stdin"]
        OUT["stdout"]
    end
    C -->|"Client sends<br/>message to server"| IN
    OUT -->|"Server sends<br/>message to client"| C
```

First, I want to give you a very quick reminder of a diagram I showed you in the last video. And I made a big deal about how the standard IO transport had the ability to initiate a request from the client to the server and then get a response back.

And likewise, the server at any point in time could initiate a request off to the client and get a response back. So keep that in mind for just a moment, as I give you a quick review on HTTP communication. So this is going back to some of the basics around HTTP, and this is all HTTP communication, not just MCP related stuff.

So as a reminder, if we have a client and a server, at any point in time, a client can very easily make a request off to the server. For example, on the right-hand side, the client can make a post request off to the server and expect to get back some kind of response.

No issue with this setup whatsoever. So translating this over to the MCP world, that means that if we want to make an initial request from the client to the server, no problem, it's going to work. And if we want to get a response from the server back with the client, no problem whatsoever, it's going to work just fine.

<!-- diagram from video at 04:36 -->
*(on screen at 04:36: slide "HTTP Communication": two grey boxes on the left, then two green boxes with a check mark each that are added at this point; a sequence diagram on the right; a note in the bottom right corner. The first four items below are the boxes, the last is the note)*

- HTTP clients can easily initiate requests to servers. The server is hosted at a known URL
- The server can easily *respond* to these requests
- **Initial request** from **Client** → Server ✔
- **Response** from **Server** → Client ✔
- Note: This applies to all HTTP requests, not just with MCP

<!-- diagram from video at 04:36 -->
```mermaid
sequenceDiagram
    participant C as HTTP Client
    participant S as HTTP Server
    C->>S: POST https://my-server.com/api
    S->>C: Response from server
```

However, if we consider the reverse scenario, if the server wants to initiate a request down to the client, that's not quite so easy with HTTP requests. At a very basic level, the server doesn't know the address of the client, and the client might not even be publicly accessible.

So it's very challenging in traditional HTTP for the server to initiate a request down to the client. And that means that in our MCP world, it's really hard for the server to send that initial request down, and it also means that it's kind of hard to imagine how we would ever expect to get a response from the client back to the server.

<!-- diagram from video at 05:06 -->
*(on screen at 05:06: next slide: a sequence diagram on the left; on the right one grey box, then a red box with a cross and a yellow box with a question mark that are added at this point; the same note in the bottom right corner)*

- HTTP servers cannot easily *initiate* communication with a client. Clients don’t have a known URL!
- **Initial request** from **Server** → Client ✗
- **Response** from **Client** → Server ?
- Note: This applies to all HTTP requests, not just with MCP

<!-- diagram from video at 05:06 -->
```mermaid
sequenceDiagram
    participant C as HTTP Client
    participant S as HTTP Server
    S->>C: ??? I don’t know the address of the client!
```

So if we consider this diagram that we looked at a moment ago, where I had told you that there are some requests that are being issued from the server down to the client, that means that in this HTTP world, there are some message types that are just plain tough to implement with normal HTTP requests, specifically sampling requests, listing routes, progress notifications, and logging notifications, all in with some other message types that I'm just not showing on this diagram are tougher to implement in an HTTP world.

<!-- diagram from video at 05:36 -->
*(on screen at 05:36: the chart of message types from the previous video; a brace on the right spans "Create Message Request", "List Roots Request", "Progress Notification" and "Logging Notification" and points to a red callout)*

```mermaid
flowchart LR
    subgraph C["MCP Client"]
        C1["Call Tool Request"]
        C2["List Prompts Request"]
        C3["Read Resource Request"]
        C4["Initialize Request"]
        C5["Create Message Result"]
        C6["List Roots Result"]
        C7["Initialized Notification"]
        C8["Cancelled Notification"]
    end
    subgraph S["MCP Server"]
        S1["Call Tool Result"]
        S2["List Prompts Result"]
        S3["Read Resource Result"]
        S4["Initialize Result"]
        subgraph B[" "]
            S5["Create Message Request"]
            S6["List Roots Request"]
            S7["Progress Notification"]
            S8["Logging Notification"]
        end
    end
    C1 <--> S1
    C2 <--> S2
    C3 <--> S3
    C4 <--> S4
    C5 <--> S5
    C6 <--> S6
    B --- X["Server initiated requests<br/>Tough to implement with<br/>plain HTTP!"]
    N["Notifications don’t require a response"]
```

And sure enough, that's kind of what you saw back over here with this demo. As soon as I started to flip some of these properties from false to true, well, you saw some different parts of the application start to break and just not work as expected. And what exactly broke?

Well, that's right. The progress notification broke. The logging broke. And sampling, or essentially the create message request broke as well.

Sampling was being used to author the final research report. Now I do have some good news, even though making requests from a server down to a client is challenging in a pure HTTP world, the streamable HTTP transport does have a clever solution, but there are some caveats that you need to be aware of.

<!-- diagram from video at 06:11 -->
*(on screen at 06:11: closing slide: the text "StreamableHTTP Transport has a clever solution to this, but there are caveats" on the left; on the right four boxes: two green with a check mark, one red with a cross, one yellow with a question mark)*

- **Initial request** from **Client** → Server ✔
- **Response** from **Server** → Client ✔
- **Initial request** from **Server** → Client ✗
- **Response** from **Client** → Server ?

Let's take a look at how the transport actually works and exactly what those caveats are in just a moment.

### Lesson notes

The streamable HTTP transport enables MCP clients to connect to remotely hosted servers over HTTP connections. Unlike the standard I/O transport that requires both client and server on the same machine, this transport opens up possibilities for public MCP servers that anyone can access.

![The MCP client on your computer and the MCP server on a remote machine, talking both ways over streamable HTTP transport.](images/b92b78cda593.png)

However, there's an important caveat: some configuration settings can significantly limit your MCP server's functionality. If your application works perfectly with standard I/O transport locally but breaks when deployed with HTTP transport, this is likely the culprit.

![The MCP client and a remote MCP server exchange JSON over HTTP, which makes all four communication patterns challenging.](images/75cfbece553b.png)

### Configuration Settings That Matter

Two key settings control how the streamable HTTP transport behaves:

- `stateless_http` - Controls connection state management
- `json_response` - Controls response format handling

By default, both settings are `false`, but certain deployment scenarios may force you to set them to `true`. When enabled, these settings can break core functionality like progress notifications, logging, and server-initiated requests.

### The HTTP Communication Challenge

To understand why these limitations exist, we need to review how HTTP communication works. In standard HTTP:

![HTTP client sends a POST to https://my-server.com/api and the server responds; applies to all HTTP requests, not just MCP.](images/c294c167879d.png)

- Clients can easily initiate requests to servers (the server has a known URL)
- Servers can easily respond to these requests
- Servers cannot easily initiate requests to clients (clients don't have known URLs)
- Response patterns from client back to server become problematic

![The server does not know the address of the client, and a note adds this applies to all HTTP requests, not just with MCP.](images/453bc7c551e0.png)

### MCP Message Types Affected

This HTTP limitation impacts specific MCP communication patterns. The following message types become difficult to implement with plain HTTP:

- **Server-initiated requests:** Create Message requests, List Roots requests
- **Notifications:** Progress notifications, Logging notifications, Initialized notifications, Cancelled notifications

These are exactly the features that break when you enable the restrictive HTTP settings. Progress bars disappear, logging stops working, and server-initiated sampling requests fail.

### The Streamable HTTP Solution

The streamable HTTP transport does provide a clever solution to work around HTTP's limitations, but it comes with trade-offs. When you're forced to use `stateless_http=True` or `json_response=True`, you're essentially telling the transport to operate within HTTP's constraints rather than working around them.

![Checks on client requests and server responses, a cross on server-initiated requests, a question mark on client responses.](images/d2b9ff4ddcfc.png)

Understanding these limitations helps you make informed decisions about:

- Which transport to use for different deployment scenarios
- How to design your MCP server to gracefully handle HTTP constraints
- When to accept reduced functionality for the benefits of remote hosting

The key is knowing that these restrictions exist and planning your MCP server architecture accordingly. If your application heavily relies on server-initiated requests or real-time notifications, you may need to reconsider your transport choice or implement alternative communication patterns.
