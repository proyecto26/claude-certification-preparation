# Working with skills

> Source: https://academy.claude.com/courses/claude-101/working-with-skills · 15 min

**By the end, you'll be able to:**

- Explain what Skills are and how Claude uses them
- Identify Anthropic's built-in Skills for document creation
- Enable and manage Skills

### What are Skills?

Skills are folders of instructions, scripts, and resources that Claude loads dynamically to improve performance on specialized tasks. Think of them as expertise packages—they teach Claude how to complete specific tasks in a repeatable way.

You've already seen Skills at work if you've used Claude to create Excel spreadsheets, PowerPoint presentations, Word documents, or PDFs. Those file creation capabilities are powered by Skills running behind the scenes. But Skills go far beyond document creation. Custom Skills can codify entire repeatable workflows — a quarterly variance analysis methodology, a brand voice review process, or a compliance checklist — so Claude follows the same rigorous steps every time.

### Types of Skills

There are two categories of Skills you'll encounter:

- **Anthropic Skills** are created and maintained by Anthropic. These include enhanced document creation capabilities for Excel, Word, PowerPoint, and PDF files. Claude invokes them automatically when relevant, so you don't need to do anything special to use them.
- **Custom Skills** are ones you or your organization create for specialized workflows and domain-specific tasks. For example, you might create a skill that applies your company's brand guidelines to presentations, structures meeting notes in a specific format, or executes your organization's data analysis workflows.

### Enabling Skills

Skills are available on all plans. To use Skills, you'll need to have **Create and edit files** turned on (some versions of Settings call it Code execution and file creation), since Skills require Claude's secure sandboxed computing environment to function.

Here's how to enable Skills on the web or in the desktop app:

1. Click your name in the lower left corner, then go to **Settings > Capabilities** .
2. Ensure that **Create and edit files** (or **Code execution and file creation** ) is toggled on. (On Team and Enterprise plans, you won't see this toggle, because an organization Owner controls it in Organization settings. Skip to step 3.)
3. Open [your skills](https://claude.ai/customize/skills/yours), or [browse skills](https://claude.ai/customize/skills) to find a new one. (On some accounts, Skills are listed with plugins.)
4. Click a skill to open it. Depending on the skill, you can add it, turn it on or off, or remove it from its page. Removing a skill you made can delete it.

For **Enterprise plans** , organization Owners need to make sure both Code execution and Skills are enabled in Organization settings before individual members can access them.

For **Team plans** , this feature is enabled by default at the organization level.

The Skills you've added or uploaded, and any your organization provides, are listed in [your skills](https://claude.ai/customize/skills/yours). Anthropic's built-in Skills for Excel, Word, PowerPoint, and PDF files work without being added.

### Using Skills in practice

The beauty of Skills is that you typically don't need to think about them—Claude handles skill selection automatically based on your request. Here are some examples of prompts that would invoke Skills:

- “Create an Excel spreadsheet tracking monthly expenses with formulas for totals”
- “Turn this meeting notes document into a PowerPoint presentation”
- “Generate a PDF report summarizing this data”
- “Build a financial model in Excel with scenario analysis”

When Claude uses a Skill, you'll see it mentioned in Claude's chain of thought as it works. The output will be a downloadable file you can save to your computer or directly to Google Drive. (If Claude Slides and Claude Docs are turned on for you, asking for a deck or a document can create an artifact instead — one you keep working on with Claude, then export when you're done. The "Creating with artifacts" lesson covers how the two differ.)

### File execution

**Claude works with you on slides, spreadsheets, and contract redlines**

### Video: Claude works with you on slides, spreadsheets, and contract redlines

*(silent demo, described from video frames)*

The video has no narration (background music only). Frames sampled every second (text read from the 1920×1080 video) show three workflows (a strategy deck, a comps analysis and an NDA redline), framed by a calendar that fills up and then frees time:

<!-- diagram from video at 00:00 -->
1. 00:00 – A weekly calendar (Mon 5 – Fri 9) builds up, packed with pink work blocks and green personal blocks; legible entries include "Build Q4 strategy deck", "DCM Team Sync", "Deal Team Standup", "School pick-up", "Weekly grocery run", "School drop-off", "Morning Research Call", "Pipeline Review: Active M...", "Product Stand-up" and a birthday all-day event on Wed 7. The view zooms into Monday's blocks.

<!-- diagram from video at 00:06 -->
2. 00:06 – Close-up of Monday morning: the long "Build Q4 strategy deck" / "Focus block" (it covers the faded "DCM Team Sync"); the block then floats alone as a card.

<!-- diagram from video at 00:07 -->
3. 00:07 – Two files are dragged onto Claude.ai: "Drop files here to add to chat", with "Q4-Performance-Summary.xlsx" and "2026-Strategic-Priorities.docx".

<!-- diagram from video at 00:10 -->
4. 00:10 – Claude.ai home screen in a project labelled "Lumifi", greeting "Morning, Adaira", model "Opus 4.5". The prompt is typed and sent: "Here's our Q4 financials and strategic priorities. Give me two narrative outlines: one leading with growth momentum, one leading with capital efficiency. Then build the full deck for whichever direction I pick." Attached files: "Q4-Performance-Summary.xlsx" (XLSX) and "2026-Strategic-Priorities.docx" (DOCX).

<!-- diagram from video at 00:17 -->
5. 00:17 – Claude's answer starts below the sent message: "Narrative 1: Growth Momentum Lead"; "Open: $7M net-new ARR this quarter (18% QoQ) puts us ahead of pace for $60M target"; "Proof points:" "Enterprise motion working: $205K ACV, 92% gross retention", "Product expansion underway: mobile redesign, embedded APIs, crypto rails all in-flight", "Team scaled to 220 to support velocity"; "Acknowledge the friction:" "Burn at $4.2M vs. $3.8M target—tradeoff for accelerated hiring", "CAC up; 18-month enterprise cycles pressure near-term efficiency metrics", "Regulatory uncertainty in 3 states could delay..." (still being written).

<!-- diagram from video at 00:18 -->
6. 00:18 – The answer scrolls on: "Regulatory uncertainty in 3 states could delay pipeline conversion"; "Board discussion needed:" "Are we calibrated correctly on growth vs. efficiency tradeoff?", "Regulatory strategy: fight, wait, or deprioritize those markets?"; then "Narrative 2: Capital Efficiency Lead"; "Open: 11+ months runway with line of sight to $3.8M burn target"; "Proof points:" "Gross retention at 92% = stable base; not funding a leaky bucket", "Headcount growth front-loaded; hiring pace normalizing", "Path to default-alive math: hit $60M ARR + $3.8M burn = ~16-month runway extension".

<!-- diagram from video at 00:20 -->
7. 00:20 – End of the answer: "Acknowledge the friction:" "Haven't hit burn target yet—$400K/month gap", "CAC headwinds real; need PLG motion from mobile redesign to ease pressure", "Growth rate must hold or efficiency story becomes "slow death""; "Board discussion needed:" "If macro worsens, where do we cut to extend runway 6+ months?", "Should we accelerate PLG investment to reduce CAC dependency?"; "Growth narrative lands better if board is bullish on market timing. Efficiency narrative if they're feeling cautious about fundraising environment." The follow-up prompt is typed and sent: "Let's go with Narrative 1. Build the full deck."

<!-- diagram from video at 00:23 -->
8. 00:23 – Claude replies: "Got it—leading with growth momentum. I'll build out a strategy deck that opens with the $7M net-new ARR headline, walks through the enterprise traction and product expansion proof points, then proactively addresses the burn and CAC friction. Give me a minute to put this together." A step group grows ("1 steps", then "5 steps"): "Reading more of html2pptx documentation for critical text rules", "Architected professional fintech presentation with strategic narrative structure."

<!-- diagram from video at 00:24 -->
9. 00:24 – Claude works through the deck: "8 steps" ("Reading more of html2pptx documentation for critical text rules", "Architected professional fintech presentation with strategic narrative structure."); then "Now I have a good understanding of the requirements. Let me create a professional strategy deck for Lumifi with the Growth Momentum narrative." and "Design approach: I'll use a confident, data-forward aesthetic with a deep navy primary color and a yellow accent to signal growth momentum. Clean typography, bold metric callouts, and strategic whitespace to let the numbers breathe."; then a second step group whose counter keeps rising ("14 steps" and up), "Presented file", "Assembled comprehensive presentation deck for download."

<!-- diagram from video at 00:25 -->
10. 00:25 – "Here's your Lumifi strategy deck with the Growth Momentum narrative. The 8-slide presentation includes:" "1. Title — Lumifi Q4 2025 Board Update with $45M ARR hero metric"; "2. Executive Dashboard — Four key metrics ($45M ARR, $48M cash, $4.2M burn, 220 headcount), unit economics callouts (92% retention, 8% churn, $205K ACV), and quarterly summary highlighting enterprise growth, elevated burn from Q4 hiring, SMB churn concentration, and $60M ARR target status"; "3. Financial Performance — Quarterly ARR growth bar chart (Q1'24 through Q4'25), cash bridge waterfall ($60.5M starting → $48.0M ending), and monthly burn trend line"; "4. Revenue Mix and Retention — ARR by segment pie chart (Enterprise 60%/97% ret, Mid- Market 30%/91% ret, SMB 10%/78% ret) plus cohort retention by quarter bar chart"; "5. Product and Engineering Update — Three initiative cards with status badges and progress bars: Mobile App Redesign (78%, On Track), Embedded Banking APIs (52%, In Progress), Crypto Payment Rails (31%, At Risk with regulatory note)"; "6. Strategic Risks and Mitigations — Three risk rows covering regulatory uncertainty in 3 states, elevated customer acquisition costs, and extended 18-month enterprise sales cycles — each with severity indicator and mitigation strategy"; then "The deck uses a navy/yellow color palette with clean data visualizations—should feel appropriately confident for a Series C growth story." and a file card "Lumifi strategy deck" / "Presentation · PPTX" with the button "Open in Microsoft PowerPoint" (the list stops at item 6 on screen; items 4–6 read from 1920×1080 frames).

<!-- diagram from video at 00:27 -->
11. 00:27 – "6. Strategic Risks and Mitigations — Three risk rows covering regulatory uncertainty in 3 states, elevated customer acquisition costs, and extended 18-month enterprise sales cycles — each with severity indicator and mitigation strategy"; "The deck uses a navy/yellow color palette with clean data visualizations—should feel appropriately confident for a Series C growth story." File card "Lumifi strategy deck" / "Presentation · PPTX"; the cursor clicks "Open in Microsoft PowerPoint".

<!-- diagram from video at 00:30 -->
12. 00:30 – PowerPoint opens the generated deck: title slide "LUMIFI" / "Q4 2025 Update" with a side panel reading "$45M", plus chart/table slides in the thumbnail rail.

<!-- diagram from video at 00:32 -->
13. 00:32 – Back on the calendar: a line is drawn up the long "Build Q4 strategy deck" / "Focus block", shrinking it.

<!-- diagram from video at 00:33 -->
14. 00:33 – "Build Q4 strategy deck" is now a short block marked "Complete", and the freed "DCM Team Sync" block below it is highlighted with burst lines.

<!-- diagram from video at 00:35 -->
15. 00:35 – The calendar scrolls to the afternoon: "Comp analysis deep work" / "Focus block" sits at 4 PM, above "Board Deck Working Ses..." / "Focus block".

<!-- diagram from video at 00:37 -->
16. 00:37 – Close-up: the "Comp analysis deep work" / "Focus block" card floats alone.

<!-- diagram from video at 00:38 -->
17. 00:38 – Three files are dragged onto Claude.ai ("Drop files here to add to chat").

<!-- diagram from video at 00:39 -->
18. 00:39 – "Afternoon, Adaira" (project "Lumifi", Opus 4.5). Typed and sent: "Create a comps analysis of our financials and valuation against our peers, using the attached comps template". Attached files: "comps_template.xlsx" (XLSX), "dp_10k.pdf" (PDF), "lumifi_financials.xlsx" (XLSX).

<!-- diagram from video at 00:45 -->
19. 00:45 – A zoomed status line with a book icon: "Reading xlsx skill documentatio..." (cropped by the zoom).

<!-- diagram from video at 00:47 -->
20. 00:47 – Claude's steps: "Reading xlsx skill documentation for best practices"; "Viewing the uploaded files to understand structure"; "Examining the template to understand structure".

<!-- diagram from video at 00:48 -->
21. 00:48 – Web searches follow: "DataPulse Technologies DPLZ stock market cap enterprise value revenue 2024"; "CloudMetrics Holdings CMHQ market cap revenue EBITDA 2024 financials"; "InsightFlow Software IFLS market cap enterprise value revenue 2024 gross mar..."; "AnalytiCore Inc ACIX market cap revenue EBITDA valuation 2024"; "Nexus Intelligence Systems NIQS revenue EBITDA net income gross margin 202..." (both cut off on screen).

<!-- diagram from video at 00:49 -->
22. 00:49 – Last steps: "Creating the Trading Comps sheet with valuation multiples"; "Creating the Output Summary sheet with implied valuation ranges"; "Recalculating all formulas in the workbook".

<!-- diagram from video at 00:50 -->
23. 00:50 – File card "Lumifi comps analysis" / "Spreadsheet · XLSX"; the cursor clicks "Open in Microsoft Excel".

<!-- diagram from video at 00:52 -->
24. 00:52 – Excel opens "lumifi_comps_analysis": "LUMIFI INC. - COMPARABLE COMPANY ANALYSIS", "Target: Lumifi Inc. | Comps: DataPulse Technologies • CloudMetrics Holdings • InsightFlow Software", with the tables "OPERATING STATISTICS & FINANCIAL METRICS" and "VALUATION MULTIPLES & INVESTMENT METRICS" (rows for Lumifi Inc. (Target), DataPulse Technologies, CloudMetrics Holdings, InsightFlow Software, PayVault Technologies, LedgerPoint Financial, NexusAI Systems, Prism Analytics, Mean, Median). In the "Claude for Excel" side panel the user asked "Can you also add PayVault Technologies and LedgerPoint Financial to the comps analysis?" and Claude replies: "Done! I've added PayVault Technologies and LedgerPoint Financial to the comps analysis with the following profiles:" "PayVault Technologies - A payments-focused fintech with $365mm LTM revenue, 28% YoY growth, and strong FCF conversion (1.14x). Trading at 6.7x EV/Revenue with a 48x P/E ratio." "LedgerPoint Financial - A financial software company with $255mm LTM revenue, 22% growth, and solid 73% gross margins. Trading at 6.7x EV/Revenue with a 62x P/E ratio." "Both have been added to the Operating Statistics (rows 11-12) and Valuation Multiples (rows 24-25) sections, and I've updated the Mean/Median formulas to include them."

<!-- diagram from video at 00:55 -->
25. 00:55 – The calendar in the late afternoon: Monday shows "Build Q4 strategy deck" and "Comp analysis deep work" both "Complete", with "Board Deck Working Ses..." / "Focus block" just below the blue current-time marker; on Tuesday the "Work on this: Comp analysis update" block is fading out.

<!-- diagram from video at 00:56 -->
26. 00:56 – A line strikes through where that Tuesday block was, and "Client Meeting" turns green.

<!-- diagram from video at 00:58 -->
27. 00:58 – On Thursday the block "Time tou complete the board deck! Do not schedule over this :}" (typo as on screen), now marked "Complete", is crossed out with a hand-drawn black scribble.

<!-- diagram from video at 00:59 -->
28. 00:59 – A green "Gym" / "Core boot camp" block takes its place, boxed by hand; on Monday "Board Deck Working Sesi..." is now "Complete".

<!-- diagram from video at 01:01 -->
29. 01:01 – The calendar moves to Tuesday ("Tue 6" highlighted): "Work on Acorns & Oak NDA" is the next pink block.

<!-- diagram from video at 01:02 -->
30. 01:02 – Close-up: the "Work on Acorns & Oak NDA" card floats alone.

<!-- diagram from video at 01:04 -->
31. 01:04 – "mnda-template.docx" is dragged onto Claude.ai ("Drop files here to add to chat"), with "Adaira returns!" faint behind.

<!-- diagram from video at 01:07 -->
32. 01:07 – "Adaira returns!" (project "Lumifi"). The prompt is typed and sent: "Using tracked changes, can you customize this NDA template for business between my company, “Lumifi, Inc.” (incorporated in CA) and “Acorns & Oak, LLC”? Add comments to content that might require our attention." Attached: "mnda-template.docx" (DOCX), model "Opus 4.5".

<!-- diagram from video at 01:12 -->
33. 01:12 – A zoomed status line with a book icon: "Reading the docx skill documen..." (cropped by the zoom).

<!-- diagram from video at 01:14 -->
34. 01:14 – Claude's steps: "Reading the docx skill documentation for tracked changes workflow"; "Convert the NDA template to markdown to see its current content"; "Unpack the NDA template for editing"; "Find locations of text that needs to be changed"; "Creating Python script to customize NDA with tracked changes and comments"; "Run the NDA customization script"; "Fix line number ranges for finding nodes".

<!-- diagram from video at 01:15 -->
35. 01:15 – More steps: "Re-unpack the document fresh"; "Creating a simpler, more robust NDA customization script"; "Re-unpack and run the updated script"; "Fix batch 5 using iteration"; "Run the script again after fixes"; "Pack the customized NDA document".

<!-- diagram from video at 01:16 -->
36. 01:16 – Last steps: "Convert document to see tracked changes"; "Check signature block section"; "Fix the signature block company name"; "Pack the final customized NDA".

<!-- diagram from video at 01:17 -->
37. 01:17 – File card "Lumifi acorn oak nda" / "Document · DOCX"; the cursor clicks "Open in Microsoft Word".

<!-- diagram from video at 01:20 -->
38. 01:20 – Word opens "lumifi-acorn-oak-nda": "MUTUAL NON-DISCLOSURE AGREEMENT" with tracked changes: inserted "LUMIFI, INC.", "California" and "Acorns & Oak, LLC" in the opening paragraph, and change balloons from "Claude" in the margin ("Deleted: SAMPLE COMPANY NAME", "Deleted: Delaware", "Deleted: Other", "Deleted: Signatory", "Deleted: Signatory", "Deleted: Signatory"), plus a comment from "Claude": "ACTION REQUIRED: Fill in the Effective Date before execution."

<!-- diagram from video at 01:22 -->
39. 01:22 – The Tuesday calendar again: "Work on Acorns & Oak NDA" (pink) and, on Wednesday, "FINISH THIS !!! Review & redline contract" / "Focus block".

<!-- diagram from video at 01:24 -->
40. 01:24 – "Work on Acorns & Oak NDA" is now "Complete", and the Wednesday "FINISH THIS !!! Review & redline contract" block is scribbled out and removed.

<!-- diagram from video at 01:25 -->
41. 01:25 – A new green block, boxed by hand on Wednesday: "Team lunch" / "@ Forest Park"; the card is then shown in close-up.

<!-- diagram from video at 01:28 -->
42. 01:28 – A message is typed in a chat composer (green send button): "Hey @team I've just wrapped a big task much faster than expected, so we've got that time back. Let's not fill it with more meetings ... lunch at the park tomorrow at noon?"

<!-- diagram from video at 01:35 -->
43. 01:35 – The sent message gets emoji reactions: 🙌 and 🔥, then 🚀.

<!-- visual at 01:36 skipped: end card (Claude logo) -->

This same capability means that Claude can work with **your actual files** (within a contained environment) to create updated versions of your files (note: when you upload a file in Chat, Claude creates a new version rather than editing your original in place). Upload slides, spreadsheets, contracts, (or any .xlsx, .pptx, .docx, or .pdf files) and watch as Claude creates slides, performs analyses, and adds suggested edits. When Claude is done, you can download these files or open them in Drive.

Note: These capabilities work without network access, but Claude needs it to download extra tools for some files. See [Create and edit files with Claude](https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude) for how network access works and who controls it on your plan.

#### Security considerations

Because Skills can include executable code, it's important to use them thoughtfully:

- Only install custom Skills from trusted sources
- Anthropic's built-in Skills are tested and maintained by Anthropic
- Custom Skills you upload aren't visible to colleagues until you share them
- If you're installing a custom Skill from an external source, review its contents before use to understand what it does.

### Creating custom skills

While Anthropic's built-in Skills cover common document creation tasks, the real power of Skills comes from creating your own. Custom Skills let you teach Claude your specific workflows, brand guidelines, and ways of working—so Claude can apply that knowledge automatically whenever it's relevant.

The easiest way to create a custom Skill is through conversation with Claude itself. You don't need to write code or manually create files—Claude handles the technical structure for you.

Here's how to create a Skill through conversation:

1. **Start a new chat** and tell Claude what you want to create. For example: "I want to create a skill for writing quarterly business reviews" or "I need a skill that applies our brand guidelines to presentations."
2. **Answer Claude's questions.** Claude will interview you about your workflow, asking things like: What should this skill do? What makes good output for this type of work? Can you give examples of when you'd use this skill?
3. **Upload reference materials** if you have them. Templates, style guides, brand assets, or examples of work you're proud of all help Claude understand exactly what you're looking for.
4. **Save your skill.** When finished, Claude generates a file containing your properly structured skill. Use the save button on that file to add it to your Skills list, and it will be ready for Claude to use.

**See your skills.** Open [your skills](https://claude.ai/customize/skills/yours). There you can see the skills you've added or created and even edit the skills you use manually or by chatting with Claude.

Your custom Skill will appear in your Skills list. From that point forward, Claude will automatically invoke it whenever you work on relevant tasks—no manual triggering needed. You can improve your skills with iteration: ask Claude to edit a skill, then click **Update** on the new version to save it.

**Don't see your skill?** Download the file Claude created and add it yourself: in [your skills](https://claude.ai/customize/skills/yours), click **Add** , then choose the upload option.

### Skills vs. Projects

You might be wondering—if both skills and projects can be used to give more context to Claude, when should I use each? Think of it this way: **projects store knowledge, skills perform tasks** .

**Projects** are knowledge hubs. They hold the reference materials Claude needs to understand your work—project specs, meeting notes, research documents. When you upload files to a project, Claude draws on that information across every conversation within that project.

**Skills** are procedural machines. They encode *how* Claude should execute a task—the specific steps, order of operations, and methodology you want followed every time. Skills shine when you have repeatable workflows you want Claude to run consistently.

The two features complement each other. A skill can reference knowledge stored in a project—your "customer call prep" skill might pull from customer profiles uploaded to a project's knowledge base. The project provides the *what* (information), the skill provides the *how* (process).

|  | Projects | Skills |
| --- | --- | --- |
| **Purpose** | Store knowledge Claude references | Define processes Claude executes |
| **Best for** | Long-term context, reference materials, team collaboration | Repeatable workflows, multi-step tasks, consistent methodology |
| **Example** | Customer hub, research buddy, feedback generator | Process guidelines (like brand or legal), Blog drafting, PDF creation |
| **Persistence** | Knowledge available across all chats in the project | Instructions applied when the skill is invoked |

### Lesson reflection

Before moving on, consider:

- What types of documents do you create regularly that could benefit from Claude's built-in Skills?
- Are there repetitive workflows in your work that might be good candidates for custom Skills?
- How might Skills change the way you think about document creation and data analysis?

For more information on Skills, including how to create your own custom Skills, visit the [Anthropic Help Center](https://support.claude.com/en/articles/12512176-what-are-skills).

### My notes

- *(outdated: Anthropic Skills are no longer limited to paid users; Skills are now available on all plans.)* **Anthropic Skills** are created and maintained by Anthropic. These include enhanced document creation capabilities for Excel, Word, PowerPoint, and PDF files. Anthropic Skills are available to all paid users and Claude invokes them automatically when relevant—you don't need to do anything special to use them.

*(outdated: Skills are no longer a feature preview, they are on all plans, and the setting is now called **Create and edit files**; skills are managed from the "your skills" page instead of a Skills section in Settings.)*

*(editor: earlier owner notes for "Enabling Skills")*

Skills are currently available as a feature preview for users on Pro, Max, Team, and Enterprise plans. To use Skills, you'll need to have Code execution and file creation enabled, since Skills require Claude's secure sandboxed computing environment to function.

Here's how to enable Skills:
- Navigate to Settings > Capabilities
- Ensure that Code execution and file creation is toggled on
- Scroll to the Skills section
- Toggle individual skills on or off as needed
For Enterprise plans, organization Owners must first enable both Code execution and Skills in Admin settings before individual members can access them.

For Team plans, this feature preview is enabled by default at the organization level.

Once enabled, you'll see available Skills listed in your settings, including Anthropic's built-in Skills and any custom Skills you've uploaded.

- *(reworded: the note now reads "when you upload a file in Chat, Claude creates a new version rather than editing your original in place".)* This same capability means that Claude can work with your actual files (within a contained environment) to create updated versions of your files (note: in Chat, Claude creates a new version of the document rather than editing the original in place).
- *(outdated: these capabilities now work without network access; Claude only needs it to download extra tools for some files.)* Note: To use these capabilities you'll need to give Claude access to external data sources. Simply toggle Allow limited network access on when prompted.
- *(outdated: custom Skills now "aren't visible to colleagues until you share them".)* Custom Skills you upload are private to your individual account
- *(outdated: you now use the save button on the generated file to add it to your Skills list.)* **Save your skill.** When finished, Claude generates a file containing your properly structured skill. All you have to do is save it and the skill will be ready for Claude to use.
- *(outdated: skills are now found on the "your skills" page, not a Customize tab in the left sidebar.)* **See your skills.** Find the Customize tab in the left sidebar. There you can see all of the skills that are available to you and even edit the skills you use manually or by chatting with Claude.
- *(outdated: after Claude edits a skill you now click **Update** on the new version to save it.)* Your custom Skill will appear in your Skills list alongside Anthropic's built-in Skills. From that point forward, Claude will automatically invoke it whenever you work on relevant tasks—no manual triggering needed. You can improve your skills with iteration — ask Claude to edit a skill and it will update the files for you.
