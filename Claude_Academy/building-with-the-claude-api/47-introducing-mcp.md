# Introducing MCP

> Source: https://academy.claude.com/courses/building-with-the-claude-api/introducing-mcp · 2 min

### Video: Introducing MCP

MCP is a communication layer designed to provide Claude with context and tools without requiring you, the developer, to write a bunch of tedious code.

<!-- visual at 00:00 skipped: title card "Model Context Protocol (MCP)" -->

When you first get started with MCP, you will see diagrams that look like this very often.

<!-- diagram from video at 00:13 -->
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

It shows two major elements of MCP, namely the client and the server. The server often contains a number of internal components, named tools, resources, and prompts. Now there's a lot of terminology here, so to help you understand all of this, we're going to imagine that we are building a small app and see how MCP fits into it.

Our sample app is going to be another chat interface.

<!-- diagram from video at 00:38 -->
```mermaid
flowchart LR
    subgraph SA["Sample App"]
        B1["Chat interface, using a LLM with tools that can access a user’s Github account"]
        B2["Claude will need a set of tools to access the user’s data"]
    end
    subgraph M[" "]
        Y["You<br/>What open pull requests are there across all my repositories?"]
        AI["AI<br/>..."]
        SEND["Send"]
    end
```

It's going to allow a user to chat with Claude about their GitHub data. So if a user asks a question like, what open pull requests do I have across all my different repositories, the expectation is that Claude is probably going to make use of a tool to reach out to GitHub, access the user's account, and see what open pull requests they have, maybe open repositories or whatever else.

<!-- diagram from video at 00:52 -->
```mermaid
flowchart LR
    subgraph APP[" "]
        Y["You<br/>What open pull requests are there across all my repositories?"]
        AI["AI<br/>..."]
        SEND["Send"]
    end
    subgraph OS["Our Server"]
        subgraph T1["tool<br/>get_repos()"]
            S1["schema"]
            F1["fn"]
        end
        subgraph T2["tool<br/>get_pull_requests()"]
            S2["schema"]
            F2["fn"]
        end
    end
    APP --- T1
    APP --- T2
    F1 --> G["Github API"]
    F2 --> G
```

The point here is that we would implement this probably by using a set of tools. Now, one thing I want to mention really quickly is that GitHub has a tremendous amount of functionality.

<!-- diagram from video at 01:10 -->
```mermaid
flowchart LR
    subgraph TF["Tool Functions"]
        B1["To handle all of Github’s functionality, we’d have to create an incredible number of tool schemas and functions"]
        B2["This is all code that we (developers) have to write, test, and maintain"]
    end
    subgraph OS["Our Server"]
        subgraph A1["tool<br/>get_repos()"]
            A1S["schema"]
            A1F["fn"]
        end
        subgraph A2["tool<br/>list_repos()"]
            A2S["schema"]
            A2F["fn"]
        end
        subgraph A3["tool<br/>create_repos()"]
            A3S["schema"]
            A3F["fn"]
        end
        subgraph A4["tool<br/>search_issues()"]
            A4S["schema"]
            A4F["fn"]
        end
        subgraph A5["tool<br/>update_issue()"]
            A5S["schema"]
            A5F["fn"]
        end
        subgraph A6["tool<br/>create_issue()"]
            A6S["schema"]
            A6F["fn"]
        end
        subgraph A7["tool<br/>get_issue()"]
            A7S["schema"]
            A7F["fn"]
        end
        subgraph A8["tool<br/>create_file()"]
            A8S["schema"]
            A8F["fn"]
        end
    end
```

There are repositories, pull requests, issues, projects, and tons of other things. So to have a complete GitHub chatbot, we would really have to author a tremendous number of tools. If we wanted to build that sample app, we would be on the hook for authoring all these schemas and all these functions. And this is all code that you and I, as developers, would have to write, test, and maintain.

That's a lot of effort, a lot of burden being placed on us. This challenge of making developers maintain a big set of integrations is one of the primary difficulties that Model Context aims to solve. MCP shifts the burden of defining and running tools from your server to something else called an MCP server.

<!-- diagram from video at 01:49 -->
```mermaid
flowchart LR
    H["Model Context Protocol"]
    D["Shifts the burden of tool definitions and execution onto MCP Servers."]
    subgraph OS["Our Server"]
        subgraph T["tool<br/>get_repos()"]
            S["schema"]
            F["fn"]
        end
    end
    OS <--> MS["MCP Server"]
    OS <--> CL["Claude"]
```

So no longer would you and I have to author this tool right here.

Instead, it would be authored and executed somewhere else inside of this MCP server.

<!-- diagram from video at 02:03 -->
```mermaid
flowchart LR
    H["Model Context Protocol"]
    D["Shifts the burden of tool definitions and execution onto MCP Servers."]
    OS["Our Server"]
    subgraph MS["MCP Server"]
        subgraph T["tool<br/>get_repos()"]
            S["schema"]
            F["fn"]
        end
    end
    OS <--> MS
    OS <--> CL["Claude"]
```

These MCP servers can really be thought of as like an interface to some outside service.

<!-- diagram from video at 02:06 -->
```mermaid
flowchart LR
    H["MCP Servers"]
    D["MCP Servers provide access to data or functionality implemented by some outside service."]
    OS["Our Server"]
    subgraph MS["MCP Server for Github"]
        subgraph T["tool<br/>get_repos()"]
            S["schema"]
            F["fn"]
        end
    end
    OS <--> MS
    T --> G["Github"]
    OS <--> CL["Claude"]
```

So I might have a GitHub MCP server that provides access to data and functionality provided by specifically GitHub. We're essentially wrapping up a ton of functionality around GitHub and placing it into this MCP server in the form of a set of tools.

So at this point, we have a very basic understanding of what a MCP server is. It gives us access to a set of tools that exposes functionality related to some outside service. And the benefit here is that you and I do not have to author all these different tool schemas and functions and so on. Now that we have this basic understanding, I want to address some very common questions that a lot of people have when they first learn about MCP servers.

<!-- diagram from video at 02:49 -->
*(on screen at 02:49)*

| Common Questions | |
|---|---|
| Who authors the MCP Server? | Anyone! Often the service provider itself will make their own MCP implementation. You can make a MCP server to wrap up access to some service. |
| How is using an MCP Server different from just calling a service’s API directly? | MCP Servers provide tool schemas + functions. If you want to directly call an API directly, you’ll be authoring those on your own. |
| Sounds like MCP Servers and tool use are the same thing. | MCP Servers provide tool schemas + functions already defined for you. |

So three common questions that seem to always come up. The first common question is who authors these MCP servers? And the answer is anyone. Anyone can make an MCP server implementation.

But very often, you will find that service providers make their own official implementation. So for example, AWS might decide to release their own official MCP server implementation. And inside of it, it might have a wide variety of different tools available for you to use. The second common question is how is using a MCP server different than just calling a services API directly?

<!-- diagram from video at 03:26 -->
```mermaid
flowchart LR
    H["MCP Servers"]
    D["MCP Servers provide access to data or functionality implemented by some outside service."]
    OS["Our Server"]
    subgraph MS["MCP Server for Github"]
        subgraph T["tool<br/>get_repos()"]
            S["schema"]
            F["fn"]
        end
    end
    OS <--> MS
    T --> G["Github"]
    OS <--> CL["Claude"]
```

Well, as we just saw, if we wanted to call a API directly, such as GitHub, then we would have to author this tool ourselves.

<!-- diagram from video at 03:32 -->
```mermaid
flowchart LR
    H["MCP Servers"]
    D["MCP Servers provide access to data or functionality implemented by some outside service."]
    subgraph OS["Our Server"]
        subgraph T["tool<br/>get_repos()"]
            S["schema"]
            F["fn"]
        end
    end
    OS <--> MS["MCP Server for Github"]
    MS --> G["Github"]
    OS <--> CL["Claude"]
```

And now we can call GitHub directly.

<!-- diagram from video at 03:36 -->
```mermaid
flowchart LR
    H["MCP Servers"]
    D["MCP Servers provide access to data or functionality implemented by some outside service."]
    subgraph OS["Our Server"]
        subgraph T["tool<br/>get_repos()"]
            S["schema"]
            F["fn"]
        end
    end
    T --> G["Github"]
    OS <--> CL["Claude"]
```

So what did we gain here? Well, all that really changed was we are now having to author the schema ourselves and the function implementation ourselves.

So simply by adding in the MCP server, we are saving ourselves a little bit of time. The final common question is more of a common criticism that you're going to see people have around MCP.

<!-- diagram from video at 03:46 -->
*(on screen at 03:46)*

| Common Questions | |
|---|---|
| Who authors the MCP Server? | Anyone! Often the service provider itself will make their own MCP implementation. You can make a MCP server to wrap up access to some service. |
| How is using an MCP Server different from just calling a service’s API directly? | MCP Servers provide tool schemas + functions. If you want to directly call an API directly, you’ll be authoring those on your own. |
| Sounds like MCP Servers and tool use are the same thing. | MCP Servers provide tool schemas + functions already defined for you. |

And this criticism is most often coming from people who don't quite understand what MCP is all about. So very often, you will see people saying MCP and tool use are the same thing.

Well, as I have just laid out to you, MCP servers and tool use, they are complementary. They are different things, but they are complementary. The idea behind MCP is that you do not have to author the tool function and the tool schema. That is something that is done for you by someone else and is being wrapped up inside of this MCP server.

So at some level, yeah, they're kind of similar because we are talking about tool use in both cases, but MCP servers are really talking about who is doing the actual work. So if you ever see this criticism, again, it's usually because people don't quite understand what MCP is all about.

### Lesson notes

Model Context Protocol (MCP) is a communication layer that provides Claude with context and tools without requiring you to write a bunch of tedious integration code. Think of it as a way to shift the burden of tool definitions and execution away from your server to specialized MCP servers.

![MCP architecture: our server holds the MCP client, which connects to two MCP servers, each reaching its own outside service.](images/67a3dc4f3b47.jpg)

When you first encounter MCP, you'll see diagrams showing the basic architecture: an MCP Client (your server) connecting to MCP Servers that contain tools, prompts, and resources. Each MCP server acts as an interface to some outside service.

### Understanding MCP Through a Real Example

Let's say you're building a chat interface where users can ask Claude about their GitHub data. A user might ask "What open pull requests are there across all my repositories?" To answer this, Claude needs tools to access GitHub's API.

![Our server holds two tools, get_repos and get_pull_requests, each with a schema and a function that calls the GitHub API.](images/ec4cb615cb14.jpg)

Without MCP, you'd need to create all the GitHub integration tools yourself. This means writing schemas and functions for every piece of GitHub functionality you want to support.

### The Tool Function Problem

GitHub has massive functionality - repositories, pull requests, issues, projects, and much more. To build a complete GitHub chatbot, you'd need to author an incredible number of tools:

![Our server holding eight GitHub tools, such as get_repos, search_issues and create_file, each with a schema and a function.](images/fb120ae3e674.jpg)

Each tool requires both a schema definition and a function implementation. This represents a lot of code that you have to write, test, and maintain as a developer.

### How MCP Solves This

MCP shifts the burden of tool definitions and execution from your server to MCP servers. Instead of you writing all those GitHub tools, they're authored and executed inside a dedicated MCP server.

![Our server holds a get_repos tool made of "schema" and "fn" blocks, with two-way arrows to an empty MCP server and Claude.](images/4575f8cefd76.jpg)

The MCP server acts as a wrapper around GitHub's functionality, providing pre-built tools that you can use without having to implement them yourself.

![Our server connects both ways to Claude and an MCP server whose get_repos tool has a schema and a function calling GitHub.](images/ed302c0ffd32.jpg)

MCP servers provide access to data or functionality implemented by outside services. They package up complex integrations into reusable components that any application can connect to.

### Common Questions About MCP

![Three common questions about MCP servers, on authoring, how they differ from calling an API, and tool use, answered below.](images/8f732f327ed4.jpg)

#### Who Authors MCP Servers?

Anyone can create an MCP server implementation. Often, service providers themselves will make their own official MCP implementations. For example, AWS might release an official MCP server with tools for their various services.

#### How is MCP Different from Direct API Calls?

MCP servers provide tool schemas and functions already defined for you. If you call an API directly, you're responsible for authoring those tool definitions yourself. MCP saves you that implementation work.

#### Isn't MCP Just Tool Use?

This is a common misconception. MCP servers and tool use are complementary but different concepts. MCP is about who does the work of creating and maintaining the tools. With MCP, someone else has already written the tool functions and schemas for you - they're packaged inside the MCP server.

The key insight is that MCP servers provide tool schemas and functions already defined for you, eliminating the need to build and maintain complex integrations yourself.
