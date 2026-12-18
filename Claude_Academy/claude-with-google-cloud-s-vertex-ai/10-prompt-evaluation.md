# Prompt evaluation

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/prompt-evaluation · 2 min

### Video: Prompt evaluation

Now that we understand how to access Claude, we're going to shift our focus a little bit and look at two new topics, prompt engineering and prompt evaluation.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Improving and Evaluating Prompts", subtitle "Building effective prompts and testing how they perform", with two cards side by side; each card has a heading, one sentence (the words "improve" and "measure" in bold) and three bullets)*

| Prompt Engineering | Prompt Evaluation |
| --- | --- |
| Set of best practices and guidance to improve your prompts | Automated testing to measure how well your prompts work |
| Multishot prompting | Test against expected answers |
| Structuring with XML tags | Compare different versions of the same prompt |
| Many more! | Review outputs for errors |

These two topics are all about making sure that we are writing prompts that will get us the best possible output from Claude. Prompt engineering is a series of techniques that we'll use anytime that we want to write or edit a prompt. These techniques will aid Claude in understanding what we're asking of it and how we want it to respond.

Prompt evaluation, on the other hand, is where we do some automated testing of a prompt with a goal of getting some kind of objective metric that tells us if our prompt is effective or not. In this section, we're going to be mostly focused on prompt evaluation. After we understand how to measure the effectiveness of a prompt, we'll then take a look at some prompt engineering techniques. So let's get to it.

The first thing I want to do is help you understand where prompt evaluation fits in to the prompt writing process in general. Whenever you first write a prompt, you generally have three different paths ahead of you, three different ways you can go from there.

<!-- diagram from video at 00:53 -->
```mermaid
flowchart TB
    D["Draft a Prompt"]
    D --> O1["Option #35;1<br/>Test the prompt once and<br/>decide it’s good enough"]
    D --> O2["Option #35;2<br/>Test the prompt a few<br/>times and tweak it to<br/>handle a corner case or<br/>two"]
    D --> O3["Option #35;3<br/>Run the prompt through an<br/>evaluation pipeline to<br/>score it, then iterate on the<br/>prompt"]
    O1 ~~~ N1["Risk of breaking in production"]
    O2 ~~~ N2["Users will often provide very<br/>unexpected outputs!"]
    O3 ~~~ N3["More work and cost, but more<br/>confidence"]
```

With option number one, you might take that prompt you put together, maybe test it once or twice, and decide it is good enough to use in production. With option number two, you might test the prompt a couple of times with your own custom inputs, and maybe tweak it a little bit to handle a corner case or two that you notice.

Now right away, I want you to understand that options number one and number two are kind of traps that all engineers fall into, myself included. It happens to everybody. We all start writing out prompts that are going to eventually be used in serious applications, and we don't really test them enough to make sure that they are working as expected. So whenever you write a prompt, I highly recommend going with option number three.

Run your prompt through an evaluation pipeline to get an objective score that will tell you how well your prompt is performing. You can then try to iterate on your prompt a little bit and make sure that it's performing as well as it possibly can.

### Lesson notes

When working with Claude, writing a good prompt is just the beginning. To build reliable AI applications, you need to understand two critical concepts: prompt engineering and prompt evaluation. Prompt engineering gives you techniques to write better prompts, while prompt evaluation helps you measure how well those prompts actually work.

![Improving and evaluating prompts: side-by-side definitions of prompt engineering and prompt evaluation, described below.](images/c1b0e1164b44.png)

### Prompt Engineering vs Prompt Evaluation

Prompt engineering is your toolkit for writing and improving prompts. It's a set of best practices that help Claude understand exactly what you're asking for and how you want it to respond. Think of it as the craft of prompt writing - techniques like multishot prompting, structuring with XML tags, and many other approaches we'll explore.

Prompt evaluation, on the other hand, is about measurement. It's automated testing that gives you objective metrics on whether your prompts are actually effective. Instead of guessing if your prompt works well, evaluation lets you:

- Test against expected answers
- Compare different versions of the same prompt
- Review outputs for errors

### The Three Paths After Writing a Prompt

Once you've drafted a prompt, you typically face three options for what to do next:

![Diagram branching from drafting a prompt into the three options and their tradeoffs, described below.](images/332ba59ed871.png)

**Option 1:** Test the prompt once and decide it's good enough. This carries a significant risk of breaking in production when users provide unexpected inputs.

**Option 2:** Test the prompt a few times and tweak it to handle a corner case or two. While better than option 1, users will often provide very unexpected outputs that you haven't considered.

**Option 3:** Run the prompt through an evaluation pipeline to score it, then iterate on the prompt based on objective data. This requires more work and cost upfront, but gives you much more confidence in your prompt's reliability.

### Why Most Engineers Fall Into Testing Traps

Options 1 and 2 are traps that all engineers fall into - myself included. It's natural to write a prompt, test it a couple times with your own inputs, and think "this looks good enough." But when you're building serious applications, this approach often leads to problems in production.

The issue is that you can't predict all the ways users will interact with your prompt. What seems to work perfectly in your limited testing might fail completely when faced with real-world usage patterns.

### The Value of Systematic Evaluation

Option 3 - running your prompt through an evaluation pipeline - gives you objective data about performance. Instead of relying on gut feelings or limited manual testing, you get measurable scores that tell you how well your prompt handles a variety of inputs.

This approach lets you iterate confidently. You can make changes to your prompt and immediately see whether those changes improve or hurt performance. It's the difference between guessing and knowing whether your prompt improvements actually work.

While evaluation requires more upfront investment in time and resources, it pays dividends when you need reliable, production-ready prompts that work consistently across diverse user inputs.
