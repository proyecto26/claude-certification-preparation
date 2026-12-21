# Research for deep dives

> Source: https://academy.claude.com/courses/claude-101/research-mode-for-deep-dives · 10 min

**By the end, you'll be able to:**

- Explain what Research does: systematic, multi-source investigation
- Identify when to use Research for comprehensive information gathering
- Understand how Research uses Thinking to plan its approach before it gathers information
- Write effective Research prompts for complex investigations

> **Plan availability:** Research is available on paid plans (Pro, Max, Ultra, Team, and Enterprise).

### What is Research?

Research is a feature that transforms Claude from a conversational assistant into a systematic investigator. It's designed for situations where a thorough understanding requires pulling together information from multiple sources, comparing different perspectives, and synthesizing findings into actionable insights. With Research enabled, Claude goes well beyond answering a question and explores it from multiple angles, synthesizing information from across the web and your connected integrations.

Think of it as having a skilled research assistant who gathers information, cross-references sources, and compiles a comprehensive report while you stay on your own work.

### Researching with Claude

### Key takeaways

- **Research transforms how Claude finds and analyzes information.** Instead of a single search, Claude operates agentically—conducting multiple searches that build on each other while determining exactly what to investigate next. It explores different angles of your question automatically and works through open questions systematically.
- **Research takes longer than your usual search** — a few minutes or more, depending on the question. That's because it isn't one lookup: Claude can send out many searches at once, sometimes across hundreds of sources, and pull what they find into one answer. That work isn't instant.
- **Research works with Thinking, so Claude can plan its approach before it searches.** It breaks a complex request into manageable pieces, then gathers what each piece needs.
- **Citations make verification easy.** Research delivers thorough answers complete with easy-to-check citations, so you can trust Claude's findings and quickly verify sources yourself.

### When to use Research

Understanding when to use Research versus other Claude capabilities helps you get the best results for your specific needs.

Exercise: the learner routes sample questions to Research, quick web search, Thinking, or enterprise search, then compares two versions of a Research prompt to pick the stronger one, learning what distinguishes each tool and an effective Research prompt.

Try it

#### Research or not?

Part 1 of 2 · Route the question

Question 1 of 5

“Compare the three payroll providers we're considering—pricing, implementation time, and support quality—and give me sources I can check.”

Research

Quick web search

Thinking

Enterprise search

Where would you send it?

Next question

*(interactive: all states captured from the page)*

*(editor: inventory. controls × values = 30 states; captured: 30 of 30, by script on the live page. Part 1: 5 questions × 4 destinations = 20 answer states; every destination of every question was chosen, and each question shows the same explanation whichever destination is chosen, followed by "Right call." for the right destination or "Close—the reason is above." for any of the other three. Opening of Part 2: 6 score outcomes, 0 to 5 of 5, all captured, table below; 32 answer paths were run, one for every right/wrong pattern of the five questions, and the score line depends only on how many were right. Part 2: 2 moves × 2 picks = 4 states, all captured; Part 2 and the Finish screen were replayed with a score of 0 and of 5 and with both picks at each move, and apart from the score number every word is the same.)*

#### Question 1 of 5 — after you choose (Research is the right call)

Research. This is a comparative analysis that needs information from multiple sources, synthesized into one answer, with citations you can verify—all four of the signals that point to Research. A single search can’t compare three vendors on three criteria.

Right call.

#### Status line when you chose another destination

Close—the reason is above.

#### Question 2 of 5

“I'm prepping the quarterly investor update—what's our biggest competitor's current stock price?”

Quick web search. The investor update sounds big, but the question itself is a single fact with one authoritative source. When you need a quick, specific answer and speed matters more than comprehensiveness, web search is the right size—Research would spend its effort gathering breadth this question doesn’t need.

#### Question 3 of 5

“This SQL query keeps returning duplicate rows and I can't see why. Walk through the logic and find the bug.”

Thinking. Everything needed to answer is already in the question—the answer comes from reasoning carefully through the query’s logic, not from gathering outside information. Code debugging, math, and logical analysis are Thinking’s home ground.

#### Question 4 of 5

“Plan our 20-person team offsite: compare two or three city options with venues, rough costs, and travel logistics.”

Research. Planning a complex project like an offsite means pulling together many sources—venues, prices, logistics—and synthesizing them into something you can act on. That’s thorough-investigation territory, the kind of work that would otherwise take hours by hand.

#### Question 5 of 5

“What's our travel reimbursement policy for international trips?”

Enterprise search. The answer lives in your organization’s own documents, not on the public web—this is a company-specific question, and company knowledge is exactly what enterprise search draws from. Research investigates the outside world; your policies live inside.

Next: upgrade a prompt

#### Part 2 of 2 · Upgrade the prompt — First move

You routed 5 of 5 correctly. Now take the payroll comparison—the kind of question Research is for—and make the prompt worth the run. First move—the goal. Both versions are specific and both ask for sources. Which one steers the report better?

“Research the payroll provider market: the leading vendors, their reputations, and where the market is heading. Include sources I can check.”

“Compare payroll providers that could serve our 200-person company: pricing, implementation time, and support quality. Include sources I can check.”

#### Part 2 of 2 — the opening line for every score

| Questions routed correctly | Opening line of Part 2 |
|---|---|
| 0 | You routed 0 of 5 correctly. |
| 1 | You routed 1 of 5 correctly. |
| 2 | You routed 2 of 5 correctly. |
| 3 | You routed 3 of 5 correctly. |
| 4 | You routed 4 of 5 correctly. |
| 5 | You routed 5 of 5 correctly. |

*(editor: only the number changes; the rest of the paragraph, "Now take the payroll comparison…", and the two prompts are word for word the same for every score.)*

#### First move — picked the second prompt

That’s the stronger one.

#### First move — picked the first prompt

The other one does more work.

#### First move — explanation (either pick)

Scope to your decision, not the topic. Both prompts are polished and nearly the same length—but the first scopes to the payroll market, so Research writes an industry overview. The second scopes to the choice you’re actually making: which provider fits a 200-person company, judged on the three criteria you’ll weigh. A report can only aim at the decision if the prompt names it.

Second move

#### Second move

Second move—one more line before you send it. Which addition does more work?

“Prioritize vendor pricing pages and customer reviews from the last twelve months—payroll pricing changes fast, and we’ll need to verify anything we act on.”

“Also cover each provider’s company history, leadership team, and market reputation, so the comparison feels complete and well-rounded.”

#### Second move — picked the first addition

That’s the stronger one.

#### Second move — picked the second addition

The other one does more work.

#### Second move — explanation (either pick)

Constrain the sources and the timeframe. The history-and-leadership line reads thorough, but none of it feeds the decision—breadth you won’t use dilutes the report you will. Naming which sources count and how recent they must be changes what Research gathers: current, verifiable pricing instead of stale summaries. More sections isn’t more signal.

Finish

#### Finish

The pattern to remember: multi-source synthesis goes to Research; single facts go to web search; pure reasoning goes to Thinking; company questions go to enterprise search.

Try again

**Use Research when you need:**

- Comprehensive reports that synthesize information from multiple sources
- In-depth analysis across the web and your connected integrations (like Google Workspace)
- Thorough investigations that would typically require hours of manual work
- Comparative analysis, such as evaluating competitors or vendor options
- Reports with citations you can verify

**Research is ideal for tasks like:**

- Market analysis and competitive research
- Planning complex projects, like team offsites or product launches
- Synthesizing information from your email, calendar, and documents
- Creating technical documentation that draws from multiple sources
- Preparing briefings that require current, verified information

**Consider web search instead when:**

- You need a quick, specific fact (like today's stock price or a company's address)
- The answer requires only one or two sources
- Speed matters more than comprehensiveness

**Consider raising the [effort level](https://support.claude.com/en/articles/8664678-change-the-model-effort-and-thinking-settings) or turning on Thinking instead when:**

- You need deep reasoning on a complex problem that doesn't require external information
- You're working on mathematical problems, code debugging, or logical analysis
- The answer comes from reasoning through a problem rather than gathering information

**Consider enterprise search instead when:**

- You need answers that draw from your organization's internal knowledge — documents, Slack threads, emails, meeting notes
- You're onboarding and want to quickly find how your company handles something (like policies, processes, or past decisions)
- You're asking a question that's specific to your company, not the public web

### How Research works

When you enable Research, you're activating an agentic, multi-step process that goes far beyond a simple web search. Claude autonomously decides what to search next based on what it has already found, pursuing leads and filling gaps without you needing to direct each step.

1. **Step 1: Claude plans its approach.** Claude thinks through its approach before it searches: it breaks down your request, identifies what information it needs, and plans how to investigate the different angles of your question.
2. **Step 2: Claude conducts multiple searches.** Rather than running a single search, Claude conducts many searches that build on each other. It determines what to investigate next based on what it finds, pursuing promising leads and filling in gaps.
3. **Step 3: Claude synthesizes findings.** After gathering information from multiple sources—including the web and any connected integrations like Gmail, Google Calendar, or Google Drive—Claude compiles everything into a comprehensive, well-organized report.
4. **Step 4: Claude provides citations.** Every claim in Research reports links back to its source, making it easy to verify information and dig deeper when needed.

### Using Research in practice

Here's how to enable and use Research:

1. Click the **+** button on the bottom left of your chat interface
2. Select **Research** from the menu—it appears highlighted once active
3. Enter your prompt and submit
4. Claude will work in the background, and you'll see progress indicators as it searches and analyzes

> **Important:** Web search must be enabled for Research to function. If you haven't already turned on web search, you can do so from the same **+** menu. If you have the new Claude experience, there's no web search toggle. Claude searches the web when it helps.

#### Tips for effective Research prompts

Since a Research run takes minutes rather than seconds, investing time in crafting your prompt pays off. Here are some strategies:

- **Be specific about your goals.** Instead of "Tell me about the EV market," try "Analyze the electric vehicle battery market—identify key players, technology trends, and supply chain challenges that might affect investment decisions."
- **Specify the sections or structure you want.** Claude will organize its findings around the structure you provide. For example: "Compare venue options for a team offsite including: location and accessibility, meeting space and amenities, catering options, and pricing considerations."
- **Include relevant constraints.** Budget ranges, timelines, geographic requirements, and other parameters help Claude focus its research on relevant options.
- **Ask Claude to help refine your prompt.** If you're not sure how to frame your research question, you can even ask Claude to help you write a better Research prompt before enabling the feature.

#### Working with connected integrations

When you have Google Workspace or other integrations connected, Research becomes even more powerful. Claude can pull context from your emails, calendar, and documents alongside web research.

For example, you might ask Claude to:

- “Summarize what's been discussed about Project X across my emails and Slack, then research industry best practices for similar initiatives”
- “Review my calendar commitments for next week and research each company I'm meeting with”
- “Find all internal documents about our pricing strategy and compare to how competitors are positioning themselves”

When using Research with integrations, you can steer Claude by saying things like "Pull relevant context from my Google Drive" or "Include insights from my recent emails on this topic."

### Lesson reflection

Before moving on, consider:

- What research tasks in your work typically require gathering information from multiple sources?
- How might combining Research with your connected integrations (like Google Workspace) change your workflow?
- What's a complex question you've been putting off because it would take too much research time?

For more information on Research, including video tutorials, visit the [Anthropic Help Center](https://support.claude.com/en/articles/11088861-using-research-on-claude-ai).

### My notes

- *(outdated: the lesson now says Research takes "a few minutes or more, depending on the question", without the 5–45 minute figures.)* Research delivers comprehensive answers in minutes. Most reports complete in 5 to 15 minutes, though more complex investigations may take up to 45 minutes—work that would typically require hours of manual research.
- *(outdated: "extended thinking" is now called Thinking; the lesson says Research works with Thinking so Claude can plan before it searches.)* Extended thinking is automatically enabled with Research. This powerful combination lets Claude both plan its approach thoughtfully and gather comprehensive information, breaking complex requests into manageable pieces.
- *(reworded: the lesson no longer calls Research "advanced" and merged this with the next paragraph.)* What is Research? Research is an advanced feature that transforms Claude from a conversational assistant into a systematic investigator. When you enable Research, Claude doesn't just answer your question—it explores it from multiple angles, synthesizing information from across the web and your connected integrations.
- *(outdated: the lesson no longer promises "minutes instead of hours"; the assistant now compiles the report "while you stay on your own work".)* Think of it as having a skilled research assistant who can spend hours gathering information, cross-referencing sources, and compiling a comprehensive report—except it happens in minutes instead of hours.
- *(reworded: now part of the opening paragraph of "What is Research?".)* Research is particularly valuable when you need more than a quick answer. It's designed for situations where a thorough understanding requires pulling together information from multiple sources, comparing different perspectives, and synthesizing findings into actionable insights.
- *(outdated: this heading now reads "Consider raising the effort level or turning on Thinking instead when:".)* Consider extended thinking instead when:
- *(outdated: Claude now "thinks through its approach before it searches"; extended thinking no longer "automatically activates".)* Step 1: Claude plans its approach. When Research is enabled, extended thinking automatically activates. This lets Claude break down your request, identify what information it needs, and plan how to investigate different angles of your question.
- *(outdated: a run now "takes minutes rather than seconds", no 5–45 minute range.)* Tips for effective Research prompts: Since Research can take 5 to 45 minutes depending on complexity, investing time in crafting your prompt pays off. Here are some strategies:
- *(outdated: removed from the lesson; in the new Claude experience there is no web search toggle.)* Pro tip: You can also turn off web search to do internal-only research across your connected tools — great for questions like "What did our team discuss about the Q3 launch across Slack and Docs?"
