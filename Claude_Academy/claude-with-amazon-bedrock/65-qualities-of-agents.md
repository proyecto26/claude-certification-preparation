# Qualities of agents

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/qualities-of-agents · 3 min

### Video: Qualities of agents

We have now taken a look at two agentic tools authored by Anthropic. So let's now spend some time to reflect on how they work and use that knowledge to better understand what agents are all about. First, I want to review Claude Code. I went back to our small project and gave Claude an additional task.

I asked it to write out some tests for a particular corner case. Claude then used a series of tools to fulfill the request, and I've shown the entire log for this operation on the screen. Now, out of all these different tool calls, two were used to read existing files inside the project. One was used to write to a file, and one was used to run a test.

Now, I'd like to think critically about each of these different tool calls and what they were meant to achieve. In other words, why did Claude decide to use each? Well, three out of the four tool calls were really intended to gather information about the environment. By environment here, I really mean the code base that Claude was operating on.

The one remaining call was intended to modify the environment in some way. We can see a similar pattern with computer use. When I asked Claude to test out that mentioner component, Claude made a variety of different tool calls. Just so you know, the computer use tools automatically return screenshots.

So if Claude attempts to type or move the mouse, it'll immediately get some visual feedback of the environment. So as we examine the tool use of Claude code and computer use, we start to notice a pattern really quickly. Both of them are using tools, and these tools are largely focused on just delivering or getting information into Claude. Let's summarize some of this tool use inside of a table and use it to better understand what agents are all about and what really goes into making a successful agent.

So in both Claude code and computer use, we're going to see that they share a wide variety of different qualities in how they work, how they run, and how they are getting information into Claude. Both these make use of tools extensively, and they both run tools inside of a loop until some goal is achieved or until some unrecoverable error occurs. They both rely upon tool calls as their primary source of information about the environment, as opposed to relying upon some kind of rag process, or relying upon a developer to write out a super detailed prompt, or relying upon a user to write out extensive instructions. They are both given a very small, very focused set of tools, where each tool has a very clear purpose.

Finally, they are both intended to work on high-value problems, where failure doesn't cost much money. In other words, Claude is writing code, which is traditionally a very high-value task. It takes a tremendous amount of knowledge and experience to write effective code. At the same time, if Claude makes a mistake in the code it generates, there's not necessarily an immediate, inherent, economic, or safety impact.

Compare this to Claude, say, building a complex design for a bridge, where an error could have a very large safety impact. In summary, when we consider building an agent, there are a few concepts we need to keep in mind. First, an agent is a language model that has access to a set of tools and is being executed repeatedly until a goal has been achieved. Second, context is king.

Claude doesn't have any knowledge of the outside world at all, and it relies entirely upon being given a set of tools to inspect the environment. Third, we really want to think about using agents only when we have a high-value task, where an error or failure won't have a large economic or safety impact. And finally, the best way to make sure you are building an effective agent is evals. Creating some evaluation criteria and evaluating your agent against it is the only way to ensure that you are making an effective agent.

### Lesson notes

After exploring Claude Code and Computer Use, we can identify key patterns that reveal what makes agents successful. Both tools demonstrate a systematic approach to problem-solving that relies on focused tool usage, environmental awareness, and iterative execution.

### How Agents Work in Practice

When Claude was asked to add a test for a specific corner case, it followed a clear pattern of tool usage. The agent made four distinct tool calls: two to read existing files, one to update a file, and one to run tests. This breakdown reveals something important about agent behavior.

![Claude Code adding a test for document_path_to_markdown, with the user input, tool calls and success criteria labeled.](images/f5ad5bff0897.png)

Three of these calls were purely about gathering information from the environment - understanding the existing codebase before making changes. Only one call actually modified the environment. This pattern of "observe first, then act" appears consistently across both Claude Code and Computer Use.

Computer Use follows the same approach when testing web applications. Each tool call returns a screenshot, giving Claude immediate visual feedback about the current state of the interface. This constant feedback loop allows the agent to understand what's happening and adjust its next actions accordingly.

![Computer Use transcript: tool calls with actions "screenshot", "left_click" and "type", each returning a screenshot.](images/f729ca317476.png)

### Comparing Agent Approaches

Both Claude Code and Computer Use share several fundamental characteristics that make them effective:

![Table comparing Claude Code and Computer Use on six questions, from tool use to cost of an error, described below.](images/327fc00b2bcb.png)

- **Tool-based execution:** Both systems use tools extensively and run them in loops until reaching success criteria or hitting an error
- **Environmental context:** Rather than relying on detailed prompts or RAG processes, they gather context directly through tool interactions
- **Focused toolsets:** Each agent has a small, well-defined set of tools with clear purposes
- **High-value, low-risk tasks:** Both tackle complex problems where mistakes are manageable
- **Low error costs:** Computer Use has very low error costs, while Claude Code has low but not negligible costs

### Key Qualities of Effective Agents

Based on these observations, successful agents share four critical qualities:

#### Focused Tool Sets Running in Loops

Agents work best with a small number of simple, well-defined tools. They keep executing these tools until reaching an iteration limit, encountering an error, or meeting success criteria. This iterative approach allows for course correction and refinement.

#### Context is Everything

Claude has no inherent knowledge of your specific environment. It needs tools to read from and understand the current state of whatever system it's working with. The quality of context gathering directly impacts agent performance.

#### High Value Tasks with Low Error Costs

Agents excel at complex, knowledge-intensive work where mistakes won't cause major damage. Writing code is a perfect example - it requires significant expertise, but errors can be caught and fixed without catastrophic consequences. Avoid using agents for high-stakes decisions where errors could have serious economic or safety impacts.

#### Continuous Evaluation

The only reliable way to build effective agents is through rigorous testing. Create evaluation criteria and continuously test your agent's performance against real scenarios. This feedback loop is essential for identifying weaknesses and improving reliability.

![Recap of the four qualities of effective agents described above, ending with testing your prompts and tool descriptions.](images/138be9580cf8.png)

Understanding these patterns helps explain why Claude Code and Computer Use work so well - they're designed around these fundamental principles of effective agent architecture. When building your own agents, keep these qualities in mind to create systems that are both powerful and reliable.
