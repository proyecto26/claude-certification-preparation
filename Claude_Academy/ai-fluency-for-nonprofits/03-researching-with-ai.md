# Researching with AI

> Source: https://academy.claude.com/courses/ai-fluency-for-nonprofits/researching-with-ai · 30 min

**By the end, you'll be able to:**

- Use Description skills to craft effective prompts that direct AI to gather and synthesize information relevant to your nonprofit work
- Use Discernment skills to evaluate AI-generated research for accuracy, relevance, and appropriateness to your nonprofit context

### Video: Researching with AI

<!-- visual at 00:00, 00:15 skipped: Anthropic logo, title card and presenter lower-third -->

Non-profit leaders spend huge amounts of time gathering information about policies, funding opportunities, community needs, and best practices. AI can dramatically accelerate this process, but only if you know how to guide it effectively and evaluate what it gives you.

We're called that the description discernment loop guides the day-to-day interactions with AI.

<!-- diagram from video at 00:40 -->
```mermaid
flowchart LR
  A["Ask AI"] -.- B["Evaluate results"]
  B -.- A
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B dim
```

<!-- diagram from video at 00:42 -->
```mermaid
flowchart LR
  A["Ask AI"] -.- B["Evaluate results"]
  B -.- A
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B dim
```

It's basically you ask AI something, check if what you got back is actually useful and accurate, and then use what you learned to ask better questions.

<!-- diagram from video at 00:45 -->
```mermaid
flowchart LR
  A["Ask AI"] --> B["Evaluate results"]
  B -.- A
```

<!-- diagram from video at 00:50 -->
```mermaid
flowchart LR
  A["Ask AI"] --> B["Evaluate results"]
  B --> A
```

You keep going back and forth like this until you're confident that what you've created accomplishes your goal. But let's not just talk about it. Let's see it in practice.

Here's our hypothetical situation.

<!-- diagram from video at 00:58, 01:00 -->
```mermaid
flowchart TD
  subgraph R["Research scenario — Moss and Momentum"]
    A["Operates emergency shelters and transitional housing in Portland."]
    B["They're expanding to Seattle and need a broad understanding of the ecosystem to get started."]
    C["Working with AI to create a report on the state of Seattle housing for low income individuals."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B,C dim
```

Moss and Momentum has been operating emergency shelters and transitional housing in Portland for 15 years.

<!-- diagram from video at 01:02 -->
```mermaid
flowchart TD
  subgraph R["Research scenario — Moss and Momentum"]
    A["Operates emergency shelters and transitional housing in Portland."]
    B["They're expanding to Seattle and need a broad understanding of the ecosystem to get started."]
    C["Working with AI to create a report on the state of Seattle housing for low income individuals."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

They've built deep expertise and strong community relationships. Their executive director, Maria, is looking to expand into Seattle, a new city with different policies, different funding streams, different tenant protection laws.

<!-- diagram from video at 01:10 -->
```mermaid
flowchart TD
  subgraph R["Research scenario — Moss and Momentum"]
    A["Operates emergency shelters and transitional housing in Portland."]
    B["They're expanding to Seattle and need a broad understanding of the ecosystem to get started."]
    C["Working with AI to create a report on the state of Seattle housing for low income individuals."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

And she's looking for practical, up-to-date information. What programs exist? How do they work? What does this mean for the families that they serve? Are there funding opportunities that they should pursue? Compliance requirements they need to understand?

For the purposes of this example, we'll assume that she has worked through delegation and diligence considerations and is planning to work with AI to create a report on the state of Seattle housing for low-income individuals that they will later use to inform their expansion strategy.

<!-- diagram from video at 01:34 -->
```mermaid
flowchart TD
  subgraph R["Research scenario — Moss and Momentum"]
    A["Operates emergency shelters and transitional housing in Portland."]
    B["They're expanding to Seattle and need a broad understanding of the ecosystem to get started."]
    C["Working with AI to create a report on the state of Seattle housing for low income individuals."]
  end
```

So let's start with description—how Maria communicates with AI to guide her research. She could start with something generic like "tell me about Seattle housing policy," but she'll get an equally generic response.

<!-- diagram from video at 01:56 -->
*(on screen at 01:56, Claude home screen)*

**Good morning, Maria**

> Tell me about Seattle's housing policy

<!-- diagram from video at 02:00, 02:03 -->
*(on screen at 02:00–02:03, generic prompt in Claude; chat titled "Seattle housing policy overview")*

**Tell me about Seattle's housing policy**

> I can search for current information about Seattle's housing policy. Let me do that for you.

> Searching the web

> Seattle housing policy 2024 2025

> Based on my knowledge through January 2025, I can tell you about Seattle's housing policy landscape, though things may have evolved since then:

> **Key Housing Policy Elements:**

> **Zoning Reforms** Seattle has been at the forefront of residential zoning reform. The city passed its "One Seattle Comprehensive Plan" which significantly expanded where multifamily housing can be built, moving away from single-family-only zoning in most neighborhoods. This aimed to increase housing supply and affordability.

> **Mandatory Housing Affordability (MHA)** This program requires developer

*(editor: the answer is cut off here on screen)*

Instead, consider what this challenge might look like if she applied AI fluency.

<!-- diagram from video at 02:04 -->
*(on screen at 02:04, the home screen "Evening, Maria" with the model picker "Sonnet 4.5"; Maria starts typing the prompt shown complete at 02:40 below)*

Starting with product description, Maria should define exactly what she wants: a policy landscape overview organized around specific topics like assistance programs, legislation, compliance, and funding. Then, guiding how AI should approach this. Ask it to focus on recent changes, like the last two years, specific income thresholds, and even request comparisons to Portland system where relevant. Finally, she considers performance. The tone she set is practical and mission-focused. She's not asking for academic analysis. She wants actionable information that connects directly to serving families experiencing homelessness.

<!-- diagram from video at 02:40 -->
*(on screen at 02:40, Maria's prompt in Claude, model Sonnet 4.5)*
> I'm the executive director of Moss & Momentum, a nonprofit that provides emergency shelter and transitional services for low income families experiencing homelessness. We've operated successfully in Portland, Oregon for 15 years and are now expanding into Seattle, Washington.
>
> I need to understand Seattle's current housing policy landscape as it relates to our work. Specifically, I need information about:
> - Key city and county housing assistance programs
> - Recent tenant protection legislation
> - Compliance requirements for organizations operating transitional housing
> - Available funding streams from city, county, and state sources
>
> Focus on any changes from the past two years and upcoming deadlines for 2026 plus policies that apply to families under 30% AMI. Since I'm coming from Portland, help me understand what's the same and what's different. Our families typically need 6-12 months of housing stability plus wraparound services. We want to know what opportunities or challenges we should anticipate.

<!-- on-screen at 02:44 -->
*(on screen at 02:44, the prompt has just been sent; the chat is still titled "Untitled", the prompt shows as the user message with Claude's spinner below it, and the input reads "How can I help you today?")*

And a quick pro tip: if you have a lot of information to share, try dictating or uploading content to establish this context faster.

<!-- diagram from video at 02:56, 03:00 -->
*(on screen at 02:56–03:00, chat "Nonprofit expansion to Seattle housing services")*

> I'll research Seattle's current housing policy landscape for you, focusing on recent changes and how they compare to Portland's framework. Let me gather comprehensive information about programs, legislation, compliance requirements, and funding opportunities.

> Searching the web

> Seattle housing assistance programs families 2024 2025

Now, let's watch as AI provides a comprehensive response covering Seattle's major housing programs, recent tenant protection laws, and available funding sources.

<!-- on-screen at 03:01 -->
*(on screen at 03:01, the steps box keeps changing while Claude searches; three successive states)*

> 1 step

> Seattle tenant protection laws 2024 2025 eviction · 10 results

> Searching the web

> 2 steps

> Seattle transitional housing regulations compliance requirements 2025 · 10 results

> Searching the web

> 4 steps

> Portland Seattle housing policy comparison tenant protections · 10 results

> Searching the web

<!-- on-screen at 03:05 -->
*(on screen at 03:05–03:12, Claude's response streaming and scrolling in the chat "Nonprofit expansion to Seattle housing services", continued from the block above; bracketed names are the source chips shown after a claim; the shot fades out while the last line is still being written, so the text is cut off there (its last words were read from a frame already half faded))*

> 4 steps

> Portland Seattle housing policy comparison tenant protections · 10 results

> Washington state housing trust fund 2026 nonprofit housing providers · 10 results

> Based on my research, I can provide you with a comprehensive overview of Seattle's housing policy landscape and how it compares to Portland. Here's what you need to know:

> **KEY CITY & COUNTY HOUSING ASSISTANCE PROGRAMS**

> **Emergency Rental Assistance (Major 2025-2026 Investment)** Seattle's rental assistance programs have nearly doubled from $6 million annually in 2023-2024 to approximately $11 million in 2025, with Mayor Harrell proposing $4 million in new ongoing annual rental assistance as part of a total $11.5 million investment strategy for 2026 [City of Seattle] [Seattle.gov]. This is critical timing given your families' needs for 6-12 month stability.

> **King County Housing Stability Project** The Housing Stability Project serves residents experiencing short-term crises and maintains a 92% success rate in helping households regain housing stability, with income limits at 50% AMI [YWCA Works]. However, this may not directly align with your 30% AMI population.

> **Seattle Housing Authority** SHA recently changed its Housing Choice Voucher application process to an ongoing rolling application system, replacing the previous periodic lottery system [West Seattle Blog]. This continuous access could benefit your transitioning families.

> **Major Funding Context & Challenges** The King County Regional Homelessness Authority (KCRHA) budget decreased 20% from $249.1 million in 2024 to $206.87 million in 2025, primarily due to reductions in federal HUD Continuum of Care funding (66% decrease) and state encampment resolution program funding [The Center Square]. KCRHA faces a projected $4.7 million budget shortfall in 2026 and plans a 22% workforce reduction [The Black Chronicle].

> **RECENT TENANT PROTECTION LEGISLATION (2023-2025)**

> **Seattle's Just Cause Eviction Ordinance** Seattle requires landlords to have just cause reasons to terminate tenancy or evict month-to-month tenants, with 18 total just causes listed (recently expanded from 16) [Tenants Union] [Solid Ground]. This is **more protective than Portland**, which relies primarily on Oregon's statewide protections.

> **Rent Increase Notice Requirements** Seattle requires 180 days' notice for any housing cost increase, and increases of 10% or more in any 12-month period require service of an Economic Displacement Relocation Assistance (EDRA) notice [Seattle.gov] [Steadily]. **Portland requires only 90 days' notice** currently, though advocates are pushing to double this to six months [Street Roots].

> **Relocation Assistance** Seattle requires relocation assistance for rent increases of 10% or more within 12 months [Seattle.gov], while Portland currently has the same 10% threshold but advocates are pushing to lower it to 5% [Street Roots].

> **No Rent Control** Washington State banned rent control in 1981 through the Rent Control Preemption Act, though a new bill filed in January 2025 proposes a 7% cap on yearly rent increases [Propertymanagersseattle]. Oregon has statewide rent control, giving Portland a different framework.

> **Right to Counsel** Seattle provides renters who cannot afford an attorney the right to free legal representation in eviction lawsuits [Waproplaw]. Portland is still working toward this protection.

> **COMPLIANCE REQUIREMENTS FOR TRANSITIONAL HOUSING**

> **Rental Registration & Inspection Ordinance (RRIO)** All rental properties must be registered under the RRIO and pass periodic safety inspections [GPS Renting]. Failure to register prevents landlords from evicting tenants or raising rent, and was a requirement established in 2014 [Waproplaw]. **This is a key difference from Portland**, which doesn't have universal rental registration.

> **Fair Chance Housing Ordinance** Seattle prohibits discrimination based on criminal history, with limited exceptions [Real Property Associates] [GPS Renting]. This is crucial for transitional housing serving families with barriers.

> **Source of Income Protection** Seattle prohibits discrimination based on source of income, including government assistance and housing vouchers [Real Property Associates]. This is similar to Portland's protections.

> **Renter's Handbook Distribution** Landlords must provide tenants with the official Seattle Renter's Handbook at move-in, lease signing, or renewal [GPS Renting].

> **Key Difference from Portland**: Seattle has significantly more stringent inspection and registration requirements, while Portland focuses more on tenant anti-harassment protections through its proposed Tenant Protection Ordinance.

> **AVAILABLE FUNDING STREAMS**

> **City of Seattle**

> - 2026 Budget: Historic $349 million housing investment, including the $11.5 million rental assistance packa

The final result looks all right—detailed, well-organized, covering all the points requested.

<!-- diagram from video at 03:13 -->
*(on screen at 03:13, Claude's research result in the chat "Seattle nonprofit housing expansion strategy")*

> landscape for your expansion. This is a critical planning phase, and I want to make sure you have all the current information about policy differences from Portland, compliance requirements, and funding opportunities.

> Let me get started on this research right away.

**Seattle housing policy research**

> Research complete · 533 sources · 16m 48s

> Your Seattle transitional housing expansion analysis is ready. It covers the coordinated entry system, recent tenant protection legislation, compliance requirements across multiple jurisdictions, funding opportunities with 2026 deadlines, and strategic recommendations for navigating Seattle's $207 million homelessness response system compared to Portland's Metro SHS structure.

> Seattle Transitional Housing Expansion: Strategic Analysis for Moss & Momentum

<!-- diagram from video at 03:15 -->
*(on screen at 03:15, the opened document beside the chat, with "Copy" and "Publish" buttons; bracketed names are source chips; the second paragraph is cut at the bottom edge)*

**Seattle Housing Policy Landscape for Transitional Housing Expansion**

> Moss & Momentum’s expansion from Portland to Seattle enters a larger, more complex market with significant opportunities but notably less funding stability than your current operating environment. [Washington State Standard] **Seattle/King County serves over 16,000 people experiencing homelessness annually through a $207 million regional system coordinated by a single authority (KCRHA),** [King County] [Kcrha] **compared to Portland's smaller but more stably funded Metro SHS tax-supported system.** [Soundpointpm +3] The transition requires understanding fundamentally different governance structures, regulatory frameworks, and market dynamics that will shape your success.

> The strategic context is critical: Seattle lacks Portland's dedicated regional homeless services tax, creating budget volatility—KCRHA's budget dropped 20% from 2024 to 2025. [Publicola +3] However, the larger geographic footprint spanning 39 cities across King County, [City of Kirkland] combined with Seattle's $349.5 million annual housing investment [Seattle.gov] [City of Seattle] and Washington State's $419 million Housing Trust Fund, [MRSC] [Washington State Departm…] presents substantial growth opportunities for experienced providers. Your 15 years of Portland experience positions you well, but success demands careful navigation of a centralized coordinated entry system, results-driven contracting…

But this is where discernment becomes critical. Maria can't just accept this information at face value. She needs to evaluate it carefully.

<!-- on-screen at 03:19 -->
*(on screen at 03:19, the cursor hovers source chips in the first paragraph; the source card for each chip)*

> Cap on rent increases across Washington is signed into law • Washington State Standard

> Washington State Standard

> About us - King County, Washington

> King County

> 1 1 2 3 King County Regional Homelessness 4 Authority 5 6 7 8 9

> Kcrha

Here's her mental checklist as she reviews. Are the program names and descriptions accurate? Are the sources of information legitimate? Are there any claims that are too general or not verifiable? What's missing that she expected to see? How's the tone? Is this calling out opportunities and challenges appropriately?

<!-- on-screen at 03:25 -->
*(on screen at 03:25, the document scrolled down: the second paragraph ends "expectations, and intense public scrutiny of provider performance.", then the next section, cut at the bottom edge)*

> **Coordinated entry is your gateway to the entire Seattle system**

> Every housing resource for families experiencing homelessness in King County flows through **Coordinated Entry for All (CEA)**, the centralized assessment and prioritization system administered by KCRHA. [Kcrha] This differs fundamentally from Portland's structure. Families must call 211 or contact one of five Regional Access Points (RAPs) throughout the county for assessment using the Housing Triage Tool— [Kingcounty] a streamlined two-question assessment [Kcrha] that's far simpler than Portland's MSST. [Kingcounty] The system prioritizes households based on vulnerability factors, racial equity considerations, pregnancy status, health risks, and length of homelessness. [kcrha]

> For Hope Housing Alliance as a provider, becoming a CEA Assessor is essential. Your staff must complete HMIS General Training, Privacy Training, and the monthly Assessor Credential Training (ACT) offered by KCRHA. This enables direct client enrollment and nomination for housing resources through weekly case conferencing meetings. The by-name list approach means you'll nominate specific clients for available housing, coordinating with other providers through collaborative Office Hours meetings. The entire system requires HMIS participation— [wa] non-negotiable for virtually all federal and state funding. [MRSC] [kcrha]

> Emergency family shelter operates separately from the coordinated entry

More than likely, Maria will find areas for revision. But instead of throwing out the whole AI response based on those concerns, Maria should keep working with AI to build towards something that works for her. This might look like: "Thank you for that overview. I need to verify some specifics. It seems like a lot of these sources are news articles. Can you confirm everything from official government websites? Where did these deadlines for funding come from? Point me to the sources where I can verify. I appreciate that this report is centered on the facts. Let's make sure to keep that energy up."

<!-- on-screen at 03:47 -->
*(on screen at 03:47–04:08, the chat "Nonprofit expansion to Seattle housing services" scrolled further down the first response while Maria types the follow-up into the input box (shown sent at 04:08 below); bracketed names are source chips; it scrolls in jumps, so some lines pass without a readable position: "…" marks a gap or a line hidden behind the input box or the scroll-down button)*

> **Key Difference from Portland**: Seattle has significantly more stringent inspection and registration requirements, while Portland focuses more on tenant anti-harassment protections through its proposed Tenant Protection Ordinance.

> **AVAILABLE FUNDING STREAMS**

> **City of Seattle**

> - 2026 Budget: Historic $349 million housing investment, including the $11.5 million rental assistance package mentioned above [Seattle.gov] [City of Seattle]

> - 2024 Housing Levy: $108 million allocated annually through competitive Notice of Funding Availability (NOFA), funding 655 affordable homes serving low-income individuals and families [at Home]

> - Human Services Department: $385 million adopted budget for 2025, contracting with 190+ community-based organizations [Seattle.gov]

> **King County Housing Finance Program** The 2025 RFP included approximately $38.3 million in capital funding, with decisions announced in January 2026. The 2024 round generated 939 affordable homes serving populations at 30%, 50%, and 60% AMI, with priority for homeless and very low-income populations [King County].

> **Washington State Housing Trust Fund** Since 1986, the HTF has invested over $2 billion and helped build or preserve 58,600+ affordable housing units statewide, supporting households below 80% AMI but primarily serving those below 30% AMI [Washington State Departm…]. The Legislature provided a record $400 million in the most recent funding cycle [Washington State Standard].

> Funding is distributed through competitive grants and loans with 0-3% interest rates, with applications typically opening in July and due in September, with decisions by year-end [Washington State Standard]. Eligible applicants inc… local governments, housing authorities, behavioral health organizations, nonprofit organizations, and tribes

> … [Washington State Departm…].

> **Federal Programs** National Housing Trust Fund (NHTF) serves families at or below 30% AMI including homeless families, administered through Washington State's application process [Washington State Departm…].

> **CRITICAL UPCOMING DEADLINES FOR 2026**

> - **January 2026**: King County Housing Finance Program award announcements from 2025 RFP

> - **State HTF**: Applications typically due September for following year funding

> - **Seattle NOFA**: Annual competitive funding rounds (timing varies)

> - **2026 Budget Implementation**: New rental assistance programs and anti-displacement initiatives begin

> **KEY DIFFERENCES FROM PORTLAND**

> 1. **Stronger Eviction Protections**: Seattle's 18 just cause reasons vs. Oregon's statewide framework

> …

> - Multiple funding streams at city, county, and state levels specifically targeting 30% AMI families

> - Source of income protections facilitate voucher acceptance

> - Right to counsel helps families avoid eviction during transition

> **Challenges:**

> - KCRHA facing significant budget cuts and staff reductions heading into 2026 [The Black Chronicle] [The Center Square]

> - More complex regulatory environment with RRIO compliance

> - King County faces a $150 million general fund deficit for 2026-2027, with homelessness prevention programs under threat [Uwkc]

> - Higher competition for limited funding dollars

> - Federal funding uncertainty with potential additional cuts

<!-- diagram from video at 04:08 -->
*(on screen at 04:08, Maria's follow-up as sent in the demo; it is typed from 03:47)*

> Thank you for this overview! I need to verify some specifics.
> 1. It seems like a lot of these sources are news articles, can you confirm these facts from official government websites?
> 2. Where did these deadlines for funding come from? Point me to the sources where I can verify.
> 3. Generally, the focus on facts is helpful. Let's keep that energy up!

The AI might respond that it needs to search for current sources for verification, or it might acknowledge uncertainty about specific details. Either way, Maria is narrowing in on reliable information through iteration, built on her own expertise in this space.

Let me pause here to highlight some practical discernment strategies that Maria is using.

<!-- diagram from video at 04:27 -->
```mermaid
flowchart TD
  subgraph S["Discernment strategies"]
    A["Product Discernment → Flagging claims that need extra verification."]
    B["Process Discernment → Evaluating gaps in reasoning."]
    C["Performance Discernment → Observing how AI is behaving."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B,C dim
```

First, she's flagging claims that need extra verification.

<!-- diagram from video at 04:28, 04:30 -->
```mermaid
flowchart TD
  subgraph S["Discernment strategies"]
    A["Product Discernment → Flagging claims that need extra verification."]
    B["Process Discernment → Evaluating gaps in reasoning."]
    C["Performance Discernment → Observing how AI is behaving."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

That's product discernment. Specific numbers, recent legislation, active programs—Maria will want to check these against primary sources before acting on them. Second, she's evaluating gaps in process or reasoning, like whether AI really did look for up-to-date information, or if it just gave you its best guess.

<!-- diagram from video at 04:46 -->
```mermaid
flowchart TD
  subgraph S["Discernment strategies"]
    A["Product Discernment → Flagging claims that need extra verification."]
    B["Process Discernment → Evaluating gaps in reasoning."]
    C["Performance Discernment → Observing how AI is behaving."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

She's also observing how AI is behaving—that's performance discernment—to ensure that the AI's communication style is actually serving her needs.

<!-- diagram from video at 04:55 -->
```mermaid
flowchart TD
  subgraph S["Discernment strategies"]
    A["Product Discernment → Flagging claims that need extra verification."]
    B["Process Discernment → Evaluating gaps in reasoning."]
    C["Performance Discernment → Observing how AI is behaving."]
  end
```

As Maria continues this description discernment loop, refining her questions based on what she learns, evaluating each response critically, she builds a clearer picture of Seattle's housing landscape. But here's what's important: she's not using AI to replace her own thoughtfulness as she approaches her expansion. She's using it to accelerate her understanding so she can make better-informed decisions. But when she needs to use this information in a funding proposal or an outreach, she'll apply diligence to verify what she's learned and own the final result.

So let's pull out the essential lessons from Maria's research process.

<!-- diagram from video at 05:36 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    A["Effective Description provides ample context."]
    B["Discernment isn't optional. Evaluate AI outputs critically. Flag specific claims, notice gaps, question recency of information."]
    C["The Description-Discernment loop is iterative."]
    D["AI accelerates research but doesn't replace expertise."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class A,B,C,D dim
```

First, effective description provides context.

<!-- diagram from video at 05:38, 05:40 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    A["Effective Description provides ample context."]
    B["Discernment isn't optional. Evaluate AI outputs critically. Flag specific claims, notice gaps, question recency of information."]
    C["The Description-Discernment loop is iterative."]
    D["AI accelerates research but doesn't replace expertise."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C,D dim
```

Maria didn't just ask about housing policy. She explained who she is, who she serves, and what she needs to know. That context helped the AI provide relevant information.

Second, discernment is not optional.

<!-- diagram from video at 05:54 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    A["Effective Description provides ample context."]
    B["Discernment isn't optional. Evaluate AI outputs critically. Flag specific claims, notice gaps, question recency of information."]
    C["The Description-Discernment loop is iterative."]
    D["AI accelerates research but doesn't replace expertise."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C,D dim
```

You must evaluate AI outputs critically, especially when accuracy matters, as it can make mistakes. Flag specific claims, notice gaps, question recency of information.

Third, the description discernment loop is iterative.

<!-- diagram from video at 06:06 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    A["Effective Description provides ample context."]
    B["Discernment isn't optional. Evaluate AI outputs critically. Flag specific claims, notice gaps, question recency of information."]
    C["The Description-Discernment loop is iterative."]
    D["AI accelerates research but doesn't replace expertise."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class D dim
```

Your first prompt rarely gives you everything you need. Use what you learn from evaluating one response to craft better, more targeted follow-up questions.

And finally, AI accelerates research, but it doesn't replace expertise.

<!-- diagram from video at 06:18 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    A["Effective Description provides ample context."]
    B["Discernment isn't optional. Evaluate AI outputs critically. Flag specific claims, notice gaps, question recency of information."]
    C["The Description-Discernment loop is iterative."]
    D["AI accelerates research but doesn't replace expertise."]
  end
```

Maria still needs to apply her professional judgment to every deliverable she owns. AI got her oriented quickly, and that's valuable, but she's still the decision maker.

You'll see how the loop works when you're creating content rather than gathering information, and we'll think through how to preserve the authenticity that matters so much in nonprofit communications.

<!-- visual at 06:30, 06:59 skipped: "UP NEXT: Writing with AI" card and GivingTuesday/Anthropic end card -->

**Summary:** This video demonstrates the Description-Discernment loop in action through a
research scenario. You'll follow Maria, an executive director expanding her
housing nonprofit from Portland to Seattle, as she uses AI to research
policy landscapes, funding opportunities, and compliance requirements. The
video shows how to craft context-rich prompts, evaluate AI outputs
critically, and iterate toward useful results.

### Key takeaways

- **Effective Description provides context** : Don't just ask broad questions—explain who you are, who you serve, and what you specifically need to know. This context helps AI provide relevant, actionable information
- **Discernment isn't optional** : You must evaluate AI outputs critically, especially when accuracy matters. Flag specific claims for verification, notice gaps, and question recency of information
- **The Description-Discernment loop is iterative** : Your first prompt rarely gives you everything you need. Use what you learn from evaluating each response to craft better, more targeted follow-up questions
- **AI accelerates research but doesn't replace expertise** : AI can help you get oriented quickly, but you're still the decision-maker who must apply professional judgment to every deliverable you own

### Exercises

Exercise 1

Exercise 2

#### Policy and legislation tracking

This exercise helps you practice using Description and Discernment to research policy areas relevant to your nonprofit's work.

**Part I: Self-reflection**

Choose a policy area relevant to your work (housing policy, education funding, healthcare access, environmental regulations, etc.). Craft a research prompt that includes:

- The specific policy or legislation you want to understand
- Your nonprofit's context (who you serve, why this matters to your mission)
- What you need to know (impact on beneficiaries, funding implications, compliance requirements, advocacy opportunities)
- Time frame or geographic scope

**Part II: Collaboration**

Share your prompt with AI and review the response. Apply Discernment:

- Identify at least 2 claims that need verification
- Note any missing perspectives relevant to your communities
- Flag any information that seems outdated or too general

**Part III: Reflection**

- Did your initial prompt give AI enough context to be useful?
- What would you revise in your prompt for a second attempt?
- What verification steps would you take before using this information in your work?

**Stretch goal** : Ask AI to track down the original source for one key claim in its summary and compare how accurately it was represented.

*(interactive: all states captured from the page)*

#### Exercise 2

**Donor or grant prospecting**

This exercise applies Description and Discernment to fundraising research—a high-stakes area where accuracy is essential.

**Part I: Self-reflection**

Choose your research focus (for example: grant opportunities for a specific program, corporate donors in your region with relevant giving priorities, or foundation prospects that fund organizations like yours). Craft a research prompt that includes:

- Your organization's mission and the specific program/need seeking funding
- Your nonprofit's characteristics (budget size, geographic area, populations served)
- Funding parameters (grant size range, eligible expenses, application timing)
- What makes a "good fit" beyond just topic alignment (values, giving history, accessibility)

**Part II: Collaboration**

Share your prompt with AI and review the response. Apply Discernment:

- Check if suggested funders actually fund organizations of your size/type
- Verify current application deadlines and eligibility requirements
- Identify any outdated information (closed programs, changed priorities)
- Note which prospects align with your values, not just your budget needs

**Part III: Reflection**

- Did AI understand what makes a funder "aligned" with your mission vs. just topically related?
- What critical details would you need to verify before investing time in an application?
- What's missing from this research that only you (or your network) would know?

**Stretch goal**: Pick one suggested funder and ask AI to help you research their recent grants to understand their actual giving patterns vs. stated priorities.

### Lesson reflection

- How did providing context about your nonprofit change the quality of AI's research output compared to a more generic prompt?
- What verification habits will you build into your workflow when using AI for research?
