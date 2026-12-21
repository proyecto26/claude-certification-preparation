# The CLAUDE.md file

> Source: https://academy.claude.com/courses/claude-code-101/the-claude-md-file · 10 min

### Video: The CLAUDE.md file

One of the most useful parts of Claude Code is the CLAUDE.md file. It gives Claude Code persistent memory about your project. When you open up Claude Code without a CLAUDE.md file, it's like it has to start fresh every single time. It has to re-explore your code base, understand what dependencies are needed, and the features that are already implemented. Sometimes it has to make assumptions which makes it harder for us to steer Claude in the right direction.

<!-- diagram from video at 00:07 -->
*(on screen at 00:07: a FastAPI project CLAUDE.md, right edge cut off)*

```
1   # CLAUDE.md
5   ## Project Overview
7   This is a **production-ready task management API** built with FastAPI that inc
    authentication, task management, payment processing with Stripe, and subscript
    API uses SQLite for storage and JWT tokens for authentication.
8
9   ## IMPORTANT
10
11  Always use `pydantic` classes when defining new classes or return types.
12
13  ## Development Setup
14
15  ### Initial Setup
```

But that's where CLAUDE.md comes in. It's a markdown file that you add to the root of your project and Claude Code reads it automatically every time you start a session. It's like an onboarding script for your code base. Simply put, the contents of CLAUDE.md file are appended to your own prompt. You can run the /init command which will make Claude generate one based off of your code base.

<!-- diagram from video at 00:57 -->
*(on screen at 00:57: the Next.js project CLAUDE.md)*

```
1   # Project
2
3   This is a Next.js 15 app using the App Router, Tailwind and Drizzle ORM.
4
5   # Commands
6   - Dev Server: `pnpm dev`
7   - Run tests: `pnpm test`
8   - Lint: `pnpm lint`
9
10  # Code Style
11  - Use 2 space indentation
12  - Prefer named exports
13  - All API routes go in app/api
```

So let's have a look at one. This is a Next.js 15 app using the app router, Tailwind, and Drizzle ORM. Command, dev server, run tests, lint, code style, use two space indentation, preferred named exports, all API routes go in app/API, use server actions instead of API routes where possible.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: the same file, scrolled down)*

```
5   # Commands
6   - Dev Server: `pnpm dev`
7   - Run tests: `pnpm test`
8   - Lint: `pnpm lint`
9
10  # Code Style
11  - Use 2 space indentation
12  - Prefer named exports
13  - All API routes go in app/api
14  - Use server actions instead of API routes where possible
15
```

And it's pretty straightforward. Now, if I ask Claude Code to create a React component, it knows how to style it with Tailwind or any other CSS framework that I'm using. We can see that Claude does a better job at doing its job right off the bat versus having to understand where everything is at first.

And before you ask, the answer is yes. You share this in your version control for your team to use, but there's actually a hierarchy of memory files depending on who is for. So first you have your project level CLAUDE.md that lives in the root directory of your project. You have a user level CLAUDE.md that lives in your configuration folder. This one is just for you and goes across all your projects. So put your personal preferences here like how you write code comments.

<!-- visual at 01:43 skipped: transition (blank beige frame with the Claude mascot alone) -->

First, if you have to correct Claude to do something like always use server actions instead of API routes, then explicitly ask Claude to save this to memory so that when you come back to this project, it will know every single time.

<!-- diagram from video at 02:06 -->
*(on screen at 02:06: terminal)*

```
❯ Where are the api routes located?
  ⎿ Selected 1 lines from src/components/entry-modal.tsx in Visual Studio Co
● There are no API routes in this project. All data operations use server actio
  src/actions/ (persons.ts and entries.ts) instead of API routes.
❯ Where are the server actions
● They're in src/actions/:

  - src/actions/persons.ts — CRUD for people (get, create, delete)
  - src/actions/entries.ts — CRUD for journal entries (get, create, delete)

❯ Ok, put in the CLAUDE.md file to only use server actions instead of A
⏵⏵ accept edits on (shift+tab to cycle)
```

Second, if you have docs in your project that you want Claude to reference, just use the @ symbol with the file path.

<!-- diagram from video at 02:17 -->
*(on screen at 02:17: editor)*

```
FRIEND-DATABASE          CLAUDE.md
> .next                  9
v docs                   10  # Code Style
    architecture.md      11  - Use 2 space indentation
    database.md          12  - Prefer named exports
    getting-started.md   13  - Always use server actions (`src/actions/`) instead
    server-actions.md        of API routes
> node_modules           14
> public                 15
> src                    16  Database Connection Info @docs/
```

And third is we recommend you start off a project without a CLAUDE.md file so you can see where you have to constantly course correct the model. This keeps your CLAUDE.md file compact and contained only the necessary information that Claude can work with.

The difference between a frustrating Claude Code session and a productive one comes down to the context and the CLAUDE.md files how you provide that context.

<!-- diagram from video at 02:35 -->
*(on screen at 02:35: the Next.js project CLAUDE.md again)*

```
1   # Project
2
3   This is a Next.js 15 app using the App Router, Tailwind and Drizzle ORM.
4
5   # Commands
6   - Dev Server: `pnpm dev`
7   - Run tests: `pnpm test`
8   - Lint: `pnpm lint`
9
10  # Code Style
11  - Use 2 space indentation
12  - Prefer named exports
13  - All API routes go in app/api
```

Start with your stack, your preferences, and then commands. And just build from there as you go.

<!-- visual at 03:00 skipped: end card "claude.com/courses" -->

**Summary:** One of the most useful features in Claude Code is the CLAUDE.md file. It gives Claude Code persistent memory about your project.

### The Problem It Solves

When you open Claude Code in a project with no written instructions, it starts each session knowing little about the project. It has to re-explore your codebase, figure out what dependencies are needed, and understand what features are already implemented. Sometimes it makes assumptions, which makes it harder to steer Claude in the right direction.

CLAUDE.md solves this. It's a Markdown file you add to the root of your project, and Claude Code reads it automatically every time you start a session. Think of it as an onboarding script for your codebase. The contents of the CLAUDE.md file are appended to your prompt. If your project has an [AGENTS.md file](https://code.claude.com/docs/en/memory#agents-md) and there is no CLAUDE.md or CLAUDE.local.md in your working directory or above it, Claude Code reads AGENTS.md instead by default.

### An Example

Here's what a typical CLAUDE.md file looks like:

```markdown
# Project

This is a Next.js 15 app using the App Router, Tailwind, and Drizzle ORM.

# Commands
- Dev server: `pnpm dev`
- Run tests: `pnpm test`
- Lint: `pnpm lint`

# Code Style
- Use 2-space indentation
- Prefer named exports
- All API routes go in app/api/
- Use server actions instead of API routes where possible
```

It's straightforward. Now if you ask Claude Code to create a React component, it already knows to use Tailwind for styling and to follow your code conventions.

![A CLAUDE.md file open in VS Code showing project info, commands, and code style rules](images/3bc0b82a5595.jpg)

### CLAUDE.md is for Teams

You can (and should) commit your CLAUDE.md to version control so your team benefits from it. There's actually a hierarchy of memory files depending on who they're for:

- **Project-level CLAUDE.md** lives in the root directory of your project. Shared with the team.
- **User-level CLAUDE.md** lives in your configuration folder. This one is just for you and applies across all your projects. Put your personal preferences here.

### Tips

**Save corrections to CLAUDE.md.** If you keep correcting Claude, like telling it to always use server actions instead of API routes, ask it to add that rule to CLAUDE.md. Next time you open the project, it'll know.

![Asking Claude to save a rule to the CLAUDE.md file — always use server actions instead of API routes](images/aa738f148200.jpg)

**Reference project docs.** If you have documentation in your project that you want Claude to reference, use the `@` symbol with the file path:

```markdown
## README.md

See @README.md for the project overview.
```

Claude loads an imported file along with CLAUDE.md in every session, so import only what it always needs.

**Start without one.** We recommend starting a project without a CLAUDE.md file so you can see where you constantly have to course-correct the model. This keeps your CLAUDE.md compact and focused on only the necessary information. When you're ready, run `/init` to have Claude generate one for you.

### Try it now

Pick a project with no CLAUDE.md and run `/init`. Read what Claude wrote and cut any line you wouldn't bother telling a new teammate. Add one correction you find yourself repeating, then start a new session and ask for something that correction covers. Did Claude follow it?

### Recap

The difference between a frustrating Claude Code session and a productive one often comes down to context — and the CLAUDE.md file is how you provide that context. Start with your stack, your preferences, and your commands, then build from there as you go.
