# State and the StreamableHTTP transport

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/state-and-the-streamablehttp-transport · 2 min

The [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) of the MCP specification drops session IDs, so every request stands alone there. On version 1 of the MCP Python SDK, which this course uses, sessions and the two flags in this lesson still work as described.

### Video: State and the StreamableHTTP transport

The last thing we need to do is understand what the stateless and JSON response flags are all about.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: VS Code, `main.py` in the project `transport-http` (a second tab `index.html` is open), lines 1-25; line 25 is cut off at the bottom edge of the window)*

```python
import asyncio
from starlette.requests import Request
from starlette.responses import Response
from mcp.server.fastmcp import FastMCP, Context


mcp = FastMCP(
    "mcp-server",
    # stateless_http=True,
    # json_response=True,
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
```

How do they affect our server and when would we ever set them to true? I first want to walk you through a scenario where we might want to set these things to true because it really frames why these flags exist and how they affect our server. Let's imagine that you and I build an MCP server and we deploy it somewhere publicly online where anyone can connect to it.

So maybe we connect to it with our own client and then some other people connect to it with their own clients as well.

<!-- diagram from video at 00:15 -->
```mermaid
flowchart TB
    subgraph U1["You"]
        C1["MCP<br/>Client"]
    end
    subgraph U2["Someone else"]
        C2["MCP<br/>Client"]
    end
    subgraph U3["Someone else"]
        C3["MCP<br/>Client"]
    end
    subgraph RM["Remote Machine"]
        S["MCP<br/>Server"]
    end
    C1 --> S
    C2 --> S
    C3 --> S
```

Over time, our server might become really, really popular and in addition to the three initial clients we had connected, maybe many, many other people connect to it as well.

<!-- diagram from video at 00:32 -->
```mermaid
flowchart TB
    subgraph U1["You"]
        C1["MCP<br/>Client"]
    end
    subgraph U2["Someone else"]
        C2["MCP<br/>Client"]
    end
    subgraph U3["Someone else"]
        C3["MCP<br/>Client"]
    end
    P["+ 99999 other people..."]
    subgraph RM["Remote Machine"]
        S["MCP<br/>Server"]
    end
    C1 --> S
    C2 --> S
    C3 --> S
    P --> S
```

At a certain point, running a single instance of our server on a single machine would probably not scale to the amount of traffic that is incoming. So one way we might solve this is through a little bit of horizontal scaling.

With horizontal scaling, we might run multiple copies of our server and then gate access to them with a load balancer.

<!-- diagram from video at 01:00 -->
```mermaid
flowchart TB
    subgraph U1["You"]
        C1["MCP<br/>Client"]
    end
    subgraph U2["Someone else"]
        C2["MCP<br/>Client"]
    end
    subgraph U3["Someone else"]
        C3["MCP<br/>Client"]
    end
    C1 --> LB["Load Balancer"]
    C2 --> LB
    C3 --> LB
    LB --> S1["MCP<br/>Server"]
    LB --> S2["MCP<br/>Server"]
    LB --> S3["MCP<br/>Server"]
```

So any incoming request would be randomly routed to one of these different servers. This would allow us to scale up to meet higher demands of traffic. Now let's think about what would happen if we put a load balancer here, particularly keeping in mind the fact that we want to have really two separate connections to our MCP server from any given client.

First, we want to have that running get request running at all times so we can receive requests from the server to the client. And our client also needs to make post requests and then receive a SSE response with some number of messages inside of it as well. So let's consider just one client connecting to maybe two different servers. This client would then make an initial request setting up that initial get SSE response pipeline.

<!-- diagram from video at 01:30 -->
```mermaid
flowchart TB
    C["MCP Client"] -->|"GET SSE"| LB["Load Balancer"]
    LB --> S1["MCP<br/>Server"]
    S2["MCP<br/>Server"]
```

So we then imagine that we've got this response pending or kind of running continuously down to the client.

<!-- diagram from video at 01:38 -->
*(on screen at 01:38: the request arrows are gone; one arrow runs from the first server back up to the client, past the load balancer)*

```mermaid
flowchart BT
    S1["MCP<br/>Server"] -->|"GET SSE<br/>Response"| C["MCP Client"]
    LB["Load Balancer"]
    S2["MCP<br/>Server"]
```

Again, remember, this is all about allowing a server to send a request down to the client. Then maybe at some future point in time, the client decides to run a tool. So it might make a call tool request using a post request, and maybe this request gets routed to the second MCP server.

<!-- diagram from video at 01:52 -->
```mermaid
flowchart TB
    S1["MCP<br/>Server"] -->|"GET SSE<br/>Response"| C["MCP Client"]
    C -->|"CallToolRequest"| LB["Load Balancer"]
    LB --> S2["MCP<br/>Server"]
```

The second server would then respond by setting up its own separate SSE response. Now at this point in time, I'm not going to show the load balancer just for clarity.

<!-- diagram from video at 01:57 -->
*(on screen at 01:57: the load balancer is no longer drawn; the second server holds two highlighted message chips and has its own arrow up to the client)*

```mermaid
flowchart BT
    S1["MCP Server"] -->|"GET SSE<br/>Response"| C["MCP Client"]
    subgraph S2["MCP Server"]
        M1["Create Message Request"]
        M2["Call Tool Result"]
    end
    S2 -->|"POST SSE<br/>Response"| C
```

As the tool runs inside that server, let's imagine for a second that it needs to make use of Claude. And it might try to make use of Claude by creating a create message request.

Remember, that represents an attempt to use sampling. Now sampling requests always need to go through the get SSE response. But that connection has been formed by a completely separate server. So we would need to figure out some way to get this request right here over to this other server and have this server send the request down through this get SSE response, have the MCP client run Claude, generate some text, send it back to this server, and then somehow get that generated text back over to this server.

As you can tell right away, coordinating all this would be really, really challenging. Now, it absolutely could be done, but it represents a lot of difficulty and a lot of added configuration and infrastructure. So if we are building an MCP server that we expect to scale horizontally, and we do not want to go through all this extra coordination and infrastructure setup, we might decide to set that stateless HTTP flag to true.

<!-- diagram from video at 03:05 -->
*(on screen at 03:05: slide with a dark code panel on the right, in which the two settings are each framed, and two boxes on the left, each with an arrow to one of the framed lines; the code panel:)*

```python
mcp = FastMCP(
    "mcp-server",
    stateless_http=True,
    json_response=True,
)
```

<!-- diagram from video at 03:05 -->
```mermaid
flowchart LR
    A["Clients don’t get a session ID - server<br/>can’t keep track of clients.<br/>Disables:<br/>• Server to client requests<br/>• Sampling<br/>• Progress reports<br/>• Subscriptions (resource updates, etc)"]
    B["POST request responses aren’t<br/>streamed"]
    subgraph F["FastMCP"]
        L1["stateless_http=True,"]
        L2["json_response=True,"]
    end
    A --> L1
    B --> L2
```

Setting this flag to true has one immediate but very important effect. It means that clients do not get a session ID. And that means that a server can never keep track of a client. Right away, that has some really big follow-up effects.

Without a session ID, the MCP server can no longer make use of the get SSE response pathway to send requests down to the client. To understand why that response pathway can't be used anymore, I would encourage you to think of a bank where you don't have any account IDs.

<!-- diagram from video at 03:33 -->
*(on screen at 03:33: slide "No session id?", three bullets on the left and a diagram on the right, in which the "GET SSE Response" arrow from the server up to the client is greyed out and dashed)*

- GET SSE response can’t be used anymore - the server can’t figure out how to pair that response pathway with any incoming request
- Without the GET SSE response, we can’t use sampling, progress logging, subscriptions
- In stateless mode, client initialization is no longer required

<!-- diagram from video at 03:33 -->
```mermaid
flowchart TB
    C["MCP Client"] -->|"POST SSE<br/>Response"| S["MCP Server"]
    S -.->|"GET SSE<br/>Response"| C
```

So a bank might receive money, but it wouldn't really know who gave them the money, and it wouldn't really know who to give money to because it doesn't know who is owed what. That's the same situation here without any identifying token. Now, without that get SSE response pathway, that means that because our server can't send any requests on the client, we also can't use features like sampling or progress logging or subscriptions around things like changing resources and so on.

There is another upside to this, however. In stateless mode, you do not need to go through client initialization anymore. So that means that back over here inside of this application, remember, whenever we connect to the server, we had to make that initial initialized request and then the follow-up initialized notification.

<!-- diagram from video at 04:18 -->
*(on screen at 04:18: the browser client from the previous video (tab "MCP Protocol Demo", localhost:8000), scrolled to the button "Send Initialize Request" and panel "2 Initialized Notification", before anything was sent: the request body is the same `notifications/initialized` JSON as before, the button "Send Initialized Notification" is greyed out, the "Response" box reads "No response yet. Initialize first, then send notification.", and the request headers are:)*

```text
Content-Type:    application/json
Accept:          application/json, text/event-stream
mcp-session-id:  Not yet available
```

When you're in stateless mode, you do not have to make those two requests, which definitely cuts down on the amount of traffic that your server is receiving. So there is a pretty good trade-off here. Now, the other flag that we've been discussing has been JSON response.

Whenever you set JSON response to true, that just means that the post requests that you send down to the client are not going to have streaming enabled. And I can give you a very simple and easy demonstration of what that looks like. So over here, very quickly, let me give you a reminder of how this application usually works.

I'll send the initialized request, initialized notification. And then when I call the add tool function, I'm going to open up that SSE connection and I'll first get back a message and then the call tool result.

<!-- diagram from video at 04:54 -->
*(on screen at 04:54: panel "3 Tool Call - Add Function" after "Call Add Tool" with both settings still commented out: the "Response" box, with the badge "✓ Success", shows the headers of a streamed response and the start of the event stream; the rest is hidden behind the floating box "Server-Initiated Events (GET SSE)" and below the edge of the window. The session id, a 32-character hex string, is redacted here)*

```text
cache-control:        no-cache, no-transform
connection:           keep-alive
content-type:         text/event-stream
mcp-session-id:       [redacted]
server:               uvicorn
transfer-encoding:    chunked
x-accel-buffering:    no

stream: SSE connection established
event: message
data: {"method":"notifications/messag
{"level":"info","data":"Preparing to
```

Now, I'm going to very quickly flip the JSON response flag to true.

And again, that means that all the responses that I get back are going to be just the final result as plain JSON.

<!-- diagram from video at 05:09 -->
*(on screen at 05:09: `main.py` with line 10 uncommented; the rest of the file as at 00:00)*

```python
mcp = FastMCP(
    "mcp-server",
    # stateless_http=True,
    json_response=True,
)
```

There's no streaming at all. So I'm going to go through the same process again. I'm going to run the initialize.

I'm going to run the notification. And now this time when I call the add function, I'm not going to get those intermediate messages about some logging or anything like that. Instead, instead, I'm going to get the final tool call result and nothing else.

So now if I run this, we'll see that I'm not streaming response back. Instead, I'm waiting until the tool call is complete and I get just the result and absolutely nothing else.

<!-- diagram from video at 05:39 -->
*(on screen at 05:39: the same panel after running initialize, the notification and "Call Add Tool" again with `json_response=True`: the "Response" box, with the badge "✓ Success", shows four headers and one plain JSON body, which the narrator selects; no event stream. The new session id is redacted here)*

```text
content-length:    90
content-type:      application/json
mcp-session-id:    [redacted]
server:            uvicorn

{
  "jsonrpc": "2.0",
  "id": 3,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "8"
      }
    ],
    "isError": false
  }
}
```

No log statements at all. So you can see right away how these two flags have a tremendous impact on how your server behaves.

But depending upon how you are trying to develop and deploy your application, setting these flags to true might be entirely appropriate. All right. Through a lot of patience and many different diagrams, I think we finally got a reasonable idea of how the streamable HTTP transport works. So keep in mind these two flags and exactly how they affect your server.

If you are developing your server in development on your local machine using a standard IO as your transport, when you deploy to production, if you are intending to use the streamable HTTP transport, just keep in mind that your server might behave a little bit differently. So as you are developing your server, I would encourage you to use the transport that you plan to use in production because it's going to save you a lot of trouble down the line.

### Lesson notes

The `stateless_http` and `json_response` flags in MCP servers control fundamental aspects of how your server behaves. Understanding when and why to use them is crucial, especially if you're planning to scale your server or deploy it in production.

### When You Need Stateless HTTP

Imagine you build an MCP server that becomes popular. Initially, you might have just a few clients connecting to a single server instance:

![Three MCP clients, one labeled "You" and two labeled "Someone else", all connecting to one MCP server on a remote machine.](images/d376b529089d.png)

As your server grows, you might have thousands of clients trying to connect. Running a single server instance won't scale to handle all that traffic:

![Three MCP clients, yours and two others, plus 99999 other people, all connecting to one MCP server on a remote machine.](images/88f8b947de6b.png)

The typical solution is horizontal scaling - running multiple server instances behind a load balancer:

![Three MCP clients, yours and two others, all route through one load balancer that distributes to three MCP servers.](images/036078bb8958.png)

But here's where things get complicated. Remember that MCP clients need two separate connections:

- A GET SSE connection for receiving server-to-client requests
- POST requests for calling tools and receiving responses

![A "GET SSE Response" arrow from one of two MCP servers up to the MCP client, with the load balancer between them.](images/8a2bab206dac.png)

With a load balancer, these requests might get routed to different server instances. If your tool needs to use Claude (through sampling), the server handling the POST request would need to coordinate with the server handling the GET SSE connection. This creates a complex coordination problem between servers.

![One MCP client, two servers: GET SSE Response from one, POST SSE Response with Create Message Request and Call Tool Result.](images/b92d21851ccf.png)

### How Stateless HTTP Solves This

Setting `stateless_http=True` eliminates this coordination problem, but with significant trade-offs:

![FastMCP constructor with the stateless_http=True and json_response=True arguments, each tied to the trade-offs listed below.](images/602d481b3eb2.png)

When stateless HTTP is enabled:

- **Clients don't get session IDs** - the server can't track individual clients
- **No server-to-client requests** - the GET SSE pathway becomes unavailable
- **No sampling** - can't use Claude or other AI models
- **No progress reports** - can't send progress updates during long operations
- **No subscriptions** - can't notify clients about resource updates

However, there's one benefit: **client initialization is no longer required** . Clients can make requests directly without the initial handshake process.

![Diagram with a solid POST SSE Response arrow from the MCP client to the server and a dashed grey GET SSE Response arrow back.](images/685167d8dee5.png)

### Understanding JSON Response

The `json_response=True` flag is simpler - it just disables streaming for POST request responses. Instead of getting multiple SSE messages as a tool executes, you get only the final result as plain JSON.

With streaming disabled:

- No intermediate progress messages
- No log statements during execution
- Just the final tool result

### When to Use These Flags

**Use stateless HTTP when:**

- You need horizontal scaling with load balancers
- You don't need server-to-client communication
- Your tools don't require AI model sampling
- You want to minimize connection overhead

**Use JSON response when:**

- You don't need streaming responses
- You prefer simpler, non-streaming HTTP responses
- You're integrating with systems that expect plain JSON

### Development vs Production

If you're developing locally with standard I/O transport but planning to deploy with HTTP transport, test with the same transport you'll use in production. The behavior differences between stateful and stateless modes can be significant, and it's better to catch any issues during development rather than after deployment.

These flags fundamentally change how your MCP server operates, so choose them based on your specific scaling and functionality requirements.
