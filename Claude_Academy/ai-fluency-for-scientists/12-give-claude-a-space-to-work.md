# Give Claude a space to work

> Source: https://academy.claude.com/courses/ai-fluency-for-scientists/give-claude-a-space-to-work · 3 min

You can give Claude standing instructions. Claude already has a set of standing instructions built in, called its **system prompt** . You can [read Claude’s system prompt here](https://platform.claude.com/docs/en/release-notes/system-prompts). The system prompt is part of Claude’s context, so it is sent along with every message you send.

There are other ways to give Claude standing instructions that are more flexible than adding global instructions. These include:

Diagram: lists three flexible ways to give Claude standing instructions beyond global instructions—a folder of files, a skill, and memory—explaining when each is loaded into context.

- A folder with files that Claude can reference.It can be a Claude project, a connected third-party cloud drive, or a folder on your computer. Use this approach for context you want Claude to access selectively.
- A skill.This is a set of standing instructions you can trigger when helpful.
- Claude’s memory.If it is turned on, Claude takes notes on important things you share and includes those notes in its context.

### What is included in Claude's context window?

| What | Who writes it, and when Claude reads it |
| --- | --- |
| **System prompt** | Anthropic writes it. It is in every chat. |
| **Global instructions** | You write them. They are in every chat. |
| **Memory** | Claude writes the notes, if memory is turned on. They are in every chat. |
| **A folder with files** | You and Claude write them. Claude reads a file when the task needs it. In a Claude project, it can read all of them in every chat. |
| **A skill** | Instructions for one kind of job. Claude loads them when the skill is triggered. |
| **Your message** | You write it. It comes after the standing instructions. |

The system prompt, your instructions and memory take up room in every chat. A skill takes up little room until it is used. So do files, unless they are in a Claude project.

### Try it in Claude

In this exercise you will set up a folder with files where Claude can track important context about your work.

1. Go to your course chat.

My goal is to ensure you have the context you need about my work, my goals, my preferences, etc. without me having to tell you every time. I would like to set this up as a folder structure that you have read and write access to. First, give me three different options for where we can create this folder.



1. Now, have a conversation with Claude. Ask any clarifying questions, and continue until Claude has set up a set of folders for you. If you want it to connect to a third-party cloud provider, ask it for a step-by-step guide on how to do that.
2. Don’t worry about getting the folder structure exactly right. It’s very easy to change later.

### Key takeaway

You likely have context that is relevant to some, but not all, of your conversations. Claude can keep this context organized in folders so it can pull it only when relevant.
