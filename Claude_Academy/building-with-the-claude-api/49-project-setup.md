# Project setup

> Source: https://academy.claude.com/courses/building-with-the-claude-api/project-setup · 5 min

### Video: Project setup

To better understand some aspects of MCP, we are going to start to implement our own CLI-based chatbot. This is going to give us a better idea of how clients and servers actually work together. In this video, I want to do a little bit of project setup and just help you understand exactly what we're going to make. I've got a lot of product description over here of what we're going to build. We're going to go through all this over time.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Project!", a bullet list next to a terminal mock-up with an "@" autocomplete list)*

- CLI based chatbot that allows users to chat with a set of documents
- Claude should be able to read a document
- Claude should be able to edit a document
- Users can “mention” a document by writing out “@doc_name”
  - The doc’s contents will automatically be included as context
- Users can run a “command” with “/command_name”

```text
> Can you please summarize the contents
of @
     deposition.md  Resource
     design.md      Resource
     financials.md  Resource
     outlook.md     Resource
     plan.md        Resource
     spec.md        Resource
```

For right now, I just want you to get a high-level understanding. So, as I mentioned, it's going to be a CLI-based chatbot. We're going to allow users to work with a collection of documents. These are going to be fake documents. They're just going to be stored in memory.

We're going to build out a small MCP client that is going to connect to our own custom MCP server. For right now, this server is going to have two tools implemented inside of it. One tool to read the contents of a document and one tool to update the contents of a document. Again, these documents over here on the right-hand side, they're all fake, so they are going to be persisted only in memory. That's it.

<!-- diagram from video at 00:42 -->
```mermaid
flowchart LR
    subgraph OS["Our Server"]
        C["Our<br/>MCP Client"]
    end
    subgraph MS["Our<br/>MCP Server"]
        T1["Tool to read a doc"]
        T2["Tool to update a doc"]
    end
    C <--> MS
    MS --- D1["document.pdf"]
    MS --- D2["spreadsheet.xlsx"]
    MS --- D3["report.txt"]
    MS --- D4["spec.md"]
```

Now, before we go any further, there is a very important note, something I really want you to understand around this entire process. And that is that on a normal project, typically, we would be implementing either a client or an MCP server.

<!-- diagram from video at 01:12 -->
```mermaid
flowchart LR
    N["Important Note!<br/>Normally a project will implement either an MCP client or an MCP server.<br/>Our project will implement both just so we understand how they work"]
    subgraph OS["Our Server"]
        C["MCP Client"]
    end
    C <--> S["MCP Server"]
```

So, on a real project, we might be authoring just an MCP server to distribute to the world and allow developers to access some service that we have built up.

<!-- diagram from video at 01:15 -->
*(on screen at 01:15: same slide "Important Note!"; the "Our Server" box and the arrow are hidden, only the box "MCP Server" remains)*

Alternatively, we might be building a project where we make only a MCP client.

<!-- diagram from video at 01:28 -->
*(on screen at 01:28: same slide; now the box "MCP Server" and the arrow are hidden, only "Our Server" containing "MCP Client" remains)*

And the intent here would be that we would be connecting to some outside MCP servers that have already been implemented by some other engineers. So, in this project, we are making both a client and a server. And we're just doing that in one project so you get a better understanding of how this stuff actually works together. All right, now that we have this disclaimer out of the way, let's go through just a little bit of setup.

<!-- diagram from video at 01:38 -->
*(on screen at 01:38: same slide; "Our Server" with "MCP Client", the double-headed arrow and "MCP Server" are all visible again)*

Attached to this video, you should find a file named CLIProject.zip. Inside there is some starter code for our project. Make sure you download that zip file, extract it, and then open up your code editor inside of that project directory. Just to save a little bit of time, I have already done so.

<!-- diagram from video at 01:57 -->
*(on screen at 01:57: a Finder window "Downloads" holding one file, `cli_project.zip`)*

So, I've already got my code editor open inside of that small project.

<!-- diagram from video at 02:05 -->
*(on screen at 02:05: VS Code window "mcp", Explorer file list, no file open)*

```text
core
.env
.gitignore
main.py
mcp_client.py
mcp_server.py
pyproject.toml
README.md
uv.lock
```

Inside this project, I would encourage you to take a look at the readme.emd file. Inside of here, I've placed some setup directions. So, it's going to walk you through the process of making sure you put your API key into the .emd file inside this project.

<!-- diagram from video at 02:10 -->
*(on screen at 02:10: editor `README.md`, lines 1 to 32 with the editor line numbers; the video does not scroll further)*

```text
 1  # MCP Chat
 2
 3  MCP Chat is a command-line interface application that enables interactive chat capabilities with AI models through the Anthropic API. The application supports document retrieval, command-based prompts, and extensible tool integrations via the MCP (Model Control Protocol) architecture.
 4
 5  ## Prerequisites
 6
 7  - Python 3.10+
 8  - Anthropic API Key
 9
10  ## Setup
11
12  ### Step 1: Configure the environment variables
13
14  1. Create or edit the `.env` file in the project root and verify that the following variables are set correctly:
15
16  ```
17  ANTHROPIC_API_KEY=""  # Enter your Anthropic API secret key
18  ```
19
20  ### Step 2: Install dependencies
21
22  #### Option 1: Setup with uv (Recommended)
23
24  [uv](https://github.com/astral-sh/uv) is a fast Python package installer and resolver.
25
26  1. Install uv, if not already installed:
27
28  ```bash
29  pip install uv
30  ```
31
32  2. Create and activate a virtual environment:
```

And it's also going to walk you through the process of installing dependencies, either with UV or without UV. Once you have gone through all this setup, you can then run the starter project right away. To do so, inside of your terminal, make sure that you are inside of your project directory. So, I called my project MCP.

And inside there, I've got all my different project files and folders.

<!-- diagram from video at 02:40 -->
*(on screen at 02:40: terminal, project directory listing)*

```text
(mcp) → mcp ls
__pycache__   main.py        mcp_server.py
core          mcp_client.py  README.md
(mcp) → mcp
```

To run the project, we will run uv run main.py if you're making use of uv. If you are not making use of uv, then it will be just python main.py. Now, I'm making use of uv, so I'm going to do a uv run main.py.

And then when I run that, I should see a chat prompt appear. And if I ask, what's 1 plus 1, I should see a response rather quickly.

<!-- diagram from video at 03:07 -->
*(on screen at 03:07: terminal, the starter project running and answering)*

```text
(mcp) → mcp uv run main.py
(mcp) → mcp python main.py
(mcp) → mcp uv run main.py
> whats 1+1?

Response:
1+1 = 2
>
```

That is it for our setup. So, now we can start to focus on adding in some new features to this application.

### Lesson notes

We're going to build a CLI-based chatbot to better understand how MCP clients and servers work together. This hands-on project will give you practical experience with both sides of the MCP architecture.

When the setup is done, you should be able to do two things: say what the client does and what the server does, and tell whether a reply came through a tool or straight from the model.

### What We're Building

Our chatbot will allow users to interact with a collection of documents through a command-line interface. The system consists of two main components:

- An MCP client that handles user interactions
- A custom MCP server that manages document operations

![Our MCP client talks both ways with our MCP server, whose tools reach document.pdf, spreadsheet.xlsx, report.txt and spec.md.](images/d0ad72fc54e4.jpg)

The server will provide two essential tools: one for reading document contents and another for updating them. All documents will be stored in memory for simplicity - no database required.

### Important Architecture Note

In real-world projects, you typically implement either an MCP client or an MCP server, not both. You might create:

- An MCP server to expose your service to other developers
- An MCP client to connect to existing MCP servers

![Our server contains the MCP client, which communicates both ways with a separate MCP server.](images/7bfe22eedd2e.jpg)

We're building both components in this project purely for educational purposes - to understand how they communicate and work together.

### Project Setup

Download `cli_project.zip` from the Downloads section at the end of this lesson and extract it to your preferred development directory. Open your code editor in the project folder.

The project includes a comprehensive README file with setup instructions. Follow these steps:

1. Add your Anthropic API key to the `.env` file
2. Install dependencies using either UV (recommended) or pip
3. Run the starter application to verify everything works

### Running the Application

Navigate to your project directory in the terminal. You'll see the main project files including `main.py`, `mcp_client.py`, and `mcp_server.py`.

To start the application, use one of these commands:

```bash
# If using UV (recommended)
uv run main.py

# If using standard Python
python main.py
```

When the application starts successfully, you'll see a chat prompt.

**Check the baseline yourself.** Type a question you can verify on sight, like "what's 1+1?". Don't settle for a reply appearing: confirm the answer is actually 2. A correct reply proves your API key, dependencies, and chat loop all work.

Then type a second question, something like "what do the documents say?". Whatever comes back, it can't have come from the document tools, because you haven't built them yet. The reply is the model answering on its own. Notice which component will own that work once it exists: the server manages document operations, and the client handles your side of the conversation.

The habit behind this check: match how carefully you verify to the cost of being wrong. A broken setup here costs you every later lesson built on top of it; checking costs two questions.

### A check worth keeping

The behavior to carry beyond this project: every time you add a new layer to an API project, whether a tool, a data source, or an MCP server, ask the running system one question whose answer you already know before you build the next layer. A baseline you have verified is the only baseline you can debug against.

With the basic setup complete, we're ready to start implementing MCP features and exploring how clients and servers communicate through the Model Context Protocol.

### Downloads

- Starter project (cli_project.zip)The chatbot project you build on for the rest of this section.[Download](https://academy.claude.com/assets/v1/cli_project-nyyqxfy9.zip)
- Completed project (cli_project_COMPLETE.zip)The finished version, for checking your work.[Download](https://academy.claude.com/assets/v1/cli_project_COMPLETE-b23twvys.zip)
