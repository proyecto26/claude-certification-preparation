# JSON message types

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/json-message-types · 2 min

This lesson describes MCP messages as they worked before the [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) of the specification. In that revision servers no longer start requests of their own. Servers and clients built on version 1 of the MCP Python SDK, which this course uses, still work as described here.

### Video: JSON message types

We have gotten through a couple of topics, and before we move on, I just want to give you a little heads up. You see, the next two or three videos are going to be focused on MCP messages and the standard IO transport.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Our Plan", three boxes stacked along a vertical arrow that points down; there is no title card)*

1. **Messages Format**<br/>Examine communication between MCP servers and clients
2. **Stdio Transport**<br/>See how the stdio transport receives and responds to messages
3. **StreamableHTTP Transport**<br/>Understand critical limitations of the HTTP transport

These videos might seem a little bit dry and a little bit boring, but there's a very important reason that we're going to cover these topics. One of the big goals of this course is to help you understand the streamable HTTP transport, which allows clients to connect to remotely hosted MCP servers.

The issue is that in some cases, there are some big limitations on what a MCP server can do when it is using the HTTP transport. Understanding those limitations can be rather challenging, and it's a lot easier to understand if you have a solid footing in MCP messages and a standard IO transport. So that's why we're going to spend some time on these first two topics. So with all this in mind, let's take a look at the format that MCP uses to communicate, specifically the messages format.

<!-- diagram from video at 00:57 -->
*(on screen at 00:57: slide "MCP Messages", two bullets on the left, a small diagram and a code panel on the right)*

- There are many types of messages, each designed to achieve a particular goal (list tools, call tools, get a resource, etc)
- The MCP specification defines a full list of all the different message types

<!-- diagram from video at 00:57 -->
```mermaid
flowchart TB
    C["MCP Client"] <-->|"JSON<br/>Message"| S["MCP Server"]
```

*(on screen: the "JSON Message" box sits on the single client–server arrow, and a red arrow points from it to the code panel captioned "Example Message")*

<!-- diagram from video at 00:57 -->
*(on screen at 00:57: the code panel labeled "Example Message" on that slide)*

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": {"a": 5, "b": 3}
  }
}
```

Clients and servers communicate using JSON. We refer to these snippets of JSON as messages. There are many different types of messages defined inside the MCP spec, each of which are designed for a distinct purpose. So let me show you an example right away.

As an example, if a language model connected to a MCP client decides to call a tool provided by MCP server, the client will send a message over to the server.

<!-- diagram from video at 01:12 -->
```mermaid
sequenceDiagram
    participant C as MCP Client
    participant S as MCP Server
    Note left of C: I need to call a tool!
    C->>S: Call Tool Request
    Note right of S: I’ll call that tool and respond with the result
    S->>C: Call Tool Result
```

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: the two code panels of that diagram, "Call Tool Request" above the arrow to the server and "Call Tool Result" above the arrow back to the client)*

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "add", "arguments": {"a": 5, "b": 3}
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "content": [{"type": "text", "text": "8"}],
    "isError": false
  }
}
```

This type of message is named a call tool request. And I've got an example of a call tool request at the top of this diagram. The MCP server will then run the tool and then put the result of the tool run into another message type named a call tool result.

And I've got an example of that on the bottom of the diagram as well. Now, as I mentioned, the MCP spec defines a full list of all the different message types.

<!-- diagram from video at 01:40 -->
*(on screen at 01:40: slide "MCP Specification" with the address github.com/modelcontextprotocol/modelcontextprotocol under the title and two boxes)*

- **Defines how MCP clients and servers should behave**
- **Defines all the different valid message types**<br/>Written in Typescript for convenience

You can find the full list inside the MCP spec repository hosted on GitHub. And we're going to take a look at that in just a moment.

But first, to be clear about this repository that we're going to take a look at, this specification repo is separate from all the different SDK repositories, like the Python or the TypeScript MCP SDKs. This specification repo has some different documents that describe how the MCP spec works. So in this repository, the full list of message types is written inside of a TypeScript file. Again, to be clear here, this TypeScript file isn't ever executed by anything.

It's not included in any of the different SDKs. The types are just written in TypeScript because TypeScript is a really convenient language for describing type data. So I'd like to show you this schema file that lists out all the different message types, just because there are some really interesting insights to be pulled out of it. So I'm going to navigate to the address you see up here at the top of the screen.

<!-- diagram from video at 02:38 -->
*(on screen at 02:38: browser at github.com/modelcontextprotocol/modelcontextprotocol/blob/main/schema/draft/schema.ts, the GitHub file view of schema.ts on branch "main", "1366 lines (1240 loc) · 35.9 KB"; the first 17 lines of the file)*

```typescript
/* JSON-RPC types */

/**
 * Refers to any valid JSON-RPC object that can be decoded off the wire, or encoded to be sent.
 */
export type JSONRPCMessage =
  | JSONRPCRequest
  | JSONRPCNotification
  | JSONRPCResponse
  | JSONRPCError;

export const LATEST_PROTOCOL_VERSION = "DRAFT-2025-v2";
export const JSONRPC_VERSION = "2.0";

/**
 * A progress token, used to associate progress notifications with the original request.
 */
```

And then inside this repository, you will find at a certain path, a file called schema.ts. The schema.ts file contains all the different message types that are available to us. So inside this file, I can do a search for call tool request. And here we go.

Here's an example of what a call tool request looks like.

<!-- diagram from video at 02:53 -->
*(on screen at 02:53: the browser's find bar with "calltoolrequest" (match 1/2) has jumped to lines 709-718 of schema.ts; "CallToolRequest" is highlighted)*

```typescript
/**
 * Used by the client to invoke a tool provided by the server.
 */
export interface CallToolRequest extends Request {
  method: "tools/call";
  params: {
    name: string;
    arguments?: { [key: string]: unknown };
  };
}
```

So a call tool request must have a method of tool slash call and then a params object that has the name of the tool we want to call and some arguments to pass into it. You might notice that in the diagram I showed you a moment ago, back over here, there's also this JSON RPC and an ID on there as well.

<!-- visual at 03:05 skipped: transition back to the sequence diagram from 01:12, unchanged; the mouse pointer moves over "jsonrpc" and "id" in the Call Tool Request panel -->

Those are actually defined on a separate object back inside the schema file called a JSON RPC request.

So if I look that up, I'll see, okay, here is JSON RPC request.

<!-- diagram from video at 03:20 -->
*(on screen at 03:20: back in schema.ts, the find bar with "jsonrpcrequest" (match 2/2) has jumped to lines 62-68; "JSONRPCRequest" is highlighted)*

```typescript
/**
 * A request that expects a response.
 */
export interface JSONRPCRequest extends Request {
  jsonrpc: typeof JSONRPC_VERSION;
  id: RequestId;
}
```

And it also must have an ID as well. Now, out of this entire file, what I really want you to focus on are some different types that are defined at the very bottom. So I'm going to scroll down to the very bottom, very, very bottom of the file.

I'll then scroll up just a little bit. And I'm going to find a comment that says server messages and a comment that says client messages.

<!-- diagram from video at 03:34 -->
*(on screen at 03:34: near the end of schema.ts, lines 1316-1366 (the end of the file), put together from several scroll positions over the next 15 seconds; the narrator selects the comments "Server messages" and "Client messages" with the mouse)*

```typescript
/* Client messages */
export type ClientRequest =
  | PingRequest
  | InitializeRequest
  | CompleteRequest
  | SetLevelRequest
  | GetPromptRequest
  | ListPromptsRequest
  | ListResourcesRequest
  | ListResourceTemplatesRequest
  | ReadResourceRequest
  | SubscribeRequest
  | UnsubscribeRequest
  | CallToolRequest
  | ListToolsRequest;

export type ClientNotification =
  | CancelledNotification
  | ProgressNotification
  | InitializedNotification
  | RootsListChangedNotification;

export type ClientResult = EmptyResult | CreateMessageResult | ListRootsResult | ElicitResult;

/* Server messages */
export type ServerRequest =
  | PingRequest
  | CreateMessageRequest
  | ListRootsRequest
  | ElicitRequest;

export type ServerNotification =
  | CancelledNotification
  | ProgressNotification
  | LoggingMessageNotification
  | ResourceUpdatedNotification
  | ResourceListChangedNotification
  | ToolListChangedNotification
  | PromptListChangedNotification;

export type ServerResult =
  | EmptyResult
  | InitializeResult
  | CompleteResult
  | GetPromptResult
  | ListPromptsResult
  | ListResourceTemplatesResult
  | ListResourcesResult
  | ReadResourceResult
  | CallToolResult
  | ListToolsResult;
```

You'll notice that inside these two sections, there are some kind of similarly named types. So inside of client messages, there are client request, client notification, and client result.

And then down inside the server section, there is server request, server notification, and server result. So let me show you a diagram that's going to help you understand what these different types inside this file and specifically the client and server sections are really telling us. Okay, here we go. So inside that type file, we can kind of divide all these different types of messages into two or three different categories.

<!-- diagram from video at 04:02 -->
```mermaid
flowchart LR
    subgraph RR["Request - Result Messages<br/>Message types where we make a request and<br/>expect to get a response back"]
        A1["Call Tool Request"] <--> B1["Call Tool Result"]
        A2["List Prompts Request"] <--> B2["List Prompts Result"]
        A3["Read Resource Request"] <--> B3["Read Resource Result"]
        A4["Initialize Request"] <--> B4["Initialize Result"]
    end
    subgraph NM["Notification Messages<br/>Message types where we are informing the client or<br/>server about some event, but don’t need a response"]
        N1["Progress Notification"]
        N2["Logging Message Notification"]
        N3["Tool List Changed Notification"]
        N4["Resource Updated Notification"]
    end
```

First, on the left-hand side of this diagram, there are request result messages. These are message types that always come in pairs. They're always going to have a name of something, something, request, and then a paired message type of something, something, result. So as an example, we have call tool request that gets paired up with a call tool result.

We have a initialized request that gets paired up with a initialized result. All these different message types, I bet you could guess what they do for us. They describe messages that we send off either to a client or a server, and then the type of message that we expect to get back in response. So if I ever send off a call tool request, I would expect to get back a call tool result.

The other type of messages that we're going to work with are notification messages. These are more like events. They tell the client or the server about something that just occurred, but they don't really need a response. So we have types like progress notification, logging message notification, tool has changed notification, and so on.

<!-- diagram from video at 05:10 -->
*(on screen at 05:10: schema.ts in the browser again, the same lines as at 03:34, with GitHub's symbol side panel open; while speaking the narrator selects with the mouse, in turn, the members of `ClientRequest`, then of `ServerRequest`, then of `ServerNotification`, then of `ClientNotification`)*

Now back inside of the type file that we were looking at a moment ago, you may have noticed that we have the headers here of server messages and client messages. These comments and the types inside of each one are meant to indicate whether or not these types of messages are meant to be sent by the client or the server. So for example, this client request type describes all of the different types of requests that are expected to be sent from the client. And likewise down here, these are all requests that are expected to be sent from the server and the same thing for server notifications.

These are all notifications issued by the server, and these are all notifications that are issued by the client. So we can kind of summarize everything in a diagram a little bit like this.

<!-- diagram from video at 05:46 -->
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
    NT["Notifications don’t require a response"]
```

Now, this doesn't show every type of message. I just mean to indicate that there are some requests that are meant to come from the MCP client, and I've got examples of those right here.

There are results that are meant to come from the server. There are results that are meant to be sent from the client, there are requests that are meant to be sent from the server, and so on. All right, so here's the critical thing that I want you to understand, the big takeaway from this video that's going to become really important as we start to talk about the streamable HTTP transport. The big critical thing to understand here is that there are a bunch of different messages that are meant to be sent from the server over to the client.

<!-- diagram from video at 06:20 -->
*(on screen at 06:20: schema.ts in the browser once more; the narrator selects everything from the comment "Server messages" through the last member of `ServerNotification` (lines 1340-1354), then clicks `ServerRequest`; no new code)*

So the server request types right here, and the server notification types. These are all messages that are going to be sent from the server over to the client. And I know right now that might seem like just completely irrelevant, just why is that important to know at all? Again, this is going to become really important as we start to look at the streamable HTTP transport.

So just keep that in mind for a little bit.

### Lesson notes

MCP (Model Context Protocol) uses JSON messages to handle communication between clients and servers. Understanding these message types is crucial for working with MCP, especially when dealing with different transport methods like the streamable HTTP transport.

### Message Format

All MCP communication happens through JSON messages. Each message type serves a specific purpose - whether it's calling a tool, listing available resources, or sending notifications about system events.

![MCP client sends a tools/call request for tool "add" with a 5 and b 3; the server returns text "8" and isError false.](images/ebaf35d65cc2.png)

Here's a typical example: when Claude needs to call a tool provided by an MCP server, the client sends a "Call Tool Request" message. The server processes this request, runs the tool, and responds with a "Call Tool Result" message containing the output.

![The MCP specification at github.com/modelcontextprotocol/modelcontextprotocol defines how clients and servers should behave.](images/3e75ce9b60eb.png)

### MCP Specification

The complete list of message types is defined in the official MCP specification repository on GitHub. This specification is separate from the various SDK repositories (like Python or TypeScript SDKs) and serves as the authoritative source for how MCP should work.

The message types are written in TypeScript for convenience - not because they're executed as TypeScript code, but because TypeScript provides a clear way to describe data structures and types.

### Message Categories

MCP messages fall into two main categories:

![Four request-result message pairs and four notification messages that need no response, all listed below.](images/7cc6ab727a5d.png)

#### Request-Result Messages

These messages always come in pairs. You send a request and expect to get a result back:

- **Call Tool Request** → **Call Tool Result**
- **List Prompts Request → List Prompts Result**
- **Read Resource Request → Read Resource Result**
- **Initialize Request → Initialize Result**

#### Notification Messages

These are one-way messages that inform about events but don't require a response:

- **Progress Notification** - Updates on long-running operations
- **Logging Message Notification** - System log messages
- **Tool List Changed Notification** - When available tools change
- **Resource Updated Notification** - When resources are modified

### Client vs Server Messages

The MCP specification organizes messages by who sends them:

**Client messages** include requests that clients send to servers (like tool calls) and notifications that clients might send.

**Server messages** include requests that servers send to clients and notifications that servers broadcast.

### Why This Matters

Understanding that servers can send messages to clients is particularly important when working with different transport methods. Some transports, like the streamable HTTP transport, have limitations on which types of messages can flow in which directions.

The key insight is that MCP is designed as a bidirectional protocol - both clients and servers can initiate communication. This becomes crucial when you need to choose the right transport method for your specific use case.
