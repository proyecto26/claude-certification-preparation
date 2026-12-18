# Adding MCP servers to Claude Code

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/enhancements-with-mcp-servers · 5 min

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

Claude Code has an MCP client built right into it, which means you can connect MCP servers to dramatically expand its functionality. This opens up some really powerful possibilities for customizing your development workflow.

### How MCP Integration Works

The Model Context Protocol allows Claude Code to connect to external services through MCP servers. Each server can provide tools, prompts, and resources that extend what Claude can do.

![Claude Code's MCP client connects to two MCP servers with tools, prompts and resources, each calling an outside service.](images/f6811880b277.png)

In this example, we'll connect Claude Code to a custom MCP server that provides a document conversion tool. This will let Claude read and convert PDF and Word documents to markdown format.

![The MCP client inside Claude Code connects to our MCP server, which holds the document_path_to_markdown tool.](images/0a249b24a136.png)

### Adding an MCP Server to Claude Code

Setting up an MCP server is straightforward. First, stop any running Claude Code session, then use the MCP add command:

```bash
claude mcp add documents -- uv run main.py
```

This command takes two arguments:

- The server name (can be anything you want - "documents" in this case)
- The command to start your MCP server

The `--` marks where your server's command starts. Without it, a command like `npx -y` fails because Claude Code reads `-y` as its own option.

After adding the server, restart Claude Code and it will automatically connect to your MCP server.

### Testing the Integration

Once connected, Claude can use the tools provided by your MCP server. In our example, we can ask Claude to convert document files to markdown format, and it will automatically use the document conversion tool we created.

![Claude Code runs the MCP tool document_path_to_markdown on mcp_docs.docx, returning markdown with a primitives table.](images/84fd59d8fe1f.png)

The tool successfully converts the document content, showing how MCP servers can add entirely new capabilities to Claude Code.

### Popular MCP Servers for Development

There are many existing MCP servers that can enhance your development workflow:

![Extending Claude with MCP: a table of six MCP servers and what each one lets Claude do, listed below.](images/e1fbfe9fdc01.png)

- **[sentry-mcp](https://mcp.sentry.dev/)** - Automatically discover and fix bugs logged in Sentry
- **[playwright-mcp](https://github.com/microsoft/playwright-mcp)** - Gives Claude browser automation capabilities for testing and troubleshooting
- **[figma-context-mcp](https://www.framelink.ai/)** - Exposes Figma designs to Claude
- **[mcp-atlassian](https://github.com/sooperset/mcp-atlassian)** - Allows Claude to access Confluence and Jira
- **[firecrawl-mcp-server](https://docs.firecrawl.dev/mcp-server)** - Adds web scraping capabilities to Claude
- **[slack-mcp](https://docs.slack.dev/ai/slack-mcp-server/)** - Allows Claude to post messages or reply to specific threads

These are project names. A package with the same name may be someone else's, so install each one only with the command on its maker's own page.

### Building Your Custom Workflow

The real power comes from combining multiple MCP servers that match your specific development needs. For example, you might set up:

- A Sentry server to fetch production error details
- A Jira server to read ticket requirements
- A Slack server to notify your team when work is complete
- Custom servers for your specific tools and processes

This flexibility makes Claude Code incredibly adaptable to different development environments and workflows. Take some time to think about which external services and tools you use regularly - there's likely an MCP server that can integrate them with Claude Code.
