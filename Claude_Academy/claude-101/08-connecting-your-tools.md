# Connecting your tools

> Source: https://academy.claude.com/courses/claude-101/connecting-your-tools · 15 min

**By the end, you'll be able to:**

- Explain what connectors are and why they matter for your work with Claude
- Navigate the connectors directory and set up your first connection
- Use connected tools effectively in your conversations with Claude

### What are connectors?

Most of what you work on lives outside the conversation: the spreadsheet with this quarter's numbers, the email thread where a decision was made, the project tracker with your team's deadlines. Connectors let Claude reach the tools that hold that work, so you can ask about the real file or thread instead of pasting in a copy. Once a tool is connected, Claude can search it, read from it, and, where the connector allows, take actions in it on your behalf. Connecting a tool usually takes a sign-in and a permissions check. You can disconnect a tool at any time.

### Key takeaways

- **Connectors transform Claude from an assistant into an informed collaborator** by giving Claude access to the same tools, data, and context that you use every day. Instead of starting every conversation from scratch, Claude can work directly with your actual information.
- **Connectors allow Claude to read information and perform actions on your behalf.** Depending on the connector and permissions you grant, Claude can search your files, retrieve documents, analyze data, create new content, update records, and execute tasks across your connected applications—all from within your conversation.
- **The Model Context Protocol (MCP) powers connectors.** Think of MCP like USB-C for AI—a universal standard that allows Claude to connect to many different applications through a single, consistent interface. This open standard means developers can build connectors for any tool, and those connectors work seamlessly with Claude.
- **There are two types of connectors: web connectors and desktop extensions.** Web connectors link Claude to cloud services like Google Drive, Notion, Slack, and Asana. Desktop extensions run locally on your computer through the Claude Desktop app, giving Claude access to local files and native applications.

### Finding and connecting tools

Exercise: the learner toggles three connector sources on and off, each adding a sentence to a request asking for outside information, to show that connections only give the request somewhere to point, not a reason for Claude to search unprompted.

Try it

#### Connect a source, ask for more

Below is a request Claude can already handle—everything it needs is in the words you typed. Nothing else is connected yet. **Turn on a source and watch the request grow:** each connection lets you ask for something that lives outside your message.

Your request to Claude

Draft a short status update on the budget project for my manager.

One sentence—that's a complete request. Claude drafts it from your words alone.

Turn a source on or off

Cloud storage

not connected

Email

not connected

Team chat

not connected

Same request underneath the whole time. What changes is what you’re able to ask it to draw on.

What each connection lets you ask for

Right now: only what’s in your message. Turn a source on to add to it.

Turn everything off

*(interactive: all states captured from the page)*

#### Cloud storage turned on

Your request to Claude

Draft a short status update on the budget project for my manager. Pull this quarter's actual numbers from the budget spreadsheet.

Two sentences now. The second one asks for something you couldn't have gotten from your typing alone.

Turn a source on or off

Cloud storage

connected

Email

not connected

Team chat

not connected

What each connection lets you ask for

- **Cloud storage:** The numbers live in a file, not in your message. With Cloud storage connected, you can point Claude at that file.

**Claude didn’t go looking on its own.** You wrote every clause; each connection only added somewhere the request could point. Turn a source off and that part of the request has nowhere to go—so it comes back out.

#### Email turned on

Your request to Claude

Draft a short status update on the budget project for my manager. Note the two questions finance raised over email last week, and how we're answering them.

Two sentences now. The second one asks for something you couldn't have gotten from your typing alone.

Turn a source on or off

Cloud storage

not connected

Email

connected

Team chat

not connected

What each connection lets you ask for

- **Email:** That thread is in your inbox. Connect Email and the request can reach it.

**Claude didn’t go looking on its own.** You wrote every clause; each connection only added somewhere the request could point. Turn a source off and that part of the request has nowhere to go—so it comes back out.

#### Team chat turned on

Your request to Claude

Draft a short status update on the budget project for my manager. Match the tone the team has been using in the project channel this week.

Two sentences now. The second one asks for something you couldn't have gotten from your typing alone.

Turn a source on or off

Cloud storage

not connected

Email

not connected

Team chat

connected

What each connection lets you ask for

- **Team chat:** Tone comes from a conversation you didn't paste in. With Team chat connected, you can ask Claude to read it.

**Claude didn’t go looking on its own.** You wrote every clause; each connection only added somewhere the request could point. Turn a source off and that part of the request has nowhere to go—so it comes back out.

#### Cloud storage and Email turned on

Your request to Claude

Draft a short status update on the budget project for my manager. Pull this quarter's actual numbers from the budget spreadsheet. Note the two questions finance raised over email last week, and how we're answering them.

Three sentences. Same request underneath—you're just able to ask for more of it.

Turn a source on or off

Cloud storage

connected

Email

connected

Team chat

not connected

What each connection lets you ask for

- **Cloud storage:** The numbers live in a file, not in your message. With Cloud storage connected, you can point Claude at that file.
- **Email:** That thread is in your inbox. Connect Email and the request can reach it.

**Claude didn’t go looking on its own.** You wrote every clause; each connection only added somewhere the request could point. Turn a source off and that part of the request has nowhere to go—so it comes back out.

#### Cloud storage and Team chat turned on

Your request to Claude

Draft a short status update on the budget project for my manager. Pull this quarter's actual numbers from the budget spreadsheet. Match the tone the team has been using in the project channel this week.

Three sentences. Same request underneath—you're just able to ask for more of it.

Turn a source on or off

Cloud storage

connected

Email

not connected

Team chat

connected

What each connection lets you ask for

- **Cloud storage:** The numbers live in a file, not in your message. With Cloud storage connected, you can point Claude at that file.
- **Team chat:** Tone comes from a conversation you didn't paste in. With Team chat connected, you can ask Claude to read it.

**Claude didn’t go looking on its own.** You wrote every clause; each connection only added somewhere the request could point. Turn a source off and that part of the request has nowhere to go—so it comes back out.

#### Email and Team chat turned on

Your request to Claude

Draft a short status update on the budget project for my manager. Note the two questions finance raised over email last week, and how we're answering them. Match the tone the team has been using in the project channel this week.

Three sentences. Same request underneath—you're just able to ask for more of it.

Turn a source on or off

Cloud storage

not connected

Email

connected

Team chat

connected

What each connection lets you ask for

- **Email:** That thread is in your inbox. Connect Email and the request can reach it.
- **Team chat:** Tone comes from a conversation you didn't paste in. With Team chat connected, you can ask Claude to read it.

**Claude didn’t go looking on its own.** You wrote every clause; each connection only added somewhere the request could point. Turn a source off and that part of the request has nowhere to go—so it comes back out.

#### All three sources turned on

Your request to Claude

Draft a short status update on the budget project for my manager. Pull this quarter's actual numbers from the budget spreadsheet. Note the two questions finance raised over email last week, and how we're answering them. Match the tone the team has been using in the project channel this week.

Four sentences, all yours to send. Everything past the first is reach the connections gave you.

Turn a source on or off

Cloud storage

connected

Email

connected

Team chat

connected

What each connection lets you ask for

- **Cloud storage:** The numbers live in a file, not in your message. With Cloud storage connected, you can point Claude at that file.
- **Email:** That thread is in your inbox. Connect Email and the request can reach it.
- **Team chat:** Tone comes from a conversation you didn't paste in. With Team chat connected, you can ask Claude to read it.

**Claude didn’t go looking on its own.** You wrote every clause; each connection only added somewhere the request could point. Turn a source off and that part of the request has nowhere to go—so it comes back out.

Anthropic maintains a [directory of connectors](https://claude.ai/directory) that you can search and filter by category or type. It includes both kinds of connectors:

- **Web connectors:** Cloud services and applications (Gmail, Notion, Slack, Asana, Linear, Stripe, and many more)
- **Desktop extensions:** Local tools that run on your computer through the Claude Desktop app

Not sure which kind you need? It depends on where your work lives. In most cases, use a desktop extension for local files and tools on your computer, and a web connector for a service hosted on the internet, like Notion or Slack.

The directory lists connectors rather than individual applications, so one entry can cover several related tools. The Atlassian connector, for example, reaches both Jira and Confluence, so look for Atlassian rather than either app by name. If a tool you need doesn't have its own entry, you may be able to add it as a custom connector instead.

You can also [browse connectors](https://claude.ai/customize/connectors) from inside Claude, or add one from the **+** menu in any chat. (On some accounts, connectors are listed with plugins.)

#### Setting up a web connector

Here's how to connect a cloud service:

1. **Find the connector:** Open the [connector directory](https://claude.ai/directory)
2. **Connect it:** Select the connector you want and connect it to Claude. On Team and Enterprise plans, an organization Owner needs to add that connector for your organization first
3. **Authenticate:** You'll be redirected to the service's login page. Sign in with your existing credentials
4. **Grant permissions:** Review the specific permissions Claude is requesting, then authorize access
5. **Test the connection:** Return to Claude and try a simple request, like "Can you access my [tool name]?"

Once connected, Claude can search, read, and in some cases take actions within that service—depending on the permissions you've granted.

#### Desktop extensions

Desktop extensions require the Claude Desktop app rather than the web interface. These extensions let Claude interact with local applications, your file system, and native features on macOS or Windows.

Some desktop extensions include:

- Local file access for reading and organizing documents
- Browser control for automated web tasks
- Native application integration for working with desktop apps on your computer

To install a desktop extension:

1. Download and install the [Claude Desktop app](https://claude.ai/download)
2. Open the app, open Settings, search for Extensions and click it in the results
3. Browse available extensions and click Install
4. Follow any additional setup steps specific to that extension

### Using connectors in your work

Once you've connected your tools, Claude considers them when responding to your requests. Here are some practical ways to use connected tools:

**Project management (Asana, Linear, Jira)**

- “What are my highest priority tasks due this week?”
- “Create a new task for reviewing the Q4 budget proposal”
- “Summarize the status of our product launch project”

**Communication (Slack, Gmail)**

- “Find the email thread where we discussed the vendor contract”
- “Draft a reply to the latest message in the #marketing channel”
- “What did the team decide about the timeline in yesterday's discussion?”

**Documentation (Notion, Google Drive, Confluence)**

- “Search our documentation for our brand voice guidelines”
- “Summarize the meeting notes from last week's product review”
- “What does our style guide say about using contractions?”

**Business tools (Stripe, PayPal, HubSpot)**

- “Show me revenue trends for the past quarter”
- “What's the status of the Acme Corp opportunity?”
- “List recent transactions over $1,000”

### Security and permissions

When you connect Claude to external services, you're granting it access to read—and sometimes modify—data within those services. Here are some important considerations:

- **Scoped access:** Permissions are specific to what the connector needs and you can toggle individual permissions on and off within each application's menu.
- **Claude sees what you see:** Claude can only access data *you* have access to. Connecting your work email doesn't give Claude access to your CEO's inbox—only your own.
- **Revocable at any time:** You can disconnect a service in [your connectors](https://claude.ai/customize/connectors/yours) or through the third-party service's security settings. Just as with Skills, you can also find or build custom connectors. Exercise the same caution: only install connectors from trusted sources.

### Lesson reflection

Before moving on, consider:

- Which of your daily work tools would be most valuable to connect to Claude?
- What tasks currently require you to copy and paste information that connectors could handle automatically?
- Are there workflows where combining data from multiple connected sources would save you significant time?

For more information on connectors and the Model Context Protocol, visit the [Anthropic Help Center](https://support.claude.com/en/articles/11176164-pre-built-web-connectors-using-remote-mcp) or explore the [connector directory](https://claude.ai/directory).

### My notes

- *(outdated: the directory is no longer described as two tabs; you now search and filter it by category or type, and you can also browse connectors from inside Claude.)* Anthropic maintains a directory of recommended connectors at claude.ai/directory. The directory is organized into two tabs:
  - Web: Cloud services and applications (Gmail, Notion, Slack, Asana, Linear, Stripe, and many more)
  - Desktop extensions: Local tools that run on your computer through the Claude Desktop app
  To browse available connectors, you can also click the + button in the lower left of the chat window, then select Connectors.
- *(outdated: the setup steps now just say to open the connector directory and connect it; on Team and Enterprise an Owner must add the connector for the organization first.)*
  1. Find the connector: Navigate to claude.ai/directory, or click + > Connectors in any chat
  2. Click Connect: Select the connector you want to add
- *(reworded: the example is now "Native application integration for working with desktop apps on your computer".)* Native application integration (like Figma for design work)
- *(outdated: in the app you now open Settings and search for Extensions.)* Open the app and navigate to Settings > Extensions
- *(outdated: the business tools examples now list HubSpot instead of Salesforce.)*

  Business tools (Stripe, PayPal, Salesforce)
  "Show me revenue trends for the past quarter"
  "What's the status of the Acme Corp opportunity?"
  "List recent transactions over $1,000"
- *(outdated: you now disconnect a service in "your connectors" rather than in Claude's settings.)* **Revocable at any time:** You can disconnect a service through Claude's settings or through the third-party service's security settings. Just as with Skills, you can also find or build custom connectors. Exercise the same caution — only install connectors from trusted sources.
