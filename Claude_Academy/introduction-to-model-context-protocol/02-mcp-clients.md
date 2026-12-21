# MCP clients

> Source: https://academy.claude.com/courses/introduction-to-model-context-protocol/mcp-clients · 2 min

### Video: MCP clients

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    subgraph OS["Our Server"]
        C["MCP Client"]
    end
    subgraph S1["MCP Server"]
        T1["Tools"]
        P1["Prompts"]
        R1["Resources"]
    end
    subgraph S2["MCP Server"]
        T2["Tools"]
        P2["Prompts"]
        R2["Resources"]
    end
    C --> S1
    C --> S2
    S1 --> O1["Outside Service"]
    S2 --> O2["Outside Service"]
```

The purpose of the client is to provide a means of communication between your server and a MCP server. This client is going to be your access point to all the tools implemented by that server. Now MCP is transport agnostic.

<!-- diagram from video at 00:14 -->
```mermaid
flowchart LR
    H["Transport Agnostic"]
    D["Communication between the Client and Server can be done over many different protocols"]
    subgraph OS["Our Server"]
        C["MCP Client"]
    end
    C <-->|"Standard IO"| S["MCP Server for Github<br/>Running locally"]
```

This is a fancy term that just says that the client and the server can communicate over a variety of different protocols. A very common way to run a MCP server right now is on the same physical machine as the MCP client. And if these two things are running on the same machine, then they can communicate over standard input-output. And that's what we are going to be setting up later on inside this section.

There are, however, other ways we can connect the MCP client with the MCP server.

<!-- diagram from video at 00:42 -->
```mermaid
flowchart LR
    H["MCP Client"]
    D["Communication between the Client and Server can be done over many different protocols"]
    subgraph OS["Our Server"]
        C["MCP Client"]
    end
    C <-->|"HTTP"| S["MCP Server for Github"]
```

So they can also connect over HTTP or WebSockets or any of a number of other varieties or techniques.

<!-- diagram from video at 00:45 -->
```mermaid
flowchart LR
    H["MCP Client"]
    D["Communication between the Client and Server can be done over many different protocols"]
    subgraph OS["Our Server"]
        C["MCP Client"]
    end
    C <-->|"Websockets"| S["MCP Server for Github"]
```

Once a connection has been formed between the client and the server, they communicate by exchanging messages.

<!-- diagram from video at 00:50 -->
```mermaid
flowchart LR
    H["MCP Communication"]
    D["The MCP specification defines different types of messages that can be exchanged"]
    subgraph OS["Our Server"]
        C["MCP Client"]
    end
    C -->|"Give me a list of tools you provide<br/>ListToolsRequest"| S["MCP Server for Github"]
    S -->|"ListToolsResult<br/>Here are the tools I can run"| C
```

The exact messages that are allowed are all defined inside of the MCP spec.

Some of the message types that you and I are going to be focusing are the list tools request and the list tools result. As you guessed, list tools request is sent from the client to the server and it asks the server to list out all the different tools that it provides. The server would then respond with a list tools result message, which contains a list of all the different tools that it can provide. Two other common message types that you and I are going to see are the call tool request and call tool result.

<!-- diagram from video at 01:22 -->
```mermaid
flowchart LR
    H["MCP Communication"]
    D["The MCP specification defines different types of messages that can be exchanged"]
    subgraph OS["Our Server"]
        C["MCP Client"]
    end
    C -->|"Please run a particular tool with these arguments<br/>CallToolRequest"| S["MCP Server for Github"]
    S -->|"CallToolResult<br/>Here’s the result of the tool run"| C
```

The first will ask the server to run a tool with some particular arguments. And the second will contain the result of the tool run. Now, at this point in time, we've got this idea of a server and a client, but I suspect it's probably not really clear how all this stuff really works together. So here's what we're going to do in the remainder of this video.

We are going to walk through a example call between a lot of different things.

<!-- diagram from video at 01:50 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant G as Github
    participant C as Claude
```

So this will be kind of a involved process, but we're going to imagine the communication that goes on between a user, our server that we're putting together, a MCP client, the MCP server, GitHub as some provider that we're trying to access some data from, and Claude. So let's get to it again, step-by-step first thing we would expect to happen is a user to submit some kind of query or question to our server.

<!-- diagram from video at 02:07 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant G as Github
    participant C as Claude
    U->>OS: What repositories do I have?
```

Like what repositories do I have at this point?

It would be up to our server to make a request off to Claude. But in that request, we want to list out all the different tools that Claude has access to. So before our server can make the request off to Claude, it's first going to go through a little side detour through the MCP client and the server. So here's what happens.

The server is going to realize that it needs to see a list of tools to send off to Claude along with the user's query.

<!-- diagram from video at 02:31 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant G as Github
    participant C as Claude
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
```

So it's going to ask the MCP client to get a list of tools. The MCP client, in turn, is going to send a list tools request off to the server, and the server will respond with a list tools result.

<!-- diagram from video at 02:43 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
```

<!-- diagram from video at 02:47 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
```

Now that our MCP client has a list of the tools, it will give that list of tools back to the server.

<!-- diagram from video at 02:53 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OS: Here are the tools
```

And now our server has everything it needs to make an initial request off to Claude. It has both the original message from the user and a list of tools to include. So our server can make a request off to Claude with that query and the set of tools.

<!-- diagram from video at 03:03 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OS: Here are the tools
    OS->>C: Query + Tools
```

Claude is going to take a look at the tools and realize, you know what, in order to answer the user's original question right here, I really want to call a tool.

So Claude would respond with some tool use message part.

<!-- diagram from video at 03:18 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OS: Here are the tools
    OS->>C: Query + Tools
    C->>OS: ToolUse
```

At this point, our server is going to realize that Claude wants to run a tool. But our server is no longer really in charge of executing any tools. Instead, our tools are going to be executed by the MCP server.

So in order to run the tool that Claude is asking for, our server is going to ask the MCP client to run a tool with some particular arguments that were provided by Claude.

<!-- diagram from video at 03:37 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OS: Here are the tools
    OS->>C: Query + Tools
    C->>OS: ToolUse
    OS->>MC: Please run this tool with these args
```

The MCP client, however, doesn't actually run the tool. It's going to send a call tool request off to the MCP server. The MCP server will receive that request and make a follow-up request off to GitHub.

<!-- diagram from video at 03:45 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OS: Here are the tools
    OS->>C: Query + Tools
    C->>OS: ToolUse
    OS->>MC: Please run this tool with these args
    MC->>MS: CallToolRequest
    MS->>G: Request to Github
```

So this is where we would actually be getting a list of repositories that belong to this particular user. GitHub would respond with that list of repositories.

<!-- diagram from video at 04:00 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OS: Here are the tools
    OS->>C: Query + Tools
    C->>OS: ToolUse
    OS->>MC: Please run this tool with these args
    MC->>MS: CallToolRequest
    MS->>G: Request to Github
    G->>MS: Response
    MS->>MC: CallToolResult
    MC->>OS: Here’s the result of running the tool
```

Then the MCP server would wrap up that data inside of a call tool result and send that back to the MCP client. Then the MCP client, in turn, would hand the result off to our server.

Now our server has the list of repositories, and it can make a follow-up request to Claude with the tool result parked inside of a user message.

<!-- diagram from video at 04:19 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OS: Here are the tools
    OS->>C: Query + Tools
    C->>OS: ToolUse
    OS->>MC: Please run this tool with these args
    MC->>MS: CallToolRequest
    MS->>G: Request to Github
    G->>MS: Response
    MS->>MC: CallToolResult
    MC->>OS: Here’s the result of running the tool
    OS->>C: toolResult
```

So this tool result would include the list of repositories that Claude was asking for. And now Claude has all the information it needs to formulate a final response. So it'll write out some text of something like, your repositories are, and then send that back to our server.

And our server would send it on back to our user.

<!-- diagram from video at 04:30 -->
```mermaid
sequenceDiagram
    participant U as User
    participant OS as Our Server
    participant MC as MCP Client
    participant MS as MCP Server
    participant C as Claude
    participant G as Github
    U->>OS: What repositories do I have?
    OS->>MC: I need a list of tools to send to Claude
    MC->>MS: ListToolsRequest
    MS->>MC: ListToolsResult
    MC->>OS: Here are the tools
    OS->>C: Query + Tools
    C->>OS: ToolUse
    OS->>MC: Please run this tool with these args
    MC->>MS: CallToolRequest
    MS->>G: Request to Github
    G->>MS: Response
    MS->>MC: CallToolResult
    MC->>OS: Here’s the result of running the tool
    OS->>C: toolResult
    C->>OS: Your repositories are...
    OS->>U: Your repositories are...
```

All right, so this flow, yes, it is rather complicated. The reason I want to show you this is that we are going to see all these different pieces as you and I start to implement our own custom MCP client and MCP server a little bit later on.

The MCP client serves as the communication bridge between your server and MCP servers. It's your access point to all the tools that an MCP server provides, handling the message exchange and protocol details so your application doesn't have to.

### Transport Agnostic Communication

One of MCP's key strengths is being transport agnostic - a fancy way of saying the client and server can communicate over different protocols depending on your setup.

![Our server holds the MCP client, talking both ways over standard input/output with a GitHub MCP server running locally.](images/b393bf3821c3.png)

The most common setup runs both the MCP client and server on the same machine, communicating through standard input/output. But you can also connect them over:

- HTTP
- WebSockets
- Various other network protocols

![Our server contains the MCP client, which talks both ways with an MCP server for GitHub over WebSockets.](images/3a63d189484f.png)

### MCP Message Types

Once connected, the client and server exchange specific message types defined in the MCP specification. The main ones you'll work with are:

![The MCP client in our server sends ListToolsRequest to a GitHub MCP server, which replies with ListToolsResult.](images/4dbfe7029779.png)

**ListToolsRequest/ListToolsResult:** The client asks the server "what tools do you provide?" and gets back a list of available tools.

![Our server holds the MCP client, which sends a CallToolRequest to an MCP server for GitHub and gets back a CallToolResult.](images/b94c5c441b19.png)

**CallToolRequest/CallToolResult:** The client asks the server to run a specific tool with given arguments, then receives the results.

### How It All Works Together

Here's a complete example showing how a user query flows through the entire system - from your server, through the MCP client, to external services like GitHub, and back to Claude.

Let's say a user asks "What repositories do I have?" Here's the step-by-step flow:

1. **User Query:** The user submits their question to your server
2. **Tool Discovery:** Your server needs to know what tools are available to send to Claude
3. **List Tools Exchange:** Your server asks the MCP client for available tools
4. **MCP Communication:** The MCP client sends a `ListToolsRequest` to the MCP server and receives a `ListToolsResult`
5. **Claude Request:** Your server sends the user's query plus the available tools to Claude
6. **Tool Use Decision:** Claude decides it needs to call a tool to answer the question
7. **Tool Execution Request:** Your server asks the MCP client to run the tool Claude specified
8. **External API Call:** The MCP client sends a `CallToolRequest` to the MCP server, which makes the actual GitHub API call
9. **Results Flow Back:** GitHub responds with repository data, which flows back through the MCP server as a `CallToolResult`
10. **Tool Result to Claude:** Your server sends the tool results back to Claude
11. **Final Response:** Claude formulates a final answer using the repository data
12. **User Gets Answer:** Your server delivers Claude's response back to the user

![Sequence diagram of the whole flow between the user, our server, MCP client, MCP server, Claude and GitHub, described above.](images/92b5f03a879d.png)

Yes, this flow involves many steps, but each component has a clear responsibility. The MCP client abstracts away the complexity of server communication, letting you focus on your application logic while still getting access to powerful external tools and data sources.

Understanding this flow is crucial because you'll see all these pieces when building your own MCP clients and servers in the upcoming sections.
