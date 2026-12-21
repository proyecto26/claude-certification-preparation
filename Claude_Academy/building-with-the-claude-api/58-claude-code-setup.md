# Claude Code setup

> Source: https://academy.claude.com/courses/building-with-the-claude-api/claude-code-setup · 1 min

### Video: Claude Code setup

Let's take a look at Claude Code. We'll do some setup, learn how it works, and see some advanced use cases. Claude Code is a terminal-based coding assistant.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Claude Code", a bullet list next to a mock-up of the Claude Code terminal window)*

- Terminal-based coding assistant
- Capabilities:
  - Search/Read/Edit files
  - Terminal access (can run commands)
  - Web access (search docs, code, etc)
  - MCP Server support (add additional tools)
- Works with MacOS, Windows WSL, and Linux

```text
✻ Welcome to the Claude Code research preview!

• Hi! What can I help you with today?

> Try “fix lint errors”
! for bash mode • / for commands • tab to undo          \⏎ for newline
```

This is a program running in your terminal that can help with a wide variety of code-related tasks. To help you with coding projects, Claude Code has access to many different tools. So it has many basic tools like the ability to search, read, and edit files. But it also has many advanced tools, like web fetching and terminal access. Finally, Claude Code can act as an MCP client. And you know what that means. It means it can consume tools that are provided by MCP servers. So we can easily expand the capabilities of Claude Code by adding in some additional MCP servers. Let's now go through a little bit of setup and install Claude Code on your machine. Setup is easy.

<!-- diagram from video at 00:47 -->
```mermaid
flowchart TB
    T["Claude Code Setup<br/>Full setup guide available at<br/>docs.anthropic.com"]
    S1["Install NodeJS<br/>nodejs.org/en/download<br/>Run ‘npm help’ to see if you already have Node installed"]
    S2["Install Claude Code from your terminal<br/>npm install -g @anthropic-ai/claude-code"]
    S3["Start Claude Code and Login<br/>claude"]
    S1 --> S2 --> S3
```

We're going to first install a copy of Node.js. You might already have Node installed on your machine. And to figure out whether or not you do, open up your terminal and execute the command npm help. If you see a result come back, that means you probably already have Node installed. Once you have Node installed, you'll do a npm install command that will install Claude Code itself. Once installation is complete, run the command Claude at your terminal. This will prompt you to log in. This will prompt you to log into your Anthropic account. Now a full setup guide can be found at the official Anthropic documentation at docsanthropic.com.

Now I'm going to let you go through this setup process on your own. Again, just these three steps right here. As soon as you are done, we're going to walk through a little project together and see what Claude Code can really do for us.

### Lesson notes

Claude Code is a terminal-based coding assistant that runs directly in your command line. Think of it as having Claude available right in your terminal to help with any coding task you're working on.

![Claude Code terminal welcoming you to the research preview, asking how it can help, and prompting Try "fix lint errors".](images/c84a726b5533.jpg)

### What Claude Code Can Do

Claude Code comes with a comprehensive set of tools to help with your development workflow:

- **File operations** - Search, read, and edit files in your project
- **Terminal access** - Run commands directly from the conversation
- **Web access** - Search documentation, fetch code examples, and more
- **MCP Server support** - Add additional tools by connecting MCP servers

The MCP integration is particularly powerful because it means you can extend Claude Code's capabilities by adding specialized tools for databases, APIs, or any other services you work with.

Claude Code works across macOS, Windows (natively or inside WSL), and Linux, so you can use it regardless of your development environment.

### Installation

![Timeline of the three Claude Code setup steps.](images/640fa9f720b8.jpg)

Getting Claude Code set up takes just two steps:

1. **Install Claude Code** by following Step 1 of the [Claude Code quickstart](https://code.claude.com/docs/en/quickstart#step-1-install-claude-code)
2. **Start and login** by running `claude` in your terminal

When you run the `claude` command for the first time, it will prompt you to log in to your Anthropic account. The full setup guide is available at docs.anthropic.com if you need more detailed instructions.

Once you're set up, you'll have Claude available directly in your terminal, ready to help with any coding project or task you're working on.

You can also use Claude Code without a terminal. The [Claude desktop app](https://claude.ai/claude-code/desktop-download?utm_source=claude_code&utm_medium=academy) includes it in its Code tab, on a Pro, Max, Ultra, Team, or Enterprise plan. Later lessons in this course use the `claude` command, so install it in your terminal to follow along.
