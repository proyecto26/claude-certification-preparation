# Project setup

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/project-setup · 1 min

### Video: Project setup

To better understand some aspects of MCP, we are going to start to implement our own CLI-based chatbot. This is going to give us a better idea of how clients and servers actually work together. In this video, I want to do a little bit of project setup and just help you understand exactly what we're going to make. I've got a lot of product description over here of what we're going to build.

We're going to go through all this over time. For right now, I just want you to get a high-level understanding. So, as I mentioned, it's going to be a CLI-based chatbot. We're going to allow users to work with a collection of documents.

These are going to be fake documents. They're just going to be stored in memory. We're going to build out a small MCP client that is going to connect to our own custom MCP server. For right now, this server is going to have two tools implemented inside of it.

One tool to read the contents of a document and one tool to update the contents of a document. Again, these documents over here on the right-hand side, they're all fake, so they are going to be persisted only in memory. That's it. Now, before we go any further, there is a very important note, something I really want you to understand around this entire process.

And that is that on a normal project, typically, we would be implementing either a client or an MCP server. So, on a real project, we might be authoring just an MCP server to distribute to the world and allow developers to access some service that we have built up. Alternatively, we might be building a project where we would make only a MCP client, and the intent here would be that we would be connecting to some outside MCP servers that have already been implemented by some other engineers. So, in this project, we are making both a client and a server, and we're just doing that in one project so you get a better understanding of how this stuff actually works together.

All right, now that we have this disclaimer out of the way, let's go through just a little bit of setup. Attached to this video, you should find a file named CLIProject.zip. Inside there is some starter code for our project. Make sure you download that zip file, extract it, and then open up your code editor inside of that project directory.

Just to save a little bit of time, I have already done so. So, I've already got my code editor open inside of that small project. Inside this project, I would encourage you to take a look at the README document. I put in some setup directions inside of here, and it's really critical that you go through these setup.

You're going to do a little bit of environment variable configuration by specifying the bedrock region and model ID. The region and the model ID can be the exact same one that you used previously inside of all of our different Jupyter notebooks. And then after that, you're going to go through a little bit of dependency installation. So, all you have to do is set up a Python environment, install a couple of packages, and that's it.

Once you have gone through all this setup, you can then run the starter project right away. To do so, inside of your terminal, make sure that you are inside of your project directory. So, I called my project MCP, and inside there, I've got all my different project files and folders. To run the project, we will run uvrunmain.py.

If you're making use of uv. If you are not making use of uv, then it will be just python main.py. Now, I'm making use of uv, so I'm going to do a uvrunmain.py. And then when I run that, I should see a chat prompt appear.

And if I ask what's 1 plus 1, I should see a response rather quickly. That is it for our setup. So, now we can start to focus on adding in some new features to this application.

### Lesson notes

The files mentioned in this video aren't available here.

We're going to build our own CLI-based chatbot to better understand how MCP clients and servers work together. This hands-on project will give you practical experience with both sides of the MCP architecture.

### What We're Building

Our chatbot will be a command-line interface that allows users to chat with a set of documents. Here's what the system will include:

- A CLI-based chatbot interface
- Document reading and editing capabilities for Claude
- Document "mention" functionality using `@doc_name` syntax
- Command execution with `/command_name` syntax
- A collection of fake documents stored in memory

![Typing @ in a prompt lists deposition.md, design.md, financials.md, outlook.md, plan.md and spec.md, all labeled "Resource".](images/d46a61c16751.png)

### System Architecture

The project consists of three main components working together:

- **Our MCP Client** - Handles user interaction and chat interface
- **Our MCP Server** - Provides tools for document operations
- **Document Storage** - In-memory collection of various file types

![Our server holds our MCP client, which talks both ways with our MCP server, whose tools read and update four documents.](images/1107d9787fc7.png)

The MCP server will implement two core tools:

- Tool to read document contents
- Tool to update document contents

All documents (PDFs, spreadsheets, text files, markdown files) will be stored in memory rather than on disk, keeping the project simple and focused on MCP concepts.

### Important Architecture Note

In real-world projects, you typically implement either an MCP client or an MCP server - not both. You might:

- Build an MCP server to distribute a service to other developers
- Build an MCP client that connects to existing third-party MCP servers

![Diagram of our server containing the MCP client, which connects both ways to a separate MCP server.](images/690971468320.png)

Our project implements both components in a single codebase purely for educational purposes, so you can see how clients and servers interact with each other.
