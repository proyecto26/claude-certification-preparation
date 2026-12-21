# Your first conversation with Claude

> Source: https://academy.claude.com/courses/claude-101/your-first-conversation-with-claude · 15 min

**By the end, you'll be able to:**

- Start a new conversation with Claude and navigate the interface
- Write effective prompts using clear, specific language
- Upload files and images to provide Claude with additional context
- Use follow-up messages to iterate and refine Claude's responses

### Video: Getting started with Claude.ai

<!-- visual at 00:00 skipped: title card "Meet Claude, your thinking partner" -->

Imagine this: you're looking at a blank page, wrestling with a big, complex project, and not sure where to start. What if you had a partner who could help you break it down? Claude is a powerful, intelligent collaborator that amplifies your capabilities across all of your work. Claude brings AI intelligence, but you bring the context and expertise that makes the work meaningful.

<!-- visual at 00:26 skipped: title card "Using Claude" -->

Let's explore chatting with Claude, beginning with the sidebar. Here you will encounter icons for creating new chats and jumping back into old ones. There are options for projects where you can organize your conversations with persistent context and custom instructions, and then artifacts which allow you to turn ideas into shareable apps, tools, or content. No matter what you hope to accomplish, Claude offers support to achieve your goals.

All interactions with Claude begin with a prompt, and these prompts, combined with other context, impact its response. The best approach when speaking to Claude is like you would a coworker: naturally, concisely, and conversational. But you may ask, what is a good prompt?

Before your next conversation with Claude, consider a few things.

<!-- visual at 01:13 skipped: title card "Writing a good prompt?" (text-cursor icon only) -->

One, setting the stage.

<!-- diagram from video at 01:16 (first tile) -->
```mermaid
flowchart LR
  subgraph W["Writing a good prompt?"]
    direction LR
    A["1. Set Stage"]
  end
```

What is your role and what are your objectives? Is there context about your work that Claude should know about? Two, defining the task.

<!-- diagram from video at 01:24, 01:28 (second tile added) -->
```mermaid
flowchart LR
  subgraph W["Writing a good prompt?"]
    direction LR
    A["1. Set Stage"] ~~~ B["2. Define Task"]
  end
```

What action do you want Claude to take? Do you want Claude to write, analyze, build, etc.? Three, specifying rules.

<!-- diagram from video at 01:31 (third tile added) -->
```mermaid
flowchart LR
  subgraph W["Writing a good prompt?"]
    direction LR
    A["1. Set Stage"] ~~~ B["2. Define Task"] ~~~ C["3. Specify Rules"]
  end
```

Is there a style or tone you want Claude to use? Are there examples that you can attach to show Claude?

Let's review this prompt below.

<!-- on-screen at 01:40 -->
*(on screen at 01:40)* The title and tiles are gone; an empty Claude.ai prompt box: greeting "Hey there, Steven", placeholder "How can I help you today?", "Research", model "Claude Sonnet 4", chips "Write", "Learn", "Code", "Career chat", "Claude's choice".

First, we're setting the stage by telling Claude this is for an investor pitch deck for a new indie streaming app.

<!-- diagram from video at 01:43 -->
```mermaid
flowchart TD
  A["1. Set Stage"] ~~~ P["Create a market analysis repo"]
```

*(on screen at 01:43)* The Claude.ai prompt box under the tab shows the greeting "Hey there, Steven" while "Create a market analysis repo" is being typed.

That's the context and the objective. Then, we define the task clearly by providing relevant details.

<!-- diagram from video at 01:52 (tab "2. Define Task" added above the prompt box while the prompt is still being typed) -->
```mermaid
flowchart LR
  A["1. Set Stage"] ~~~ B["2. Define Task"]
```

Finally, we specify the rules by using current web research with citations, structuring it as a professional report, which tells Claude exactly what style and format we need. Perfect.

<!-- diagram from video at 01:55, 01:58 (tab "3. Specify Rules" added) -->
```mermaid
flowchart LR
  A["1. Set Stage"] ~~~ B["2. Define Task"] ~~~ C["3. Specify Rules"]
```

<!-- on-screen at 02:02 -->
*(on screen at 02:02)* The full prompt shown in the input:

> Create a market analysis report on the US indie film streaming opportunity. Include market size, growth trends, key competitors, consumer preferences, revenue models, and market gaps. Use current web research with citations. Structure as a professional report for an investor deck for a new indie streaming app.

<!-- visual at 02:03 skipped: section card "Using context sources" -->

With your basic prompt in place, now comes the real power move: adding your specific context to make Claude's response truly tailored to your needs.

<!-- on-screen at 02:05 -->
*(on screen at 02:05, a split screen: a new chat with the prompt on the left, a Finder window on the right; Finder truncates the long names with "…" and spells the folder "Resarch")*

> What's new, Steven?

> Create a market analysis report on the US indie film streaming opportunity. Include market size, growth trends, key competitors, consumer preferences, revenue models, and market gaps. Use current web research with citations. Structure as a professional report for an investor pitch deck for a new indie streaming app.

> Opus 4.1

> Film Industry Resarch files

> Biggest grossing US…een 2021-2025.gdoc

> Financial analysis stuff.gdoc

> Indie Film Research.gdoc

> Movies/ a stream of consciousness.gdoc

> Notes/ The history of Netflix.gdoc

> Project Plan/ Indie Fi…eaming Service.gdoc

> US Film Market History.gdoc

> Video streaming plat…y the numbers.gdoc

<!-- on-screen at 02:08 -->
*(on screen at 02:08, "Indie Film Research.gdoc" is dragged onto the chat)*

> Drop files here to add to chat

When you upload relevant documents or background information into a specific chat, Claude considers that context in its response, whether that's company documents, project files, or background research.

<!-- on-screen at 02:13 -->
*(on screen at 02:13, the file is attached and the prompt is sent; the right side now shows the Google Doc)*

> Pluto Sandbox

> Indie Film Research.gdoc

> Indie Film Research

> United States Indie Film Market Analysis 2025

> Executive Summary

> Market Size and Financial Performance

<!-- on-screen at 02:17 -->
*(on screen at 02:17, Claude's reply streaming in the chat "US indie film streaming ma…"; collapsed steps are cut off with "…")*

> I'll create a comprehensive market analysis report on the US indie film streaming opportunity for your investor pitch deck. Let me start by researching current market data and trends.

> First, let me check the uploaded file to see if there's an…

> Let me check if the skills for document creation are av…

> Now let me read the document skill since I'll be creating a professional report:

> Reading the docx skill documentation to create a professi…

<!-- on-screen at 02:25 -->
*(on screen at 02:25, the end of the same reply; a scroll button covers part of the last sentence)*

> Now let me create a comprehensive market analysis report with current web research. I'll structure this as a professional Word document for your investor pitch deck.

> Installing docx library for creating professional Word d…

> Now let me create the comprehensive market analysis report:

> Creating a comprehensive … indie_streaming_market_report.js

> Generating the market analysis Word document

> View your market analysis report

Think of it as a shortcut so that Claude can understand what your needs are.

<!-- diagram from video at 02:28 (tip card) -->
```mermaid
flowchart TD
  T["Tip: Use context as a shortcut to understanding your needs."]
```

Claude can intake and output many file types such as PDF, CSV, docs, and more.

<!-- on-screen at 02:37 -->
*(on screen at 02:37, a card with five file icons: open book, spreadsheet, document, handwritten page with a leaf, code window with a check mark)*

> PDF, CSV, DOCX, TXT, HTML, ODT, RTF, EPUB, JSON, XLSX

In the search and tools menu, you can level up your experience yet again by giving Claude access to more tools, to pull in more context, and it will pull in these tools as needed while solving your request.

<!-- on-screen at 02:40 -->
*(on screen at 02:40, the same prompt under "Hey there, Steven" with the search and tools menu open, every switch off)*

> Research · Sonnet 4.5

> Search menu

> Use style

> Extended thinking (off)

> Web search (off)

> Drive search (off)

> Gmail search (off)

You might toggle on options like web search to let Claude research current market data, or use connected data sources to pull from Google Drive, allowing access to real-time information.

<!-- on-screen at 02:54 -->
*(on screen at 02:54, the first switch is turned on)*

> Web search (on)

<!-- on-screen at 02:56 -->
*(on screen at 02:56, the second switch is turned on)*

> Web search (on) · Drive search (on)

<!-- on-screen at 02:58 -->
*(on screen at 02:58, the third switch is turned on; "Calendar search" stays off)*

> Web search (on) · Drive search (on) · Gmail search (on) · Calendar search (off)

Claude will choose the right approach.

<!-- visual at 03:01 skipped: section card "Advanced customizations" -->

While those options directly impact the information Claude has access to, there are a few more ways to customize how Claude responds. You could choose the best Claude model for your task. To use the model selector, start chatting with Claude or open an existing chat. The selected model will appear under your text input.

<!-- on-screen at 03:09 -->
*(on screen at 03:09, the prompt under "Good evening, Steven"; the cursor points at the model name)*

> Good evening, Steven

> Research · Opus 4.1

To change it, click on the model name and choose which model of Claude you'd like to chat with instead.

<!-- on-screen at 03:20 -->
*(on screen at 03:20–03:33, the model menu; "Opus 4.1" is checked)*

> Opus 4.1 – Powerful, large model for complex challenges

> Sonnet 4.5 – Smartest model. Efficient for everyday use.

> More models

Changing the model will result in a new chat.

Claude currently supports numerous models with distinct capabilities intended to meet specific user's needs. Use the Claude Opus model for your most complex tasks.

<!-- diagram from video at 03:34 (Opus card) -->
```mermaid
flowchart LR
  subgraph R["Claude model review"]
    direction LR
    O["Opus<br/>Use for most complex tasks."]
    subgraph F[" "]
      A["The largest scale model"]
      B["Hybrid reasoning capabilities"]
    end
  end
```

It's the largest scale model with hybrid reasoning capabilities, for example, running a multi-step financial analysis.

Claude Sonnet is the best choice for everyday users and is our recommended default model.

<!-- diagram from video at 03:43 (Sonnet card replaces the Opus card) -->
```mermaid
flowchart LR
  subgraph R["Claude model review"]
    direction LR
    subgraph F[" "]
      D["Default mode"]
      E["Balances capabilities with cost-effectiveness"]
    end
    S["Sonnet<br/>Use for everyday tasks."]
  end
```

It balances sophisticated capabilities with cost effectiveness. Think of it like choosing the right tool for the job.

<!-- diagram from video at 03:51 (both models side by side) -->
```mermaid
flowchart LR
  subgraph R["Claude model review"]
    direction LR
    O["Opus<br/>Use for most complex tasks."]
    S["Sonnet<br/>Use for everyday tasks."]
  end
```

You can always switch models based on what you're trying to accomplish.

Extended thinking mode is particularly valuable for complex thinking and analysis, though it increases latency and may not be necessary for simple questions and everyday conversations.

<!-- on-screen at 03:57 -->
*(on screen at 03:57, the prompt under "Good morning, Steven" with the search and tools menu open)*

> Good morning, Steven

> Opus 4.1

> Search menu

> Use style

> Extended thinking (off)

> Research (off)

<!-- diagram from video at 04:00 (first tile) -->
```mermaid
flowchart LR
  subgraph T["Thinking Mode best practices"]
    G["(thumbs up)<br/>Project planning<br/>Planning & trend analysis<br/>Technical problems<br/>Math & coding"]
  end
```

<!-- diagram from video at 04:04 (second tile added) -->
```mermaid
flowchart LR
  subgraph T["Thinking Mode best practices"]
    G["(thumbs up)<br/>Project planning<br/>Planning & trend analysis<br/>Technical problems<br/>Math & coding"]
    N["(thumbs down)<br/>Simple questions<br/>Basic information<br/>General writing"]
  end
```

To get the fastest output for more straightforward tasks, you can start with Sonnet models and leave thinking mode off.

<!-- on-screen at 04:08 -->
*(on screen at 04:08, the prompt under "Hi Steven, how are you?" with Sonnet selected)*

> Hi Steven, how are you?

> Sonnet 4.5

If you need more support, you can change the model or turn on thinking mode.

<!-- on-screen at 04:15 -->
*(on screen at 04:15, the model menu again; "Sonnet 4.5" is checked)*

> Opus 4.1 – Powerful, large model for complex challenges

> Sonnet 4.5 – Smartest model. Efficient for everyday use.

> More models

<!-- on-screen at 04:16 -->
*(on screen at 04:16, Opus is selected and the search and tools menu is opened)*

> Opus 4.1

> Extended thinking (off)

> Research (off)

> Web search (on)

<!-- on-screen at 04:18 -->
*(on screen at 04:18, the thinking switch is turned on)*

> Extended thinking (on) · Research (off) · Web search (on)

Claude Sonnet enables Claude to conduct systematic multi-angle investigations by automatically breaking down complex questions and exploring hundreds of sources to deliver comprehensive, cited reports in five to 45 minutes.

<!-- on-screen at 04:19 -->
*(on screen at 04:19, the Research switch is turned on, then the prompt is sent)*

> Extended thinking (on) · Research (on) · Web search (on)

<!-- on-screen at 04:24 -->
*(on screen at 04:24, Claude's first reply under the sent prompt)*

> I'll conduct comprehensive research to create a detailed market analysis report on the US indie film streaming opportunity for your investor pitch deck. Let me gather the most current data and insights.

> Activating research mode...

<!-- on-screen at 04:32 -->
*(on screen at 04:32, the research has started)*

> Lead Researcher

> Creating my research plan... · 7s

> Claude is off doing its research. Check back in later or start a new chat while you wait.

Claude does the research for you while you focus on other high-value work.

Now just wait as Claude delivers to you a well-crafted response that effectively accomplishes your task.

<!-- on-screen at 04:37 -->
*(on screen at 04:37, the finished reply next to the report it created; only the opening lines are reproduced here)*

> I've created a comprehensive market analysis report on the US indie film streaming opportunity based on extensive web research with current data and citations.

> Key Findings

> The report reveals a significant investment opportunity with:

> US Indie Film Streaming Market Analysis

> Investment Opportunity Report 2025

> Executive Summary

> Key Investment Highlights

> Market Size & Growth Projections

But the real power of Claude comes with continued and frequent communication, not just one-off prompts.

<!-- visual at 04:43 skipped: title card "Interact with Claude" with a doodle illustration that builds up -->

The more you interact with Claude, the better it becomes at understanding your communication style and preferences for future conversations.

<!-- on-screen at 04:57 -->
*(on screen at 04:57–05:12, the prompt under "Welcome, Steven" with a file attached and "Research" turned on)*

> Welcome, Steven

> Research · Sonnet 4.5

> Indie Film Research.gdoc · GDOC

Working with Claude, you have a great partner and a powerful intelligent collaborator that amplifies your capabilities across everything you work on. Claude brings AI intelligence to your work. You bring the context and expertise that makes the work meaningful.

<!-- visual at 05:13 skipped: end logo "Claude" -->

> **Update:** This video was published in December 2025, and parts of Claude have changed since:
>
> - The "Use style" menu is gone.
> - Most options in the search and tools menu are now under the **+** button in the message box. On some accounts, the connectors you've added are listed there under **Plugins** .
> - In the [new Claude experience](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude), there's no web search switch. Claude searches when it helps (on Team and Enterprise plans, once an Owner has turned web search on).
> - The long, cited reports come from Research, a feature of paid plans that lesson 10 covers.
> - To change how much Claude thinks, click the model name, then **Effort** . On the newest models thinking is always on, so choose a lower effort for a faster answer. Some older models have a **Thinking** or **Extended** switch, under **Effort** or directly in the model menu.
> - The model list has changed, not every model is on every plan, and you can now switch models in the middle of a chat. See [Change the model, effort, and thinking settings](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings).

### Key takeaways

- Claude is a powerful, intelligent collaborator that amplifies your capabilities across all of your work. Claude brings intelligence, but you bring the context and expertise that make the work meaningful.
- The best approach is to speak to Claude like you would speak to a coworker: naturally, concisely, and conversationally.
- Before your next conversation with Claude, consider: **setting the stage** (your role, objectives, and context), **defining the task** (what action you want Claude to take), and **specifying rules** (style, tone, and examples).
- When you upload relevant documents or background information into a chat, Claude considers that content in its response—think of it as a shortcut so Claude can understand what your needs are.
- The real power of Claude comes with continued and frequent communication, not just one-off prompts.

### Starting your first conversation

When you open Claude.ai, you'll see a clean interface with a message box.

Your prompts can range from simple questions (like brainstorming code names for a new feature) to complex requests to co-create files.

### Writing effective prompts

All interactions with Claude begin with a prompt, and these prompts, combined with other context, impact Claude's response. Write your prompt as if you were talking to a coworker.

But you may ask, what is a good prompt? Before your next conversation with Claude, consider a few things:

1. **Setting the stage:** What is your role and what are your objectives? Is there context about your work that Claude should know about?
2. **Defining the task:** What action do you want Claude to take? Do you want Claude to write, analyze, build, or something else?
3. **Specifying rules:** What's the style or tone you want Claude to use? Are there examples that you can attach to show Claude what you're looking for?

#### Putting it together

Here's an example prompt that uses all three elements:

> "I'm the marketing lead at an indie streaming startup, and we're preparing an investor pitch deck for Series A investors. Can you research the current state of the independent film streaming market and identify key trends, competitor positioning, and growth opportunities? Use current web research with citations and structure it as a professional report of up to 5 pages, with an executive summary, market analysis, competitive landscape, and growth opportunities."

In this prompt:

- **Setting the stage.** We tell Claude this is for an investor pitch deck for an indie streaming startup. That's the context and objective.
- **Defining the task.** We provide the specific action (research the market) with relevant details (trends, competitors, opportunities).
- **Specifying rules.** We ask for current web research with citations, structured as a professional report—telling Claude exactly what style and format we need.

**Want to go deeper?** This prompt framework is adapted from the **4D Framework for AI Fluency** , developed through research collaboration between Professor Rick Dakan (Ringling College of Art and Design) and Professor Joseph Feller (University College Cork). The framework identifies four core competencies—Delegation, Description, Discernment, and Diligence—that enable effective collaboration with AI.

[Take our free AI Fluency course](https://academy.claude.com/courses/ai-fluency-framework-foundations) to learn how all four competencies work together to enable efficient, effective, ethical, and safe AI use.

### Adding context

Uploads, connectors, and custom preferences offer ways to give Claude even more context about your work.

Claude can analyze both text and visual elements (like images, charts, and graphics) in PDFs and other documents. Supported file types include PDF, DOCX, CSV, TXT, and common image formats like PNG and JPEG.

Some practical ways to use file uploads:

- Upload a document and ask Claude to summarize the key points
- Share an image and ask Claude to describe or analyze what it sees
- Attach a spreadsheet and ask Claude to identify trends in the data
- Upload code and ask Claude to explain how it works or find bugs

Once uploaded, Claude will automatically attempt to parse the file's content. In the chat, the file appears as an attachment and you can then prompt Claude about it.

> **Pro tip:** If you'd like Claude to consider specific preferences in every response, click your name or initials in the lower left corner, choose **Settings** , and search for **Instructions** . What you write there applies to every conversation. In a phone browser, open the menu at the top left to find your name. Settings has no search box there, so choose the **Your Claude** tab (**Account** in the older Settings layout).

### Iterating on Claude's responses

Conversations with Claude are meant to be iterative. Chaining bite-sized prompts together allows for a natural dialogue where you guide the conversation based on Claude's replies.

If Claude's first response isn't quite what you wanted, you have several options:

**Ask follow-up questions** : Build on Claude's response by asking for more detail, a different angle, or clarification. For example: "Can you expand on the second point?" or "That's helpful, but can you make it more concise?"

**Provide feedback** : Tell Claude what you liked and didn't like about its response. "This is good, but the tone is too formal. Can you make it more conversational?"

**Redirect or restart:** If Claude went in a different direction than you intended, simply steer it back. "Actually, I was asking about X, not Y. Let me clarify...". Worst case, restart your conversation in a new chat to fully refresh the context.

> **Pro tip:** You can also click the pencil icon on any of your messages to edit and resubmit your prompt — useful when you want to refine your request rather than add a new message.

### Personalizing Claude

There are two features that help Claude work better for you over time to increase the power of your prompts.

**Memory** automatically saves key context from your conversations (your role, preferences, past decisions, and working style) so you don't have to repeat yourself every time you start a new chat. For example, if you tell Claude you work in marketing at a B2B company, it'll remember that context going forward. To turn memory on or off, or to review, edit, or delete anything Claude remembers, open Settings and search for **Memory** (in a phone browser, look under **Your Claude** or **Memory** ). The on/off switch is **Generate memory from chats** . Memory syncs across all your devices. On Free, Pro, Max, and Ultra plans, check that it's on if you want Claude to remember. On Team and Enterprise plans, it may start on or off, [depending on your organization](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context#h_0feedd3ca9), and you can change it yourself unless it's turned off for your organization.

**Skills** are reusable sets of instructions that teach Claude how to approach specific tasks and workflows. They can encode your preferences for everything from how you write and the output formats you want to the specific processes you follow, the expertise you want applied, or how you like different types of work handled. Claude applies them automatically whenever they're relevant. Lesson 7, Working with skills, shows you how to enable and create them; for a quick overview, visit the [Anthropic Help Center](https://support.claude.com/en/articles/12512176-what-are-skills).

### Put it into practice

Before moving on, try prompting Claude with a question or task. If you need an idea to get started, feel free to explore our [use-case gallery](https://academy.claude.com/all?kind=use-case).

### My notes

- When you open Claude.ai, you'll see a clean interface with a text input area at the bottom of the screen. *(outdated: the lesson now just says "a message box".)*
- *(reworded: the lesson text now says "Write your prompt as if you were talking to a coworker.")* All interactions with Claude begin with a prompt, and these prompts, combined with other context, impact Claude's response. The best approach when speaking to Claude is like you would a coworker—naturally, concisely, and conversationally. But you may ask, what is a good prompt? Before your next conversation with Claude, consider a few things:
- *(outdated: the preferences field moved; now open Settings and search for **Instructions**.)* Pro-tip: If you'd like Claude to consider specific preferences in every response, go to Settings > General > 'What personal preferences should Claude consider?' to set preferences that apply to every conversation.
- *(outdated: memory is now managed by searching Settings for **Memory**, with the **Generate memory from chats** switch, and its default depends on the plan.)* **Memory** automatically saves key context from your conversations — your role, preferences, past decisions, and working style — so you don't have to repeat yourself every time you start a new chat. For example, if you tell Claude you work in marketing at a B2B company, it'll remember that context going forward. You can review, edit, or delete anything Claude remembers anytime in Settings, and memory syncs across all your devices.
- *(outdated: the "Use style" menu is gone; the lesson now presents **Skills** as the second personalization feature.)* **Styles** let you customize how Claude communicates. Choose from preset options — like concise, formal, or explanatory — or create your own custom style by describing exactly how you want Claude to write. Once set, your style applies across all conversations automatically.

- *(reworded: the course words this differently now)* Starting your first conversation
When you open Claude.ai, you'll see a clean interface with a text input area at the bottom of the screen.

- *(reworded: the course words this differently now)* Setting the stage: We tell Claude this is for an investor pitch deck for a new indie streaming app—that's the context and objective.
