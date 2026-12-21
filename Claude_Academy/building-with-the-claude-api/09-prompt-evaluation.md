# Prompt evaluation

> Source: https://academy.claude.com/courses/building-with-the-claude-api/prompt-evaluation · 2 min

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

When working with Claude, writing a good prompt is just the beginning. To build reliable AI applications, you need to understand two critical concepts: prompt engineering and prompt evaluation. Prompt engineering gives you techniques for writing better prompts, while prompt evaluation helps you measure how well those prompts actually work.

![Improving and evaluating prompts: side-by-side definitions of prompt engineering and prompt evaluation, described below.](images/c1b0e1164b44.png)

### Prompt Engineering vs Prompt Evaluation

Prompt engineering is your toolkit for crafting effective prompts. It includes techniques like:

- Multishot prompting
- Structuring with XML tags
- Many other best practices

These techniques help Claude understand exactly what you're asking for and how you want it to respond.

Prompt evaluation takes a different approach. Instead of focusing on how to write prompts, it's about measuring their effectiveness through automated testing. You can:

- Test against expected answers
- Compare different versions of the same prompt
- Review outputs for errors

### Three Paths After Writing a Prompt

Once you've drafted a prompt, you typically face three options for what to do next:

![Diagram branching from drafting a prompt into the three options and their tradeoffs, described below.](images/332ba59ed871.png)

**Option 1:** Test the prompt once and decide it's good enough. This carries a significant risk of breaking in production when users provide unexpected inputs.

**Option 2:** Test the prompt a few times and tweak it to handle a corner case or two. While better than option 1, users will often provide very unexpected outputs that you haven't considered.

**Option 3:** Run the prompt through an evaluation pipeline to score it, then iterate on the prompt based on objective metrics. This approach requires more work and cost, but gives you much more confidence in your prompt's reliability.

### Why Most Engineers Fall Into Testing Traps

Options 1 and 2 are common traps that all engineers fall into, myself included. It's natural to write a prompt for a serious application and not test it thoroughly enough. We tend to underestimate how many edge cases real users will encounter.

The reality is that when you deploy a prompt to production, users will interact with it in ways you never anticipated. What seemed like a solid prompt during your limited testing can quickly break down when faced with the full variety of real-world inputs.

### The Evaluation-First Approach

Option 3 represents a more systematic approach to prompt development. By running your prompt through an evaluation pipeline, you get objective metrics about its performance across a broader range of test cases. This data-driven approach lets you:

- Identify weaknesses before they become production issues
- Compare different prompt versions objectively
- Iterate with confidence based on measurable improvements
- Build more reliable AI applications

While this approach requires more upfront investment in time and testing infrastructure, it pays dividends in the reliability and robustness of your final application. The goal is to catch problems during development rather than after your users encounter them.
