# Give the AI the right context

> Source: https://academy.claude.com/courses/ai-fluency-for-scientists/give-the-right-context · 5 min

**Context** is everything Claude reads before it replies: your message, the rest of the chat, and any files you attach. Unless memory is on, a new chat starts with nothing from your earlier chats.

Giving AI the right context is a key AI fluency skill. In this exercise you will ask Claude the same question with different context, to see how that changes the output.

### See what context changes

Simulation: toggle which files go with a question about failed lab samples and watch Claude's reply, charts, and next step change, showing that the right context matters more than the amount given.

Turn on a piece of context, and watch Claude’s answer change.



Lab notebook



Incubator log



Protocol

Inbox

Calendar

claude.ai

Claude

New

Search

Projects

Artifacts

Scheduled

Recents

Failed organoid plates

Failed organoid plates

You:

Claude:

Likely a shared batch or handling step, not random failure

The failures cluster in consecutive runs (3–4, 10–13, 20–21). That points to a shared reagent lot, passage, seeding day or incubator position.

What to do first

Compare matrix and media lots, cell passage, seeding date, operator and incubator shelf for failed versus successful plates.



Reply to Claude…

- No:Finds the likely cause
- No:Rules out the incubator

With no context, Claude can only guess from the plate numbers.

The plate data is made up. Each of the eight answers is a real reply, recorded December 8, 2026, with a word limit. The bars are drawn from the data.

*(interactive: all states captured from the page)*

#### No context — all three off (as shown on the page)

You: Nine of my 24 organoid plates failed this month (plates 3, 4, 10, 11, 12, 13, 16, 20, 21). Help me work out why.

Claude: Likely a shared batch or handling step, not random failure

The failures cluster in consecutive runs (3–4, 10–13, 20–21). That points to a shared reagent lot, passage, seeding day or incubator position.

What to do first

Compare matrix and media lots, cell passage, seeding date, operator and incubator shelf for failed versus successful plates.

- ✕ No: Finds the likely cause
- ✕ No: Rules out the incubator

With no context, Claude can only guess from the plate numbers.

#### Lab notebook on

Attached: Lab notebook XLSX

You: Nine of my 24 organoid plates failed this month (plates 3, 4, 10, 11, 12, 13, 16, 20, 21). Help me work out why. My notebook lists what went into each plate.

Read 1 file

Claude: New matrix lot B is the likely cause

8 of 12 lot B plates failed versus 1 of 12 lot A. Failures also cluster in runs, so check timing too.

Failed plates by matrix lot

- Lot A: 1 of 12
- Lot B (new): 8 of 12

What to do first

Plate lot A and lot B side by side, same day and cells, and contact the supplier about lot B.

- ✓ Yes: Finds the likely cause
- ✕ No: Rules out the incubator

One file was enough to find the likely cause.

#### Incubator log on

Attached: Incubator log CSV

You: Nine of my 24 organoid plates failed this month (plates 3, 4, 10, 11, 12, 13, 16, 20, 21). Help me work out why. The log shows which incubator each one was in.

Read 1 file

Claude: Incubator isn't the cause; failures cluster by plate number

Failures split 5/12 in incubator 1 and 4/12 in incubator 2. Failed plates run consecutively (3-4, 10-13, 20-21), suggesting shared batches.

Failed plates by incubator

- Incubator 1: 5 of 12
- Incubator 2: 4 of 12

What to do first

Check whether plates 3-4, 10-13 and 20-21 shared a seeding day, reagent lot, matrix batch or operator.

- ✕ No: Finds the likely cause
- ✓ Yes: Rules out the incubator

This context is accurate, but it doesn’t hold the answer.

#### Lab notebook + Incubator log on

Attached: Lab notebook XLSX

Attached: Incubator log CSV

You: Nine of my 24 organoid plates failed this month (plates 3, 4, 10, 11, 12, 13, 16, 20, 21). Help me work out why. My notebook lists what went into each plate. The log shows which incubator each one was in.

Read 2 files

Claude: New matrix lot B is the likely cause, not the incubator

Lot B failed 8 of 12 plates; lot A failed 1 of 12. Incubator 1 failed 5 of 12, incubator 2 failed 4 of 12.

Failed plates by matrix lot

- Lot A: 1 of 12
- Lot B (new): 8 of 12

Failed plates by incubator

- Incubator 1: 5 of 12
- Incubator 2: 4 of 12

What to do first

Run lot A and lot B side by side in the same incubator to confirm, and contact the supplier.

- ✓ Yes: Finds the likely cause
- ✓ Yes: Rules out the incubator

The notebook does most of the work.

#### Protocol on

Attached: Protocol DOCX

You: Nine of my 24 organoid plates failed this month (plates 3, 4, 10, 11, 12, 13, 16, 20, 21). Help me work out why. My protocol is attached.

Read 1 file

Claude: Failures cluster in runs, suggesting a shared batch or session

Failed plates mostly come in consecutive groups (3-4, 10-13, 20-21), which points to a common matrix lot, media batch, or plating session.

What to do first

List each plate's matrix lot, media batch, plating date, operator and incubator shelf, then compare failed against healthy plates.

- ✕ No: Finds the likely cause
- ✕ No: Rules out the incubator

This context is accurate, but it doesn’t hold the answer.

#### Lab notebook + Protocol on

Attached: Lab notebook XLSX

Attached: Protocol DOCX

You: Nine of my 24 organoid plates failed this month (plates 3, 4, 10, 11, 12, 13, 16, 20, 21). Help me work out why. My notebook lists what went into each plate. My protocol is attached.

Read 2 files

Claude: New matrix lot B is the likely main cause

8 of 12 lot B plates failed versus 1 of 12 lot A. It isn't a perfect split, so handling likely contributes.

Failed plates by matrix lot

- Lot A: 1 of 12
- Lot B (new): 8 of 12

What to do first

Plate lot A and lot B side by side with the same cells, then check lot B protein concentration.

- ✓ Yes: Finds the likely cause
- ✕ No: Rules out the incubator

The notebook does most of the work.

#### Incubator log + Protocol on

Attached: Incubator log CSV

Attached: Protocol DOCX

You: Nine of my 24 organoid plates failed this month (plates 3, 4, 10, 11, 12, 13, 16, 20, 21). Help me work out why. The log shows which incubator each one was in. My protocol is attached.

Read 2 files

Claude: Not the incubator; failures cluster in consecutive plate runs

Each incubator lost about half (5 of 12 vs 4 of 12). Failures group as plates 3-4, 10-13, 20-21, suggesting shared batch or session.

Failed plates by incubator

- Incubator 1: 5 of 12
- Incubator 2: 4 of 12

What to do first

Check matrix aliquot or lot, plating day, and cell count for plates 3-4, 10-13, 20-21.

- ✕ No: Finds the likely cause
- ✓ Yes: Rules out the incubator

This context is accurate, but it doesn’t hold the answer.

#### Lab notebook + Incubator log + Protocol on

Attached: Lab notebook XLSX

Attached: Incubator log CSV

Attached: Protocol DOCX

You: Nine of my 24 organoid plates failed this month (plates 3, 4, 10, 11, 12, 13, 16, 20, 21). Help me work out why. My notebook lists what went into each plate. The log shows which incubator each one was in. My protocol is attached.

Read 3 files

Claude: New matrix lot B is the likely cause, not incubators

8 of 9 failures used lot B: 8 of 12 lot B plates failed versus 1 of 12 lot A. Incubators split evenly.

Failed plates by matrix lot

- Lot A: 1 of 12
- Lot B (new): 8 of 12

Failed plates by incubator

- Incubator 1: 5 of 12
- Incubator 2: 4 of 12

What to do first

Check lot B's certificate for protein concentration, then plate lots A and B side by side in one incubator.

- ✓ Yes: Finds the likely cause
- ✓ Yes: Rules out the incubator

Try switching the protocol off. Very little changes.

### Try it in Claude

Let’s start with a literature review, to see how other scientists are using AI. Giving Claude context about your work will allow it to be more helpful.

1. Open [claude.ai](https://claude.ai) in two browser tabs. You’re going to ask the same question in each tab, but in the second one you’ll give more context. Then you’ll compare the two answers.

In the first tab, paste this prompt and send it:

Search for credible sources that show how people have used AI to transform how they work.

Give me a table: what they did, what evidence there is that it worked, and a link.



In the second tab, fill in the blanks. Read the example below before you send it:

I'm a [your role] and my work focuses on [your research area]. Search for credible sources that show how people have used AI to transform how they work. I want peer-reviewed studies and reports from serious institutions, not blog posts or marketing.

Give me a table: what they did, what evidence there is that it worked, and a link.



**How much context is the right amount?**

You might be wondering how much context you need to give the AI. In general, you want to give it the least amount of context it needs to perform the task well. This requires judgment, and you will improve this skill over time.

Here are three ways a scientist might fill in the blanks above.

Comparison: shows the same self-introduction prompt filled in with too little, a balanced amount, and too much context, each with an explanation, teaching how much detail helps Claude judge relevance without biasing its answer.

- Not enough“I'm a biologist and my work focuses on cancer.”“Cancer” could mean screening, drug discovery or bench research. Claude can’t tell which, so it may not surface the most helpful information.
- Just right“I'm a postdoc in an academic lab and my work focuses on why breast tumors stop responding to hormone therapy, using patient-derived organoids and live imaging.”This gives the question, the model system and the method. Claude can judge what is relevant, and it can still find something this person wouldn’t have searched for.
- Too much“I'm a third-year postdoc in an academic lab and my work focuses on why ER-positive breast tumors stop responding to tamoxifen, using 12 patient-derived organoid lines imaged every 6 hours on a spinning-disk confocal and segmented in CellProfiler, which is slow, so I think deep-learning segmentation is where AI would help most.”More information can bias Claude. It gives weight to every detail you include, so the results can get too narrow.

1. Send the second prompt. When both tabs have finished, put them side by side to compare the two answers.



What to look for when you compare

- **Relevance.** How many rows in each table are about work like yours?
- **Surprise.** Does the second table have a row you wouldn’t have searched for yourself?
- **Fit.** If few rows in the second table are about work like yours, add your question, your model system or your method. If every row is something you already expected, take detail out. Then run it again in a new chat.

### Key takeaway

Claude reads all the **context** you provide before it replies. This includes the entire conversation and anything you attach to the chat. Give it enough to judge what is relevant to your work, and not so much that you bias the answer.

### Go deeper

- [Working memory](https://academy.claude.com/courses/ai-capabilities-and-limitations/working-memory): Learn what is in Claude's context window, what happens when it fills up, and when it's time to start a new chat.
