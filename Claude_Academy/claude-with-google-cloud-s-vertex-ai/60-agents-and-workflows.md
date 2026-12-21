# Agents and workflows

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/agents-and-workflows · 2 min

### Video: Agents and workflows

Workflows and agents are strategies that we use to handle user tasks that can't be completed by Claude in a single request.

<!-- visual at 00:00 skipped: title card "Workflows and Agents" on a dark background -->

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: slide "Workflows and Agents", two cards side by side)*

| Workflows | Agents |
| --- | --- |
| A series of calls to Claude meant to solve a specific problem through a predetermined series of steps. | Claude is given a goal and a set of tools. Claude is expected to figure out how to complete the goal through the provided tools |
| **Used when:** | **Used when:** |
| You can picture the exact flow or steps that Claude should go through to solve a problem | You’re not sure exactly what task or task parameters will give to Claude |
| The UX in your app constraints a user to a set of tasks | |

Believe it or not, you have already been creating workflows and agents throughout this course.

For example, when learning about tools, we fed tasks into Claude and relied upon Claude to figure out how to complete them using some provided tools. That was an example of an agent. Now, here's the rule of thumb that we use whenever we are trying to decide whether to create a workflow or an agent. If we have a very precise idea of the task we need to complete, and we know the exact series of steps that are used to complete it, we'll use a workflow.

Otherwise, if we're not really sure about the details of a task that Claude needs to solve, we'll use an agent. In this video and the next couple, we're going to be 100% focused on workflows. I'm going to show you several examples of workflows, so let's take a look at our first one right now. Let's imagine that we are building a small web application.

<!-- diagram from video at 00:55 -->
```mermaid
flowchart LR
    subgraph APP["Image To CAD"]
        DZ["Drag and drop an image of your part here and we’ll create a STEP file for you"]
        P["(photo of a metal bracket)"] --> M["(3D model of the bracket)"]
    end
    N["STEP file: industry standard for 3D models"]
```

The goal of this app is to allow a user to drag and drop an image of some metal part onto the screen. We're then going to take that image and then somehow build a 3D model out of it. We're then going to give the user back something called a step file. Now, if you're not familiar with a step file, totally fine.

Step file is just an industry standard way of communicating or sharing 3D models. So essentially, we're making a 3D model out of an image. Now, even if you are not very familiar with 3D modeling, with a little bit of help and a little bit of time, I bet you could figure out a way to implement this application. Here's how we might do it.

<!-- diagram from video at 01:25 -->
```mermaid
flowchart TB
    subgraph W["Workflow"]
        B1["We have a pretty good idea of exactly what to do when a user supplies an image file"]
        B2["We can easily write all of this out with code as a predefined series of steps"]
        S1["Feed an image into Claude, asking it to describe the object"]
        S2["Based on the description, ask Claude to use the Cadquery library to model the object"]
        S3["Create a rendering"]
        S4["Ask Claude to grade the rendering against the original image. If there are issues, fix them"]
        D["Done"]
        S1 ~~~ S2 ~~~ S3 ~~~ S4 ~~~ D
        S4 --> S2
    end
    subgraph APP["Image To CAD"]
        DZ["Drag and drop an image of your part here and we’ll create a STEP file for you"]
    end
```

*(on screen: the steps are stacked boxes with one arrow running down beside them, first to last; there are no arrows between consecutive boxes)*

We might take the image that the user uploaded and feed it into Claude and ask Claude to describe this object in great detail. Then we could take that description, feed it back into Claude separately, and ask Claude to use a Python library called CAD Query to model the object. CAD Query is a Python library that allows you to do 3D solid modeling, and then you can output a step file from that process. Now, it's entirely possible that Claude is not going to get this model entirely accurate the first time around.

So once we build out this initial model, we might decide to add in a little error-checking step, where we could create a rendering as a plain image, and then feed that image back into Claude, and ask it how well this image represents the original image that the user uploaded. And if Claude decides that there are major issues in our rendering, we can then go back to the second step and ask Claude to attempt to render the part again. We can then repeat this process over and over again, until hopefully we eventually end up with some kind of accurate model of the original part. Now, the important thing to understand here is that this is an entire flow of steps that we can kind of imagine ahead of time.

We can sit down and design out this entire process. We could easily write out some code to implement it. As a matter of fact, I have previously implemented something almost exactly like this. Because we can explicitly list out and detail all these steps ahead of time, we would refer to this as a workflow.

<!-- diagram from video at 02:50 -->
*(on screen at 02:50: the slide "Workflows and Agents" with the two cards is shown again, unchanged)*

Remember, we define a workflow as a series of calls off to Claude, meant to solve some very specific problem, where we really know exactly what those steps are supposed to be ahead of time. This modeling workflow that I've described is an example of something we call an evaluator optimizer.

<!-- diagram from video at 02:59 -->
```mermaid
flowchart TB
    T["Workflow Type:<br/>Evaluator-optimizer"]
    subgraph L[" "]
        S1["Feed an image into Claude, asking it to describe the object"]
        S2["Based on the description, ask Claude to use the Cadquery library to model the object"]
        S3["Create a rendering"]
        S4["Ask Claude to grade the rendering against the original image. If there are issues, fix them"]
        D["Done"]
        S1 ~~~ S2 ~~~ S3 ~~~ S4 ~~~ D
        S4 --> S2
    end
    subgraph R[" "]
        I["Input"] --> PR["Producer"]
        PR -->|"Submission"| G["Grader"]
        G -->|"Feedback"| PR
        G -->|"Accepted"| O["Output"]
    end
```

*(on screen: the steps are stacked boxes with one arrow running down beside them, first to last; there are no arrows between consecutive boxes)*

The idea behind this workflow is that we push some input into something called a producer. In our case, the producer is Claude, using the CAD query library to model a part, and then creating a rendering out of it.

This output, the rendering, is fed into something called a grader. The grader will look at the output and decide if it meets some criteria. If it does, then the workflow ends. Otherwise, if the output doesn't meet some criteria, feedback is given back into the producer, which gets an opportunity to improve the output in some way.

This cycle is then going to keep on repeating until eventually the grader accepts the output. Now, at this point in time, you've probably got a somewhat reasonable idea of what this evaluator optimizer thing is all about. But you're probably wondering, okay, what exactly is going on with these workflows?

<!-- diagram from video at 03:44 -->
*(on screen at 03:44: slide "Workflows", two text boxes)*

- The goal of identifying different workflows is to give you a set of repeatable recipes for implementing your own features
- The Evaluator-Optimizer is one workflow pattern that has worked well for other engineers - consider using it in your own app!

So there's just something I want to clarify here really quickly.

Identifying workflows doesn't really inherently do anything for us. We still have to write down and write out the actual code to implement these things. The only reason that we are discussing workflows and the reason that you're going to see workflows as a popular discussion topic is that many other engineers have implemented workflows using these exact same patterns and found a lot of success. So the reason I'm showing you these different workflows is so that you can use these same patterns on your own projects and hopefully find some success with them because they have worked well for other engineers.

### Lesson notes

When building applications with Claude, you'll often encounter tasks that can't be completed in a single request. This is where workflows and agents come in - they're strategies for handling complex, multi-step processes.

You've actually been using these concepts throughout this course. Remember when we used tools and let Claude figure out how to complete tasks? That was an agent in action.

### Choosing Between Workflows and Agents

![Side-by-side definitions of workflows and agents and when to use each, described below.](images/5a8594e2bfd9.png)

The decision comes down to how well you understand the task:

- **Use workflows** when you can picture the exact flow or steps that Claude should go through to solve a problem, or when your app's UX constrains users to a set of tasks
- **Use agents** when you're not sure exactly what task or task parameters you'll give to Claude

Workflows are series of calls to Claude meant to solve a specific problem through a predetermined series of steps. Agents give Claude a goal and a set of tools, expecting Claude to figure out how to complete the goal through the provided tools.

### A Real-World Workflow Example

![Mock "Image to CAD" web page with a drag and drop box and a photo of a metal bracket turned into a 3D model.](images/dae5c080943b.png)

Let's look at a practical example: building an "Image to CAD" application. Users drag and drop an image of a metal part, and the app creates a STEP file (an industry standard for 3D models).

![Four Image to CAD workflow steps, feed image to Claude, model with CadQuery, render, then grade and loop back to fix issues.](images/0715058392b2.png)

Here's how we might break this down into workflow steps:

1. Feed the image into Claude, asking it to describe the object in detail
2. Based on the description, ask Claude to use the CadQuery library to model the object
3. Create a rendering of the 3D model
4. Ask Claude to grade the rendering against the original image. If there are issues, fix them and repeat

This is a perfect workflow scenario because we have a pretty good idea of exactly what to do when a user supplies an image file, and we can easily write all of this out with code as a predefined series of steps.

### The Evaluator-Optimizer Pattern

![Evaluator-optimizer workflow in which a Producer and a Grader trade submissions and feedback until output is accepted.](images/e314a2900b33.png)

The CAD example demonstrates a common workflow pattern called the evaluator-optimizer:

- **Producer** : Takes input and creates output (Claude using CadQuery to model and render)
- **Grader** : Evaluates the output against criteria
- **Feedback loop** : If the grader rejects the output, feedback goes back to the producer for improvement
- **Acceptance** : The cycle continues until the grader accepts the output

### Why Learn Workflow Patterns?

Identifying different workflows gives you a set of repeatable recipes for implementing your own features. The evaluator-optimizer is one workflow pattern that has worked well for other engineers - consider using it in your own applications!

Remember, workflows don't implement themselves. You still need to write the actual code. But having these proven patterns as starting points can save you significant time and help you avoid common pitfalls that others have already solved.
