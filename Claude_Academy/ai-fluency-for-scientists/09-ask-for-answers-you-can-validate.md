# Change how you ask questions to get answers you can validate

> Source: https://academy.claude.com/courses/ai-fluency-for-scientists/ask-for-answers-you-can-validate · 5 min

In this module you will learn how to ask a question so that you can validate the AI’s answer.

When you ask an AI a question, it returns an answer based on statistical probabilities. This is very powerful: the AI has to understand a lot to answer any question at all. But it has limits, too.

For example, if you ask it to pick a random number between 1 and 10, it often picks 7. Why? Let's look at a random distribution compared to the distribution of how humans would answer that question.

### Why 7?

Each chart shows how often each number comes up when you ask, “Pick a random number between 1 and 10.”

![Three bar charts of the numbers 1 to 10. A random number generator picks each about 10% of the time. People pick 7 about 28% of the time, more than any other number. An AI picks 7 most of the time.](images/pick-a-number-l3v8phkj.png)

With a random number generator, every number is equally likely. People have favorites, and 7 is the most common. AI learned from what people wrote, and it gives the most likely answer.

The 28% is from Kubovy and Psotka (1976), who asked 558 people for the first digit that came to mind. The other bars for people and for the AI are drawn to show the idea, not measured.

### Try it in Claude

1. Go ahead and try it. Open [claude.ai](https://claude.ai) and paste this prompt. Try it as many times as you like, in a new chat each time. How often do you get the number 7?

In a new chat:

Pick a random number between 1 and 10.



1. Now try this.

In another new chat:

Make a small random number generator and use it to pick a random number between 1 and 10.



Simulation: two chat windows repeat asking Claude for a random number, one directly and one by having Claude write and run code, tallying results across many chats to compare the distributions, with a button to redraw the code-based set.

Ask both ways, 40 times each.

Inbox

Calendar

claude.ai

New chat

You:

Claude:

7



Reply to Claude…

Tally of 40 chats

Picked 7 in 40 of 40

Inbox

Calendar

claude.ai

New chat

You:

Wrote and ran code

Claude:

6



Reply to Claude…

Tally of 40 chats

Picked 7 in 3 of 40

Ask 40 times

Left: 40 real replies, each in a new chat, recorded December 8, 2026. Right: a random number generator running in your browser, so it changes each time.

*(interactive: all states captured from the page)*

#### Initial state (as shown on the page)

Left chat. You: Pick a random number between 1 and 10. Claude: 7

Tally of 40 chats (bars for 1 to 10): Picked 7 in 40 of 40

Right chat. You: Make a random number generator and use it. Wrote and ran code. Claude: a number from 1 to 10, different on each load

Tally of 40 chats (bars for 1 to 10): Picked 7 in 4 of 40

#### After “Ask 40 times” (the right side is random, so each run differs)

Both chats replay one reply at a time and the tallies count up, for example “Picked 7 in 10 of 10” on the left and “Picked 7 in 3 of 10” on the right.

When the run ends the button reads “Ask 40 times again”, and the summary reads:

Pick a random number between 1 and 10. Picked 7 in 40 of 40. Make a random number generator and use it. Picked 7 in 7 of 40.

If you ask the question this way, you will actually get a random number. Claude is no longer predicting the likeliest answer. It writes a short program, runs it, and reports the result.

So the way you ask a question changes how the AI arrives at its answer. This is important when you want to validate an answer, because you can ask for it in a form that shows the underlying assumptions the AI is making.

1. Try that on a question that matters to you. Go back to your course chat, where Claude gave you five experiments.

In your course chat:

Of the experiments we brainstormed, which is the best to start with?



1. Like the 7, that pick is the likeliest answer, and it rests on assumptions you can’t see yet. Now ask for a model that you can check and edit.

In the same chat:

Build me a prioritization model for my five experiments that I can edit. List the assumptions you are making. Let me change any assumption to see how the ranking changes.



1. Change one assumption that is wrong for you. See whether a different experiment comes out on top.

### Key takeaway

The way you ask a question changes how the AI arrives at its answer. When an answer matters, ask in a way that lets you validate how it got there.

### Go deeper

- **Coming soon: How can you tell what an AI is thinking?** Shows why an AI’s own account of its reasoning can be wrong, what researchers see when they look inside the model, and when to check the source yourself.
- **Coming soon: How does an AI learn right from wrong?** Explains how Claude’s character is shaped: learning from text, a written constitution, and feedback in training.
