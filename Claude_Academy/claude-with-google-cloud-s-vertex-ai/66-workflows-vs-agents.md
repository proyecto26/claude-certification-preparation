# Workflows vs agents

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/workflows-vs-agents · 2 min

### Video: Workflows vs agents

Let's wrap up by comparing and contrasting some different aspects of workflows and agents.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: one slide for the whole video, two columns "Workflows" and "Agents", each with the cards "Summary", "Benefits" and "Downsides")*

**Workflows**

- Summary
  - A predefined series of calls to Claude meant to solve a known problem or set of problems
  - Workflows are used to handle tasks where you can picture the flow of steps ahead of time
- Benefits
  - Claude can often focus on one subtask at a time, generally leading to higher accuracy
  - Far easier to evaluate and test, since we know each exact step
- Downsides
  - Far less flexible - dedicated to solving specific of tasks
  - Generally more constrained UX - we need to know the exact inputs to the flow

**Agents**

- Summary
  - Claude is given a set of basic tools
  - We expect Claude to formulate a plan to use these tools to complete a task
- Benefits
  - Allow for more flexible UX
  - Far more flexible task completion. Claude can combine tools in unexpected ways to complete a wide variety of tasks
- Downsides
  - Lower successful task completion rate
  - More challenging to instrument, test, and evaluate

First, recall that workflows are a predefined series of calls to Claude. We often use workflows when we have a good idea of the exact series of steps that are needed to complete a task. With agents, on the other hand, we don't know exactly what tasks will be provided, so we instead provide a solid set of basic tools and expect Claude to combine these tools together to complete a given task.

You might have noticed that a common theme around workflows is that we take a big task and we divide it up into much smaller tasks. Each of these smaller tasks are much more specific in nature, allowing Claude to focus on a single area at a time. This increased focus generally leads to higher accuracy for completing a task, compared to agents. Because we know the exact series of steps that a workflow executes, they're also far easier to test and evaluate.

With agents, we aren't constrained to a series of steps etched in stone. Instead, Claude can creatively figure out how to handle a wide variety of challenges. Along with this flexibility, we also get flexibility in the user experience. While workflows expect to receive a very particular set of inputs, agents can create their own inputs based on queries received from the user, and agents can also ask user for more input when it's needed.

The downside to agents is that they generally have a lower successful task completion rate compared to workflows because we are delegating so much work to Claude. In addition, they're also harder to test and evaluate, since we often don't have a good idea of what series of steps an agent will execute to complete a given task. At the end of the day, agents are really interesting, but remember, your primary goal as an engineer is to solve problems reliably. Users probably don't care that you've made a fancy agent.

They really just want a product that's going to work 100% of the time. So with this in mind, the general recommendation is to always focus on implementing workflows where possible and only resort to agents when they are truly required.

### Lesson notes

When building AI-powered applications, you'll need to choose between two main architectural patterns: workflows and agents. Each has distinct advantages and trade-offs that make them suitable for different scenarios.

![Side by side comparison of workflows and agents, with a summary, benefits and downsides for each, described below.](images/a3bd1241321d.png)

### Workflows

Workflows are a predefined series of calls to Claude designed to solve a known problem or set of problems. Think of them as a recipe - you know exactly what ingredients you need and what steps to follow.

You'll want to use workflows when you can picture the flow of steps ahead of time. The key insight is breaking down a big task into much smaller, more specific subtasks.

#### Benefits of Workflows

- Claude can focus on one subtask at a time, generally leading to higher accuracy
- Far easier to evaluate and test, since you know each exact step
- More predictable and reliable execution

#### Downsides of Workflows

- Far less flexible - dedicated to solving specific types of tasks
- Generally more constrained user experience - you need to know the exact inputs to the flow

### Agents

With agents, Claude is given a set of basic tools and we expect it to formulate a plan to use these tools to complete a task. Instead of following a predetermined path, Claude creatively figures out how to handle challenges.

#### Benefits of Agents

- Allow for more flexible user experience
- Far more flexible task completion - Claude can combine tools in unexpected ways to complete a wide variety of tasks
- Can create their own inputs based on user queries and ask for more input when needed

#### Downsides of Agents

- Lower successful task completion rate compared to workflows
- More challenging to instrument, test, and evaluate since you often don't know what series of steps the agent will execute

### Choosing the Right Approach

While agents are really interesting from a technical perspective, remember that your primary goal as an engineer is to solve problems reliably. Users probably don't care that you've built a fancy agent - they want a product that works 100% of the time.

The general recommendation is to always focus on implementing workflows where possible, and only resort to agents when they are truly required. Workflows give you the predictability and reliability that most production applications need, while agents provide flexibility for scenarios where the exact solution path can't be predetermined.
