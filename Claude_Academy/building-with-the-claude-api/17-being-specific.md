# Being specific

> Source: https://academy.claude.com/courses/building-with-the-claude-api/being-specific · 5 min

### Video: Being specific

The next topic we're going to discuss in the world of prompt engineering is the idea of being specific. To be specific, we want our prompts to list out some sort of guidelines or steps to somehow direct our model in a particular direction. For example, consider the prompt I have on the left-hand side of the screen. In this prompt, I'm asking Claude to write out a short story about a character who discovers a hidden talent.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Be specific", subtitle "Provide a list of guidelines or steps to direct the model"; a box labeled "Not Great" on the left, an arrow pointing to a box labeled "Better!" on the right; first the "Not Great" box, then the "Better!" box)*

```python
prompt = f"""
Write a short story about a character who discovers a hidden talent
"""
```

```python
prompt = f"""
Write a short story about a character who discovers a hidden talent

Guidelines:
1. Keep the story under 1,000 words
2. Include a clear action that reveals the character’s talent
3. Include at least one supporting character
"""
```

If I just put that prompt by itself into Claude, Claude can go any of an infinite number of directions. It can decide to vary the story length significantly. It can decide to add in extra elements or remove elements from the story. It might have just one character.

It might introduce five different characters. If I want to ensure that I'm going to get a particular kind of output, I might decide to put in a list of guidelines, as you see on the right-hand side. These guidelines will provide some high-level guidance or kind of direct Claude in a specific way when it starts generating the response. So for example, I might decide to add in some guidelines of keeping the story under a thousand words, add in some rising actions, and including at least one supporting character.

Now I've provided a little bit of guidance to direct Claude towards writing a particular kind of short story. Now there are two kinds of guidelines you're going to see very often in prompts. Type A on the left-hand side is kind of like what I just showed you in the previous diagram. You might decide to put in a list of guidelines, and those are going to list out some qualities that you want your output to have.

<!-- diagram from video at 01:13 -->
*(on screen at 01:13: slide "Guideline Types" with two prompt boxes side by side; the left one is headed "List qualities that the output should have", the right one "Provide steps the model should follow"; left box first)*

```text
Write a short story about a character who discovers a hidden talent

Guidelines:
1. Keep the story under 1,000 words
2. Include a clear action that reveals the character’s talent
3. Include at least one supporting character
```

```text
Write a short story about a character who discovers a hidden talent

Follow these steps:
1. Brainstorm 3 talents that would create dramatic tension
2. Pick the most interesting talent
3. Outline a pivotal scene that reveals the talent
4. Brainstorm 3 supporting characters types that could increase the impact of this discovery
```

So you might try to control maybe the length of the output, or the structure of the output, or maybe list out some different attributes that the output should have. On the right-hand side, the second type of guidelines that we can provide are to provide some actual steps that the model should follow, with the intent of making the model think about specific things or choose between different directions that would hopefully increase the quality of our output. So for example, we might instruct Claude to maybe first brainstorm three special talents that would be really interesting, and then pick the most interesting one.

We might then ask Claude to try to outline or think about some kind of interesting scene that would reveal that talent. And then think about different kinds of supporting characters that could make the story a little bit more interesting. So on the left-hand side, we're really guiding attributes in the output. On the right-hand side, we're trying to be a little bit more specific in how Claude arrives at the final product.

You can absolutely, and you're going to see this very often in professional prompts. You'll absolutely very often see these two techniques mixed together. So you might have a list of guidelines that intend to control some attributes of the output, and then a list of steps that the model should follow as well. Both of these are examples of being specific in your prompting.

So now that we've seen some idea around what it means to be specific, let's go back over to our prompt in progress and see if we can incorporate this idea of being specific. All right, so back over here, I'm taking a look at my run prompt function. Now, just to save a little bit of time, I'm going to first paste in a list of guidelines. So this is kind of like that first type of being specific, where I include a list of attributes that I really want to see inside of the output.

<!-- diagram from video at 03:00 -->
*(on screen at 03:00: VS Code notebook `002_prompting_completed.ipynb`, the `run_prompt` cell after the guidelines are pasted in; the six guideline lines are the same as the page block "Guidelines:" below)*

```python
# Define and run the prompt you want to evaluate, returning the raw model output
# This function is executed once for each test case
def run_prompt(prompt_inputs):
    prompt = f"""
    Generate a one-day meal plan for an athlete that meets their dietary restrictions.

    - Height: {prompt_inputs["height"]}
    - Weight: {prompt_inputs["weight"]}
    - Goal: {prompt_inputs["goal"]}
    - Dietary restrictions: {prompt_inputs["restrictions"]}

    Guidelines:
    1. Include accurate daily calorie amount
    2. Show protein, fat, and carb amounts
    3. Specify when to eat each meal
    4. Use only foods that fit restrictions
    5. List all portion sizes in grams
    6. Keep budget-friendly if mentioned
    """

    messages = []
    add_user_message(messages, prompt)
    return chat(messages)
```

I'm going to run that cell. And then go down and run the eval again. And let's see what we get here. So after a quick pause, I'm going to get back a final score of 7.86.

<!-- diagram from video at 03:23 -->
*(on screen at 03:23: the eval cell of the same notebook and its output after the run)*

```python
results = evaluator.run_evaluation(
    run_prompt_function=run_prompt,
    dataset_file="dataset.json",
    extra_criteria="""
    The output should include:
    - Daily caloric total
    - Macronutrient breakdown
    - Meals with exact foods, portions, and timing
    """,
)
```

```text
Graded 10/50 test cases
Graded 20/50 test cases
Graded 30/50 test cases
Graded 40/50 test cases
Graded 50/50 test cases
Average score: 7.86
```

That is an incredible improvement over our previous 3.92, just by adding in a little bit of guidance and telling Claude precisely what things we want to see inside of the output. Now I'm going to try to put in a little variant of this, where I use that second variation of being specific. So I'm going to provide some steps that Claude should follow when deciding exactly how to build up this meal plan. So now in this scenario, I'm telling Claude to first do a calculation and then think about this and then do a little bit of planning.

<!-- diagram from video at 03:50 -->
*(on screen at 03:50: the same `run_prompt` cell; the "Guidelines:" list inside the prompt is replaced by the lines below, the rest of the function is unchanged)*

```text
    Follow these steps:
    1. Calculate daily calories needed
    2. Figure out protein, fat, carb amounts
    3. Plan meal timing around workouts
    4. Choose foods that fit restrictions
    5. Set portion sizes in grams
    6. Adjust for budget if needed
```

You kind of get the idea. I'm providing some steps that Claude should go through. I'm going to run the cell again. And then run down here.

And I'm going to remember that score of 7.86. That is really, really high. It might be a little bit of a statistical anomaly. And now we get 7.3.

<!-- diagram from video at 04:10 -->
*(on screen at 04:10: output of the eval cell after the second run; the cell itself is unchanged)*

```text
Graded 10/50 test cases
Graded 20/50 test cases
Graded 30/50 test cases
Graded 40/50 test cases
Graded 50/50 test cases
Average score: 7.3
```

So still a dramatic improvement, but not quite as good as listing out some attributes that we'd want to see inside the output. So for me, I'm going to revert and go back to listing out some guidelines. So when would you want to use one technique versus the other? Well, I would generally recommend almost always listing out qualities that the output should have, as I'm showing on the left-hand side, on just about any prompt you ever work on.

And you will usually want to provide steps the model should follow, as shown on the right-hand side, anytime you are asking Claude to work on a more complex problem where you want to kind of force Claude to consider a wider view or some extra topics beyond what it naturally might want to consider. For example, consider the prompt on the right-hand side of the screen where I ask Claude to figure out why a sales team's numbers have dropped in the last quarter.

<!-- diagram from video at 04:37 -->
*(on screen at 04:37: slide "When to Provide “Steps”"; on the left the heading "Try listing steps for the model to follow with these kinds of prompts:" and four bullets, on the right a prompt box)*

- Troubleshooting hard problems
- Decision making
- Critical thinking
- Anytime you want to force Claude to consider a “wider” view

```text
Write a one page decision report to troubleshoot why a sales team’s numbers have dropped 30% last quarter.

Follow these steps:
1. Compare current vs previous market metrics
2. Identify relevant industry changes
3. Analyze individual team member performance
4. Consider recent organizational changes
5. Review customer feedback
```

In this scenario, we might want to force Claude to consider some extra viewpoints or extra pieces of data that it might not otherwise immediately consider. All right, so now that we've got a better idea of what it really means to be specific and this idea of adding guidelines or steps as the situation warrants, Let's take another break right here and then move on to our next prompt engineering topic in just a moment.

<!-- visual at 05:03 skipped: transition back through the earlier slides "Guideline Types" and "Be specific", same content as above -->

### Lesson notes

When working with Claude, one of the most effective ways to improve your results is to be specific about what you want. Instead of leaving everything up to the model's interpretation, you can provide clear guidelines or steps that direct Claude toward the kind of output you're looking for.

Think about it this way: if you ask Claude to "write a short story about a character who discovers a hidden talent," Claude could go in countless directions. The story might be 200 words or 2,000 words. It might have one character or five. It could focus on any type of talent discovery scenario.

![The same short story prompt labeled "Not Great" beside a "Better!" version that adds three numbered guidelines.](images/369e6e634eb4.png)

By adding specific guidelines, you give Claude a clearer target to aim for. This dramatically improves both the consistency and quality of the output.

### Two Types of Guidelines

There are two main approaches to being specific in your prompts, and you'll often see them used together in professional applications.

![The same short story prompt twice, once with a list of qualities the output should have and once with four steps to follow.](images/559eb8d6c697.png)

#### Output Quality Guidelines

The first type focuses on listing qualities that your output should have. These guidelines help you control:

- Length of the response
- Structure and format
- Specific attributes or elements to include
- Tone or style requirements

For example, you might specify that a story should be under 1,000 words, include a clear action that reveals the character's talent, and feature at least one supporting character.

#### Process Steps

The second type provides specific steps for Claude to follow. This approach is particularly useful when you want Claude to think through a problem systematically or consider multiple perspectives before arriving at a final answer.

Instead of jumping straight to writing, you might ask Claude to:

1. Brainstorm three talents that would create dramatic tension
2. Pick the most interesting talent
3. Outline a pivotal scene that reveals the talent
4. Brainstorm supporting character types that could increase the impact

### Real-World Impact

The difference that specificity makes is dramatic. In testing a meal planning prompt, adding guidelines improved the evaluation score from 3.92 to 7.86 - more than doubling the quality of the output simply by telling Claude exactly what elements to include.

```
Guidelines:
1. Include accurate daily calorie amount
2. Show protein, fat, and carb amounts  
3. Specify when to eat each meal
4. Use only foods that fit restrictions
5. List all portion sizes in grams
6. Keep budget-friendly if mentioned
```



### When to Use Each Approach

Here's a practical guide for when to use each type of specificity:

#### Always Use Output Guidelines

You should include quality guidelines in almost every prompt you write. They're your safety net for getting consistent, useful results.

#### Use Process Steps For Complex Problems

Add step-by-step instructions when you're dealing with:

- Troubleshooting complex problems
- Decision-making scenarios
- Critical thinking tasks
- Any situation where you want Claude to consider multiple angles

![An example prompt asking for a one page decision report on a sales team's 30% drop, with five numbered steps to follow.](images/b2d486f7abc2.png)

For instance, if you're asking Claude to analyze why a sales team's performance dropped, you'd want to guide it through examining market metrics, industry changes, individual performance, organizational changes, and customer feedback - rather than letting it focus on just one potential cause.

### Combining Both Approaches

In professional prompting, you'll often see both techniques used together. You might have guidelines that control the format and content of your output, plus steps that ensure Claude thinks through the problem thoroughly before responding.

This combination gives you both consistency in your results and confidence that Claude has considered all the important factors in reaching its conclusion.
