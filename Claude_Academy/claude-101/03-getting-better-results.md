# Getting better results

> Source: https://academy.claude.com/courses/claude-101/getting-better-results · 10 min

**By the end, you'll be able to:**

- Recognize common challenges when starting out with AI and use troubleshooting techniques to overcome them
- Define AI Fluency and know where to go to learn more about working with AI in a fluent way
- Explain how you might set up evals to better understand how Claude might perform with your unique workflows

### Common challenges and how to fix them

As you start working with Claude, you'll likely encounter moments where the response isn't quite what you expected. This is normal—and it's an opportunity to refine your approach. Here are some of the most common challenges and how to address them.

| Challenge | What's happening | Try this |
| --- | --- | --- |
| **Claude's response is too generic** | Your prompt didn't include enough context about your specific situation | Add details about your audience, role, or constraints. Instead of "Write an email about the project delay," try "Write an email to our enterprise client explaining that the software integration will be delayed by two weeks. They've been patient so far but this is the second delay. Keep it professional but apologetic." |
| **The response is too long (or too short)** | Claude is guessing at appropriate length | Be explicit: "Give me a two-paragraph summary" or "Keep this under 100 words" or "I need a comprehensive analysis—length isn't a concern." |
| **Claude didn't follow my format** | Claude understood *what* you want but not *how* you want it presented | Show, don't just tell. Provide an example of the format, or describe the structure explicitly: "Use bullet points with bold headers for each section." |
| **I got confident-sounding information that turned out to be wrong** | Claude occasionally generates plausible but incorrect information, especially with specific facts or niche topics | For high-stakes work, verify key facts independently. Ask Claude to cite sources or indicate confidence level. Use web search to ground responses in current information. |
| **The tone isn't right** | Claude defaults to helpful and professional, which may not match your needs | Describe the tone in plain language: "Make this more conversational" or "This should sound authoritative and formal." Provide an example of writing in the style you want. |

### The iteration mindset

One of the most important shifts when working with Claude is recognizing that your first prompt rarely produces a perfect result—and that's okay. Think of your initial prompt as the start of a conversation, not a one-shot request.

Effective Claude users:

- **Treat first drafts as starting points.** Review what Claude produces, identify what's working and what isn't, then refine.
- **Give specific feedback.** "Make it shorter" is fine, but "Cut the first two paragraphs and make the conclusion more action-oriented" is better.
- **Know when to start fresh.** If a conversation has gone off track, sometimes it's faster to open a new chat with a clearer prompt than to try to redirect.

### What is AI Fluency?

AI Fluency is the ability to collaborate effectively with AI tools—not just knowing which buttons to click, but developing the judgment to use AI well across different situations.

The **4D Framework for AI Fluency** , developed through research collaboration between Professor Rick Dakan (Ringling College of Art and Design) and Professor Joseph Feller (University College Cork), identifies four core competencies that, when combined, can help you make the most of your AI interactions:

- **Delegation:** Deciding on what work should be done by humans, what work should be done by AI, and how to distribute tasks between them. Includes understanding your goals, AI capabilities, and making strategic choices about collaboration.
- **Description:** Effectively communicating with AI systems. Includes clearly defining outputs, guiding AI processes, and specifying desired AI behaviors and interactions.
- **Discernment:** Thoughtfully and critically evaluating AI outputs, processes, behaviors and interactions. Includes assessing quality, accuracy, appropriateness, and determining areas for improvement.
- **Diligence:** Using AI responsibly and ethically. Includes making thoughtful choices about AI systems and interactions, maintaining transparency, and taking accountability for AI-assisted work.

You've already been practicing these skills throughout this course. The prompt framework from Lesson 2 (setting the stage, defining the task, specifying rules) is rooted in Description. The troubleshooting techniques above draw on Discernment and Diligence.

To learn more, check out our free [AI Fluency course](https://academy.claude.com/courses/ai-fluency-framework-foundations) that explores all four competencies in depth, with practical exercises and real-world applications.

### Evaluating Claude for your workflows

As you start integrating Claude into more of your work, you might wonder: how do I know if Claude is actually good at this particular task?

This is where Discernment becomes essential. Evals (short for evaluations) are a way to develop intuition for assessing Claude's outputs on the tasks that matter to you. They're systematic ways to test how well Claude performs on specific types of tasks that matter to you.

#### Why evals matter

Your work is unique. Claude might excel at drafting marketing copy but need more guidance for technical documentation in your specific domain. Running simple evals helps you:

- Understand where Claude adds the most value in your workflow
- Identify tasks where you'll need to provide more context or examples
- Build confidence in Claude's outputs for recurring tasks

#### A simple eval approach

You don't need complex infrastructure to evaluate Claude. Here's a practical approach:

1. **Gather examples.** Collect 5-10 examples of a task you do regularly—emails you've written, reports you've created, analyses you've done.
2. **Create test prompts.** Write prompts that would generate similar outputs. Include the context you'd naturally have when doing this work.
3. **Compare outputs.** Run your prompts and compare Claude's responses to your examples. Ask yourself:
  - Does Claude capture the key information?
  - Is the tone and style appropriate?
  - What's missing or could be improved?
4. **Refine your approach.** Based on what you learn, adjust your prompts, add examples to show Claude what good looks like, or identify where human review is essential.

#### Example: Using Claude for data analysis

### Video: Getting better results

In our last lesson, we dealt with data privacy and security—what you absolutely need to protect and how to do it. So now, let's talk about the question that's probably stopped you from using AI for data analysis in the first place: How can I trust the results?

<!-- visual at 00:15 skipped: speaker lower-third "Zoe Ludwig – Claude Apps Education Lead, Anthropic" -->

Today's lesson is about the delegation diligence loop, specifically building confidence in AI's analytical capabilities for your specific work by systematically testing it against data you already understand.

<!-- diagram from video at 00:26 -->
```mermaid
flowchart TD
  A["DELEGATION"]
```
*(diagram: at 00:26 only the label "DELEGATION" is shown)*

<!-- diagram from video at 00:28 -->
```mermaid
flowchart TD
  A["DELEGATION"] --> B["DILIGENCE"]
```
*(diagram: at 00:28 only the right-hand arrow is drawn)*

<!-- diagram from video at 00:30 -->
```mermaid
flowchart TD
  A["DELEGATION"] --> B["DILIGENCE"]
  B --> A
```

By doing this, you can better understand how AI will support your specific circumstances.

The process starts with delegation. Here's how this works. First, identify a specific analytical task you do regularly that you want to delegate to AI.

<!-- diagram from video at 00:45 -->
```mermaid
flowchart LR
  subgraph L["Delegation-Diligence loop"]
    direction LR
    A["Delegation approach:<br/>reproduce past data analysis using AI"]
    B["Diligence questions:<br/>evaluate AI output quality against known results"]
    A -.-> B
    B -.-> A
  end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class B dim
```
*(diagram: at 00:45 only the left box is solid; the right box and both arrows are faded, drawn grey and dotted here)*

Find past data where you already completed the analysis, and then work with AI to reproduce what you did, evaluating what works and what doesn't.

<!-- diagram from video at 00:59, 01:02 -->
```mermaid
flowchart LR
  subgraph L["Delegation-Diligence loop"]
    direction LR
    A["Delegation approach:<br/>reproduce past data analysis using AI"]
    B["Diligence questions:<br/>evaluate AI output quality against known results"]
    A --> B
    B -.-> A
  end
```
*(diagram: at 00:59 and still at 01:02 both boxes and the top arrow are solid; the bottom arrow is still faded, drawn dotted here)*

Refine your approach and test again.

<!-- diagram from video at 01:04 -->
```mermaid
flowchart LR
  subgraph L["Delegation-Diligence loop"]
    direction LR
    A["Delegation approach:<br/>reproduce past data analysis using AI"]
    B["Diligence questions:<br/>evaluate AI output quality against known results"]
    A --> B
    B --> A
  end
```

If AI can match your known results, you know how to use it and trust it for similar future tasks. And if not, you've learned that this task is something you shouldn't delegate.

So let me show you what this looks like in practice, and then we'll talk through what to do if you're not that data savvy to begin with.

Meet Rio, the program director at Valley Veterans Services.

<!-- diagram from video at 01:22 -->
```mermaid
flowchart TD
  subgraph S["Data analysis scenario"]
    subgraph V["Valley Veterans Services"]
      A["Analyzes program attendance alongside employment outcomes calculating participation rates."]
      B["Tracking monthly changes, and determining whether attendance correlates with job placement success. This analysis takes hours."]
      C["Rio wants to interpret the results himself, but could do without the data cleaning, and formula mayhem he usually finds himself in."]
    end
  end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class A,B,C dim
```
*(diagram: only the heading "Valley Veterans Services" is bright; faded parts are drawn grey here)*

Every quarter, he analyzes program attendance alongside employment outcomes, calculating participation rates, tracking monthly changes, and determining whether attendance correlates with job placement success.

<!-- diagram from video at 01:25 -->
```mermaid
flowchart TD
  subgraph S["Data analysis scenario"]
    subgraph V["Valley Veterans Services"]
      A["Analyzes program attendance alongside employment outcomes calculating participation rates."]
      B["Tracking monthly changes, and determining whether attendance correlates with job placement success. This analysis takes hours."]
      C["Rio wants to interpret the results himself, but could do without the data cleaning, and formula mayhem he usually finds himself in."]
    end
  end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class B,C dim
```
*(diagram: faded parts are drawn grey here)*

This analysis consistently takes him hours.

<!-- diagram from video at 01:32 -->
```mermaid
flowchart TD
  subgraph S["Data analysis scenario"]
    subgraph V["Valley Veterans Services"]
      A["Analyzes program attendance alongside employment outcomes calculating participation rates."]
      B["Tracking monthly changes, and determining whether attendance correlates with job placement success. This analysis takes hours."]
      C["Rio wants to interpret the results himself, but could do without the data cleaning, and formula mayhem he usually finds himself in."]
    end
  end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class C dim
```
*(diagram: faded parts are drawn grey here)*

Considering delegation, Rio knows he wants to continue using the results of this analysis to improve his program. He wants to interpret the results himself, but he could do without the data cleaning and formula mayhem he usually finds himself in to do the actual analysis.

<!-- diagram from video at 01:41 -->
```mermaid
flowchart TD
  subgraph S["Data analysis scenario"]
    subgraph V["Valley Veterans Services"]
      A["Analyzes program attendance alongside employment outcomes calculating participation rates."]
      B["Tracking monthly changes, and determining whether attendance correlates with job placement success. This analysis takes hours."]
      C["Rio wants to interpret the results himself, but could do without the data cleaning, and formula mayhem he usually finds himself in."]
    end
  end
```

So in order to test whether AI is appropriate in this scenario, he's going to evaluate it using last quarter's data. He knows exactly what this data showed after he analyzed it without AI, and he has the raw messy data from before he started. This is his test case.

<!-- diagram from video at 02:04 -->
*(on screen at 02:04)* Spreadsheet window "valley_veterans_q3_2024.numbers", Sheet 1: rows of participants VVS030 to VVS060 with names, emails, phone numbers, a program type ("Housing Support", "Mental Health", "Job Training", "Job Training + Housing Support") and three monthly attendance columns.

Rio uploads the data and starts to work with AI, using description and discernment to perform his analysis.

<!-- diagram from video at 02:11 -->
*(on screen at 02:11)* The "Evening, Rio" home screen with the first sentence of the prompt already typed in the message box, no file attached yet, "Sonnet 4.5" selected:

> I'm sharing attendance data and employment outcome data from our job training program last quarter.

<!-- diagram from video at 02:12, 02:16 -->
*(on screen at 02:12–02:16)* The file "valley_veterans_q3_2024_data.csv" is dragged onto the "Evening, Rio" home screen ("Drop files here to add to chat"); it is then attached below the sentence already typed.

Only each time AI responds, Rio is going to check the results against what he knows to be true and jot down potential gaps in AI's reasoning.

<!-- diagram from video at 02:20 -->
*(on screen at 02:20)* The finished first response flashes on screen beside its chart panel "Attendance employment analysis · PNG" (its text is given below at 03:20).

Sometimes additional description helps AI get the outcome he's looking for. In these cases, Rio knows he has to include that kind of information for future data analysis tasks. Other times, Rio might find legitimate capability gaps. This is the delegation diligence loop in action. Rio's diligence to evaluate the model's capabilities can change what he chooses to delegate to AI in the future.

His first attempt might look like: "I'm sharing attendance data and employment outcome data from our job training program last quarter. Please analyze the participation patterns across the three months and graph the correlations between attendance levels and employment success. I'm particularly interested in understanding whether consistent attendance predicts better job placement outcomes."

<!-- diagram from video at 02:48, 03:08 -->
*(on screen at 02:48–03:08)* The prompt above is typed on the "Evening, Rio" home screen with "valley_veterans_q3_2024_data.csv" attached and "Sonnet 4.5" selected, and is sent at 03:08.

AI responds with a summary.

<!-- diagram from video at 03:15 -->
*(on screen at 03:15)* Chat "Job training program outcomes analysis": "I'll analyze the attendance and employment outcome data from your job training program. Let me start by examining the data structure." / "Examining the CSV file to understand the data structure and available fields" / "Perfect! Now I'll analyze this data to understand participation patterns and the relationship between attendance and employment outcomes. Let me create a comprehensive analysis with visualizations." / "Analyzing the attendance and employment data to identify patterns and correlations" / "Interesting! Now let me create comprehensive visualizations to illustrate these findings:" / "Now let me create a detailed statistical breakdown document:" / "Perfect! Let me create one more focused visualization specifically for the correlation analysis:" / "Creating a focused visualization highlighting the correlation between atten…"

But rather than assuming this is fact, Rio checks this against his records and notes what's good and what's not.

<!-- diagram from video at 03:20, 03:24 -->
*(on screen at 03:20–03:24, beside the chart panel "Attendance employment analysis · PNG" titled "Valley Veterans Job Training Program - Q3 2024 Analysis Attendance Patterns and Employment Outcomes")* "Summary" / "I've completed a comprehensive analysis of your Q3 2024 job training program data. Here are the key findings:" / "Bottom Line: Attendance Strongly Predicts Success" / "While the overall statistical correlation is weak (0.055), the categorical analysis reveals a clear and powerful trend: participants with higher attendance rates achieve substantially better employment outcomes." / "Critical Insights:" / "Placement Rates by Attendance:" / "Very High (80-100%): 71.4% placement rate" / "High (60-80%): 46.7% placement rate" / "Medium (40-60%): 33.3% placement rate" / "Low (0-40%): 0.0% placement rate" / "Monthly Patterns:" / "Attendance peaked in August (9.2 sessions) but declined sharply in September (7.2 sessions)" / "This September drop-off represents a 22% decrease and warrants attention" / "Program Performance:" / "Job Training programs achieved a 54.8% placement rate" / "Job Training + Housing Support showed exceptional results at 90% placement"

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

<!-- diagram from video at 03:28 -->
*(on screen at 03:28)* "Your Files:" / "View comprehensive analysis graphs" / "View correlation analysis" / "View detailed report" / "The data clearly shows that maintaining 60%+ attendance should be a program priority, as this threshold marks where placement rates begin to approach and exceed your overall program average." / download cards "Attendance employment analysis · Image · PNG · Download", "Correlation analysis · Image · PNG · Download", "Attendance analysis report · TXT · Download", "Download all"

So Rio refines his description, asking AI to try again but pay special attention to the program type.

<!-- diagram from video at 03:36 -->
*(on screen at 03:36)* "Thanks! This is what I found as well, but can you try again paying extra attention to the programs they were enrolled in?"

This time AI catches its mistake.

<!-- diagram from video at 03:44, 03:46 -->
*(on screen at 03:44–03:46)* "You're absolutely right - let me reanalyze this paying closer attention to the program enrollment patterns. I noticed something odd in my previous analysis that I need to correct." / "Reanalyzing with specific focus on program enrollment patterns and how t…" / "Wow! Now I see the real story. Let me create updated visualizations that highlight these critical program-specific findings:" / "Creating updated visualizations focused on program enrollment patterns" / "Creating a corrected comprehensive report focus… · corrected_program_analy…" / "Corrected Analysis - You Were Right!" / "I apologize for missing the crucial program-specific patterns in my first analysis. Here's what the data actually shows:" / "The Real Story:" / "Job Training + Housing Support is your superstar program:" / "90% placement rate (9 out of 10 participants)" / "84.3% attendance rate" / "Dramatically outperforms every other program" / "Program Type Matters More Than Attendance Alone:" / "Job Training programs: 54.8% placement" / "Non-Job Training programs: 37.9% placement" / "Difference: 16.9 percentage points" / "Critical Insights I Missed:" / "1. Attendance rates are misleading - Housing Support shows "162% attendance" because participants attend 32 sessions when only 20 are scheduled. This suggests cross-program enrollment or additional sessions."

So Rio notes that for future quarters, he'll need to specifically request the AI to consider the program type when performing its analysis.

<!-- diagram from video at 03:48 -->
*(on screen at 03:48, "Great" being typed in the message box)* "…lose 50%+ of attendance in September, while Housing Support and Mental Health stay consistent." / "3. Housing Support is the secret ingredient - Adding Housing Support to Job Training increases placement rates from 38.1% to 90.0% (a 136% improvement!)." / "Updated Recommendations:" / "1. Expand Job Training + Housing Support from 10 to 30 participants" / "2. Investigate what makes Housing Support so effective and add it to standalone Job Training" / "3. Address the September attendance crisis specifically in Job Training programs" / "4. Within Job Training, maintain the 70% attendance threshold (73.3% placement above it)" / "Your Updated Files:" / "View program-specific analysis" / "View corrected report" / "Thank you for catching that - the program enrollment patterns tell a much more actionable story than attendance rates alone!" / download cards "Program specific analysis · Image · PNG · Download", "Corrected program analysis · TXT · Download", "Download all"

Then he does something harder: "Can you also look at this based on when participants enrolled?" AI responds as Rio observes that despite not knowing the enrollment data, AI could help extract it.

<!-- diagram from video at 03:58 -->
*(on screen at 03:58, beside the chart panel "Program specific analysis · PNG")* "Great! Can you also look at this based on when participants enrolled?" / "Excellent question! Let me check the data to see if we have enrollment date information."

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

<!-- diagram from video at 04:04 -->
*(on screen at 04:04)* "Checking the CSV file structure again to see if there's enrollme… · Show working file" / "I don't see an explicit enrollment date column in the data. However, I can infer enrollment timing based on the attendance patterns across the three months. Let me analyze when participants likely enrolled based on when they started showing attendance:" / "Running `cd /home/claude && python3 << 'EOF' import pandas a…`"

He makes a note to cross-reference these results later on.

By going through this process, Rio has systematically validated what AI can and can't do for his quarterly reporting. He's learned that with the right description, AI can accurately reproduce the analysis he used to do manually. But he's also identified clear limitations and areas for follow-up. AI needs enrollment dates in the data to do cohort analysis; otherwise it'll try to infer them, which he doesn't want. And most importantly, Rio now has a tested approach that he can confidently use with this quarter's data and clear notes about what information he needs to include and what context he still needs to add himself.

When Rio uses this validated approach with new data, his diligence continues. He'll check whether numbers make sense based on what he knows about his programs. He'll take accountability for the final report, and he'll be transparent about AI's role if asked. But now he's working from validated confidence, not guesswork.

So here's the framework. Identify a specific analytical task that you want to delegate.

<!-- diagram from video at 05:00 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    A["Identify a specific analytical task you want to delegate."]
    B["Find past data where you already completed that analysis."]
    C["Work with AI to reproduce your past analysis. Systematically evaluate the results."]
    D["Identify gaps, refine your delegation, and test again."]
  end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class B,C,D dim
```
*(diagram: faded parts are drawn grey here)*

Be precise about what you need. Then find past data where you already completed that analysis. You need the right answers to evaluate whether AI can arrive at them.

<!-- diagram from video at 05:08 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    A["Identify a specific analytical task you want to delegate."]
    B["Find past data where you already completed that analysis."]
    C["Work with AI to reproduce your past analysis. Systematically evaluate the results."]
    D["Identify gaps, refine your delegation, and test again."]
  end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class C,D dim
```
*(diagram: faded parts are drawn grey here)*

Work with AI to reproduce your past analysis and systematically evaluate the results.

<!-- diagram from video at 05:16 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    A["Identify a specific analytical task you want to delegate."]
    B["Find past data where you already completed that analysis."]
    C["Work with AI to reproduce your past analysis. Systematically evaluate the results."]
    D["Identify gaps, refine your delegation, and test again."]
  end
    classDef dim color:#bbbbbb,stroke:#dddddd,fill:#f7f7f7
    class D dim
```
*(diagram: faded parts are drawn grey here)*

What did AI produce? How did it approach the task? How did it communicate findings? Identify gaps, refine your delegation, and then test again.

<!-- diagram from video at 05:26 -->
```mermaid
flowchart TD
  subgraph K["Key takeaways"]
    A["Identify a specific analytical task you want to delegate."]
    B["Find past data where you already completed that analysis."]
    C["Work with AI to reproduce your past analysis. Systematically evaluate the results."]
    D["Identify gaps, refine your delegation, and test again."]
  end
```

If you can validate that AI produces correct results, you've built an approach that you can confidently use on new data. But if you can't get there after several refinements, you've learned that this isn't a task you should delegate.

So this is all great, but what if you're not very comfortable with the data to begin with and wouldn't be able to spot those process gaps yourself? AI can also be a useful tool to brainstorm and implement solutions you might not have thought of on your own. Because AI models are uniquely good at coding, they can help with things like writing Excel formulas, reformatting messy data, and more. In these cases, you can simply bring your question or idea to AI and specifically ask for help understanding what a solution could look like, just like how you would work with a data analyst on your team.

<!-- diagram from video at 06:09 -->
*(on screen at 06:09)* Claude.ai screen "Welcome, Zoe" with the prompt typed in: "I run a conservation non-profit and I have a ton of data from our emails — clicks, open rate, things like that. Can you help me analyze to figure out what emails are most impactful for donations?"

As you work with AI, just keep asking for clarifications and explanations so that you can follow the process and understand the final output.

<!-- diagram from video at 06:18 -->
*(on screen at 06:18)* Chat "Email metrics for donation impact": "I'd be happy to help you analyze your email data to understand what drives donations! This is a great use case for data analysis." / "To get started, could you share your email data with me? Ideally, I'd need a file (CSV, Excel, etc.) that includes:" / "Essential columns:" "Email campaign name/subject line", "Open rate", "Click rate", "Donations received (amount or count)", "Date sent" / "Also helpful if available:" "Number of recipients", "Unsubscribe rate", "Specific links clicked", "Donor segments/audience types", "Email content themes (appeals, updates, impact stories, etc.)" / "Once you upload the data, I can help you:" "Identify which email characteristics correlate most strongly with donations", "Find patterns in subject lines, timing, or content that drive giving", "Create visualizations showing the relationships between engagement metrics and donation outcomes", "Provide recommendations for optimizing future campaigns" / "Do you have this data readily available to share?"

Just remember, validation builds confidence, but it doesn't eliminate responsibility. You're still accountable for checking that these results make sense and being transparent about AI's role in your analysis process.

This testing works for any analytical task you're considering: donor analysis, budget forecasting, survey synthesis, outcome tracking. Test first, validate what works, then apply with more confidence, or learn what you shouldn't delegate at all.

<!-- visual at 06:52 skipped: next-lesson title slide "UP NEXT: Workflow augmentation" -->
<!-- visual at 06:56 skipped: end card with GivingTuesday / Anthropic logos, QR code and license line -->

The video above is taken from our [AI Fluency for nonprofits](https://academy.claude.com/courses/ai-fluency-for-nonprofits) course, but the example is relevant for anyone working with data in AI. To evaluate how Claude might work with your data:

- Find a dataset you've manually analyzed
- Create prompts that request Claude to do the analysis on your behalf
- Compare Claude's results to your originals
- Note patterns and refine your prompt accordingly: Maybe Claude gets the right numbers but misses the overall patterns

This kind of lightweight evaluation helps you develop intuition for how to work with Claude on tasks that matter to you—and where to focus your review and refinement energy.

### Lesson reflection

Before moving on, consider:

- Which of the common challenges have you already encountered? What techniques might you try next time?
- Where in your work would a simple eval help you understand if Claude is a good fit for a recurring task?
- How might the 4D Framework help you think about your collaboration with Claude?

### My notes

- *(reworded: the course words this differently now)* | **I got confident-sounding information that turned out to be wrong** | Claude occasionally generates plausible but incorrect information, especially with specific facts or niche topics | For high-stakes work, verify key facts independently. Ask Claude to cite sources or indicate confidence level. Enable web search to ground responses in current information. |
