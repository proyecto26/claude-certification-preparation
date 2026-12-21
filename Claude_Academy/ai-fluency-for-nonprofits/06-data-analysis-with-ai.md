# Data analysis with AI

> Source: https://academy.claude.com/courses/ai-fluency-for-nonprofits/data-analysis-with-ai · 45 min

**By the end, you'll be able to:**

- Use the Delegation-Diligence loop to systematically validate AI's analytical capabilities for your specific work
- Apply Description and Discernment to identify patterns in your data while recognizing AI's limitations
- Build confidence in AI-assisted analysis by testing against data you already understand

### Video: Data analysis with AI

In our last lesson, we dealt with data privacy and security—what you absolutely need to protect and how to do it. So now, let's talk about the question that's probably stopped you from using AI for data analysis in the first place:

<!-- visual at 00:15 skipped: speaker lower-third (name card) -->

#### How can I trust the results?

Today's lesson is about the delegation diligence loop, specifically building confidence in AI's analytical capabilities for your specific work by systematically testing it against data you already understand.

<!-- diagram from video at 00:26 -->
```mermaid
flowchart TD
  A["DELEGATION"]
```

<!-- diagram from video at 00:28 -->
```mermaid
flowchart TD
  A["DELEGATION"] --> B["DILIGENCE"]
```

<!-- diagram from video at 00:30 -->
```mermaid
flowchart TD
  A["DELEGATION"] --> B["DILIGENCE"]
  B --> A
```

By doing this, you can better understand how AI will support your specific circumstances.

#### Delegation-Diligence loop

The process starts with delegation. Here's how this works.

<!-- diagram from video at 00:45 -->
```mermaid
flowchart LR
  A["Delegation approach:<br/><br/>reproduce past data<br/>analysis using AI"]
  B["Diligence questions:<br/><br/>evaluate AI output<br/>quality against<br/>known results"]
  A --> B
  B --> A
  style A fill:#C95B3F,color:#1a1a1a,stroke:none
  style B fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  linkStyle 0 stroke:#e8e8e0
  linkStyle 1 stroke:#e8e8e0
```

1. First, identify a specific analytical task you do regularly that you want to delegate to AI.
2. Find past data where you already completed the analysis, and then work with AI to reproduce what you did, evaluating what works and what doesn't.

<!-- diagram from video at 00:59, 01:02 -->
```mermaid
flowchart LR
  A["Delegation approach:<br/><br/>reproduce past data<br/>analysis using AI"]
  B["Diligence questions:<br/><br/>evaluate AI output<br/>quality against<br/>known results"]
  A --> B
  B --> A
  style A fill:#C95B3F,color:#1a1a1a,stroke:none
  style B fill:#A8BFB4,color:#1a1a1a,stroke:none
  linkStyle 1 stroke:#e8e8e0
```

3. Refine your approach and test again.

<!-- diagram from video at 01:04 -->
```mermaid
flowchart LR
    A["Delegation approach:<br/><br/>reproduce past data<br/>analysis using AI"]
    B["Diligence questions:<br/><br/>evaluate AI output<br/>quality against<br/>known results"]

    A -->|" "| B
    B -->|" "| A

    style A fill:#C95B3F,color:#1a1a1a,stroke:none,rx:10
    style B fill:#A8BFB4,color:#1a1a1a,stroke:none,rx:10
```

If AI can match your known results, you know how to use it and trust it for similar future tasks. And if not, you've learned that this task is something you shouldn't delegate.

So let me show you what this looks like in practice, and then we'll talk through what to do if you're not that data savvy to begin with.

#### Data analysis scenario

- Scenario:
Meet Rio, the program director at Valley Veterans Services.

<!-- diagram from video at 01:22 -->
```mermaid
flowchart TD
  subgraph V["Valley Veterans Services"]
    v1["Analyzes program attendance alongside employment outcomes calculating participation rates."] ~~~ v2["Tracking monthly changes, and determining whether attendance correlates with job placement success. This analysis takes hours."] ~~~ v3["Rio wants to interpret the results himself, but could do without the data cleaning, and formula mayhem he usually finds himself in."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class v1,v2,v3 dim
```

Every quarter, he analyzes program attendance alongside employment outcomes, calculating participation rates, tracking monthly changes, and determining whether attendance correlates with job placement success.

<!-- diagram from video at 01:25 -->
```mermaid
flowchart TD
  subgraph V["Valley Veterans Services"]
    v1["Analyzes program attendance alongside employment outcomes calculating participation rates."] ~~~ v2["Tracking monthly changes, and determining whether attendance correlates with job placement success. This analysis takes hours."] ~~~ v3["Rio wants to interpret the results himself, but could do without the data cleaning, and formula mayhem he usually finds himself in."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class v2,v3 dim
```

<!-- diagram from video at 01:32 -->
```mermaid
flowchart TD
  subgraph V["Valley Veterans Services"]
    v1["Analyzes program attendance alongside employment outcomes calculating participation rates."] ~~~ v2["Tracking monthly changes, and determining whether attendance correlates with job placement success. This analysis takes hours."] ~~~ v3["Rio wants to interpret the results himself, but could do without the data cleaning, and formula mayhem he usually finds himself in."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class v3 dim
```

This analysis consistently takes him hours. Considering delegation, Rio knows he wants to continue using the results of this analysis to improve his program. He wants to interpret the results himself, but he could do without the data cleaning and formula mayhem he usually finds himself in to do the actual analysis.

<!-- diagram from video at 01:41 -->
```mermaid
flowchart TD
  subgraph V["Valley Veterans Services"]
    v1["Analyzes program attendance alongside employment outcomes calculating participation rates."] ~~~ v2["Tracking monthly changes, and determining whether attendance correlates with job placement success. This analysis takes hours."] ~~~ v3["Rio wants to interpret the results himself, but could do without the data cleaning, and formula mayhem he usually finds himself in."]
  end
```

 So in order to test whether AI is appropriate in this scenario, he's going to evaluate it using last quarter's data.

- Context:
He knows exactly what this data showed after he analyzed it without AI, and he has the raw messy data from before he started. This is his test case.

<!-- on-screen at 02:04 -->
*(on screen at 02:04, spreadsheet window "valley_veterans_q3_2024.numbers", Sheet 1: rows of participants VVS030 to VVS060 with names, emails, phone numbers, a program type ("Housing Support", "Mental Health", "Job Training", "Job Training + Housing Support") and three monthly attendance columns)*

Rio uploads the data and starts to work with AI, using description and discernment to perform his analysis.

<!-- on-screen at 02:11 -->
*(on screen at 02:11, the "Evening, Rio" home screen with the first sentence of the prompt typed in the message box, no file attached yet, "Sonnet 4.5" selected)*

> I'm sharing attendance data and employment outcome data from our job training program last quarter.

<!-- on-screen at 02:12, 02:16 -->
*(on screen at 02:12, 02:16, the file "valley_veterans_q3_2024_data.csv" is dragged onto the "Evening, Rio" home screen ("Drop files here to add to chat"); it is then attached below the sentence already typed)*

Only each time AI responds, Rio is going to check the results against what he knows to be true and jot down potential gaps in AI's reasoning.

<!-- on-screen at 02:20 -->
*(on screen at 02:20, the finished first response flashes on screen beside its chart panel "Attendance employment analysis · PNG"; its text is shown in full at 03:20 below)*

Sometimes additional description helps AI get the outcome he's looking for. In these cases, Rio knows he has to include that kind of information for future data analysis tasks. Other times, Rio might find legitimate capability gaps. This is the delegation diligence loop in action. Rio's diligence to evaluate the model's capabilities can change what he chooses to delegate to AI in the future.

- Prompt:
His first attempt might look like: "I'm sharing attendance data and employment outcome data from our job training program last quarter. Please analyze the participation patterns across the three months and graph the correlations between attendance levels and employment success. I'm particularly interested in understanding whether consistent attendance predicts better job placement outcomes."

<!-- on-screen at 02:48, 03:08 -->
*(on screen at 02:48, 03:08, the full prompt above is typed on the "Evening, Rio" home screen with "valley_veterans_q3_2024_data.csv" attached and "Sonnet 4.5" selected, and is sent at 03:08)*

- What Claude creates:
AI responds with a summary. But rather than assuming this is fact, Rio checks this against his records and notes what's good and what's not.

<!-- on-screen at 03:15 -->
*(on screen at 03:15, chat "Job training program outcomes analysis": Claude's first steps under Rio's prompt)*

> I'll analyze the attendance and employment outcome data from your job training program. Let me start by examining the data structure.

> Examining the CSV file to understand the data structure and available fields

> Perfect! Now I'll analyze this data to understand participation patterns and the relationship between attendance and employment outcomes. Let me create a comprehensive analysis with visualizations.

> Analyzing the attendance and employment data to identify patterns and correlations

> Interesting! Now let me create comprehensive visualizations to illustrate these findings:

> Now let me create a detailed statistical breakdown document:

> Perfect! Let me create one more focused visualization specifically for the correlation analysis:

> Creating a focused visualization highlighting the correlation between atten…

<!-- on-screen at 03:20, 03:24 -->
*(on screen at 03:20, 03:24, the summary, beside the chart panel "Attendance employment analysis · PNG" titled "Valley Veterans Job Training Program - Q3 2024 Analysis Attendance Patterns and Employment Outcomes")*

> **Summary**

> I've completed a comprehensive analysis of your Q3 2024 job training program data. Here are the **key findings**:

> **Bottom Line: Attendance Strongly Predicts Success**

> While the overall statistical correlation is weak (0.055), the categorical analysis reveals a **clear and powerful trend**: participants with higher attendance rates achieve substantially better employment outcomes.

> **Critical Insights:**

> **Placement Rates by Attendance:**

> - **Very High (80-100%)**: 71.4% placement rate

> - **High (60-80%)**: 46.7% placement rate

> - **Medium (40-60%)**: 33.3% placement rate

> - **Low (0-40%)**: 0.0% placement rate

> **Monthly Patterns:**

> - Attendance peaked in August (9.2 sessions) but **declined sharply in September** (7.2 sessions)

> - This September drop-off represents a 22% decrease and warrants attention

> **Program Performance:**

> - Job Training programs achieved a **54.8% placement rate**

> - Job Training + Housing Support showed exceptional results at **90%** placement

<!-- diagram from video at 03:24 -->
*(on screen at 03:24: the six charts in the "Attendance employment analysis" panel, under the title "Valley Veterans Job Training Program - Q3 2024 Analysis / Attendance Patterns and Employment Outcomes". Values printed on the chart are given as shown; values marked ≈ are unlabeled bars or points read against the axis gridlines.)*

**Monthly Attendance Trends Q3 2024** (bar chart; y axis "Average Sessions Attended", 0 to 10)

| Month | Average Sessions Attended |
|---|---|
| July | 8.3 |
| August | 9.2 |
| September | 7.2 |

**Attendance Rate Distribution by Employment Outcome** (box plot; y axis "Attendance Rate (%)", 25 to 225)

| Outcome | Box (≈) | Median (≈) | Whiskers (≈) | Outlier points (≈) |
|---|---|---|---|---|
| Placed | 75 to 107 | 87 | 53 to 135 | 180, 185, 205, 225 |
| Not Placed | 62 to 123 | 82 | 30 to 195 | 220 |

**Attendance Rate vs Employment Success** (scatter plot; x axis "Attendance Rate (%)", 25 to 225; y axis "Employment Outcome" with two rows, "Placed" and "Not Placed"; legend "Placed" (green), "Not Placed" (red)): the green "Placed" points run along the top row from about 60% to 225%, and the red "Not Placed" points along the bottom row from about 25% to 220%.

**Placement Rate by Attendance Category** (bar chart; y axis "Placement Rate (%)", 0 to 100; a dashed "Overall Rate" line at ≈47%)

| Attendance category | Placement Rate |
|---|---|
| Low (0-40%) | 0.0% (n=2) |
| Medium (40-60%) | 33.3% (n=9) |
| High (60-80%) | 46.7% (n=15) |
| Very High (80-100%) | 71.4% (n=14) |

**Monthly Attendance by Employment Outcome** (grouped bar chart; y axis "Average Sessions Attended", 0 to 10; legend "Placed", "Not Placed")

| Month | Placed (≈) | Not Placed (≈) |
|---|---|---|
| July | 9.0 | 7.6 |
| August | 9.8 | 8.7 |
| September | 7.0 | 7.3 |

**Participant Distribution by Attendance** (grouped bar chart; y axis "Number of Participants", 0 to 10; legend "Placed", "Not Placed")

| Attendance category | Placed | Not Placed |
|---|---|---|
| Low (0-40%) | 0 | 2 |
| Medium (40-60%) | 3 | 6 |
| High (60-80%) | 7 | 8 |
| Very High (80-100%) | 10 | 4 |

AI correctly identified the correlation between program attendance and job placement, but it missed a critical insight around the combined housing assistance and job placement program.

<!-- on-screen at 03:28 -->
*(on screen at 03:28, the end of the first response with its download cards)*

> **Your Files:**

> View comprehensive analysis graphs

> View correlation analysis

> View detailed report

> The data clearly shows that maintaining 60%+ attendance should be a program priority, as this threshold marks where placement rates begin to approach and exceed your overall program average.

> - Attendance employment analysis · Image · PNG · Download

> - Correlation analysis · Image · PNG · Download

> - Attendance analysis report · TXT · Download

> Download all

- Follow up prompts:
So Rio refines his description, asking AI to try again but pay special attention to the program type.

<!-- on-screen at 03:36 -->
*(on screen at 03:36, Rio's follow-up typed in the message box)*

> Thanks! This is what I found as well, but can you try again paying extra attention to the programs they were enrolled in?

This time AI catches its mistake.

<!-- on-screen at 03:44, 03:46 -->
*(on screen at 03:44, 03:46, Claude's corrected analysis)*

> You're absolutely right - let me reanalyze this paying closer attention to the program enrollment patterns. I noticed something odd in my previous analysis that I need to correct.

> Reanalyzing with specific focus on program enrollment patterns and how t…

> Wow! Now I see the real story. Let me create updated visualizations that highlight these critical program-specific findings:

> Creating updated visualizations focused on program enrollment patterns

> Creating a corrected comprehensive report focus… · corrected_program_analy…

> **Corrected Analysis - You Were Right!**

> I apologize for missing the crucial program-specific patterns in my first analysis. Here's what the data **actually** shows:

> **The Real Story:**

> **Job Training + Housing Support is your superstar program:**

> - **90% placement rate** (9 out of 10 participants)

> - 84.3% attendance rate

> - Dramatically outperforms every other program

> **Program Type Matters More Than Attendance Alone:**

> - Job Training programs: 54.8% placement

> - Non-Job Training programs: 37.9% placement

> - **Difference: 16.9 percentage points**

> **Critical Insights I Missed:**

> 1. **Attendance rates are misleading** - Housing Support shows "162% attendance" because participants attend 32 sessions when only 20 are scheduled. This suggests cross-program enrollment or additional sessions.

So Rio notes that for future quarters, he'll need to specifically request the AI to consider the program type when performing its analysis.

<!-- on-screen at 03:48 -->
*(on screen at 03:48, the rest of the corrected analysis (the start of insight 2 is scrolled out of view) and its download cards, while "Great" is being typed in the message box)*

> lose 50%+ of attendance in September, while Housing Support and Mental Health stay consistent.

> 3. **Housing Support is the secret ingredient** - Adding Housing Support to Job Training increases placement rates from 38.1% to 90.0% (a 136% improvement!).

> **Updated Recommendations:**

> 1. **Expand Job Training + Housing Support** from 10 to 30 participants

> 2. **Investigate what makes Housing Support so effective** and add it to standalone Job Training

> 3. **Address the September attendance crisis** specifically in Job Training programs

> 4. Within Job Training, maintain the 70% attendance threshold (73.3% placement above it)

> **Your Updated Files:**

> View program-specific analysis

> View corrected report

> Thank you for catching that - the program enrollment patterns tell a much more actionable story than attendance rates alone!

> - Program specific analysis · Image · PNG · Download

> - Corrected program analysis · TXT · Download

> Download all

Then he does something harder: "Can you also look at this based on when participants enrolled?" AI responds as Rio observes that despite not knowing the enrollment data, AI could help extract it.

<!-- on-screen at 03:58 -->
*(on screen at 03:58, Rio's next prompt and the start of the reply, beside the chart panel "Program specific analysis · PNG")*

> Great! Can you also look at this based on when participants enrolled?

> Excellent question! Let me check the data to see if we have enrollment date information.

<!-- diagram from video at 03:58 -->
*(on screen at 03:58: the six charts in the "Program specific analysis" panel, under the title "Valley Veterans Q3 2024: Program-Specific Analysis / Key Finding: Job Training + Housing Support Shows Exceptional Results (90% Placement)". Values printed on the chart are given as shown; values marked ≈ are unlabeled bars read against the axis gridlines.)*

**Employment Placement Rate by Program / Job Training + Housing Support Leads** (the second title line starts with an empty glyph box; horizontal bar chart; x axis "Placement Rate (%)", 0 to 100; a dashed "Overall Average" line at ≈47%)

| Program | Placement Rate |
|---|---|
| Mental Health | 28.6% (n=14) |
| Job Training | 38.1% (n=21) |
| Housing Support | 46.7% (n=15) |
| Job Training + Housing Support | 90.0% (n=10) |

**Attendance Rate by Program (Note: Some programs have >100%)** (horizontal bar chart; x axis "Average Attendance Rate (%)", 0 to 150+; a dotted "100% Threshold" line)

| Program | Average Attendance Rate |
|---|---|
| Job Training | 65.2% |
| Job Training + Housing Support | 84.3% |
| Mental Health | 94.0% |
| Housing Support | 162.0% |

**Job Training Programs Show 16.9pp Higher Placement Rate** (bar chart; y axis "Placement Rate (%)", 0 to 100; a dashed "Overall Average" line at ≈47%)

| Group | Placement Rate |
|---|---|
| Job Training Programs | 54.8% (n=31) |
| Non-Job Training Programs | 37.9% (n=29) |

**Within Job Training Programs: Attendance Still Matters** (bar chart; y axis "Placement Rate (%)", 0 to 100)

| Attendance | Placement Rate |
|---|---|
| Low (<50%) | 0.0% (n=4) |
| Medium (50-70%) | 50.0% (n=12) |
| High (>70%) | 73.3% (n=15) |

**Available vs Actual Attendance by Program Type** (grouped bar chart; y axis "Number of Sessions", 0 to 30+; legend "Available", "Actual Avg")

| Program type | Available (≈) | Actual Avg (≈) |
|---|---|---|
| Housing Support | 20 | 32.5 |
| Job Training | 30 | 19.6 |
| Job Training + Housing Support | 30 | 25.3 |
| Mental Health | 25 | 23.5 |

**Job Training + Housing Support: Higher Attendance, Better Outcomes** (grouped bar chart with two y axes: left "Placement Rate (%)", 0 to 100; right "Attendance Rate (%)", 0 to 120; legend "Placement Rate", "Attendance Rate")

| Group | Placement Rate | Attendance Rate |
|---|---|---|
| Job Training Only (n=21) | 38.1% | 65.2% |
| Job Training + Housing Support (n=10) | 90.0% | 84.3% |

<!-- on-screen at 04:04 -->
*(on screen at 04:04, the reply continues)*

> Checking the CSV file structure again to see if there's enrollme… · Show working file

> I don't see an explicit enrollment date column in the data. However, I can infer enrollment timing based on the **attendance patterns across the three months**. Let me analyze when participants likely enrolled based on when they started showing attendance:

> Running `cd /home/claude && python3 << 'EOF' import pandas a…`

He makes a note to cross-reference these results later on.

By going through this process, Rio has systematically validated what AI can and can't do for his quarterly reporting. He's learned that with the right description, AI can accurately reproduce the analysis he used to do manually. But he's also identified clear limitations and areas for follow-up.
- AI needs enrollment dates in the data to do cohort analysis; otherwise it'll try to infer them, which he doesn't want.

And most importantly, Rio now has a tested approach that he can confidently use with this quarter's data and clear notes about what information he needs to include and what context he still needs to add himself.

When Rio uses this validated approach with new data, his diligence continues.
- He'll check whether numbers make sense based on what he knows about his programs.
- He'll take accountability for the final report,
- and he'll be transparent about AI's role if asked.

But now he's working from validated confidence, not guesswork.

#### Key takeaways

So here's the framework.
1. Identify a specific analytical task that you want to delegate. Be precise about what you need.

<!-- diagram from video at 05:00 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    k1["Identify a specific analytical task you want to delegate."] ~~~ k2["Find past data where you already completed that analysis."] ~~~ k3["Work with AI to reproduce your past analysis. Systematically evaluate the results."] ~~~ k4["Identify gaps, refine your delegation, and test again."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class k2,k3,k4 dim
```

2. Then find past data where you already completed that analysis. You need the right answers to evaluate whether AI can arrive at them.

<!-- diagram from video at 05:08 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    k1["Identify a specific analytical task you want to delegate."] ~~~ k2["Find past data where you already completed that analysis."] ~~~ k3["Work with AI to reproduce your past analysis. Systematically evaluate the results."] ~~~ k4["Identify gaps, refine your delegation, and test again."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class k3,k4 dim
```

3. Work with AI to reproduce your past analysis and systematically evaluate the results. What did AI produce? How did it approach the task? How did it communicate findings?

<!-- diagram from video at 05:16 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    k1["Identify a specific analytical task you want to delegate."] ~~~ k2["Find past data where you already completed that analysis."] ~~~ k3["Work with AI to reproduce your past analysis. Systematically evaluate the results."] ~~~ k4["Identify gaps, refine your delegation, and test again."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class k4 dim
```

4. Identify gaps, refine your delegation, and then test again. If you can validate that AI produces correct results, you've built an approach that you can confidently use on new data. But if you can't get there after several refinements, you've learned that this isn't a task you should delegate.

<!-- diagram from video at 05:26 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    k1["Identify a specific analytical task you want to delegate."] ~~~ k2["Find past data where you already completed that analysis."] ~~~ k3["Work with AI to reproduce your past analysis. Systematically evaluate the results."] ~~~ k4["Identify gaps, refine your delegation, and test again."]
  end
```

So this is all great, but what if you're not very comfortable with the data to begin with and wouldn't be able to spot those process gaps yourself? AI can also be a useful tool to brainstorm and implement solutions you might not have thought of on your own. Because AI models are uniquely good at coding, they can help with things like writing Excel formulas, reformatting messy data, and more. In these cases, you can simply bring your question or idea to AI and specifically ask for help understanding what a solution could look like, just like how you would work with a data analyst on your team.

<!-- on-screen at 06:09 -->
*(on screen at 06:09, Claude.ai screen "Welcome, Zoe" with the prompt typed in)*

> I run a conservation non-profit and I have a ton of data from our emails — clicks, open rate, things like that. Can you help me analyze to figure out what emails are most impactful for donations?

As you work with AI, just keep asking for clarifications and explanations so that you can follow the process and understand the final output.

<!-- on-screen at 06:18 -->
*(on screen at 06:18, chat "Email metrics for donation impact": Claude's reply to the prompt)*

> I'd be happy to help you analyze your email data to understand what drives donations! This is a great use case for data analysis.

> To get started, could you share your email data with me? Ideally, I'd need a file (CSV, Excel, etc.) that includes:

> **Essential columns:**

> - Email campaign name/subject line

> - Open rate

> - Click rate

> - Donations received (amount or count)

> - Date sent

> **Also helpful if available:**

> - Number of recipients

> - Unsubscribe rate

> - Specific links clicked

> - Donor segments/audience types

> - Email content themes (appeals, updates, impact stories, etc.)

> Once you upload the data, I can help you:

> - Identify which email characteristics correlate most strongly with donations

> - Find patterns in subject lines, timing, or content that drive giving

> - Create visualizations showing the relationships between engagement metrics and donation outcomes

> - Provide recommendations for optimizing future campaigns

> Do you have this data readily available to share?

Just remember, validation builds confidence, but it doesn't eliminate responsibility. You're still accountable for checking that these results make sense and being transparent about AI's role in your analysis process.

This testing works for any analytical task you're considering:
- donor analysis,
- budget forecasting,
- survey synthesis,
- outcome tracking.

Test first, validate what works, then apply with more confidence, or learn what you shouldn't delegate at all.

<!-- visual at 06:52, 06:56 skipped: next-lesson title slide ("UP NEXT: Workflow augmentation") and the end card (GIVINGTUESDAY / Anthropic logos, QR code, licence line) -->

**Summary:** This video addresses a critical question that nonprofit professionals face when using AI for data analysis: How do I know I can trust the results? You'll follow Rio, a program director at Valley Veterans Services, as he uses the Delegation-Diligence loop to systematically validate AI's analytical capabilities using past data where he already knows the answers. The video demonstrates how to build confidence through testing, identify capability gaps, and develop an approach you can apply to new data with confidence.

### Key takeaways

- **Test AI against data you already understand** : Before trusting AI with new analysis, validate it using past data where you know the correct results. If AI can match your known results with the right guidance, you can confidently use it for similar future tasks
- **Use Discernment to identify gaps in AI's reasoning** : As you test, note where AI misses important context and what additional Description you need to provide
- **Build validated approaches, not blind trust** : Each testing round teaches you what AI does well and where it needs guidance. Document what works so you can replicate it
- **AI can help even if you're not data-savvy** : If you're not comfortable with data analysis yourself, AI can help brainstorm solutions, write Excel formulas, and reformat messy data—just keep asking for clarifications so you understand the process
- **Validation builds confidence but doesn't eliminate responsibility** : You're still accountable for checking that results make sense and being transparent about AI's role

### Exercises

Exercise 1

Exercise 2

Exercise 3

#### Messaging analysis

This exercise uses lower-stakes data (your own public communications) to practice the Description-Discernment loop for data analysis.

**Part I: Gather your data**

Collect 10-20 examples of your organization's communications—social media posts, email subject lines, newsletter headlines, or event announcements. Include a mix of what you consider high-performing and lower-performing content.

**Part II: Analyze with AI**

Share your dataset with AI and ask it to identify patterns:

- What themes or topics appear in your higher-performing content?
- What language, tone, or formatting patterns emerge?
- Are there any gaps between what you communicate and what resonates?

**Part III: Apply Discernment**

Evaluate AI's analysis:

- Do the identified patterns match your intuition about what works?
- What context is AI missing about your audience or goals?
- Are there patterns AI identified that surprise you?

**Reflection:**

- What are you trying to learn from your dataset?
- How does higher-performing content align with your authentic voice and organizational values?
- Are you reaching the right audience?

**Stretch goal** : Use AI to audit how your messaging compares with your organization's stated mission and values, find discrepancies, and create a messaging guide from the analysis.

*(interactive: all states captured from the page)*

#### Exercise 2 — Analyzing donor giving patterns

This exercise applies data analysis skills to high-stakes fundraising data, building on the data hygiene practices from Lesson 5.

**Part I: Prepare your data**

Use the sanitized donor dataset from Lesson 5, or prepare a new one by removing personally identifiable information. Ensure you have historical giving data across multiple time periods.

**Part II: Analyze with AI**

Ask AI to identify patterns in:

- Donor retention rates over time
- Recurring vs. one-time donation patterns
- Campaign effectiveness comparisons
- Giving trends by amount ranges

**Part III: Apply Discernment**

Critically evaluate AI's findings:

- Do the trends match what you know about your donor base?
- Is AI only focusing on monetary value, missing relationship factors?
- What patterns would help strengthen donor relationships, not just maximize revenue?

**Reflection:**

- What might the costs of implementing efficiency recommendations be? (e.g., If findings suggest focusing on major donors at the expense of small donors, what's the impact on community perception or long-term sustainability?)
- What patterns would help strengthen relationships with donors beyond just giving amounts?

#### Exercise 3 — Trend analysis to anticipate community needs (stretch goal)

This advanced exercise combines multiple data sources to practice predictive analysis—a highly requested capability.

**Part I: Gather diverse sources**

Collect information you already use to understand community needs:

- Your own program data and service requests
- External reports or datasets about your community
- News or policy developments affecting your constituents

**Part II: Analyze for emerging patterns**

Ask AI to help you identify:

- Trends in the types of support people are requesting
- External factors that might increase or change demand
- Gaps between current services and emerging needs

**Part III: Apply rigorous Discernment**

This analysis requires the highest level of critical evaluation:

- How do AI's predictions compare with your direct community experience?
- What systemic factors or local context might AI be missing?
- What values do you need to keep in mind as you anticipate community needs with dignity and respect?

**Reflection:**

- How can you approach this process responsibly?
- What factors and systemic issues can explain or contextualize what AI cannot?

### Lesson reflection

- How did testing AI against data you already understood change your confidence in using it for new analysis?
- What gaps or limitations did you identify that will shape how you delegate data analysis tasks in the future?

### My notes

- *(reworded: the course words this differently now)* Today's lesson is about the delegation-diligence loop. Specifically, building confidence in AI's analytical capabilities for your specific work by systematically testing it against data you already understand.

If AI can match your known results, you know how to use it and trust it for similar future tasks. If not, you've learned that this task is something you shouldn't delegate.

- Follow up prompts:
Rio refines his description, asking AI to try again but pay special attention to the program type. This time, AI catches its mistake. Rio notes that for future quarters, he'll need to specifically request the AI to consider the program type when performing its analysis.

Then he tests something harder. Can you also look at this based on when participants enrolled?

- AI needs enrollment dates in the data to do cohort analysis. Otherwise, it will try to infer them, which he doesn't want.
Most importantly, Rio now has a tested approach that he can confidently use with this quarter's data and clear notes about what information he needs to include and what context he still needs to add himself. When Rio uses this validated approach with new data, his diligence continues:

- *(reworded: the course words this differently now)* You can simply bring your question or idea to AI and specifically ask for help understanding what a solution could look like, just like how you would work with a data analyst on your team. As you work with AI, just keep asking for clarifications and explanations so you can follow the process and understand the final output. Just remember, validation builds confidence, but it doesn't eliminate responsibility. You're still accountable for checking that these results make sense and being transparent about AI's role in your analysis process.
This testing works for any analytical task you're considering:
