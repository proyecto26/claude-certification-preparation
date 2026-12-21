# Prompts

## Prompt framework by Anthropic

- Setting the stage: We tell Claude this is for an investor pitch deck for a new indie streaming app—that's the context and objective.
- Defining the task: We provide the specific action (research the market) with relevant details (trends, competitors, opportunities).
- Specifying rules: We ask for current web research with citations, structured as a professional report—telling Claude exactly what style and format we need.

## The 4D Framework for AI Fluency

### What is AI Fluency?

AI Fluency is the ability to collaborate effectively with AI tools—not just knowing which buttons to click, but developing the judgment to use AI well across different situations.
The **4D Framework for AI Fluency**, developed through research collaboration between Professor Rick Dakan (Ringling College of Art and Design) and Professor Joseph Feller (University College Cork), identifies four core competencies that, when combined, can help you make the most of your AI interactions:
- **Delegation**: Deciding on what work should be done by humans, what work should be done by AI, and how to distribute tasks between them. Includes understanding your goals, AI capabilities, and making strategic choices about collaboration.
- **Description**: Effectively communicating with AI systems. Includes clearly defining outputs, guiding AI processes, and specifying desired AI behaviors and interactions.
- **Discernment**: Thoughtfully and critically evaluating AI outputs, processes, behaviors and interactions. Includes assessing quality, accuracy, appropriateness, and determining areas for improvement.
- **Diligence**: Using AI responsibly and ethically. Includes making thoughtful choices about AI systems and interactions, maintaining transparency, and taking accountability for AI-assisted work.


### Evals

Evals (short for evaluations) are a way to develop intuition for assessing Claude's outputs on the tasks that matter to you. They're systematic ways to test how well Claude performs on specific types of tasks that matter to you.

___

## Design

### Package your brand guidelines in a skill
Reusable Claude skill that applies your brand standards: Package your brand guidelines into a skill to create presentations, spreadsheets, or documents that automatically match your preferred style.

```txt
Create a SKILL.md and DESIGN.md for my company's brand system, following the DESIGN.md format specification below.

The DESIGN.md must use YAML front matter for all machine-readable tokens, followed by markdown prose sections that explain the rationale and application rules. The SKILL.md must describe when and how to invoke the skill, and reference the DESIGN.md tokens directly.

---

## Brand Tokens to Encode

**Colors:**
- primary: #141413 (near-black ink — default text on light surfaces)
- on-primary: #faf9f5 (warm off-white — text on dark backgrounds)
- secondary: #b0aea5 (warm mid gray — captions, dividers, metadata)
- surface: #faf9f5 (default page/slide background)
- surface-subtle: #e8e6dc (alternate rows, subtle section backgrounds)
- accent-orange: #d97757 (primary accent — most important highlights, leading chart series)
- accent-blue: #6a9bcc (secondary accent — supporting shapes, second chart series)
- accent-green: #788c5d (tertiary accent — third chart series, decorative elements)

**Typography:**
- heading: Poppins, Bold, 1.5rem / 24pt minimum — fallback: Arial Bold
- body-md: Lora, Regular, 1rem — fallback: Georgia Regular

**Spacing:** sm: 8px, md: 16px, lg: 32px

**Rounded:** sm: 4px, md: 8px

---

## Component Rules to Formalize

Define the following components using token references (e.g. `{colors.primary}`) — not hardcoded hex values:

- slide-title (light bg): Poppins Bold, primary text on surface background
- slide-title-dark (dark bg): Poppins Bold, on-primary text on primary background
- body-text: Lora Regular, primary text
- accent-shape-orange / accent-shape-blue / accent-shape-green: fill with respective accent color
- chart-series-1 / chart-series-2 / chart-series-3: orange, blue, green respectively

---

## DESIGN.md Sections Required (in this order)

1. **Overview** — Brand personality and general aesthetic rationale
2. **Colors** — What each color is for and why
3. **Typography** — When to use each font, and what never to mix
4. **Layout** — Spacing rhythm and grid rules for slides, docs, and spreadsheets
5. **Shapes** — How to apply accents to visual/decorative elements
6. **Components** — Summary of each component's intended use
7. **Do's and Don'ts** — The most critical misapplication rules an agent must avoid

---

## SKILL.md Requirements

The SKILL.md file must include:
- **Skill name and purpose:** what this skill does and when to invoke it
- **Trigger conditions:** the types of tasks that should activate this skill (e.g. "creating a presentation", "building a spreadsheet", "formatting a document")
- **How to apply:** a concise step-by-step that references the DESIGN.md tokens and components
- **Fallback behavior:** what to do when a font or color cannot be applied (e.g. Poppins unavailable → Arial Bold)
- **Scope:** which output formats this skill applies to (Google Slides, PowerPoint, Google Docs, Word, Google Sheets, Excel)

---

## Format Spec Rules to Follow

- YAML front matter must be valid and delimited by --- fences
- All component token values must use `{path.to.token}` references, not hardcoded values
- Prose sections use ## headings in the canonical order above
- Do not duplicate section headings
- Typography tokens must include: fontFamily, fontWeight, fontSize, and a fallback field
- Components must only use valid properties: backgroundColor, textColor, typography, rounded, padding
```

#### Follow up prompts:
```
- Test the skill: Create a quarterly business review presentation covering revenue growth, customer acquisition, and market expansion. Use our brand guidelines.
- Update the skill: Update my brand guidelines skill. Use the dark background with light text for all title slides, but keep content slides light. Make the heading font size 28pt instead of 24pt. Also, add our new product colors to the brand guidelines skill: Purple #8B7AB8 for premium features, Teal #4A9B9B for analytics content. These should be used in charts when presenting those specific topics.
- Stack your skills: Create a pitch deck for our new product launch. Use my brand-guidelines skill for formatting and apply the product-research skill to find relevant information.
```

___

## Research

Tips for effective Research prompts:
- Be specific about your goals. Instead of "Tell me about the EV market," try "Analyze the electric vehicle battery market—identify key players, technology trends, and supply chain challenges that might affect investment decisions."
- Specify the sections or structure you want. Claude will organize its findings around the structure you provide. For example: "Compare venue options for a team offsite including: location and accessibility, meeting space and amenities, catering options, and pricing considerations."
- Include relevant constraints. Budget ranges, timelines, geographic requirements, and other parameters help Claude focus its research on relevant options.
- Ask Claude to help refine your prompt. If you're not sure how to frame your research question, you can even ask Claude to help you write a better Research prompt before enabling the feature.

___

## Marketing

Marketers can leverage Claude to analyze performance data and efficiently repurpose content across channels.

#### EXAMPLE PROMPT:
```txt
I'm the marketing lead at an indie streaming startup, and we're preparing an investor pitch deck for Series A investors. Can you research the current state of the independent film streaming market and identify key trends, competitor positioning, and growth opportunities? Use current web research with citations and structure it as a professional report of up to 5 pages, with an executive summary, market analysis, competitive landscape, and growth opportunities.
```

### Analyze campaign performance
Extract insights from campaign metrics to inform your strategy: Analyze campaign performance data to identify your best and worst performing channels, then get specific budget reallocation recommendations for next quarter.

#### PROMPT:
```txt
I'm running three campaigns targeting different customer segments. I have Q3 data showing impressions, clicks, conversions, and spend across social, search, and email.

Analyze performance and tell me:

• Which campaigns and channels are working
• Where to reallocate budget for Q4
• What patterns I'm missing across segments
Create a dashboard and analysis report. I need to know what to do differently next quarter.

Context: Our target ROI is 300%+. Enterprise customers have 3x higher LTV than SMB. Industry benchmark is 200-250% ROI. I can shift up to 30% of budget based on performance.
```

#### Follow up prompts:
```
- Update past work: I’'m attaching performance reviews from years prior. Reformat these older reports to match the new structure—keep all the original data and insights, just reorganize into the current template format.
- Add visual polish: Enhance the spreadsheet by adding data visualizations ( heat maps to show patterns, charts for larger trends) and dropdown menus for easy filtering.
```

### Adapt content across platforms
Efficiently repurpose content for different channels and audiences: Transform one piece of content into multiple formats adapted for different platforms and audiences.

#### PROMPT:
```txt
Repurpose this blog post about AI-powered marketing analytics into multi-channel content:

• LinkedIn carousel
• Twitter thread  
• Email nurture sequence (5 emails)
• Podcast talking points
• Infographic outline
All content should feel cohesive to my brand but fitting for the platform. To better understand our brand voice, review past work in my Google Drive's 'Social' folder.

Create a beautiful interactive artifact first so I can review everything in one place. Match the design style that I included in the attached screenshots. Also, provide individual files for each format.
```

#### Follow up prompts:
```
- Adjust for audience: This carousel copy feels too technical for my audience. Rewrite it for everyday users who want main takeaways, not intricate details.
- Match existing brand voice: I'm uploading three emails from last quarter that performed well. Compare my draft to these and revise to match our actual voice.
- Explore effective platform strategies: This thread needs to be more thought-provoking. Give me three versions: safe, debatable, and contrarian.
```

___


## Project Management

### Generate project status reports
Keep stakeholders informed with clear, consistent updates: Pull status updates from your emails, Slack channels, meeting notes, and project tools to create a tracker that shows who's working on what, what's blocked, and where things stand—all in one place.

#### PROMPT:
```txt
I need to consolidate project status from multiple sources into a task tracker.

Pull information from:

• Gmail (past 2 weeks, search "Project Hermes")
• Slack #hermes-sprint channel
• Google Drive "Project Hermes" folder
• Recent calendar meetings
For each task, I need to see:

• Who owns it and what they're working on
• Current status (not started, in progress, blocked, done)
• Any blockers and how long they've been stuck
• Notes from their updates about plans and challenges
Create an Excel tracker and include these features: visual status indicators, cell comments with context from sources (so I can hover and see the details), dropdown menus for status and priority (to make updates easy), and data bars showing progress visually. The tracker should make it obvious at a glance where the problems are and who needs help.
```

#### Follow up prompts:
```
Using the task tracker data, create a one-page status report for leadership. Include: overall progress percentage, number of blockers, which workstreams are at risk, and top 3 items that need executive attention.
```

### Analyze patterns in user feedback
Extract insights from customer comments and survey responses: Find recurring themes and pain points across user feedback to separate meaningful patterns from noise.

#### PROMPT:
```txt
Pull all Intercom conversations from the past 90 days. I'm also uploading our Q2 NPS survey responses (CSV) and notes from six user interviews we did last month (PDFs).

Read everything and tell me what patterns you're seeing:

• What issues keep showing up across different feedback sources?
• When people ask for different things, are they actually pointing to the same underlying need?
• Which complaints seem most urgent based on how users describe them?
• What's worth prioritizing vs what's noise?
Create a data workbook (Excel) organizing all the feedback by theme with filters so I can dig into specific issues. Include the source for each piece of feedback (Intercom, NPS, or interview) and use professional formatting with frozen headers
```
> Requires [Intercom](https://claude.ai/directory/connectors/b2def8dc-ae47-4d46-877a-19b6a6ebb771) connector

#### Follow up prompts:
```
- Improve the file output: Add visual polish to these files. For the document, refine with premium typography, sophisticated color schemes, and tighter formatting. For the spreadsheet, add charts to visualize trends, comparison tables, and callout boxes for key insights.

- Compare segments: Take the top three pain points and show me how they differ between enterprise and SMB customers. Are we solving the right problems for our highest-value segment?

- Create a repeatable workflow: Help me create a skill for analyzing user feedback. I want to capture where I pull data from, my analysis methodology, and the output structure I prefer—so I can reuse this process without re-explaining it every time.
```
___


## Sales

Sales professionals can use Claude to accelerate deal preparation, create compelling materials, and stay on top of competitive intelligence.

### Build a battle card library
Create competitive intelligence resources that help your team win deals: Turn sales losses and competitive data into ready-to-use battlecards with winning talk tracks, objection handlers, and differentiation strategies your team can use during actual calls.

#### PROMPT:
```txt
Pull our HubSpot closed-lost deals from the last 6 months where DataGuard, BackupPro, or SecureVault appear in the competitor field. Read the deal notes for each competitor and tell me what patterns you see for each one. Search the web for their websites, G2 reviews, and recent positioning to find additional information.

Then, build a React-based competitive intelligence dashboard with a list view showing all three competitors and detailed battlecards for each. Build it like a modern analytics dashboard - clean, flat, metric-dense, with that tech meets creative minimalism. Think calculator app but for competitive intelligence.
```
> Requires [Coupler.io](https://claude.ai/directory/connectors/dba65f24-3bd2-4d72-a86c-62b7c5290a5f) connector

#### Follow up prompts:
```
- Generate training scenarios: Create three realistic sales call scenarios using actual objections from our BackupPro losses. Include the objection, our response, and likely follow-up questions.
- Analyze competitive trends over time: Compare our current DataGuard intelligence to the battlecard from Q2. What has changed in their positioning, and should we update our counter-messaging?
```

### Prepare for sales deals
Research prospects and organize your talking points before important meetings: Pull relevant CRM data, like details on comparable opportunities, to prepare for upcoming sales conversations.

#### PROMPT:
```txt
I'm working on a healthcare deal - mid-market, around 180 employees, about $60K. They're interested in our patient engagement platform but worried about integration into their current system and how long implementation takes.

Can you pull similar healthcare deals we've closed in the last year or two? I want to see what these typically look like - how long they take, what we usually close at and typical issues that come up. If there are reps who've done deals like this, I should probably talk to them.

Create an artifact I can scan before my next call to feel the most prepared. This artifact should follow top-tier design standards. Create a industry-leading MedTech company meets top creative agency aesthetic.
```
> Requires [Hubspot](https://claude.ai/directory/connectors/hubspot) connector

#### Follow up prompts:
```
- Pull specific deal details: The Meridian Health deal looks most similar to what I'm working on. Pull the full details from my CRM—all the notes, timeline of activities, who was involved, how the deal progressed through stages, and final contract terms. I want to understand that deal thoroughly since it's the closest match.
- Create talking points: Based on the patterns from similar healthcare deals, create 5-6 talking points I can use in my next call. Focus on approaches that worked in comparable wins. Make these conversational—how I'd actually say them, not formal scripts.
- Conduct further research: They're evaluating us against [Competitor B]. Search the web to research their current positioning and messaging, then create a comparison doc: where we genuinely win for this buyer's priorities, how to differentiate without attacking, and specific language for handling "how are you different from them?" questions.
```

### Create sales reports
Turn your pipeline data into clear, actionable reports: Pull metrics from your CRM, analyze trends, and generate polished reports with data visualizations and strategic insights—all without manual data formatting.

#### PROMPT:
```txt
I need a Q4 sales report for our exec team meeting next week. Pull October through December from HubSpot.

Show me:

• Total revenue vs Q3—how much did we grow, and was it from more deals or bigger deals?
• Break it down by segment: Enterprise, Mid-Market, and SMB. For each one, show revenue, number of deals, and win rate
• How long are sales cycles taking now compared to Q3?
• Current pipeline value and health
• Top 3 reps by revenue with their numbers
• What's actually working and what needs to change
Create this as a professional document with clean serif fonts, information dense with tight spacing, proper text hierarchy, and embedded charts PNGs that seamlessly integrate into the layout as opposed to looking pasted in. Use proper business style. Opt out of using your default styles.
```

#### Follow up prompts:
```
- Test your understanding: Quiz me on the findings from this report like your manager. In addition to just the numbers, test me with questions about trends, what's driving them, and why it matters.
- Combine internal data with external intelligence: Pull my metrics, then research industry benchmarks for SaaS companies our size. How do we compare on win rate and sales cycle?
- Deep dive by segment: Take the Enterprise segment data and create a detailed analysis document. Break down performance by rep, identify which industries or company sizes are converting best, and analyze deal characteristics for our highest-value wins. I want to understand what's making Enterprise work so we can replicate it.
```
___

## Finances

Finance professionals can use Claude to build models, draft documents, and make sense of complex spreadsheets.

### Build financial models

Create and refine financial projections with Claude's help: Create investment analyses with complete financial models, scenario planning, and risk evaluation.

#### PROMPT:
```txt
I'm evaluating MediTech Solutions (healthcare SaaS) and need a complete investment analysis.

Deal structure: $75M growth equity stake at 3.6x ARR entry, exit at 7.0x in year 5. Current metrics are $50M ARR growing 35% with 18% EBITDA margin.

Get the company financials from Daloopa - search for MediTech Solutions and pull their historical revenue, EBITDA margins, customer metrics, and growth rates.

Pull healthcare SaaS comparables from S&P Global - find public companies in the sector and get their current trading multiples, growth rates, and margin profiles. I need this to validate our 7.0x exit assumption.

Search the web for healthcare SaaS customer concentration benchmarks - the company mentioned their top 3 customers represent about 40% of revenue and I need to know if that's typical or concerning for this sector. Also look up recent healthcare SaaS growth trends to stress-test the 35% growth assumption.

Retrieve our IC template from Box - search the "IC Templates" folder and use the private equity model format as the structure.

Key questions to address: How do returns look if growth slows to 25% or 20%? What does the customer concentration risk mean for our downside scenario? How does our 7.0x exit assumption compare to where public healthcare SaaS companies are trading today?

Create an Excel model with scenarios (base, upside, downside), sensitivity analysis on growth and exit multiple, risk assessment focusing on customer concentration, and a comps table showing where public companies trade. Use sophisticated private equity formatting with premium visual quality, an intentional color scheme, working formulas, frozen panes, and conditional formatting.
```
> Requires [S&P Global](https://claude.ai/directory/connectors/s-p-global), [Daloopa](https://claude.ai/directory/connectors/daloopa), [Box](https://claude.ai/directory/connectors/box) connectors

#### Follow up prompts:
```
- Create the IC memo: Take the key insights from this model and create an investment memo. Use our standard IC template from Drive. Structure it with these sections: Deal Overview, Investment Thesis, Returns Summary, Key Risks, Recommendation.
- Validate the growth assumptions: These growth numbers feel optimistic. Pull actual growth trajectories from similar healthcare SaaS companies—either from our portfolio or public comps. Show me year-over-year growth rates for companies that started at $50M ARR. Does our path match reality or are we being too aggressive?
- Research recent exit multiples: Find healthcare SaaS exit transactions in the last 18 months for companies in the $50-100M ARR range. What multiples did they actually achieve? How does our 7.0x exit assumption compare to recent deals, not just public trading multiples?
```

### Draft investment memos
Structure and write investment analyses more efficiently: Generate investment memos from platform data, formatted to match your firm's structure and requirements.

#### PROMPT:
```txt
I'm evaluating CloudBridge Technologies (ticker: CLDG) for a potential equity investment and need an initial memo for our IC meeting next week.

Pull the data I need: Using Daloopa, get CloudBridge's revenue, operating margins, and free cash flow for the last 12 quarters, plus their segment revenue breakdowns. Using Kensho, identify who CloudBridge lists as competitors in their SEC filings and pull revenue growth and margins for those competitors. Also get CloudBridge's key business relationships and major customers.

Analyze this: Calculate cloud platform segment growth versus overall company growth. Determine free cash flow conversion rate. Compare margins year-over-year. Benchmark CloudBridge against the competitors we identified. Flag customer concentration risks.

Create a professional investment memo in Word format: executive summary with recommendation, business overview with segment analysis, financial performance highlighting trends, competitive positioning, valuation assessment, and key risks. Use IC-ready formatting.
```

#### Follow up prompts:
```
- Show source citations for verification: Cite the exact source for each metric—I need to see platform name, date pulled, and which filing or transcript. Show me where the Q3 revenue number came from, which analyst report supports the margin expansion claim, and the specific competitor data points.
- Expand on the valuation methodology: Show me the DCF math step-by-step: revenue assumptions, margin projections, discount rate, terminal value. Then create a sensitivity table showing how the target price changes if growth rates or margins differ from base case by 5 percentage points.
- Transform into presentation format: Convert this analysis into a 6-slide PowerPoint: title slide with recommendation, business model overview, competitive comparison with charts, financial performance trends, valuation summary, and investment thesis. Visualize trends with visual elements, like graphs and charts.
```

### Understand and extend an inherited spreadsheet
Decode complex spreadsheets and add new functionality: Understand existing formulas and structure then add new data while preserving the original logic.

#### PROMPT:
```txt
I inherited this SaaS revenue model when Marcus left. Finance needs Q1-Q3 2026 projections by Thursday. There's a Legend tab with some basics, and a few cell comments on formulas. Can you read through those, then help me understand the rest? Specifically:

• How the four tabs connect to each other
• What the seasonality adjustment and CAC Payback formulas are actually doing
• Anything important that isn't documented
Add some visual elements so I can see the trends at a glance—data bars on the margins, or a column showing growth from baseline. And add comments explaining any complex formulas. Then extend the model through Q3 2026, following Marcus's patterns.
```

#### Follow up prompts:
```
- Create a changelog for what you modified: Can you create a summary of every change made to this file? List what was added, what formulas were extended, and what assumptions I should call out as new.
- Update with actuals and analyze variance: Q4 2025 closed at $8.2M revenue versus the $8.5M forecast. Update the model with actuals and break down the variance—how much came from customer count versus ARPU versus churn? I need to explain the miss to leadership.
```

___

## Legal

Legal professionals can use Claude to track complex timelines and manage discovery processes.

### Track discovery timelines and analyze patterns
Organize case timelines and identify key patterns in legal documents: Build chronologies and identify document patterns across large discovery productions.

#### PROMPT:
```txt
I'm representing a small software company in a contract dispute with a vendor. We hired them to build a custom inventory management system, but the project failed and we're in litigation. I've got about 40 discovery documents—contracts, change orders, email threads, project status reports, invoices, and technical documentation from the 12-month project timeline.

Create a chronological timeline with document citations, analyze patterns around scope changes and deliverables, and identify our strongest evidence and key witnesses for depositions. Generate a professional legal memo with clear sections, proper citations to source documents, and formatting suitable for sharing with co-counsel.

This needs to be a top of class legal document with exceptional formatting and structure. Opt for elevated, elegant typography, tight spacing, and muted color instead of using your default styling. Take your time developing an extremely high quality legal document that has coherent structure, and articulate legal expertise throughout.
```
> Requires [Gmail](https://claude.ai/directory/connectors/gmail-gmailmcp) and [Google Drive](https://claude.ai/directory/connectors/google-drive-drivemcp) connectors


#### Follow up prompts:
```
- Extract direct quotes: Show me the specific emails where VendorTech blamed us for each missed milestone. I want to see their exact words about why they were late, organized by milestone, so I can compare what they said then versus what they're claiming now.
- Condense and reformat findings: Condense this analysis into a one-page memo for our managing partner. Focus on: the three biggest problems with their case, our strongest evidence, and recommended next steps. Make it scannable—they need to grasp the situation in 90 seconds.
- Deep-dive on violations: Zoom in on the two scope changes where they didn't issue change orders. Pull every email and document related to those requests. I need the complete story on each one—what we asked for, how they responded, and when they later cited these as causing delays.
```

___

## Research

Researchers can use Claude to plan literature reviews and verify data analysis.

### Plan your literature review
Organize your approach to reviewing academic sources: With Claude as your research assistant, find relevant research, prioritize what to read, and organize evidence as you work through papers.

#### PROMPT:
```txt
I'm beginning a literature review on the gut-brain axis and its role in mood disorders, specifically depression and anxiety. I need to understand: 

• Mechanisms linking gut microbiome changes to mood regulation 
• Evidence for probiotic interventions in clinical trials 
• The role of inflammation and neurotransmitter production 
Search PubMed for the most relevant papers from the last 5 years and create a structured reading guide that helps me prioritize what to read first.

Organize everything into a beautifully designed Word document that serves as my research roadmap—something that feels like a premium research tool with clear visual hierarchy, color-coding by study type, and space for my notes as I work through the papers.
```
> Requires [PubMed](https://claude.ai/directory/connectors/pubmed) connector.

#### Follow up prompts:
```
- Validate a claim you develop: I want to say most recent studies focus on X while older ones focused on Y. Does this hold across these papers, or are there contradictions? Help me understand why or why not, and flag any papers that contradict this pattern.
- Understand contradicting sources: Paper A claims [finding] while Paper B claims the opposite. Analyze why they contradict and search for other papers that might resolve or explain this contradiction.
- Search for missing coverage: I'm seeing a gap in my coverage of [specific mechanism/population/intervention]. Search PubMed for papers specifically addressing this, evaluate them, and add the most relevant ones to my roadmap. Where do they fit in my reading sequence?
```

### Verify statistics from raw data

Double-check calculations and statistical analyses: Learn to evaluate published statistics by checking them against raw data.

#### PROMPT:
```txt
I'm reading this paper that's central to my literature review, and I want to understand it more deeply before citing it extensively. I've got the published manuscript and their supplementary data files.

Can you help me verify their statistical claims? Go through the paper systematically and pull out every p-value, mean, standard error, sample size, and test result they report. Then run each analysis yourself using their actual data.

For each statistical claim, show me three things: what the paper states, what you calculated from their data, and whether these match. Flag any problems you notice - things like using wrong tests for the data type, sample sizes that don't add up, or p-values that seem mathematically questionable.

Then build me a detailed Excel workbook where I can see your complete verification. Create separate sheets for each analysis showing your calculations step by step, plus a summary sheet highlighting any issues I should understand before relying on this work.

Make the spreadsheet well-designed and easy to navigate - professional formatting, frozen headers, filtered columns, and clear notes explaining what you found.
```

#### Follow up prompts:
```
- Go beyond numbers and check the figures: Check that all bar heights, error bars, and data points in Figure 2 match the actual data values. Show me any discrepancies.
- Learn what to watch for next time: Based on what we found here, teach me what warning signs I should look for when reading other papers in my field. What patterns suggest I should be skeptical, even when I can't verify the raw data?
- Draft reviewer comments: Turn these statistical problems into helpful reviewer comments that are clear about what needs correcting but encouraging about how to fix it.
```

___

## HR

HR teams can use Claude to create better onboarding experiences and documentation.

### Create new hire onboarding guides
Develop comprehensive onboarding materials tailored to different roles: Turn standard company information and a new hire's specific details into a personalized welcome guide. Claude organizes logistics, schedules, and key contacts into one clear document that helps new employees feel prepared from day one.

#### PROMPT:
```txt
Create a first week guide for Sarah Chen, starting as Senior Product Designer on our Design Systems team this Monday, November 4th. Her manager is Michael Torres. Include:

• Welcome and what to expect their first week
• Her specific onboarding schedule
• Office logistics
• Team introductions
• Tools and access she'll receive
• Common first-week questions
To find relevant information, search my Google Calendar for onboarding events, her team's slack channel #design-systems, and all the documents I've uploaded.Make it information-dense but beautifully organized—a senior designer should look at this and think "they have great taste here." Use sophisticated typography and layout, not generic HR formatting. She should be able to scan it quickly but find everything she needs.
```
> Requires [Google Calendar](https://claude.ai/directory/connectors/google-calendar-calendarmcp) connector

#### Follow up prompts:
```
- Batch create for multiple new hires: I have four people starting Monday: Alex (Engineering), Maria (Sales), Jordan (Marketing), Sam (Customer Success). Find their details and schedules across my Google Drive and Calendar. Then, create a personalized first week guide for each person—same company logistics but customized for their role, team, and what matters for their position.
- Add additional features: Using the files I just uploaded, add our team photo to the 'Your Team' section and the Floor 3 office map. Also include hyperlinks for helpful context and navigation (our office building address, relevant email addresses, our company website).
- Convert to other formats: Convert this word document into a PDF for printing, a bulleted list of urgent information and action items for email, and a powerpoint slide deck for presenting.
```

___


## Resources

- [Use Case Gallery](https://claude.com/resources/use-cases)
