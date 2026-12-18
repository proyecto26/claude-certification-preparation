# Being clear and direct

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/being-clear-and-direct · 2 min

### Video: Being clear and direct

With a starting grade of 2.32, we can definitely only go up.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: editor, notebook `002_prompting_completed.ipynb`: the evaluation cell and its output from the previous video)*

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
Average score: 2.32
```

So with that in mind, let's take a look at our first prompt engineering technique that we're going to use to improve our prompt.

<!-- diagram from video at 00:09 -->
*(on screen at 00:09: editor, he scrolls up to the `run_prompt` cell; the prompt still starts with the line `What should this person eat?`)*

All right, so we're going to be discussing the idea of being clear and direct.

<!-- diagram from video at 00:10 -->
*(on screen at 00:10: slide "Be clear and direct", two cards side by side, “Clear” (beige) and “Direct” (red); on screen until he returns to the notebook)*

| “Clear” | “Direct” |
| --- | --- |
| Use simple language | Use instructions, not questions |
| State what you want explicitly | Use direct action verbs (“Write”, “Create”, “Generate”) |
| Lead your prompt with a simple statement of the model’s task |  |
| **Instead of:** “I need to know about those things people put on their roofs that use sun - those solar panel things, I think they’re called” | **Instead of:** “I was reading about renewable energy and geothermal energy sounds neat. What countries use it?” |
| **Use:** “Write three paragraphs about how solar panels work” | **Use**: “Identify three countries that use geothermal energy. Include generation stats for each.” |

These two rules are really talking about the very first line of your prompt.

The first line of your prompt tends to be the most important. In that first line, you want to use simple and direct language and tell Claude, with a kind of action verb, exactly what its task is. So for example, we might want to have a first line of a prompt be something like, write three paragraphs about how solar panels work. That tells Claude that it's going to have a job and needs to write or generate or create something.

It also clarifies a little bit of information about the expected output and exactly what that output should contain. So we're really setting an action and providing a task in that very first line. Another great example would be, identify three countries that use geothermal energy and for each include generation stats. Again, we are telling Claude to do something or giving it an immediate task and a little bit of information about the expected output.

Let's take this idea of being clear and direct in the very first line of our prompt and see if we can't use it to improve the outcomes of our prompt that we're currently working on. Using that rule that we just learned, I might update this line to say something like generate a one day meal plan for an athlete that meets their dietary restrictions.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: editor, the `run_prompt` cell after he replaced the first line of the prompt (cell not yet run again))*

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
    """

    messages = []
    add_user_message(messages, prompt)
    return chat(messages)
```

So again, I'm being direct by making use of a action verb at the very start. And then in very simple language, I'm providing a direct task for Claude to fulfill.

Now let's rerun the cell to get our updated prompt and then rerun the eval itself and see if this does anything to improve our score. And I bet, as you can guess, yeah, we're probably going to do a little bit better than we did previously. So I think before I had a 2.32. Now I'm up to a 3.92.

<!-- diagram from video at 01:56 -->
*(on screen at 01:56: output of the evaluation cell after the rerun (4.8s); he selects the number with the mouse)*

```text
Graded 10/50 test cases
Graded 20/50 test cases
Graded 30/50 test cases
Graded 40/50 test cases
Graded 50/50 test cases
Average score: 3.92
```

Definitely an improvement, but still not great. So let's move on to the next video and take a look at our next prompt engineering topic in order to improve our prompt a little bit more.

### Lesson notes

The first line of your prompt is the most important part of your entire request. This is where you set the stage for everything that follows, and getting it right can dramatically improve your results.

### Being Clear and Direct

When crafting that crucial first line, you want to focus on two key principles: clarity and directness. This means using simple language that leaves no room for ambiguity about what you want Claude to do.

![Side-by-side rules for clear prompts and direct prompts, each with a weak prompt and a better one, described below.](images/3aff74318725.png)

### Clear Communication

Being "clear" means:

- Use simple language that anyone can understand
- State exactly what you want without beating around the bush
- Lead with a straightforward statement of Claude's task

Instead of writing something vague like "I need to know about those things people put on their roofs that use sun - those solar panel things, I think they're called," be direct and write: "Write three paragraphs about how solar panels work."

### Direct Instructions

Being "direct" focuses on how you structure your request:

- Use instructions, not questions
- Start with direct action verbs like "Write," "Create," or "Generate"

Rather than asking "I was reading about renewable energy and geothermal energy sounds neat. What countries use it?" try: "Identify three countries that use geothermal energy. Include generation stats for each."

### Putting It Into Practice

Let's see this technique in action. Starting with a weak prompt that simply asked "What should this person eat?" we can apply our clear and direct approach.

The improved version becomes: `Generate a one-day meal plan for an athlete that meets their dietary restrictions.`

This revision immediately tells Claude:

- What action to take (generate)
- What to create (a meal plan)
- Key constraints (one day, for an athlete, considering restrictions)

### Results Matter

This simple change can make a significant difference in output quality. In our example, the evaluation score jumped from 2.32 to 3.92 - a substantial improvement from just restructuring that opening line.

The key takeaway is that Claude responds best when you treat it like a capable assistant who needs clear direction rather than someone who has to guess what you want. Start strong with a direct action verb, be specific about the task, and you'll see better results right away.
