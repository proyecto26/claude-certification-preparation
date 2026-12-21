# StreamableHTTP in depth

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/streamablehttp-in-depth · 2 min

The [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) of the MCP specification drops the initialize handshake and the session ID that this lesson describes. Servers and clients built on version 1 of the MCP Python SDK, which this course uses, still work this way.

### Video: StreamableHTTP in depth

Let's do a quick recap of the last couple of videos just to make sure that we are on the same page.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "StreamableHTTP Issues" with four grey boxes; the second sentence of the third box is in smaller type; the backticks are on the slide)*

- Some MCP functionality relies on a server making a request to a client
- With HTTP, it’s challenging to allow a server to make a request to a client
- StreamableHTTP has a workaround to fix all of this! You can get full MCP functionality with StreamableHTTP!
- In some scenarios, you’ll want to set `stateless_http` and `json_response` to True, which breaks the workaround

The first thing that we understood was that some MCP functionality, namely things like sampling and notifications and logging, relies upon the server making a request to the client. Shortly after that, we learned that when we are making use of HTTP in general, it's kind of hard to allow a server to make a request to a client. So these first two points are kind of butting heads. They are at odds.

We need a server to be able to make a request to a client to get full functionality, but at the same time, that is hard to do when using HTTP. Now, as I mentioned, Streamable HTTP has a workaround to fix this, and I'm going to show you exactly what that workaround is and how the transport works in general in this video. So we're going to finally get going to get clarity on exactly what's going on. Lastly, keep in mind that in some scenarios, we are going to set those two flags to true, and we'll discuss why we'd ever set them to true.

And when you do so, that breaks the workaround. And that's kind of why Streamable HTTP as a transport is a little bit tough to wrap your head around, because we've got this limitation around HTTP, we've got the workaround, but in some cases, we want to not use that workaround per se. That's why it's a tricky subject. Well, without further ado, let's get to it.

Let's understand how this transport actually works. I'm going to begin by showing you a couple of different diagrams to help you understand the behind-the-scenes process, and I'm going to show you a short demonstration where you're going to see all these requests actually made, and the entire system come together in a very small demo application. So here we go. First thing I want you to recall is what happens when a client initially connects to a server.

<!-- diagram from video at 01:30 -->
```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    C->>S: Initialize Request
    S->>C: Initialize Result
    C->>S: Initialized Notification
    Note over C,S: Notification, no result comes back
```

According to the MCP spec, the client must send an initialized request to the server, server replies with a result, and then the client has to make a follow-up request with the initialized notification. At that point in time, the server then considers the client to be connected, and everything is good to go. Now, as soon as we start to use the HTTP transport, this flow changes ever so slightly. So as soon as you start using this transport, the initialized result that gets sent back from the server is going to have a header inside the HTTP response.

<!-- diagram from video at 02:00 -->
*(on screen at 02:00: the same sequence with a header table inside two of the message boxes: "Response Headers" under "Initialize Result" and "Request Headers" under "Initialized Notification", each with the cells "mcp-session-id" and "7089d4160bbb4d")*

```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    C->>S: Initialize Request
    S->>C: Initialize Result<br/>Response Headers<br/>mcp-session-id | 7089d4160bbb4d
    C->>S: Initialized Notification<br/>Request Headers<br/>mcp-session-id | 7089d4160bbb4d
    Note over C,S: Notification, no result comes back
```

This header is the MCP session ID. This is a random string of numbers and letters that gets assigned to our client. It's essentially an identifier for our connection to the server. As soon as we receive that header, we are required to include it in all follow-up requests we make to the server.

This allows the server to identify our client. Now, after we have done this initialization and gotten that session ID, here's where the magic part begins. So this is kind of the big workaround that allows the server to make requests to the client. As soon as we finish that initialization, the client, optionally, it doesn't have to do this.

Optionally, it can make a GET request to the MCP server and include that session. ID inside the request. The response we get back is very special. It is a SSE response.

SSE is short for server sent events. This is a kind of response that can be held open for an arbitrary amount of time. Once this response has been established with our client, the server can then stream back little bits of information, essentially individual messages down to our client. Once this connection has been made now, at this point in time, this is the real critical part.

<!-- diagram from video at 03:15 -->
*(on screen at 03:15: next diagram: the GET request and its SSE response, with an italic caption to the right of the server lifeline and a brown note at the bottom that appears last)*

```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    C->>S: GET mcp-server.com/mcp/<br/>Request Headers<br/>mcp-session-id | 7089d4160bbb4d
    S->>C: SSE Response<br/>Can be held open arbitrarily long
    Note right of S: Creates a Server<br/>Sent Events (SSE)<br/>connection
    Note over C,S: This SSE response is what allows the server<br/>to send requests to the client!
```

This now allows the server to send down messages to the client at any point in time. And this connection can be used essentially to allow the server to make a request to the client. So this is the trick. This is the workaround that the HTTP transport uses.

It makes use of this long-lived SSE response, and it's going to stream down messages that it wants to send to the client. So now let's go a little bit further and walk through what happens now whenever the client might want to call a tool. Because the complexity is not quite done just yet. There's one other critical part for you to understand.

So now at the top of this diagram, I've got that SSE response that we just created. And remember, that response, that open connection, it has a session ID tied to it. So the MCP server knows exactly what that connection or which client that connection belongs to. So then later on at some future point in time, while that response is still running, our client might decide to make a call to a request to the server.

When it makes this request, it's going to include its session ID as a header. Then the MCP server is going to open up a second SSE response. So now at this point in time, we have two separate SSE responses. The first one at the top, it is intended to be used for requests that are going from the server down to the client.

<!-- diagram from video at 04:30 -->
*(on screen at 04:30: next diagram, built up in steps: the first SSE response, then the Call Tool Request, then a second SSE response; a brown note points to each SSE response)*

```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    S->>C: SSE Response for session 7089..<br/>Can be held open arbitrarily long
    Note right of S: Intended to be used for<br/>requests from the<br/>server to the client
    C->>S: Call Tool Request<br/>POST mcp-server.com/mcp/<br/>mcp-session-id | 7089d4160bbb4d
    S->>C: SSE Response for session 7089..<br/>Can be held open arbitrarily long
    Note right of S: Used for messages that<br/>are related to the<br/>CallToolRequest.<br/>Closes once the<br/>CallToolResult is sent
```

The second brand new SSE response is intended to be used for messages that are related to this call tool request. And importantly, this is the critical part, this second SSE response, it is closed automatically as soon as the call tool result message is sent. So the bottom response closed automatically very shortly as soon as we get a result. And the upper response is meant to be held open for an arbitrary amount of time.

Then remember, our ultimate goal here was to actually call a tool.

<!-- diagram from video at 05:00 -->
*(on screen at 05:00: the same diagram without the two notes; to the right of the server lifeline an italic caption above three message chips)*

```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    S->>C: SSE Response for session 7089..<br/>Can be held open arbitrarily long
    C->>S: Call Tool Request<br/>POST mcp-server.com/mcp/<br/>mcp-session-id | 7089d4160bbb4d
    S->>C: SSE Response for session 7089..<br/>Can be held open arbitrarily long
    Note right of S: Messages produced<br/>during the tool call<br/>Logging Message Notification<br/>Progress Notification<br/>Call Tool Result
```

So maybe we call the add tool that we've seen many times. And the implementation of that, that I've shown you a couple of times, it has some logging messages inside of it and some progress notifications. And eventually it returns a result, which would be our call tool result.

Now, here's another kind of little tricky part here. Technically, both the logging message and the progress notification are really tied to the call tool request. So you would kind of think that both these first messages would be sent back in the bottom response because they're both really tied to this call tool request. Well, that's not quite how many SDKs work right now.

The progress notification ends up being considered to be separate from the incoming call tool request. So the progress notification actually gets sent in the first SSE response.

<!-- diagram from video at 05:45 -->
*(on screen at 05:45: the three chips have moved onto the arrows: "Progress Notification" sits on the first SSE response, "Logging Message Notification" and "Call Tool Result" sit on the second)*

```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    S->>C: Progress Notification<br/>SSE Response for session 7089..<br/>Can be held open arbitrarily long
    C->>S: Call Tool Request<br/>POST mcp-server.com/mcp/<br/>mcp-session-id | 7089d4160bbb4d
    S->>C: Logging Message Notification<br/>Call Tool Result<br/>SSE Response for session 7089..<br/>Can be held open arbitrarily long
```

So that's the one that is meant to be held open for a long time to allow the server to make a request down to the client. And then the logging message and the actual call to a result is sent back in the response to the post request or the get tool request that was made.

So that is the entire flow. Now, to make sure that all this is crystal clear, I want to walk you through a very quick demonstration where you can see all these different requests being made in a very visual way. So I put together a little demonstration. First, I've got a simple MCP server put together.

Once again, with a simple add tool, the add tool is going to log some information, wait for two seconds, make a progress report, and then return a result.

<!-- diagram from video at 06:15 -->
*(on screen at 06:15: VS Code, `main.py` in the project `transport-http`, lines 4-28, with the argument of `ctx.info` on line 16 selected; the browser client is partly visible behind the editor)*

```python
from mcp.server.fastmcp import FastMCP, Context


mcp = FastMCP(
    "mcp-server",
    # stateless_http=True,
    # json_response=True
)


@mcp.tool()
async def add(a: int, b: int, ctx: Context) -> int:
    await ctx.info("Preparing to add...")
    await asyncio.sleep(2)
    await ctx.report_progress(80, 100)

    return a + b


# Load the demo HTML page
@mcp.custom_route("/", methods=["GET"])
async def get(request: Request) -> Response:
    with open("index.html", "r") as f:
        html_content = f.read()
    return Response(content=html_content, media_type="text/html")
```

I've connected to this MCP server with this client that is running inside the browser. This client will allow us to make a handful of different requests to the server and then show the exact response that we get.

<!-- diagram from video at 06:30 -->
*(on screen at 06:30: the browser client, tab "MCP Protocol Demo" at localhost:8000, subtitle "Model Context Protocol - Streamable HTTP Transport". Panel "1 Initialize Request" with a "POST Request" box (below) and a "Response" box that reads "No response yet. Click the button to send request."; a floating box "Server-Initiated Events (GET SSE)" with a red dot, the text "No GET SSE connection active. Click "Start GET SSE" to begin monitoring server-initiated events." and the buttons "Start GET SSE", "Stop SSE", "Clear")*

```text
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2024-11-05",
    "capabilities": {
      "roots": {
        "listChanged": true
      }
    },
    "clientInfo": {
      "name": "MCP Demo Client",
      "version": "1.0.0"
    }
  }
}

Content-Type:    application/json
Accept:          application/json, text/event-stream
```

Now, in total, this client is going to go through the flow that you see on the screen.

<!-- diagram from video at 06:46 -->
```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    C->>S: Initialize Request
    S->>C: Initialize Result<br/>mcp-session-id | 7089d4160bbb4d
    C->>S: Initialized Notification<br/>mcp-session-id | 7089d4160bbb4d
    C->>S: GET mcp-server.com/mcp/<br/>mcp-session-id | 7089d4160bbb4d
    S->>C: SSE Response for server to client requests
    C->>S: Call Tool Request<br/>mcp-session-id | 7089d4160bbb4d
    S->>C: SSE Response for messages related to this request
```

So I know there's a lot here, but in essence, we're going to first go through the entire initialization process with the stuff up here at the top. We're then going to form the get SSE connection, which allows the server to send a request to the client. And then we'll do a call tool request that's going to form a second SSE connection that's going to be responsible for handling messages related to this particular call tool request. So let's run this and see what happens.

First, I'm going to make the initialized request. So I'll send that off. That's going to get me my session ID, which uniquely identifies my client to the server on any future request. Remember, this session ID is only provided when you are using the streamable HTTP transport.

It is not used with the standard IO transport at all. You'll notice it begins with EAA.

<!-- diagram from video at 07:12 -->
*(on screen at 07:12: the "Response" box of panel 1 after clicking "Send Initialize Request", with a green "✓ Success" badge: response headers, then the event stream. The session id is a 32-character hex string that begins with "eaa" (rest redacted here). The right part of the four `data:` lines is hidden behind the floating box; only the visible part is given)*

```text
cache-control:        no-cache, no-transform
connection:           keep-alive
content-type:         text/event-stream
mcp-session-id:       eaa[redacted]
server:               uvicorn
transfer-encoding:    chunked
x-accel-buffering:    no

stream: SSE connection established
event: message
data: {"jsonrpc":"2.0","id":1,"result
05","capabilities":{"experimental":{}
{"listChanged":false},"resources":
{"subscribe":false,"listChanged":fals
{"listChanged":false}},"serverInfo":{
server","version":"1.9.3"}}}
stream: SSE connection closed
```

This header is automatically taken and applied to all future requests. So if I scroll down to the next request, you'll notice the MCP session ID has automatically been applied with the correct session ID that I got from the request right above.

<!-- diagram from video at 07:27 -->
*(on screen at 07:27: panel "2 Initialized Notification": the "POST Request" box below, with the session id from the previous response filled in as a header; the "Response" box reads "No response yet. Initialize first, then send notification."; button "Send Initialized Notification")*

```text
{
  "jsonrpc": "2.0",
  "method": "notifications/initialized",
  "params": {}
}

Content-Type:    application/json
Accept:          application/json, text/event-stream
mcp-session-id:  eaa[redacted]
```

So now that we have sent the initialized request, that one right there, our second request is initialized notification. So I'm going to send that off. Okay. So now at this point in time, we've taken care of the first three boxes on here.

So now we're going to make our get request to the server. This get request is going to be held open for a long time. This is what allows the server to send a request down to our client at any point in time that it wishes. It's going to be used for things like sampling or any kind of server initiated request.

To make that request, I'm going to use this little box down here on the bottom right-hand side. So I'm going to click on start get SSE. This request is also going to include that session ID as well. And now I have formed that connection.

<!-- diagram from video at 08:12 -->
*(on screen at 08:12: the "Response" box of panel 2, with a green "✓ Success" badge, and below it the floating box "Server-Initiated Events (GET SSE)" after clicking "Start GET SSE": its dot is green and it reads "GET SSE connection established")*

```text
content-length:    0
content-type:      application/json
mcp-session-id:    eaa[redacted]
server:            uvicorn

HTTP 202 Accepted - Notification acknowledged
```

So now in theory, at any point in time, the server can send down a message to my client for things like sampling or logging or progress notifications and so on. And if I receive any of those, they should appear inside of this box. So now here's the last step.

<!-- diagram from video at 08:27 -->
*(on screen at 08:27: panel "3 Tool Call - Add Function": the "POST Request" box below; the "Response" box reads "No response yet. Initialize first, then call tool."; button "Call Add Tool")*

```text
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": {
      "a": 5,
      "b": 3
    }
  }
}

Content-Type:    application/json
Accept:          application/json, text/event-stream
mcp-session-id:  eaa[redacted]
```

I'm going to call the add function. I've once again got the correct session ID inside there. Now to remind you, when I click on this, in theory, we would kind of want to see the log statement, progress statement, and the final call to a result all to appear in this box right here, which represents that part of the response.

But in reality, just because the way that the MCP SDK for Python is set up, the progress notification is actually going to be sent as a part of this response up here. So we should see a log statement and a call to a result right here. And we should see the progress statement down here on the bottom right in that box.

So let's run it and see what happens. Okay. So I'm going to run it. And then after a little delay, because remember, there's the two second pause inside there.

We're then going to get our result. So sure enough, down here on the bottom right hand side, I've got a notifications progress.

<!-- diagram from video at 09:10 -->
*(on screen at 09:10: after clicking "Call Add Tool". First block: the floating box "Server-Initiated Events (GET SSE)"; its last two lines run past the right edge of the box, and after the narrator scrolls the box sideways the second one ends in `"progress":80.0,"total":100.0},"jsonrp`. Second block: the "Response" box of panel 3, below its response headers; the end of the last `data:` line is hidden behind the floating box)*

```text
GET SSE connection established
Event Type: message
Server Notification:
{"method":"notifications/progress","params
{"progressToken":"abc","progress":80.0,"to
```

```text
stream: SSE connection established
event: message
data: {"method":"notifications/message","params":
{"level":"info","data":"Preparing to add..."},"jsonrpc":"2.0"}
event: message
data: {"jsonrpc":"2.0","id":3,"result":{"content":
[{"type":"text","text":"8"}],"isError"
stream: SSE connection closed
```

So that is the progress statement on that 80 out of a hundred percent completion. So that was sent in that response channel right there.

And then the actual response to my call to a request has a login statement in the form of notification slash message. And then after that, I've got the actual result of the call tool request. So this is my call to a result. And the answer to adding those two numbers together is eight.

And then remember, as soon as we get back that call to a result, this connection is automatically closed. So I see right there. Yes, the connection was closed and I can no longer receive any messages along this SSE response we got. All right.

So that's it. That's the entire flow. So now you understand what's going on behind the scenes with the streamable HTTP transport, but we're not quite done just yet. Remember, I said many times that there are scenarios where you're going to want to set these flags to be true and it's going to break portions of this flow.

So that's the last thing we need to understand. Why would we ever set those to true? Because it is something that you probably are going to want to do at some point. And exactly what does it break?

So that's the last thing we really need to figure out.

<!-- diagram from video at 10:24 -->
*(on screen at 10:24: `main.py` scrolled to the top, lines 1-25, with the two commented-out settings on lines 9-10 selected; lines 12-25 are the same as in the block at 06:15)*

```python
import asyncio
from starlette.requests import Request
from starlette.responses import Response
from mcp.server.fastmcp import FastMCP, Context


mcp = FastMCP(
    "mcp-server",
    # stateless_http=True,
    # json_response=True
)
```

### Lesson notes

StreamableHTTP is MCP's solution to a fundamental problem: some MCP functionality requires the server to make requests to the client, but HTTP makes this challenging. Let's explore how StreamableHTTP works around this limitation and when you might need to break that workaround.

### The Core Problem

Some MCP features like sampling, notifications, and logging rely on the server initiating requests to the client. However, HTTP is designed for clients to make requests to servers, not the other way around. StreamableHTTP solves this with a clever workaround using Server-Sent Events (SSE).

### How StreamableHTTP Works

The magic happens through a multi-step process that establishes persistent connections between client and server.

![The three initialization messages listed below; the Initialized Notification carries the session ID and gets no result back.](images/672d7ee890f7.png)

#### Initial Connection Setup

The process starts like any MCP connection:

- Client sends an `Initialize Request` to the server
- Server responds with an `Initialize Result` that includes a special `mcp-session-id` header
- Client sends an `Initialized Notification` with the session ID

This session ID is crucial - it uniquely identifies the client and must be included in all future requests.

#### The SSE Workaround

After initialization, the client can make a GET request to establish a Server-Sent Events connection. This creates a long-lived HTTP response that the server can use to stream messages back to the client at any time.

![GET mcp-server.com/mcp/ with an mcp-session-id header, answered by an SSE response that can be held open arbitrarily long.](images/1de391510a4e.png)

This SSE connection is the key to allowing server-to-client communication. The server can now send requests, notifications, and other messages through this persistent channel.

### Tool Calls and Dual SSE Connections

When the client makes a tool call, things get more complex. The system creates two separate SSE connections:

![Between two SSE responses from the MCP server, the client sends a Call Tool Request POST with an mcp-session-id header.](images/bc825054ffd3.png)

- **Primary SSE Connection:** Used for server-initiated requests and stays open indefinitely
- **Tool-Specific SSE Connection:** Created for each tool call and closes automatically when the tool result is sent

#### Message Routing

Different types of messages get routed through different connections:

- **Progress notifications:** Sent through the primary SSE connection
- **Logging messages and tool results:** Sent through the tool-specific SSE connection

![Call Tool Request POSTs to mcp-server.com/mcp/ with the mcp-session-id header; SSE responses can stay open arbitrarily long.](images/857a3d847a1d.png)

### Configuration Flags That Break the Workaround

StreamableHTTP includes two important configuration options:

- `stateless_http`
- `json_response`

Setting these to `True` can break the SSE workaround mechanism. You might want to enable these flags in certain scenarios, but doing so limits the full MCP functionality that depends on server-to-client communication.

### Key Takeaways

StreamableHTTP is more complex than other MCP transports because it has to work around HTTP's limitations. The SSE-based workaround enables full MCP functionality over HTTP, but understanding the dual-connection model is crucial for debugging and optimization.

When building MCP applications with StreamableHTTP, remember that session IDs are required for all requests after initialization, and the system automatically manages multiple SSE connections to handle different types of server-to-client communication.
