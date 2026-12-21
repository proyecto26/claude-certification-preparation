# Plugins: Encode your team's expertise

> Source: https://academy.claude.com/courses/introduction-to-claude-cowork/plugins-cowork-as-a-specialist · 15 min

**By the end, you'll be able to:**

- Define a plugin and what it bundles together
- Recognize the two shapes plugins take
- Install or customize a plugin against a real piece of your work

### Watch what a plugin unlocks

### Video: Cowork and Plugins: Helping enterprises move faster

*(silent demo, described from video frames)*

<!-- diagram from video at 00:00 -->
1. 00:00 – Caption "Silvern Capital wanted to accelerate cloud growth." above a "Silvern Capital" dashboard:
```
TOTAL PIPELINE $38.4M (24 open opportunities) · AT-RISK VALUE $16.3 M (8 deals flagged) · WIN RATE (YTD) 58% (▼ 9 pts vs prior year) · LOST TO CLEAREDGE 27% (of competitive deals Q2) · AVG. ONBOARDING 47 days (vs. 25-day Q2 target)
Active Deals — Enterprise & Large Law (Synced from HubSpot · 2 min ago)
ACCOUNT / OWNER / DEAL VALUE / STATUS
Harrington & Cole – Westlaw Enterprise + Practical Law – Sarah K. – $3.8M – On Track
Whitmore Vance LLP – Westlaw Pro · Firm-Wide License – Marcus T. – $3.4M – On Track
Caldwell & Stern – Practical Law M&A + Drafting – Priya N. – $2.9M – At risk
Merritt & Ashford – Westlaw + Contract Express Bundle – Sarah K. – $2.6M – On Track
Sterling Cross LLP – Westlaw International Edition – Li W. – $2.4M – At risk
Voss & Pemberton – Practical Law Global + HighQ – Priya N. – $2.1M – Critical
```

<!-- diagram from video at 00:04 -->
2. 00:04 – Caption "But the competition with ClearEdge Systems was intensifying."; the dashboard worsens: "AT-RISK VALUE $22.0M" ("15 deals flagged"), "LOST TO CLEAREDGE 38%", and "Whitmore Vance LLP" turns "Critical".

<!-- diagram from video at 00:06 -->
3. 00:06 – Caption "With Cowork and Plugins, Silvern's team can tackle this challenge like never before."

<!-- diagram from video at 00:10 -->
4. 00:10 – Slack messages pop in: Mia "Just lost another one to ClearEdge. Onboarding timeline again."; Daniel "That's three this quarter. How bad is it across the book?"; Mia "They came in with a direct comparison. I didn't have good answers."; Daniel "We need real numbers before end of day. What's actually driving this?"; Divya types and posts "I'm on it" (about 13.5–14.8 s).

<!-- diagram from video at 00:15 -->
5. 00:15 – The Cowork home "Let's knock something off your list" now offers plugin commands "/validate", "/explore-data", "/write-query" above "How can I help you today?"; the cursor clicks "/explore-data".

<!-- diagram from video at 00:16 -->
6. 00:16 – The prompt is typed under "/explore-data" and sent with "Let's go" (about 20 s):
```
/explore-data
Hi Claude. Go through our latest CRM, BigQuery, account dashboards, Docusign, and support tickets to see what you can find on sales prospects that we're not able to turn into deals.

Share top insights here and turn raw data into a spreadsheet I can explore.
```

<!-- diagram from video at 00:22 -->
7. 00:22 – Claude: "I'll dig into your connected systems to find data on why deals are being lost. Let me start by exploring all available sources in parallel." Below it "Thought process" and a status "Using HubSpot... ↑1 ↓5" (about 23.5 s).

<!-- diagram from video at 00:25 -->
8. 00:25 – A "Progress" panel with seven steps, ticked off one after another (to about 29 s): "1 Discovering available data sources and permissions", "2 Pull lost/closed-lost deal data from HubSpot CRM", "3 Search BigQuery/Hex for deal analytics", "4 Search Slack, email, and docs for deal loss context", "5 Analyze patterns and root causes for lost deals", "6 Build Excel spreadsheet with analysis", "7 Verify and review final output".

<!-- diagram from video at 00:30 -->
9. 00:30 – The finished answer in the Cowork window (tabs "Chat", "Cowork", "Code"; task "Analyze lost deals across sales systems"; "Progress 7 of 7"; "Working folder"; Context → Connectors "HubSpot", "BigQuery", "Intercom", "Hex", "Slack", "Docusign", "Google Drive", "Gmail"; Skills "xlsx"):
```
Platform Migration is the #1 problem — 20 of 40 lost deals (50%) were migration deals, with a 0% win rate and $9.6M in lost revenue. Meanwhile, Platform License and Enterprise Renewal deals win at nearly 100%.
ClearEdge is eating your lunch — 38% of churned accounts cited them specifically. They're offering 6-month free trials, marketing "same-day onboarding," undercutting pricing 20-25%, and hired 4 enterprise reps in NYC/Boston.
Your 14-day onboarding is a dealbreaker — ClearEdge's onboarding messaging resonates hard, especially with smaller firms. Greg's fast-track initiative (target <5 days) is the right response.
One data hygiene note: the closed_lost_reason field in HubSpot is blank across all 40 lost deals. Mandating that field gets filled would give you much better loss tracking going forward.
Sources:
• HubSpot CRM - Lost Deals
• Slack: #xfn-churn-response, #sales-team, #finance-analytics, #leadership channels
[Silvern deal loss analysis · Spreadsheet · XLSX — Open in Microsoft Excel]
```

<!-- diagram from video at 00:33 -->
10. 00:33 – Excel opens "SilvernCapital_Deal_Loss_Analysis": "Silvern Capital — Sales & Deal Loss Analysis" / "Generated: February 13, 2026 | Data Sources: HubSpot CRM, Slack, Google Drive" / "KEY METRICS": "Total Pipeline Value $100,422,000", "Total Deals in CRM 199", "Closed Won 76 deals ($37,707,000)", "Closed Lost 40 deals ($20,412,000)", "Open Pipeline 83 deals ($42,303,000)".

<!-- diagram from video at 00:36 -->
11. 00:36 – Further down the "Executive Summary" sheet (tabs "Executive Summary", "Closed Lost Deals", "Loss Analysis", "At-Risk Accounts", "Competitive Intelligence", "Pipeline Snapshot", "Recommendations", "Data Sources"):
```
TOP REASONS FOR LOSING DEALS (from Slack, CRM & Exit Interviews)
Loss Reason | Est. % of Losses | Severity
Slow Onboarding (14 days avg vs ClearEdge 2 days) | ~40% | CRITICAL
ClearEdge Competitive Pressure (20-25% undercut pricing) | ~30% | HIGH
Integration Complexity (custodian data feed mapping) | ~15% | HIGH
Pricing / Free Trial Offers from Competitors | ~10% | MEDIUM
Platform Feature Gaps (speed-to-value perception) | ~5% | LOW
KEY FINDINGS FROM INTERNAL COMMUNICATIONS
• ClearEdge raised $15M Series B — offering 6-month free trials to Silvern Capital customers
• ClearEdge hired 4 enterprise sales reps in NYC and Boston (Silvern Capital's core markets)
• 30% of Q3 closed-lost deals went to ClearEdge (up from 12% in Q2)
• Accounts with >10 day onboarding are 3.2x more likely to churn within 18 months
• 8 accounts showing all 4 churn warning signs = $2.1M ARR at risk NOW
• Product team launching Fast-Track Onboarding: 14 days → under 5 days (4-6 week timeline)
• Legal prepared retention offers: 15% discount + guaranteed fast-track for 8 high-risk accounts
• Referral clients have 2.3x higher LTV and 60% lower churn vs paid marketing
```

<!-- diagram from video at 00:38 -->
12. 00:38 – The "Loss Analysis" tab: "DEAL LOSSES BY PRODUCT TYPE" (Product Type / Deals Lost / Total Value Lost / Avg Deal Size / % of Total Losses: "Platform Migration 19 $8,607,000 $453,000 47.5%", "Enterprise Platform 7 $5,821,000 $831,571 17.5%", "Analytics 10 $3,996,000 $399,600 25.0%", "Integration Package 3 $1,643,000 $547,667 7.5%", "Expansion 1 $345,000 $345,000 2.5%", "TOTAL 40 $20,412,000") and "MONTHLY DEAL LOSS TREND" (Month / Deals Lost / Value Lost / Avg Deal Size, from 2026-02 back to 2024-08).

<!-- diagram from video at 00:40 -->
13. 00:40 – The "At-Risk Accounts" tab, scrolled sideways (to about 43 s):
```
AT-RISK ACCOUNTS & CHURN WARNING SIGNALS
Source: Slack #xfn-churn-response, #customer-success, #sales-team channels
Account | Risk Level | ARR at Risk | Warning Signals | Recommended Action | Source
Ashford Wealth Partners | CRITICAL | $380K | Exploring options, competitor demo scheduled | Immediate exec outreach + retention offer | #customer-success
Northvane Advisors | CRITICAL | Flagged | Engagement score <30, taking ClearEdge demos, usage -40% | Tier 1 emergency retention | #sales-team, #customer-success
Clearwater Advisory | CRITICAL | Flagged | Evaluating alternatives, contract renews in 6 weeks | Proactive renewal with fast-track offer | #customer-success
Apex Capital Group | HIGH | Flagged | Engagement score <30 | Assign dedicated CSM | #customer-success
Bridgepoint Holdings | HIGH | Flagged | Engagement score <30 | Assign dedicated CSM | #customer-success
Harborview Capital | HIGH | Flagged | Engagement score <30 | Assign dedicated CSM | #customer-success
Lighthouse Financial | HIGH | Flagged | Engagement score <30 | Assign dedicated CSM | #customer-success
Falcon Capital | MEDIUM | N/A | ClearEdge offering free migration | Monitor + competitive positioning | #sales-team
LEADING CHURN INDICATORS (3-6 months before churn)
• Platform login frequency drops by 40%+ (Usage data)
• API call volume decreases by 30%+ (Usage data)
• Support ticket frequency increases 2x (esp. onboarding/integration) (Support data)
• No new user accounts added to the platform (Account data)
```

<!-- diagram from video at 00:44 -->
14. 00:44 – Back in Cowork (task "Analyze lost deals across CRM data"), under a file card "Lost deal analysis q4 q1" / "Spreadsheet · XLSX" / "Open in Microsoft Excel", the user asks: "Great! can you also create a powerpoint that breaks this down so I can share with my broader team?"; "Working on it...", then "Launched PowerPoint presentation skill", "Running skill", "Update todo list".

<!-- diagram from video at 00:47 -->
15. 00:47 – Claude's reply:
```
View your Lost Deal Analysis deck
It's a 9-slide deck covering the same data as the spreadsheet, designed for team sharing:
1. Title — dark navy with key stats at a glance
2. Executive Summary — KPI cards + top 4 findings
3. Deal Overview — full table of all 12 lost deals
4. Competitor Breakdown — doughnut chart + competitor cards for all 5 competitors
5. Why We're Losing — bar chart by loss reason + categorized breakdown
6. ClearEdge Deep Dive — their playbook vs. specific deals lost (dark slide for emphasis)
7. Product Vulnerability Matrix — risk-rated product lines
8. Recommended Actions — 6 prioritized action cards (P1/P2)
9. Next Steps — 5 concrete next actions with owners
[Lost deal analysis q4 q1 · Presentation · PPTX — Open in Microsoft PowerPoint]
```

<!-- diagram from video at 00:48 -->
16. 00:48 – PowerPoint shows the title slide: "DEAL LOSS & ACCOUNT RISK REVIEW" / "Account-Level Breakdown for the Account Team" / "February 2026 | Silvern Capital", with "40 DEALS LOST" and "$20.4M TOTAL VALUE".

<!-- diagram from video at 00:49 -->
17. 00:49 – More slides: "EXECUTIVE SNAPSHOT" ("65.5% Win Rate", "40 Deals Lost", "$2.1M ARR at Risk", "$42.3M Open Pipeline"; "TOP LOSS REASONS" bars: Slow Onboarding (14 days avg) ~40%, ClearEdge Competitive Pressure ~30%, Integration Complexity ~15%, Pricing / Free Trials from Competitors ~10%, Platform Feature Gaps ~5%), "LOSSES BY PRODUCT TYPE" (bar chart 8,607,000 / 5,821,000 / 3,996,000 / 1,643,000 / 345,000; cards "Platform Migration — 19 deals | 47.5% of losses | $8.6M", "Enterprise Platform — 7 deals | 17.5% of losses | $5.8M", "Analytics — 10 deals | 25.0% of losses | $4.0M"; note "Platform Migration is the biggest loss category — often cited as too slow vs. ClearEdge.") and "COMPETITOR SPOTLIGHT: CLEAREDGE" flick past.

<!-- diagram from video at 00:51 -->
18. 00:51 – Slide 9 "RECOMMENDED ACTIONS": "P0 Tier 1 Emergency Retention for 8 at-risk accounts — Protect $2.1M ARR at immediate risk — THIS WEEK"; "P0 Launch Fast-Track Onboarding (14 → <5 days) — Neutralize ClearEdge's #1 advantage; reduce churn 3.2x — 4-6 WEEKS"; "P1 Deploy retention offers for 12 Q4 renewals — Prevent $4.2M ARR erosion — 2 WEEKS"; "P1 Win-back campaign for 6 ClearEdge-churned accounts — Potential $1.1M ARR recovery — WEEKS 3-4"; "P1 Update competitive battle cards vs ClearEdge — Improve new deal win rate against ClearEdge — 1 WEEK"; "P2 Build Account Health Dashboard — Early warning system with 85% accuracy — 2-3 WEEKS".

<!-- diagram from video at 00:52 -->
19. 00:52 – The cursor clicks "Open Claude" on the PowerPoint ribbon; the Claude side panel opens (suggestions "Create a project update", "Design a framework slide"). With "Slide 9 selected" the user types "This is great! Can you do one final copy and design polish sweep" (permission mode "Ask before acting", about 54 s); Claude (Opus 4.6) answers "Contrast Improvements (All 9 Slides)" — "Improved muted text contrast — Changed low-contrast gray text (#8B92B3) to a stronger blue-gray" (about 55.6 s).

<!-- diagram from video at 00:57 -->
20. 00:57 – Slack channel "# priority-accounts-q2" (12 members) with the morning's thread; Divya types "Claude and I did a quick analysis. We need to improve onboarding and the legal review process, it's too slow. Sharing details per top account:" and drags in two files, "SilvernCapital_Deal_Loss_Analysis.xlsx" and "Deal_Loss_Account_Review.pptx" (about 60 s); the post appears with "2 files" (about 63 s).

<!-- diagram from video at 01:05 -->
21. 01:05 – Replies: Daniel "Amazing, this is exactly what we needed. @Ben legal piece is yours."; Ben "Taking a look!".

<!-- diagram from video at 01:08 -->
22. 01:08 – A "Powered by Claude" badge over Thomson Reuters CoCounsel: workspace "MSA Contracts (AMERS)" ("Research", "Active"; "45 Documents · 10 Artifacts · Last modified on Feb 20"; "AMERS MSA collection with executed agreements, templates, and contract management documentation."), with workspace documents such as "Sterling_Associates MSA.docx", "NorthStar MSA FINAL.docx", "MSA Renewal Template.docx", "MSA Amendment Template.docx", "Clearwater Advisors MSA.docx", "MSA Company Template .docx", and recent tasks "Update template", "Compare to EUR template" (about 70.5 s).

<!-- diagram from video at 01:12 -->
23. 01:12 – A prompt is typed into CoCounsel and sent (about 74 s): "Compare our last five executed agreements against our company's standard MSA template and Practical Law standard language. Identify the clauses most commonly negotiated across these agreements and our typical concessions. Then research and cite to Practical Law to draft pre-approved fallback language that reflects our common position and the market standard for these clauses, and research Westlaw to confirm enforceability in Delaware and Massachusetts. Finally, provide guidance to sales about recommended positions in a negotiation playbook."

<!-- diagram from video at 01:16 -->
24. 01:16 – CoCounsel works: a "Task Progress" list ("Read and analyze the company MSA template and all five executed agreements", "Compare executed agreements against template to identify negotiated clauses and concessions", "Research Practical Law for standard MSA language and market positions", "Research Westlaw for enforceability in Delaware and Massachusetts", "Draft pre-approved fallback language for commonly negotiated clauses", "Create negotiation playbook for sales team") and the answer "I'll help you create a comprehensive negotiation playbook by analyzing your executed agreements against your standard template and market standards." with "Key Findings from Document Comparison" (Clause / Template Position / Common Concession / Frequency: "Liability Cap – 6 months of fees – 12 months of fees – 4/5 deals"; "Liability Cap Exceptions – Fraud/willful misconduct only – Added: gross negligence, confidentiality breach, data breach, IP infringement – 3/5 deals"; "Assignment Rights – Asymmetric (Customer restricted) – Balanced/reciprocal – 2/5 deals"; "Payment Terms – 30 days – 45 days – 1/5 deals"), scrolling on to "Late Payment Rate 1.5% monthly" and "IP Ownership Service Provider retains all IP" while the last step "Create negotiation playbook for sales team" shows "Working..." (about 76.5 s).

<!-- diagram from video at 01:19 -->
25. 01:19 – The artifact "msa_negotiation_playbook.md": "Silvern Capital Services MSA Negotiation Playbook" / "Executive Summary" ("This playbook provides sales with guidance on negotiating Master Services Agreements based on analysis of our last five executed deals, market standards from Practical Law, and enforceability research for Delaware and Massachusetts. ...") / "How to Use This Playbook" ("1. Start with the template position", "2. Use fallback positions when needed", "3. Escalate to legal", "4. Document concessions") / "Part 1: Commonly Negotiated Clauses" (Clause / Negotiation Frequency / Typical Customer Ask: "Liability Cap 4/5 deals (80%) Increase from 6 to 12 months of fees"; "Liability Cap Exceptions 3/5 deals (60%) Add gross negligence, confidentiality, data breach"; "Assignment Rights 2/5 deals (40%) Make assignment rights reciprocal"; "Payment Terms 1/5 deals (20%) Extend from 30 to 45 days"; "Late Payment Rate 1/5 deals (20%) Reduce from 1.5% to 1.0% monthly"; "IP Ownership 1/5 deals (20%) Customer ownership of deliverables"), with supporting documents "pl_liability_analysis.md", "pl_assignment_analysi…", "pl_ip_ownership_analysi…".

<!-- diagram from video at 01:23 -->
26. 01:23 – In Slack, Ben types "Analyzed our last 5 deals in CoCounsel. Same clauses getting negotiated every time. Drafted pre-approved fallback positions grounded in Practical Law and adding them to the playbook. Sales can now negotiate these without legal escalation." and attaches "msa_negotiation_playbook.docx" (Word Document); he sends it (about 85 s).

<!-- diagram from video at 01:27 -->
27. 01:27 – Daniel replies: "This changes everything - @Mia can you get back in front of those accounts? @Tariq let's move on the onboarding side".

<!-- diagram from video at 01:31 -->
28. 01:31 – A collage of Cowork windows with Slack updates on top: Mia "Building new prospecting emails and campaigns based on the updated onboarding" (Cowork: "Draft up the emails with the Gmail connector so I can send them directly, please"); Tariq "Got it! Taking the friction points from the analysis above and sprinting with engineering." (Cowork task "Create Asana tasks from deal analysis", "Should I create a new Asana project for these tasks, or add them to an existing project?", a card "Deal Loss Action Plan — Q1 2026" with "Create project"); more windows (documents, a terminal) pile up (to about 96 s).

<!-- diagram from video at 01:37 -->
29. 01:37 – A row of connector logos (Google BigQuery, Slack, Hex, Docusign, Intercom, HubSpot, Asana, Gmail).

<!-- diagram from video at 01:40 -->
30. 01:40 – A checklist ticks itself off: "Map the pipeline problem", "Find the root cause", "Launch a pilot", "Prioritize the product gaps".

<!-- diagram from video at 01:44 -->
31. 01:44 – Slack reactions: Amanda | GM "Wow! I've never seen the company move like this before." (reactions 12, 11, 9, 9, 7); around it Daniel "Team did this 🙌 (I just kept the calendar)", Mia "Pipeline is moving, three follow-ups before lunch. Let's go!!", Tariq "🚀🚀🚀", Ben "For the record: 2-day legal review. Adding that to my resume.", Divya "Numbers don't lie" (cut off).

<!-- diagram from video at 01:48 -->
32. 01:48 – The Silvern Capital dashboard again, improved: "$41.6M" total pipeline, "$11.8 M" at-risk value, win rate "69%", lost to ClearEdge "22%", "30 days" average onboarding; new rows "Langford & Reid" and "Dunmore & Fox".

<!-- diagram from video at 01:52 -->
33. 01:52 – Caption "Customize Cowork for your team with plugins.", then "Bring ambitious projects to life faster than ever before." (about 115 s).

<!-- visual at 01:58 skipped: end card: Claude logo -->

**Summary:** The video shows what changes when a team's workflow stops being one person's playbook and becomes a shared toolkit anyone can install.

### Key takeaways

- **A plugin is a packaged set of skills built around a job.** Where a skill is one playbook, a plugin is several — skills, plus the connectors and subagents they depend on. (A subagent is a purpose-built helper a skill can spin up to handle one part of the work in its own context — e.g., a research subagent for a research step, a drafting subagent for a drafting step.)
- **Plugins teach Claude your team's way of working.** Install a finance plugin and Claude knows the way your team analyzes equities. Install a legal plugin and it knows your contract playbook. The expertise travels with the install, not the person.
- **Anthropic publishes plugins for common roles** — finance, legal, sales, marketing, customer support, product management, and more. You can install one off the shelf, customize it, or build your own.

### Two kinds of plugins

Plugins come in two flavors — both useful, both common.

**Shape 1: An end-to-end process bundled together.** When the work has many sequential steps, you can package the skills for each step into a plugin so the whole process runs as one. For example, a monthly-close plugin might include separate skills for pulling the actuals, building the variance table, and drafting the board memo — each one a step in the larger workflow. Anyone on the team installs the plugin and gets the entire process the way you do it.

**Shape 2: A team's most-used skills bundled together.** This is great for a set of recurring jobs the team does. You can bundle the most important ones into a single plugin. For example, a finance plugin might include separate skills for variance analysis, financial modeling, investment-memo drafting, and quarterly reports. They aren't dependent on each other — they're just the skills the team reaches for most. Bundling them means new teammates install one thing and have the team's whole toolkit.

Explore the interactive below to see the different shapes of plugins.

Explorer: a mock plugin detail page lets the learner switch between two sample plugins, one a function's toolkit and one an end-to-end pipeline, clicking metadata, toggle, description, skills, and connectors to reveal explanations of each part.

Two plugins, two shapes

Legal

function’s toolkit

Experiment Readout

end-to-end pipeline

#### Legal

›

Anthropic & Partners

›

1.2.0

›

Anthropic

›

9 hours ago

›

The contract and review work a legal team does most.

Skills

Click any skill to see what it does.

Redline an NDA against the house playbook.

›

/nda-review

Pull key terms, dates, and obligations from any contract.

›

/contract-summary

Find pre-approved fallback language for a given clause.

›

/clause-library

Flag jurisdiction-specific issues in a draft.

›

/regulatory-check

Pull public filings and prior deal history.

›

/counterparty-research

›

*Stay in the loop.* A plugin enables Claude to run your workflows, but the output is still yours to review.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 2 tabs; Legal has 8 items that each open an explanation (plugin menu, Enabled toggle, Source, Version, Author, Last updated, Description, Connectors) and 5 skills that expand; Experiment Readout has 7 such items (no Author) and 6 skills; one explanation and one skill can be open at a time, independently, so (8 + 1) × (5 + 1) = 54 and (7 + 1) × (6 + 1) = 56 states, 110 in all, made of 15 explanations and 11 skill expansions; all 15 and all 11 captured.)*

#### Legal — plugin details (labels on the mock page)

Source › Marketplace (Anthropic & Partners) · Version › 1.2.0 · Author › Anthropic · Last updated › 9 hours ago · Description › The contract and review work a legal team does most.

Connectors › Box · Egnyte · Slack · M365 · Atlassian

#### Legal — Plugin menu

Edit with Claude is usually in this menu. It lets you tailor a plugin to your work, either by entering the context yourself, or by letting Claude search your connectors to find what it needs to customize the plugin for you. You can’t edit a plugin your organization manages or one a teammate shared with you.

#### Legal — Enabled toggle

Enabled toggle — turns the whole plugin on or off for you. When it’s on, every skill below is available; when it’s off, none of them are. (If your admin set it to Required, this toggle is locked on.)

#### Legal — Source

Marketplace (Anthropic & Partners) — built and maintained by Anthropic or a partner. Updates ship to you automatically when a new version is published.

#### Legal — Version

Version — bumped each time the plugin is updated. A jump from 1.0 to 1.2 means it’s been revised since you last looked.

#### Legal — Author

Author — who built and maintains it. For Marketplace plugins this is Anthropic or a partner; for your organization’s plugins it’s usually a teammate or your enablement team.

#### Legal — Last updated

Last updated — how recently it was touched. Hours or days = actively maintained. Months = check whether it still matches how your team works.

#### Legal — Description

Description — the plugin author’s one-line summary of what it’s for. Use it to decide whether to install before reading every skill.

#### Legal — skills (click to expand)

/nda-review: Compares incoming language to the house position; flags deltas; produces a redline + a short rationale per change.

/contract-summary: One-page summary: parties, term, fees, termination triggers, indemnity, key dates calendar.

/clause-library: Searches the team’s clause bank by topic; returns the approved alternatives in priority order.

/regulatory-check: Checks the draft against the jurisdiction’s known requirements; flags missing notices or non-compliant clauses.

/counterparty-research: Public filings, prior contracts on file, recent press. One-page brief on who you’re negotiating with.

#### Legal — Connectors

Connectors — the apps this plugin reaches into. Box and Egnyte for the contracts on file; Slack and M365 for where the requests come in; Atlassian for tracking what’s open. The skills above use these so you don’t paste data in by hand.

#### Experiment Readout (end-to-end pipeline)

Experiment Readout

Source › From your organization · Version › 1.0.0 · Last updated › 3 days ago · Description › Run an A/B test from raw results to shipped readout.

Skills

Click any skill to see what it does.

- Pull experiment exposures and metrics from the warehouse. › /pull-results
- Break results down by the cuts that matter (platform, plan, geo). › /segment-cuts
- Validate traffic balance, sample ratio, and metric definitions. › /sanity-check
- Build the lift charts and confidence-interval plots. › /visualize
- Draft the decision memo in the team’s readout format. › /write-readout
- Draft the TL;DR for the experiments channel. › /ship-summary

Connectors › BigQuery · Slack · Hex

#### Experiment Readout — Plugin menu, Enabled toggle, Version, Last updated, Description

*(editor: these five explanations are word for word the same as on the Legal tab, above)*

#### Experiment Readout — Source

From your organization — built by someone in your organization and added to your private marketplace. Updates flow when the owner re-uploads or syncs from GitHub.

#### Experiment Readout — skills (click to expand)

/pull-results: Joins exposures to event tables, dedupes by user, returns one row per user per metric for the experiment window.

/segment-cuts: Computes lift per segment, flags any segment where the effect reverses sign or loses significance.

/sanity-check: Runs a chi-square SRM test, checks pre-period parity, confirms metric definitions match the spec.

/visualize: Generates the team’s standard chart pack: lift over time, CI bars, segment heatmap.

/write-readout: Headline metric → segment cuts → risks → recommendation. Same shape every readout.

/ship-summary: Drafts a Slack-ready two-line summary with a link to the full readout — you post it.

#### Experiment Readout — Connectors

Connectors — the apps this plugin reaches into. BigQuery for the experiment data; Hex for the visualizations; Slack for where the readout gets shared. The skills above use these so you don’t export and re-import.

The shape that matters in either case: a plugin is a package built around *workflows* . "Renewal prep for our customer success team" is a plugin. "Equity research for our fund" is a plugin. "The monthly board cycle for the CFO's office" is a plugin.

### Install a plugin from the Anthropic marketplace

Anthropic publishes plugins for the most common roles in knowledge work, each one built and maintained as a starting point you can use as-is or shape to your team. Find them on the [plugins page](https://claude.ai/desktop/customize/plugins). Browse for the plugin that matches your work, add it, and connect the tools it uses. The plugin's skills become available immediately.

### Customize a plugin to fit your team

A plugin from the marketplace is a strong default, not a final answer. The skills and connectors inside use a generic version of the workflow; your team has its own templates, definitions, and steps. You can usually shape an installed plugin to match, though not one your organization manages or a teammate shared with you.

After you've installed the plugin, open [your plugins](https://claude.ai/desktop/customize/plugins/yours), select the plugin, and choose **Edit with Claude** from its menu. This opens a new conversation where you and Claude work together to tailor the plugin. You can add a starter prompt by directing it to specific assets, sharing context, or uploading the examples you want it to use as a base. Claude will then update the plugin to be true to your team's context.

For example, you could say something like:

Here are our last three red-lined NDAs. Update the NDA skill in this plugin so the format and tone match these.

Claude adapts the plugin, and you save it to keep the changes. The more you shape it to your team's actual work, the more leverage it produces.

### Build your own plugin

If your team has a workflow that doesn't fit any existing plugin, you can build one by working with Cowork. It will bundle the skills the workflow needs, include any connectors it depends on, and package it for easy installation into your instance of Cowork.

Most teams start small. One skill for the most repetitive task. Then another. By the time it has three or four skills and the connectors that matter, it's a plugin worth sharing — and you'll learn how to share it with your team in Lesson 13.

Your admin may have already published plugins for your organization, so check the [plugins page](https://claude.ai/desktop/customize/plugins), also called the Directory, before you build anything yourself.

### Try it now

Let's find the plugins that fit your work. In a new Cowork conversation, type:

/setup-claude

The skill starts a short interview. Claude asks about the type of work you do, then suggests a plugin that would work best for your needs. You can easily add the plugin right from chat and test it out in the conversation. Once installed, customize it for your team.
