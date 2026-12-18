# Parallelization workflows

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/parallelization-workflows · 3 min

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

When building AI applications, you'll often encounter tasks that seem straightforward but become complex when you try to handle everything in a single request. Let's explore a workflow pattern that can help you break down complex tasks and get better results from Claude.

### The Problem with Complex Single Requests

Imagine you're building a material designer application where users upload images of parts and get recommendations for the best material to use. Your first instinct might be to send the image to Claude with a simple prompt asking it to choose between metal, polymer, ceramic, composite, elastomer, or wood.

![Material Designer page with a dashed area that says to drop an image of your part for an analysis of the best material.](images/b5e0a4935662.png)

This basic approach might work, but you're asking Claude to do a lot of analysis without giving it proper guidance. A natural improvement would be to expand the prompt with detailed criteria for each material type.

![User message to Claude: an image block plus a text block of eight metal criteria, then the start of polymer criteria.](images/27bfff2b10cf.png)

However, this creates a new problem: you end up with an enormous prompt that can confuse Claude because it has to juggle multiple complex analyses simultaneously. The model might get distracted trying to consider all the different pros and cons of each material at once.

### A Better Approach: Parallelization

Instead of cramming everything into one request, you can split the task into multiple specialized requests that run in parallel. Here's how it works:

![Four parallel requests to Claude, each a user message with the image plus metal, polymer, ceramic or composite criteria.](images/8255a868f703.png)

Send the same image to Claude multiple times, but with different specialized prompts. Each request focuses on evaluating the part for just one material type:

- One request analyzes suitability for metal
- Another evaluates polymer options
- A third considers ceramic materials
- And so on for each material type

Each prompt can be highly specialized for its specific material, including relevant criteria like strength requirements, temperature resistance, or manufacturing constraints.

### Aggregating the Results

Once you receive all the individual analysis results, you make a final request to Claude that acts as an aggregator. This request takes all the specialized analyses and asks Claude to compare them and make a final recommendation.

![Metal, polymer, ceramic and composite analysis results feed one Claude that gives the final material recommendation.](images/f0acc22d971a.png)

Now Claude doesn't need to worry about comparing materials from scratch. Instead, it can focus on evaluating the analysis results and identifying the most promising option based on the detailed evaluations you've already gathered.

### The Parallelization Pattern

This approach follows a general pattern called parallelization workflow:

![Parallelization workflow diagram in which a user task splits into three parallelizable sub-tasks feeding an aggregator.](images/932c5d0b1ab9.png)

1. **Split** a single complex task into multiple specialized sub-tasks
2. **Run** the sub-tasks in parallel (simultaneously)
3. **Aggregate** the results together in a final step

The key insight is that the parallelized sub-tasks don't need to be identical. Each can have a specialized prompt, different tools, or unique approaches tailored to its specific purpose.

### Benefits of Parallelization

This workflow pattern offers several advantages:

- **Focused attention:** Claude can concentrate on one specific analysis at a time instead of juggling multiple complex considerations
- **Easier optimization:** You can improve and test the prompt for each sub-task independently
- **Better scalability:** Adding new material types or criteria doesn't complicate existing sub-tasks
- **Faster execution:** Since the sub-tasks run in parallel, the total time is often less than a sequential approach

### When to Use This Pattern

Parallelization works well when you have a complex task that can be broken down into independent sub-problems. Look for situations where you're asking Claude to consider multiple options, perform several types of analysis, or handle different aspects of the same problem simultaneously.

The pattern is especially useful when each sub-task benefits from specialized prompting or when you want to ensure thorough coverage of different possibilities without overwhelming the model with too much complexity at once.
