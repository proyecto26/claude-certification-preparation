# The STDIO transport

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/the-stdio-transport · 2 min

The [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) of the MCP specification drops the initialize handshake that this lesson describes. Clients and servers on version 1 of the MCP Python SDK, which this course uses, still begin every connection with the handshake.

### Video: The STDIO transport

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "MCP Transports", three bullets on the left and a diagram on the right; a red outline around the arrow between the two boxes is labeled "Transport")*

- All messages exchanged between a client and a server are in JSON format
- There’s a tremendous number of ways to send/receive JSON
- The communication channel used is referred to as a transport

<!-- diagram from video at 00:00 -->
```mermaid
flowchart TB
    C["MCP Client"]
    subgraph CH[" "]
        J["JSON<br/>Message"]
    end
    C <--> J
    J <--> S["MCP Server"]
    T["Transport"] --> CH
```

As we discussed a moment ago, clients and servers communicate by exchanging JSON objects that we refer to as messages. Now, JSON in general can be transmitted between a client and a server in a wide variety of different ways. For example, we can make a HTTP request, we could use WebSockets, we could even write out a postcard with some JSON and then send it to someone else and have them manually type that JSON into a server. So there really are a tremendous number of ways to send and receive JSON.

In the MCP spec, the thing that we use to actually move JSON between a client and a server is referred to as the transport. When you are initially developing an MCP server or a client, a very commonly used transport is the standard IO transport. The idea with this transport is that our client is going to launch a server as a separate process.

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: slide "‘Stdio’ transport", five bullets on the left and a diagram on the right; "Critical:" and the whole last bullet are in bold)*

- Client launches the MCP server as a subprocess
- Client sends messages to the MCP Server using the server’s ‘stdin’
- Server responds by writing to ‘stdout’
- **Critical:** either the server or the client can send a message at any time!
- **Only appropriate when the client and server are running on the same machine**

<!-- diagram from video at 00:45 -->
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

By doing so, the client has a handle on that process.

And the client can send messages into the server by writing them into the server's standard end channel. And it can receive messages by watching the server's standard out channel. Something that is really nice about the standard IO transport is that communication between the client or the server can be very easily initiated on either side. So in other words, at any point in time, the client can communicate or send a message off to the server by writing to standard end.

And the server can communicate back to the client by writing to standard out. But the standard IO transport also has one big downside. And that is that we can only make use of this transport when the client and the server are running on the same physical machine. To help you better understand the standard IO transport, let me give you a quick demonstration.

I put together a very small MCP server. I've got some print statements up here at the top just to help you understand what's going on. But besides those print statements, the server doesn't really have a whole lot to it.

<!-- diagram from video at 01:36 -->
*(on screen at 01:36: VS Code, `server.py` in the project `transport-stdio`, lines 1-20, with the print statements on lines 7-17 selected; lines 11, 13 and 15 are cut off at the right edge of the window)*

```python
from mcp.server.fastmcp import FastMCP, Context
import asyncio

mcp = FastMCP(name="Demo Server", log_level="ERROR")


print("=== MCP STDIO Transport Demo ===")

print("Example messages:")
print(
    '{"jsonrpc": "2.0", "method": "initialize", "params": {"pr
)
print('{"jsonrpc": "2.0", "method":"notifications/initialized"
print(
    '{"jsonrpc": "2.0", "method": "tools/call", "params": {"_m
)
print("\n" + "=" * 50 + "\n")


@mcp.tool()
```

I'm creating a server.

I'm defining one single tool and then starting the server up with a standard IO transport.

<!-- diagram from video at 01:44 -->
*(on screen at 01:44: the same `server.py` with the print statements removed from the editor, lines 1-18)*

```python
from mcp.server.fastmcp import FastMCP, Context
import asyncio

mcp = FastMCP(name="Demo Server", log_level="ERROR")


@mcp.tool()
async def add(a: int, b: int, ctx: Context) -> int:
    await ctx.info("Preparing to add...")
    await asyncio.sleep(2)
    await ctx.report_progress(80, 100)

    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Now, I could create a client to connect to the server using the standard IO transport, but I can also just connect to the server directly from my terminal without creating any distinct separate client. Let me show you what I mean by that. If I run uvrun server.py right here, it's going to start up that server.

And now that server is going to be listening to standard in and then writing any outgoing messages to standard out. Well, in my terminal, in case you don't know, whenever I run a program, if I type anything down here, I am writing to standard in of this running program. So I can actually paste in JSON messages down here at the bottom, execute them, and they will be received as input to the server. So let me give you a quick demonstration of that.

I'm going to restart the server really quickly. And then I'm going to copy this first example message up here. I'm going to paste it right here, and it's going to occur almost instantly when I hit enter, I'm going to immediately get a response back.

<!-- diagram from video at 02:13 -->
*(on screen at 02:13: terminal, the server started with `uv run server.py` prints its example messages and then waits for input; long lines wrap on screen and are joined here)*

```text
➜  transport-stdio git:(main) ✗ uv run server.py
=== MCP STDIO Transport Demo ===
Example messages:
{"jsonrpc": "2.0", "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "demo-client", "version": "1.0.0"}}, "id": 1}

{"jsonrpc": "2.0", "method":"notifications/initialized"}

{"jsonrpc": "2.0", "method": "tools/call", "params": {"_meta": {"progressToken": "abc123"}, "name": "add", "arguments": {"a": 5, "b": 3}}, "id": 3}


==================================================

```

So I've written to standard in right here with a message, and I am seeing a output message on standard out right there.

<!-- diagram from video at 02:58 -->
*(on screen at 02:58: the same terminal after the first example message was pasted below the separator line and Enter was pressed: the pasted initialize request, then the server's response; wrapped lines are joined here)*

```text
{"jsonrpc": "2.0", "method": "initialize", "params": {"protocolVersion": "2024-11-05", "capabilities": {}, "clientInfo": {"name": "demo-client", "version": "1.0.0"}}, "id": 1}
{"jsonrpc":"2.0","id":1,"result":{"protocolVersion":"2024-11-05","capabilities":{"experimental":{},"prompts":{"listChanged":false},"resources":{"subscribe":false,"listChanged":false},"tools":{"listChanged":false}},"serverInfo":{"name":"Demo Server","version":"1.9.3"}}}
```

I'm then going to send another message. Here we go. And this time around, I'm not going to see any response. And then finally, I'm going to run one more message down here.

And when I run this one, I'll immediately get back one response, and then another response, and another response after that. So three objects in total. There's one, there's two, and there's three.

<!-- diagram from video at 03:13 -->
*(on screen at 03:13: the same terminal, further down: the pasted initialized notification with no output after it, then the pasted tools/call request followed by three lines of output from the server; wrapped lines are joined here)*

```text
{"jsonrpc": "2.0", "method":"notifications/initialized"}



{"jsonrpc": "2.0", "method": "tools/call", "params": {"_meta": {"progressToken": "abc123"}, "name": "add", "arguments": {"a": 5, "b": 3}}, "id": 3}
{"method":"notifications/message","params":{"level":"info","data":"Preparing to add..."},"jsonrpc":"2.0"}
{"method":"notifications/progress","params":{"progressToken":"abc123","progress":80.0,"total":100.0},"jsonrpc":"2.0"}
{"jsonrpc":"2.0","id":3,"result":{"content":[{"type":"text","text":"8"}],"isError":false}}
```

So let me show you a couple diagrams to help you understand what I'm really doing as I paste these different messages in.

Okay, so back over here, on the left-hand side, I've got what I've labeled my MCP client, but really it's just me at my terminal pasting messages in. By pasting those messages in, I'm writing to standard in of the MCP server. The server is then going to process these given messages, and then possibly send a result back by just printing it to standard out, which I see directly printed at my terminal. The first message that I sent in was something called an initialized request.

Let me just give you a little bit of backstory here.

<!-- diagram from video at 03:38 -->
```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    C->>S: Initialize Request
    S->>C: Initialize Result
    C->>S: Initialized Notification
    Note over C,S: Notification, no result comes back
```

Whenever a client first connects to the server, the MCP spec says that we must send a sequence of three different messages back and forth. The very first message must always be an initialized request. And again, that is what I initially pasted in right here.

That was initialized request. Because I sent in a request type message, I would expect to get back a result. And that's exactly what happened. I got back something referred to as a initialized result.

So that was that text right there. Then the MCP spec also says that after exchanging these initial messages, we must then also send a initialized notification from the client to the server. As a reminder, notifications do not require a response. So I did send in that initialized notification right there.

And as we noticed, we didn't get any immediate response back. Again, that's just because notifications do not require a response. Once we have exchanged these three messages, our connection to the MCP server is considered to be initialized. And at that point on, we can then run call tool requests or run prompt listing requests, whatever else we want to do.

<!-- diagram from video at 05:00 -->
```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    C->>S: Initialize Request
    S->>C: Initialize Result
    C->>S: Initialized Notification
    Note over C,S: Notification, no result comes back
    C->>S: Tool Call Request
    S->>C: Logging Message Notification
    S->>C: Logging Message Notification
    S->>C: Tool Call Result
```

So in my case, as you saw, I sent in a call tool request. That was the last one down here. I attempted to call the add tool with arguments of five and three. Now, the way that I put together the add tool, it is set up to send back a couple of different logs and then eventually a call tool result.

So if I look through the logs, I actually changed it from what you see in that diagram. First, I got a message notification. So a login statement that's coming from right there. There's my login statement.

I then got a progress statement. So there's the progress update right there. Those are both notifications being sent from the server to the client. And then finally, I got my call tool response right there.

And inside of it is the calculated results of adding three plus five. I see eight. So now that we have seen an example of the standard IO transport, there are some really critical ideas that I want to point out around this transport in particular that are going to be very relevant or very important to understand as we start to take a look at the streamable HTTP transport. First, I showed you this diagram a little bit ago, and I showed you this diagram to help you understand that there are some message types that are intended.

To be sent from the client to the server and some types that are meant to be sent from the server to the client.

<!-- diagram from video at 06:02 -->
*(on screen at 06:02: chart of message types under the two headers "MCP Client" and "MCP Server"; each row of the first two groups is joined by a double-headed arrow, the notifications in the last group have no arrows)*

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
        S5["Create Message Request"]
        S6["List Roots Request"]
        S7["Progress Notification"]
        S8["Logging Notification"]
    end
    C1 <--> S1
    C2 <--> S2
    C3 <--> S3
    C4 <--> S4
    C5 <--> S5
    C6 <--> S6
    N["Notifications don’t require a response"]
```

The other thing that I really wanted you to understand from this diagram is that there are some instances specifically with these messages on the top left-hand side, where we can kind of imagine that the client is initiating communication with the server. So in other words, the client is saying, I am making a request and I expect to get back a response. Likewise, there are some situations where the MCP server is sending the initial request off and expects to get back a response.

So that would be like the create message request, which is what is used to initiate sampling. So the server needs to send off this request to the client and expects to get back some kind of result. Now to put that in slightly more clear terms, here's what I really mean to indicate with that. There are really four different scenarios with these different transports, like the standard IO transport, that we need to be able to handle.

<!-- diagram from video at 07:02 -->
*(on screen at 07:02: slide with the heading "How can we implement each of these with stdio?" above four boxes on the left, and the stdio diagram on the right)*

- **Initial request** from **Client** → Server
- **Response** from **Server** → Client
- **Initial request** from **Server** → Client
- **Response** from **Client** → Server

<!-- diagram from video at 07:02 -->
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

We need to be able to handle the initiation or kind of a initial request from the client to the server, and the transport needs to be able to handle sending a response from the server to the client. Also, the server needs to be able to send an initial request to the client, and then likewise, the client needs to be able to respond. So I want to walk through all these four different scenarios and think about how we would implement them with the standard IO transport. So first is an initial request from the client to the server.

So the scenario here would be any time the client wants to send something off to the server, like maybe a call to a request or something like that. To implement this with a standard IO transport, all we have to do is write to standard in. And the NCP server will receive that message, process it, and then hopefully formulate a response.

<!-- diagram from video at 07:47 -->
*(on screen at 07:47: the same slide with the first box, "Initial request from Client → Server", highlighted; the arrow labels are replaced by one highlighted label)*

```mermaid
flowchart TB
    subgraph C["MCP Client"]
        N["I need to send a<br/>message to the server!"]
    end
    subgraph S["MCP Server"]
        IN["stdin"]
        OUT["stdout"]
    end
    C -->|"Write to<br/>stdin"| IN
    OUT --> C
```

Once it has a response, it would respond by just writing a message to standard out.

<!-- diagram from video at 07:54 -->
*(on screen at 07:54: the same slide with the second box, "Response from Server → Client", highlighted)*

```mermaid
flowchart TB
    C["MCP Client"]
    subgraph S["MCP Server"]
        IN["stdin"]
        OUT["stdout"]
        N["I need to respond to a<br/>message I just received"]
    end
    C --> IN
    OUT -->|"Write to<br/>stdout"| C
```

Now, the third scenario would be where we have an initial request to be sent from the client to the server. So this would be where maybe the server wants to do some sampling, and that's going to require the server to send some kind of initial message off to the client.

<!-- diagram from video at 08:02 -->
*(on screen at 08:02: the same slide with the third box, "Initial request from Server → Client", highlighted)*

```mermaid
flowchart TB
    C["MCP Client"]
    subgraph S["MCP Server"]
        IN["stdin"]
        OUT["stdout"]
        N["I need to send a<br/>message to the client"]
    end
    C --> IN
    OUT -->|"Write to<br/>stdout"| C
```

Whenever the server needs to send an initial request to the client, all it has to do is write to standard out. And then likewise, to respond, all the client has to do is write to standard in.

<!-- diagram from video at 08:17 -->
*(on screen at 08:17: the same slide with the fourth box, "Response from Client → Server", highlighted)*

```mermaid
flowchart TB
    subgraph C["MCP Client"]
        N["I need to respond to<br/>the message I just got"]
    end
    subgraph S["MCP Server"]
        IN["stdin"]
        OUT["stdout"]
    end
    C -->|"Write to<br/>stdin"| IN
    OUT --> C
```

All right. Now, I know that the last couple of minutes in this video and the sequence of diagrams I just went over are probably a little bit confusing. And you're probably thinking, what is this about initial requests and responses and whatnot? Well, here's the point.

The whole point of all this is to help you understand that the standard IO transport is really fantastic because at any point in time, the client or the server can initiate communication. Either one can send a request at any point in time and expect to get back a response. Here's the key thing. That is not going to be the case with a streamable HTTP transport.

There are some scenarios where the streamable HTTP transport does not allow for this situation. There are some cases where the server cannot send some initial request off to the client. And that's the tricky thing to understand about the streamable HTTP transport. So now we're going to take a pause right here, come back, we're going to start to take a look at the HTTP transport, and we're going to see this particular scenario and understand that, yeah, there's something a little bit tricky about this that you definitely need to understand when you are developing your own MCP servers.

### Lesson notes

MCP clients and servers communicate by exchanging JSON messages, but how do these messages actually get transmitted? The communication channel used is called a **transport** , and there are several ways to implement this - from HTTP requests to WebSockets to even writing JSON on a postcard (though that last one isn't recommended for production use).

### The Stdio Transport

When you're first developing an MCP server or client, the most commonly used transport is the **stdio transport** . This approach is straightforward: the client launches the MCP server as a subprocess and communicates through standard input and output streams.

![Diagram of the stdio transport: an MCP client sends messages to an MCP server through the server's stdin, and the server sends messages back through stdout; either side can send a message at any time, and it only works when both run on the same machine](images/e5533b780e5c.png)

Here's how it works:

- Client sends messages to the server using the server's `stdin`
- Server responds by writing to `stdout`
- Either the server or client can send a message at any time
- Only works when client and server run on the same machine

### Seeing Stdio in Action

You can actually test an MCP server directly from your terminal without writing a separate client. When you run a server with `uv run server.py`, it listens to stdin and writes responses to stdout. This means you can paste JSON messages directly into your terminal and see the server's responses immediately.

The terminal output shows the complete message exchange, including example messages for initialization and tool calls.

### MCP Connection Sequence

Every MCP connection must start with a specific three-message handshake:

![Sequence diagram of the MCP handshake: the client sends an Initialize Request to the server, the server replies with an Initialize Result, then the client sends an Initialized Notification for which no result comes back](images/784e9ecbcbd5.png)

1. **Initialize Request** - Client sends this first
2. **Initialize Result** - Server responds with capabilities
3. **Initialized Notification** - Client confirms (no response expected)

Only after this handshake can you send other requests like tool calls or prompt listings.

### Message Types and Flow

MCP supports various message types that flow in both directions:

![Chart of MCP message types between client and server: client-initiated request/result pairs like Call Tool Request → Call Tool Result, server-initiated pairs like Create Message Request and List Roots Request, plus one-way notifications from each side that don't require a response](images/ec6d64526e67.png)

The key insight is that some messages require responses (requests → results) while others don't (notifications). Both client and server can initiate communication at any time.

### Four Communication Scenarios

With any transport, you need to handle four different communication patterns:

![Diagram titled "How can we implement each of these with stdio?" listing four patterns - initial request from client to server, response from server to client, initial request from server to client, and response from client to server - next to an MCP client connected to an MCP server's stdin and stdout](images/d6a31cbd16c8.png)

- **Client → Server request** : Client writes to stdin
- **Server → Client response** : Server writes to stdout
- **Server → Client request** : Server writes to stdout
- **Client → Server response** : Client writes to stdin

The beauty of stdio transport is its simplicity - either party can initiate communication at any time using these two channels.

### Why This Matters

Understanding stdio transport is crucial because it represents the "ideal" case where bidirectional communication is seamless. When we move to other transports like HTTP, we'll encounter limitations where the server cannot always initiate requests to the client. The stdio transport serves as our baseline for understanding what full MCP communication looks like before we tackle the constraints of other transport methods.

For development and testing, stdio transport is perfect. For production deployments where client and server need to run on different machines, you'll need to consider other transport options with their own trade-offs.
