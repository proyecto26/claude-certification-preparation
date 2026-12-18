# Parallelization workflows

> Source: https://academy.claude.com/courses/building-with-the-claude-api/parallelization-workflows · 3 min

### Video: Parallelization workflows

Let's take a look at another workflow.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: browser-window mock-up titled "Material Designer" with a dashed drop zone holding this text)*

> Drop an image of your part here and we’ll give you an analysis of the best material to build your part out of

We're going to change up our application a little bit this time around. We're still going to ask the user to drag and drop an image of a part onto the screen, but this time we're going to give the user back an analysis, a report that's going to tell the user the best material to build their part out of, depending upon some various criteria. To implement this feature, we might take the user's supplied image and send it off to Claude along with a short prompt.

<!-- diagram from video at 00:24 -->
```mermaid
flowchart LR
    S["Server"] -->|"User Message<br/>Image Block: &lt;Image&gt;<br/>Text Block: Analyze the part in the attached image then decide if it would be best to make it out of a metal, polymer, ceramic, composite, elastomer, or wood."| C["Claude"]
```

And in the prompt, we might ask Claude to decide whether it would be best to make this part out of metal, polymer, ceramic, and so on.

Now, this would probably work, but we are really asking a lot out of Claude in this very simple prompt. For example, we haven't really told Claude any of the real considerations that it should take into account when deciding which material to use. So even though this might work, we might not get the best results. So a natural improvement here would be probably to go back to this prompt and add in a lot more detail.

Maybe tell Claude some of the different scenarios in which it should recommend metal or polymer and so on. So we might end up with a really, really large prompt like this.

<!-- diagram from video at 01:00 -->
*(on screen at 01:00: the same Server to Claude diagram; the "Image Block" still holds "<Image>" and the "Text Block" now holds this long prompt, cut off on the slide with "...")*

```text
Analyze the part in the attached image. Based on the visual cues and your
understanding of material properties, decide if it would be best to make it out of a
metal, polymer, ceramic, composite, elastomer, or wood.

Metal Criteria:
Here's some criteria to decide if the part should be made out of metal:
* High Strength & Stiffness: Does the part need to withstand significant loads
without deforming significantly?
* Durability: Is resistance to wear and tear, impact, and fatigue important?
* Electrical Conductivity: Is it necessary for the part to conduct electricity?
* Thermal Conductivity: Does the part need to efficiently transfer heat?
* High Operating Temperature: Will the part be exposed to high temperatures
during use?
* Machinability: Is intricate shaping or precise tolerances required through
machining processes?
* Magnetic Properties: Is it important for the part to be magnetic or not magnetic?
* Recyclability: Is ease of recycling a priority?

Polymer Criteria:
Here's some criteria to decide if the part should be made out of a polymer:
...
```

We might give some criteria for deciding when to use metal, and then some criteria for deciding when to use polymer, and then repeat with ceramic, composite, elastomere, wood, and so on. We would end up with a really, really large prompt that might end up being a little bit confusing to Claude, because it has to do a lot of analysis and a lot of work inside of one single step.

So this might not lead to the best results. Let me show you a better way to approach implementing this feature. We could decide to make a series of different requests in parallel off to Claude whenever a user initially submits an image.

<!-- diagram from video at 01:30 -->
```mermaid
flowchart LR
    H["Requests in Parallel"]
    S["Server"] -->|"User Message<br/>Image Block: &lt;Image&gt;<br/>Text Block: &lt;Metal Criteria&gt;"| C["Claude"]
    S -->|"User Message<br/>Image Block: &lt;Image&gt;<br/>Text Block: &lt;Polymer Criteria&gt;"| C
    S -->|"User Message<br/>Image Block: &lt;Image&gt;<br/>Text Block: &lt;Ceramic Criteria&gt;"| C
    S -->|"User Message<br/>Image Block: &lt;Image&gt;<br/>Text Block: &lt;Composite Criteria&gt;"| C
```

Each individual request could then include a specialized prompt asking Claude if making this given part would be a good idea using metal, or polymer, or ceramic, or composite, and so on.

So in each separate request, we are asking Claude for the suitability of building this part in one individual material. With this approach, we could specialize each individual prompt for the given material. And now Claude doesn't have to worry about all these different materials. It's really just focused on one individual material at a time.

Now, when we eventually get some responses back from Claude, I'm going to change the structure of this diagram just a little bit so I can fit everything on one screen.

<!-- diagram from video at 02:03 -->
```mermaid
flowchart TB
    M["Metal<br/>criteria"] --> C1["Claude"] --> A1["Analysis<br/>Result"]
    P["Polymer<br/>criteria"] --> C2["Claude"] --> A2["Analysis<br/>Result"]
    CE["Ceramic<br/>criteria"] --> C3["Claude"] --> A3["Analysis<br/>Result"]
    CO["Composite<br/>criteria"] --> C4["Claude"] --> A4["Analysis<br/>Result"]
    A1 --> CL["Claude"]
    A2 --> CL
    A3 --> CL
    A4 --> CL
    CL --> F["Final Material<br/>Recommendation"]
```

So we're going to get back these individual analysis results from Claude. Each one is going to tell us the suitability of building out the given part in, say, metal, polymer, ceramic, composite, and so on. We can then take each of these analysis results and then feed them back into Claude in a follow-up request and ask Claude to consider each of the different analysis results and decide upon a final material to use.

Now Claude doesn't really have to worry about comparing all these different materials up front. Instead, it can just take a look at the analysis results that seem to be the most promising. This is an example of a parallelization workflow.

<!-- diagram from video at 02:42 -->
```mermaid
flowchart TB
    subgraph T["Workflow Type:<br/>Parallelization"]
        B1["Split a single task into multiple sub-tasks"]
        B2["Run the sub-tasks in parallel"]
        B3["Aggregate the results together"]
        B4["The parallelized sub-tasks don’t need to be identical - each can have a specialized prompt, set of tools, etc."]
    end
    U["User Task"] --> P1["Parallelizable<br/>Sub-Task"]
    U --> P2["Parallelizable<br/>Sub-Task"]
    U --> P3["Parallelizable<br/>Sub-Task"]
    P1 --> AG["Aggregator"]
    P2 --> AG
    P3 --> AG
```

The idea behind a parallelization workflow is that we're going to take one task and break it up into multiple different subtasks.

Each of these subtasks can be ran in parallel, so at the same time. We will then take the results from all those different subtasks and then join them all together in a final aggregator step. In our case, the aggregator was this final step with Claude right here.

<!-- diagram from video at 03:00 -->
*(on screen at 03:00: the four-column diagram with "Analysis Result" boxes is shown again, unchanged, with the wide box "Claude" selected)*

So we fed the results of each parallel task into the aggregator, and Claude gave us this final recommendation.

There are several benefits to this workflow. First, it allows Claude to focus on one task at a time. So remember just a moment ago, I told you that we could feed the original image part into Claude with a really large prompt that listed out some criteria for many different material types.

<!-- diagram from video at 03:15 -->
*(on screen at 03:15: the Server to Claude diagram with the very large prompt is shown again, unchanged; before and after it the slide "Workflow Type: Parallelization" is shown again and stays to the end of the video)*

In this scenario, Claude might get a little bit confused or distracted as it tried to consider all the different pros and cons of each material simultaneously.

The second benefit is that we can very easily improve and evaluate the prompts that are being used inside of each subtask. Finally, this flow can generally scale very well. We can add in additional subtasks at any point if we want to without really subtracting from the other subtasks that are being executed.

### Lesson notes

When building AI applications, you'll often encounter tasks that seem simple on the surface but become complex when you try to implement them effectively. Let's explore a powerful pattern called parallelization workflows that can help you break down complex tasks into manageable, focused pieces.

### The Problem with Complex Single Prompts

Imagine you're building a material designer application where users upload images of parts and receive recommendations for the best material to use. Your first instinct might be to send the image to Claude with a simple prompt asking it to choose between metal, polymer, ceramic, composite, elastomer, or wood.

![A single message from the server to Claude with an image block and a text block asking which material suits the part.](images/6134b073c169.jpg)

While this approach might work, you're asking Claude to do a lot of heavy lifting in a single request. Without specific criteria for each material type, the results won't be as reliable as they could be.

You might think to improve this by adding detailed criteria for each material into one massive prompt. But this creates a new problem - Claude has to juggle all these different considerations simultaneously, which can lead to confusion and suboptimal results.

![A single user message from the server to Claude with an image block and a text block of metal then polymer criteria.](images/e330c0e6739a.jpg)

### A Better Approach: Parallelization

Instead of cramming everything into one request, you can split the task into multiple parallel requests. Each request focuses on evaluating the part for a single material type with specialized criteria.

![Four parallel user messages to Claude, each an image block and a text block of metal, polymer, ceramic or composite criteria.](images/63f8f53ec420.jpg)

Here's how it works:

- Send the same image to Claude multiple times simultaneously
- Each request includes specialized criteria for one material (metal criteria, polymer criteria, ceramic criteria, etc.)
- Claude evaluates the part's suitability for each material independently
- Collect all the analysis results and feed them into a final aggregation step

![Four material criteria each go to Claude, and the four analysis results feed one Claude for a final material recommendation.](images/f04eb0e6bb91.jpg)

The final step sends all the individual analysis results back to Claude with a request to compare them and make a final material recommendation.

### How Parallelization Workflows Work

The parallelization pattern follows a simple structure:

![Diagram of one user task splitting into three parallelizable sub-tasks that feed an aggregator, with the steps listed below.](images/a8cc3d1e7acd.jpg)

- **Split a single task into multiple sub-tasks** - Break down the complex decision into focused, specialized evaluations
- **Run the sub-tasks in parallel** - Execute all evaluations simultaneously for faster processing
- **Aggregate the results together** - Combine the specialized analyses into a final decision
- **The parallelized sub-tasks don't need to be identical** - Each can have a specialized prompt, set of tools, or evaluation criteria

### Benefits of This Approach

Parallelization workflows offer several key advantages:

**Focused attention:** Claude can concentrate on one specific aspect at a time rather than trying to balance multiple competing considerations simultaneously. This leads to more thorough and accurate analysis for each material type.

**Easier optimization:** You can improve and test the prompts for each material evaluation independently. If your metal analysis isn't working well, you can refine just that prompt without affecting the others.

**Better scalability:** Adding new materials to evaluate is straightforward - just add another parallel request. You don't need to rewrite existing prompts or worry about how the new criteria might interfere with existing ones.

**Improved reliability:** By breaking down the complex task, you reduce the cognitive load on the AI model and get more consistent, reliable results.

### When to Use Parallelization

This pattern works well when you have a complex decision that can be broken down into independent evaluations. Look for situations where you're asking an AI to consider multiple criteria, compare several options, or make decisions that involve different domains of expertise.

The key is identifying tasks that can be meaningfully separated - each parallel sub-task should be able to operate independently and contribute a distinct piece of analysis to the final decision.
