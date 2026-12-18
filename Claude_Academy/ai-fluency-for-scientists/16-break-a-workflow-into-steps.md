# Break a workflow down into steps

> Source: https://academy.claude.com/courses/ai-fluency-for-scientists/break-a-workflow-into-steps · 5 min

When you’re getting started with AI, it’s better to focus on small, well-defined steps, then build up to more ambitious goals as you develop your skills. It is also easier to quality-check a single step than a long and complex workflow.

In this module, you will break a workflow down into steps. Each step has inputs, a process and outputs.

### One job, pulled apart

Here is a job, as you would say it out loud: “Turn this week’s measurements of how the cells responded to the drug into one slide for lab meeting.”

Said out loud, it sounds like one job. Nothing in the sentence says what to do first, or how you would know it went right. Pulled apart, it is four steps:

| Step | Input | Process | Output |
| --- | --- | --- | --- |
| **1. Clean the data** | Raw measurements | Background readings are subtracted, and samples that failed are removed. | Clean table, removed samples |
| **2. Run the statistics** | Clean table | Each dose of the drug is compared with the untreated cells. | Test results |
| **3. Make the figure** | Clean table, test results | The data are plotted and the significant differences are marked. | Figure |
| **4. Draft the slide** | Figure, test results, removed samples | A title, the figure and three lines of text are put together. | Draft slide |

Each step does one thing, and each can be checked on its own. The output of one step is exactly the input a later step needs. The list of removed samples goes to step 4, so the lab can see what was left out. The last output is a draft. You read it before anyone else sees it.

### Try it in Claude

In this exercise you will break one of your own workflows down into steps. Then you will ask Claude to break down the same workflow, and compare the two.

First, on your own

Pick a workflow you repeat. Choose one of these, or write your own.

Go from raw data to a figure

Prepare for lab meeting

Plan next week’s experiments

Keep up with new papers in my field

Write the methods section of a paper

Review a manuscript for a journal

Now list its steps.

*(interactive: all states captured from the page)*

#### Pick a workflow you repeat — choice buttons and text field

[text field, placeholder: Go from raw data to a figure]

[Each choice button writes its label into the text field, and the first line of the prompt below changes with it. Typing your own text does the same.]

- Go from raw data to a figure → Here is a workflow I repeat: Go from raw data to a figure
- Prepare for lab meeting → Here is a workflow I repeat: Prepare for lab meeting
- Plan next week’s experiments → Here is a workflow I repeat: Plan next week’s experiments
- Keep up with new papers in my field → Here is a workflow I repeat: Keep up with new papers in my field
- Write the methods section of a paper → Here is a workflow I repeat: Write the methods section of a paper
- Review a manuscript for a journal → Here is a workflow I repeat: Review a manuscript for a journal

#### Now list its steps — text field

[text field, placeholder: 1. Export the data. 2. Clean it. 3. Run the statistics. 4. Make the plot.]

1. Go to your course chat. We are going to break down the workflow again. This time, Claude will help us, to see if we land somewhere different.

Here is a workflow I repeat: [your workflow]

Ask me up to five questions about how I do it. Then break it down into steps. Be extremely specific and granular in your steps. Answer in a table: the step, its inputs, its process, its outputs, and how I would check that the step went right.



1. Answer Claude’s questions, then compare its list with yours.



What to look for

- **Steps you left out.** These are usually steps you do automatically. An AI can’t do them automatically, so they have to be written down.
- **Steps that are still too big.** If a step has more than one output, or you can’t say how you would check it, ask Claude to split it.
- **Handoffs that don’t match.** The output of one step should be exactly the input of a later one. If it isn’t, a step is missing.

1. When the table is right, save it.

In the same chat:

Save the table in my folder as a file called “workflow steps.”



### Key takeaway

When you ask AI for help with something and it fails, break the job down into steps to troubleshoot where something went wrong. For each step, name its inputs, its process, its outputs and how you would check it. Then work on one step at a time.
