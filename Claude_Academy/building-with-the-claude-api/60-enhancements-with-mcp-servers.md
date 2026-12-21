# Adding MCP servers to Claude Code

> Source: https://academy.claude.com/courses/building-with-the-claude-api/enhancements-with-mcp-servers · 7 min

### Video: Adding MCP servers to Claude Code

In this video, I want to show you one of the most interesting aspects of Claude Code.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: VS Code window "app", no file open; the terminal panel shows a running Claude Code session with an empty prompt box and "? for shortcuts")*

Claude Code has an MCP client embedded inside of it.

<!-- diagram from video at 00:10 -->
```mermaid
flowchart LR
    subgraph CC["Claude Code"]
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
    S1 --> O1["Outside<br/>Service"]
    S2 --> O2["Outside<br/>Service"]
```

That means that we can connect MCP servers to Claude Code and dramatically expand its functionality. To demonstrate this, we are going to connect Claude Code to the MCP server that we have been working on.

We just authored a tool called Document Path to Markdown.

<!-- diagram from video at 00:19 -->
```mermaid
flowchart LR
    subgraph CC["Claude Code"]
        C["MCP Client"]
    end
    subgraph S["Our MCP Server"]
        T["document_path_to_markdown<br/>Tool we just authored"]
    end
    C --> T
```

We can now expose this tool to Claude Code, allowing it to read the contents of PDF and Word documents. So we are dynamically expanding the capabilities of Claude Code. Let me show you how to set this up.

Back inside of my terminal, I'm going to end my running session with a Control-C. I'm then going to add in an MCP server to Claude Code by executing Claude, MCP, add. Then we're going to put in the name for our MCP server. Now the name can be anything you want it to be.

In our case, we are making a server related to documents. So I'm going to call our server Documents. And then finally, we're going to put in the command that we use to start up our server, which for us is uvrun main.py. So uvrun main.py.

<!-- diagram from video at 01:05 -->
*(on screen at 01:05: VS Code terminal, prompt `app git:(main)`, the command as typed: `claude mcp add documents uv run main.py`, that is, the page block "claude mcp add documents -- uv run main.py" below without the `--`)*

And that's it. I'm going to execute that. And I'll start Claude Code back up with Claude.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: Claude Code welcome screen in the VS Code terminal; the Explorer now also shows a new file `.mcp.json`; home path redacted)*

```text
✻ Welcome to Claude Code research preview!

  /help for help

  cwd: /Users/[user]/code/workspace/app

✔ Found 1 MCP server • /mcp
✔ Installed Vscode extension • re-open terminal to use
✔ Loaded project + user memory • /memory

※ Tip: Start with small features or bug fixes, tell Claude to propose
a plan, and verify its suggested edits

> Try "write a test for <filepath>"
? for shortcuts
```

And now we can make use of that tool that we just put together.

To really test it out, inside of our test directory, there's a fixers folder. And inside there are two demo files. So a Word doc and a PDF doc.

<!-- diagram from video at 01:20 -->
*(on screen at 01:20: VS Code Explorer, the `tests` folder expanded)*

```text
tests
  fixtures
    mcp_docs.docx
    mcp_docs.pdf
  __init__.py
  test_document.py
```

They both contain just a tiny bit of documentation around MCP itself.

So I'm now going to ask Claude to convert the contents of either one of those files into Markdown.

<!-- diagram from video at 01:35 -->
*(on screen at 01:35: the request typed into the Claude Code prompt box)*

```text
> Convert the tests/fixtures/mcp_docs.docx file to markdown
```

And my expectation is that Claude will make use of that tool that we just authored a moment ago. And if we scroll up just a little bit here, sure enough, it worked. So this actually is the contents of that file.

<!-- diagram from video at 01:42 -->
*(on screen at 01:42: Claude Code output; the tool-call header is wrapped in two columns and partly cut off by the terminal, shown as on screen, home path redacted)*

```text
● documents:document_path_t(file_path: "/Users/[user]/code/works…a
  o_markdown (MCP)          ce/app/tests/fixtures/mcp_docs.docx")

  ⎿ # Overview

    The Model Context Protocol allows applications to provide
    context for LLMs in a standardized way, separating the
    concerns of providing context from the actual LLM interaction.

    ## Key Features of this Python SDK

    … +10 lines (ctrl+r to expand)

    | **Primitive** | **Control** | **Description** | **Example
    Use** |
    | --- | --- | --- | --- |
    | Prompts | User-controlled | Interactive templates invoked by
     user choice | Slash commands, menu options |
    | Resources | Application-controlled | Contextual data managed
     by the client application | File contents, API responses |
    | Tools | Model-controlled | Functions exposed to the LLM to
    take actions | API calls, data updates |

● The document has been converted to markdown format. It contains
  an overview of the Model Context Protocol (MCP), describing its
  key features, SDK capabilities, and the three core primitives:
  Prompts, Resources, and Tools.

>
```

This ability to consume MCP servers adds an incredible amount of flexibility to Claude code and really opens the door to some really interesting development opportunities. For example, you might decide to add in a series of MCP servers related to your particular development flow.

<!-- diagram from video at 01:52 -->
*(on screen at 01:52: slide "Extending Claude with MCP", a two-column table)*

| MCP Server | Functionality |
| --- | --- |
| sentry-mcp | Automatically discover and fix bugs logged in Sentry |
| playwright-mcp | Gives Claude browser automation capabilities. Allows Claude to inspect visual components it is developing or troubleshooting |
| figma-context-mcp | Exposes Figma designs to Claude |
| mcp-atlassian | Allows Claude to access Confluence and Jira |
| firecrawl-mcp-server | Adds web scraping capabilities to Claude |
| slack-mcp | Allows Claude to post messages or reply to specific threads |

For example, if you use Sentry for production monitoring, you can add a Sentry MCP server to allow Claude to fetch details about errors that are occurring in production. If you make use of Jira, you can add in an MCP server that will allow Claude to view the contents of specific tickets.

If you're a Slack user, you can add Slack to message you whenever Claude is completed working on some particular problem. These are just a small fraction of the possible enhancements that you can add into Claude code. So it would definitely be worth your time to think about how you can enhance your particular development workflow.

### Lesson notes

Claude Code has an MCP client built right into it, which means you can connect MCP servers to dramatically expand what Claude can do. This opens up some really powerful possibilities for customizing your development workflow.

### How MCP Extends Claude

The Model Context Protocol allows Claude Code to connect to external services and tools through MCP servers. Instead of being limited to Claude's built-in capabilities, you can add custom functionality by connecting servers that provide specific tools, resources, or integrations.

![The MCP client inside Claude Code connects to two separate MCP servers, each reaching its own outside service.](images/c7d903c092a6.jpg)

Each MCP server can expose different types of functionality to Claude through three main components: Tools (for taking actions), Prompts (for templates), and Resources (for accessing data).

### Setting Up an MCP Server

Adding an MCP server to Claude Code is straightforward. You use the command line to register your server:

```bash
claude mcp add [server-name] -- [command-to-start-server]
```

The `--` marks where your server's command starts. Without it, a command like `npx -y` fails because Claude Code reads `-y` as its own option.

For example, if you have a document processing server that starts with `uv run main.py`, you'd run:

```bash
claude mcp add documents -- uv run main.py
```

Once registered, Claude Code will automatically connect to your server when it starts up.

### Example: Document Processing

A practical example is creating a tool that lets Claude read PDF and Word documents. By building an MCP server with a "document_path_to_markdown" tool, you can ask Claude to convert document contents to markdown format.

![Claude Code contains the MCP client, which calls the document_path_to_markdown tool we just authored on our MCP server.](images/5d7db0b4cc0f.jpg)

When you ask Claude to "Convert the tests/fixtures/mcp_docs.docx file to markdown", it will automatically use your custom tool to read the document and return the converted content.

![Terminal markdown output: table of user-controlled Prompts, application-controlled Resources, model-controlled Tools.](images/e24f0d96487a.jpg)

### Popular MCP Integrations

The MCP ecosystem includes servers for many common development tools and services:

![Table of six popular MCP servers and the functionality each adds to Claude, listed below.](images/2f33a85e6b87.jpg)

- **[sentry-mcp](https://mcp.sentry.dev/)** - Automatically discover and fix bugs logged in Sentry
- **[playwright-mcp](https://github.com/microsoft/playwright-mcp)** - Gives Claude browser automation capabilities for testing and troubleshooting
- **[figma-context-mcp](https://www.framelink.ai/)** - Exposes Figma designs to Claude
- **[mcp-atlassian](https://github.com/sooperset/mcp-atlassian)** - Allows Claude to access Confluence and Jira
- **[firecrawl-mcp-server](https://docs.firecrawl.dev/mcp-server)** - Adds web scraping capabilities to Claude
- **[slack-mcp](https://docs.slack.dev/ai/slack-mcp-server/)** - Allows Claude to post messages or reply to specific threads

These are project names. A package with the same name may be someone else's, so install each one only with the command on its maker's own page.

### Building Your Development Workflow

The real power comes from combining multiple MCP servers that match your specific development process. You might set up:

- A Sentry server to fetch production error details
- A Jira server to read ticket requirements
- A Slack server to notify your team when work is complete
- Custom servers for your internal tools and APIs

This creates a development environment where Claude can seamlessly work with all the tools and services you already use, making it a much more powerful coding assistant tailored to your specific workflow.
