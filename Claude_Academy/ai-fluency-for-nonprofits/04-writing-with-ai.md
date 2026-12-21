# Writing with AI

> Source: https://academy.claude.com/courses/ai-fluency-for-nonprofits/writing-with-ai · 30 min

**By the end, you'll be able to:**

- Apply Description skills to craft clear, context-rich prompts that guide AI to create or improve written materials aligned with your nonprofit's mission and audience needs
- Apply Discernment skills to evaluate AI-generated written materials for accuracy, appropriateness, and alignment with your organizational values and communication standards

### Video: Writing with AI

<!-- visual at 00:00, 00:15 skipped: Anthropic logo, title card and presenter lower-third -->

Almost by definition, human issues are the heart of most non-profits' missions, whether it's directly supporting people in need, protecting the environments they live in, or performing research or advocacy on their behalf. So naturally, when writing for a non-profit organization, human connection is essential.

<!-- diagram from video at 00:31 -->
```mermaid
flowchart LR
  T["Description-Discernment loop"]
  A["Description"] -.- B["Discernment"]
  B -.- A
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B dim
```

<!-- diagram from video at 00:33 -->
```mermaid
flowchart LR
  T["Description-Discernment loop"]
  A["Description"] --> B["Discernment"]
  B -.- A
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B dim
```

We'll consider how to work with AI in a way that supports that connection and authenticity while still saving you time and energy.

Quick reminder here: the description discernment loop is how you work with AI day to day.

<!-- diagram from video at 00:34, 00:42 -->
```mermaid
flowchart LR
  T["Description-Discernment loop"]
  A["Description"] --> B["Discernment"]
  B --> A
```

<!-- diagram from video at 00:46, 00:47 -->
```mermaid
flowchart TD
  T["Description-Discernment loop"]
  A["Describe"]
  B["Evaluate"]
  C["Refine"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B,C dim
```

You describe what you want, evaluate what you get, then refine your next request.

<!-- diagram from video at 00:48 -->
```mermaid
flowchart TD
  T["Description-Discernment loop"]
  A["Describe"]
  B["Evaluate"]
  C["Refine"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

<!-- diagram from video at 00:50 -->
```mermaid
flowchart TD
  T["Description-Discernment loop"]
  A["Describe"]
  B["Evaluate"]
  C["Refine"]
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

<!-- diagram from video at 00:52 -->
```mermaid
flowchart TD
  T["Description-Discernment loop"]
  A["Describe"]
  B["Evaluate"]
  C["Refine"]
```

For writing, this means drafting, then working section by section to get something you'd actually submit.

<!-- diagram from video at 00:55 -->
```mermaid
flowchart TD
  T["Description-Discernment loop"]
  A["Drafting"]
  B["Evaluate"]
  C["Refine"]
```

<!-- diagram from video at 00:57 -->
```mermaid
flowchart TD
  T["Description-Discernment loop"]
  A["Drafting"]
  B["Working"]
  C["Refine"]
```

<!-- diagram from video at 00:58 -->
```mermaid
flowchart TD
  T["Description-Discernment loop"]
  A["Drafting"]
  B["Working"]
  C["Submit"]
```

It assumes you've already considered whether this task can be delegated to AI and how.

So let's dive into a meaty topic: grant writing. It's one of the biggest challenges non-profit leaders face, especially when there's a tight deadline. You need to move fast, but you also need to represent your organization well and demonstrate genuine capacity to use donor funds in a worthy way.

Here's our hypothetical situation. A severe ice storm just hit Detroit, taking down over 15,000 trees across the city. The damage is the worst in lower-income neighborhoods that already had less tree canopy coverage. Detroit's Office of Sustainability just announced emergency funding: $50,000 grants for rapid tree replacement and debris management. Priority goes to organizations serving environmental justice communities. Proposals due in 48 hours.

James runs Green Detroit Coalition, a small environmental justice organization that's been working on equitable urban forestry for eight years.

<!-- diagram from video at 01:54 -->
```mermaid
flowchart TD
  subgraph G["Grant writing scenario — Green Detroit Coalition"]
    A["Small environmental justice org with 8 years of experience."]
    B["The organization matches the grant requirements but never faces an emergency of this scale before."]
    C["Working with AI to create a compelling proposal that represents the organization and convince donors."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B,C dim
```

<!-- diagram from video at 01:56 -->
```mermaid
flowchart TD
  subgraph G["Grant writing scenario — Green Detroit Coalition"]
    A["Small environmental justice org with 8 years of experience."]
    B["The organization matches the grant requirements but never faces an emergency of this scale before."]
    C["Working with AI to create a compelling proposal that represents the organization and convince donors."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

They've done tree plantings before, but never an emergency response at this scale.

<!-- diagram from video at 02:04, 02:07 -->
```mermaid
flowchart TD
  subgraph G["Grant writing scenario — Green Detroit Coalition"]
    A["Small environmental justice org with 8 years of experience."]
    B["The organization matches the grant requirements but never faces an emergency of this scale before."]
    C["Working with AI to create a compelling proposal that represents the organization and convince donors."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

James knows they can do this work, but he needs to write a compelling proposal fast so he can get back to the all-hands-on-deck work his team is doing to support the recovery.

<!-- diagram from video at 02:10 -->
```mermaid
flowchart TD
  subgraph G["Grant writing scenario — Green Detroit Coalition"]
    A["Small environmental justice org with 8 years of experience."]
    B["The organization matches the grant requirements but never faces an emergency of this scale before."]
    C["Working with AI to create a compelling proposal that represents the organization and convince donors."]
  end
```

So where should James begin? The description delegation loop holds the answer. Let's look at how James might craft his initial prompt.

He'll start with a product description. He's clear about what he's asking for: four specific sections, a thousand words total, covering capacity, approach, timeline, and environmental justice. Then comes the process. James guides how he wants AI to approach this, but he doesn't just describe it. He's giving AI examples to follow, like past grant proposals, and brand elements to consider, like his mission one-pager. This way, when he tells AI to learn their voice, tone, and strengths before starting on the writing, AI can actually do it.

Finally, James specifies the performance considerations. The final result must be confident but community-focused, data-driven but always centering residents' perspectives, and doing so in an ethical way. He's explicit about what environmental justice means for Green Detroit Coalition. It's about power sharing and community decision-making, not just planting trees.

<!-- diagram from video at 02:26, 02:30 -->
*(on screen at 03:22, James's prompt in Claude (typed from 02:30 on the "Hi James, how are you?" home screen, which appears at 02:26; sent at 03:24), with an uploaded proposal and mission one-pager)*
> I need to write a 1,000 word proposal with four sections: (1) Our organizational capacity and why we're suited for this work, (2) Our approach to community centered emergency response, (3) Implementation timeline and logistics, (4) How this advances environmental justice

> Grant specifics: $50,000 for ice storm tree replacement and debris management in neighborhoods below 20% tree canopy coverage. We need to demonstrate capacity to plant 200 trees within 4 months and manage debris removal

> I've uploaded a previous successful proposal as well as our mission one-pager -- use these to understand our format and organizational voice. Structure the proposal to lead with our strongest assets and emphasize that we already have relationships with neighborhoods affected.

> Match the tone from the uploaded proposal -- confident but community focused, data driven but centered on resident's voices. These should sound like us!

This thoughtful setup gives AI enough context to generate a useful first draft—not perfect, but solid enough to refine through the discernment loop.

<!-- on-screen at 03:24, 03:28 -->
*(on screen at 03:28, the chat "Ice storm tree replacement grant proposal": James's sent prompt, collapsed under "Show more", then Claude's first reply and a tool step)*
> I'll create a grant proposal that matches your organization's voice and approach. Let me review your documents first to understand your tone and track record.

> Reading the uploaded proposal to understand organizational voice, format, and approach

<!-- on-screen at 03:32 -->
*(on screen at 03:32, Claude starts writing the document; the code box is cut off mid-line)*
> Perfect - I can see both documents. Now I'll create your ice storm emergency response proposal, matching the confident, community-centered tone and leading with your strongest qualifications.

> Creating the ice storm tree replacement and debris manag…

> Ice_Storm_Emergency_Response_Proposal…

```text
2847 Grand River Avenue, Detroit, MI 48208 | (313) 555-0147

Ice Storm Emergency Response and Tree Replacement Project
Proposal for $50,000 Emergency Relief Funding | October 2025

Funding request: $50,000
Project duration: 4 months
Trees to be planted: 200 native, climate-resilient species
Debris management: 15 priority bl
```

There's one thing that's important to call out here. Giving AI examples of past work and style through uploaded documents is essential for information-rich, high-quality writing. As you build your collaborative environment with AI, you'll have many tools at your disposal to give AI context. In Claude, you might have projects, connectors, or styles. Other tools will have their own variations. Use them.

Okay, back to James. We've got a first draft.

<!-- diagram from video at 04:00 -->
*(on screen at 04:00–04:10, Claude's first draft in the chat "Ice storm tree replacement grant proposal"; the top of the response is scrolled out of view)*

> 2. Community-centered emergency response approach
> 3. Implementation timeline and logistics (4-month timeline for 200 trees and debris removal)
> 4. How this advances environmental justice

> **Tone and voice:** I matched the confident, community-focused style from your uploaded Eastside Canopy proposal—data-driven but centered on residents' voices, with phrases like "we're not experts on what the eastside needs—residents are" and "this isn't theoretical capacity—it's demonstrated ability."

> **Formatting:** Professional Word document with your organization's header, green section headings, and justified text that mirrors your previous successful proposal format.

> The proposal emphasizes that you were already working in the hardest-hit neighborhoods before the storm, can start immediately, and are resourcing (not "helping") communities to execute their own identified priorities.

> Ice storm emergency response proposal

*(Document · DOCX)*

<!-- on-screen at 04:10 -->
*(on screen at 04:10, the document opens in a pane beside the chat at the top of page 1, with the same header and summary rows shown again at 05:15; it then scrolls down through all four sections while the narration continues)*
> Green Detroit Coalition

> Ice Storm Emergency Response and Tree Replacement Project

Time for discernment. Discernment tells us to review the AI output thoughtfully, looking for product, process, and performance gaps. Different models have different capabilities and limitations, but looking for factual errors, lapses in reasoning, or communication patterns is a good place to start.

Here, that might look like asking: Do the specific grant details look correct? Did AI consider the voice, tone, and structure from the uploaded context? Does it align to the organizational values outlined in the mission document? Does this reflect our actual capacity, or make any false assumptions?

In this case, James might notice that the organizational capacity section undersells their existing relationships. Similarly, it looks like timeline doesn't account for community input before selecting planting sites—a process error.

Now the loop begins again. James can go back and forth with AI, requesting revisions, giving direction, and discerning again based on the output.

<!-- diagram from video at 05:02 -->
*(on screen at 05:02, the document "Ice storm emergency response proposal · DOCX" open beside the chat, scrolled to its first section; the page badge reads "Page 1 / 4")*

| | |
|---|---|
| Trees to be planted: | 200 native, climate-resilient species |
| Debris management: | 15 priority blocks in sub-20% canopy neighborhoods |
| Community partners: | Osborn Neighborhood Alliance, Eastside Community Network, Brightmoor Alliance |

**Organizational capacity and why we're suited for this work**

> When the ice storm hit Detroit last month, we were already on the ground in the hardest-hit neighborhoods—not as disaster responders, but as trusted partners who've been showing up for years. That's why we're the right organization for this emergency response work.

> For eight years, Green Detroit Coalition has worked in the exact communities this storm devastated: eastside blocks where tree canopy was already below 20%, where residents were already experiencing environmental injustice, and where this disaster compounded existing vulnerabilities. We know these streets because we've planted on them. We know these residents because we've listened to them through hundreds of porch conversations, community meetings, and tree care workshops.

> Our emergency response capacity is built on proven systems. We've planted 2,400 trees across Detroit's environmental justice communities with 94% survival rates. We've trained and employed 35 local residents as planting crew members, with 23 securing full-time employment in green infrastructure. Our partnerships with twelve neighborhood associations aren't new relationships we're scrambling to build—they're established collaborations where trust and communication channels already exist.

> We can start work immediately because the infrastructure for community engagement already exists. Our crew members live in affected neighborhoods. Our community partners have already identified priority blocks. We maintain relationships with three native tree nurseries and can

*(Page 1 / 4; the next page continues)*

> secure stock on short timelines. Our equipment is ready. We have existing contracts with debris hauling services. This isn't theoretical capacity—it's demonstrated ability to do exactly what this moment requires.

<!-- diagram from video at 05:03 -->
*(on screen at 05:03–05:18, James's revision request, typed and then sent)*

> This is great but I think we can lean into our mission more, especially as it relates to our organizational capacity. Can you emphasize the greater good here? I'd also like to see what this would look like if it was about half the length.

<!-- diagram from video at 05:15 -->
*(on screen at 05:15, the document "Ice storm emergency response proposal · DOCX" scrolled back to the top of page 1)*

**Green Detroit Coalition**

2847 Grand River Avenue, Detroit, MI 48208 | (313) 555-0147

**Ice Storm Emergency Response and Tree Replacement Project**

*Proposal for $50,000 Emergency Relief Funding | October 2025*

| | |
|---|---|
| Funding request: | $50,000 |
| Project duration: | 4 months |
| Trees to be planted: | 200 native, climate-resilient species |
| Debris management: | 15 priority blocks in sub-20% canopy neighborhoods |
| Community partners: | Osborn Neighborhood Alliance, Eastside Community Network, Brightmoor Alliance |

**Organizational capacity and why we're suited for this work**

> When the ice storm hit Detroit last month, we were already on the ground in the hardest-hit neighborhoods—not as disaster responders, but as trusted partners who've been showing up for years. That's why we're the right organization for this emergency response work.

> For eight years, Green Detroit Coalition has worked in the exact communities this storm devastated: eastside blocks where tree canopy was already below 20%, where residents were already experiencing environmental injustice, and where this disaster compounded existing vulnerabilities. We know these streets because we've planted on them. We know these residents because we've listened to them through hundreds of porch conversations, community meetings, and tree care workshops.

> Our emergency response capacity is built on proven systems. We've planted 2,400 trees across Detroit's environmental justice communities with 94% survival rates. We've trained and employed 35 local residents as planting crew members, with 23 securing full-time employment in green infrastructure. Our partnerships with twelve neighborhood associations aren't new relationships we're scrambling to build—they're established collaborations where trust and communication channels already exist.

<!-- diagram from video at 05:18 -->
*(on screen at 05:18, a brief scroll past Claude's work on the revision; the document pane shows "Loading page 1…")*

```text
Fixing the apostrophe syntax error                      +2 -2      create_proposal.py
Fixing all apostrophes in the section content to u...   +17 -17    create_proposal.py
Let me recreate this file using triple quotes to handle apostrophes more cleanly:
1 step
Creating Python script with proper string handling for apost...      create_proposal.py
Running the script to generate the Word document
Perfect! Let me verify the document was created and check its word count:
Verifying the Word document was created
Checking the word count of the document
The document is a bit longer than requested. Let me create a more concise version that hits closer to 1,000 words while maintaining all four sections:
4 steps
Creating the condensed version of the proposal
```

This back-and-forth between human and AI builds what we call a cognitive environment, and it helps align AI to your specific needs. Eventually, after several turns, he'll likely decide it's time to finish up on his own. After all, he just wanted to delegate the first draft to AI. The final touches are going to be all him.

Let's recap. Here's a few strategies that made this process effective.

<!-- diagram from video at 05:33 -->
```mermaid
flowchart TD
  subgraph K["Key strategies"]
    A["Upload past successful proposals → Help AI understand your organization's voice and approach."]
    B["Inject the details AI can't know → Your track record, your partnerships, your staff expertise, your actual community relationships."]
    C["Be specific in your revisions → Instead of #quot;make this compelling,#quot; say #quot;add these specific details about our community relationships.#quot;"]
    D["Let your expertise guide every revision → AI helps you write faster, but you're shaping the substance."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B,C,D dim
```

Upload past successful proposals to help AI understand your organization's voice and approach.

<!-- diagram from video at 05:42 -->
```mermaid
flowchart TD
  subgraph K["Key strategies"]
    A["Upload past successful proposals → Help AI understand your organization's voice and approach."]
    B["Inject the details AI can't know → Your track record, your partnerships, your staff expertise, your actual community relationships."]
    C["Be specific in your revisions → Instead of #quot;make this compelling,#quot; say #quot;add these specific details about our community relationships.#quot;"]
    D["Let your expertise guide every revision → AI helps you write faster, but you're shaping the substance."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C,D dim
```

This saves time and improves authenticity. This is a mix of product and process description. Inject the details AI can't know: your track record, your partnerships, your staff expertise, your actual community relationships.

<!-- diagram from video at 05:52 -->
```mermaid
flowchart TD
  subgraph K["Key strategies"]
    A["Upload past successful proposals → Help AI understand your organization's voice and approach."]
    B["Inject the details AI can't know → Your track record, your partnerships, your staff expertise, your actual community relationships."]
    C["Be specific in your revisions → Instead of #quot;make this compelling,#quot; say #quot;add these specific details about our community relationships.#quot;"]
    D["Let your expertise guide every revision → AI helps you write faster, but you're shaping the substance."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C,D dim
```

Be specific in your revisions.

<!-- diagram from video at 06:02 -->
```mermaid
flowchart TD
  subgraph K["Key strategies"]
    A["Upload past successful proposals → Help AI understand your organization's voice and approach."]
    B["Inject the details AI can't know → Your track record, your partnerships, your staff expertise, your actual community relationships."]
    C["Be specific in your revisions → Instead of #quot;make this compelling,#quot; say #quot;add these specific details about our community relationships.#quot;"]
    D["Let your expertise guide every revision → AI helps you write faster, but you're shaping the substance."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class D dim
```

Instead of "make this compelling," say "add these specific details about our community relationships." Let your expertise guide every revision.

<!-- diagram from video at 06:11 -->
```mermaid
flowchart TD
  subgraph K["Key strategies"]
    A["Upload past successful proposals → Help AI understand your organization's voice and approach."]
    B["Inject the details AI can't know → Your track record, your partnerships, your staff expertise, your actual community relationships."]
    C["Be specific in your revisions → Instead of #quot;make this compelling,#quot; say #quot;add these specific details about our community relationships.#quot;"]
    D["Let your expertise guide every revision → AI helps you write faster, but you're shaping the substance."]
  end
```

AI helps you write faster, but you're shaping the substance.

After all, this is James's proposal, not AI's. He provided the relationships, the track record, the community-centered approach. AI helped him articulate it clearly under time pressure, but when he submits this, he can stand behind every word because he applied discernment throughout—verifying claims, ensuring authenticity, taking full ownership, feeling confident that his proposal supports the community he's serving.

<!-- visual at 06:46, 07:14 skipped: "UP NEXT: Understanding Privacy and Data" card and GivingTuesday/Anthropic end card -->

**Summary:** This video demonstrates the Description-Discernment loop applied to writing,
with a focus on maintaining authenticity and human connection. You'll follow
James, who runs a small environmental justice organization, as he uses AI to
write an emergency grant proposal under a 48-hour deadline. The video shows
how to provide rich context through uploaded documents, guide AI's approach
with specific instructions, and iterate through discernment to create a
proposal he can stand behind.

> **Update:** This video mentions styles, which the Claude apps no longer have. To give Claude lasting context, use [instructions, projects, or skills](https://support.claude.com/en/articles/10185728-understanding-claude-s-personalization-features).

### Key takeaways

- **Upload past successful work** to help AI understand your organization's voice and approach—this saves time and improves authenticity
- **Inject the details AI can't know** : your track record, partnerships, staff expertise, and actual community relationships
- **Be specific in your revisions** : Instead of "make this more compelling," say "add these specific details about our community relationships"
- **Let your expertise guide every revision** : AI helps you write faster, but you're shaping the substance
- **Build a cognitive environment** : The back-and-forth between human and AI helps align the tool to your specific needs over time
- **Own the final result** : When you submit work created with AI assistance, you should be able to stand behind every word because you applied discernment throughout

### Exercises

Exercise 1

Exercise 2

#### Grant proposal

This exercise helps you practice using Description and Discernment to create high-stakes fundraising content that authentically represents your organization.

**Part I: Self-reflection**

Select a program or initiative you need funding for. Craft a writing prompt that includes:

- The grant opportunity and what the funder cares about
- Your program's key details (who, what, where, outcomes)
- Your organization's voice and values
- Specific requirements (word count, required elements, tone)
- What makes your approach unique or effective

**Part II: Collaboration**

Share your prompt with AI and review the draft. Apply Discernment:

- Verify all data points and outcomes claimed are accurate
- Check if the language reflects your organization's actual voice or sounds generic
- Identify any deficit-based framing or problematic language about beneficiaries
- Assess whether it addresses the funder's priorities or just describes your program
- Note what's missing that only you know about your work

**Part III: Reflection**

- What context did you initially forget to include that would have improved the draft?
- What would you revise in your prompt to better capture your organization's unique approach?
- Which parts of the AI draft are usable versus which need complete rewriting?

**Stretch goal** : Iterate on your prompt with specific feedback about tone or framing issues you identified, then compare the two versions to see how description improvements affected output quality.

*(interactive: all states captured from the page)*

#### Exercise 2

**Social media posts**

This exercise applies Description and Discernment to content that requires capturing your organization's authentic voice for public audiences.

**Part I: Self-reflection**

Choose your content goal:

- Highlight a program impact or success story
- Promote an upcoming event or campaign
- Share educational content related to your mission
- Thank donors or volunteers

Craft a writing prompt that includes:

- Platform and format (Instagram carousel, LinkedIn post, Facebook story, etc.)
- Your audience and what motivates them
- Key message and call-to-action
- Your organization's social media voice (professional, playful, activist, etc.)
- Any visual elements needed (infographic data, quote graphic, photo description)
- Constraints (character limits, hashtag strategy, accessibility requirements)

**Part II: Collaboration**

Share your prompt with AI and review the content. Apply Discernment:

- Check if the tone matches how your organization actually communicates
- Verify any statistics or claims are accurate and current
- Assess if language respects the dignity of people you serve
- Evaluate visual suggestions for accessibility (alt text, color contrast if applicable)
- Consider whether this content would resonate with your actual followers or feels generic

**Part III: Reflection**

- Did your prompt capture what makes your organization's social media voice distinctive?
- What elements of the draft would you keep versus rewrite completely?
- If you requested a visualization, does it tell the right story for your audience?

**Stretch goal**: Ask AI to create 3 variations for different platforms (Instagram, LinkedIn, Twitter/X) and evaluate how well it adapted the core message to each platform's audience and norms.

### Lesson reflection

- How did uploading past work or providing detailed context change the quality of AI's writing output?
- What strategies will you use to maintain your organization's authentic voice when writing with AI?
