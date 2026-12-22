# Providing examples

> Source: https://academy.claude.com/courses/building-with-the-claude-api/providing-examples · 5 min

### Video: Providing examples

I'm really excited about this next prompt engineering technique we're going to discuss because it is probably one of the most effective that you're going to find. It's the idea of providing examples inside of your prompt. This is often referred to as one-shot or multi-shot prompting, depending upon whether or not you are providing just one example or multiple examples. Understanding this concept is definitely easiest if you take a look at an example, so let's do that right away.

Consider the prompt on the right-hand side. I'm asking Claude to categorize the sentiment of a tweet.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Provide Examples" with the heading "Give Claude sample input/output pairs" and four bullets on the left, a prompt box on the right)*

- Useful for capturing corner cases or complex output formats
- “One-Shot”: provide a single example
- “Multi-Shot”: provide multiple examples
- Highly recommend combining with XML tags for structure!

```text
Categorize the sentiment of the below tweet:

<input_tweet>
Yeah, sure, that was the best movie I’ve seen since ‘Plan 9 from Outer Space’
</input_tweet>

If the tweet has a positive sentiment, respond with “Positive”. If it is negative, respond with “Negative”.
```

Just to be clear, when we say sentiment, we mean kind of, does this tweet seem kind of happy or positive in nature or unhappy or negative? In this particular instance, I provided an input tweet of, yeah, sure, that was the best movie I've ever seen since Plan 9 from Outer Space. Now, if you're not aware, Plan 9 from Outer Space is a famously bad movie.

So if someone were to tweet something like this, they're actually probably being sarcastic and they probably did not like the movie they just watched at all. So we would probably want to classify the tweet as being negative. But Claude could potentially have some issue categorizing this. One way to solve the problem would be by using multi-shot prompting.

So here's how we would fix this. We would take our starting prompt that we have on the left-hand side and add in some examples, which I've added in on the bottom half of the prompt right here.

<!-- diagram from video at 01:08 -->
*(on screen at 01:08: slide with the starting prompt in a box labeled "Input Containing Sarcasm" on the left and an arrow pointing to a larger prompt box on the right; the right box is below, its two sample tweets and the two answers "Positive" and "Negative" are set in bold)*

```text
Categorize the sentiment of the below tweet:
<input_tweet>
Yeah, sure, that was the best movie I’ve seen since ‘Plan 9 from Outer Space’
</input_tweet>

If the tweet has a positive sentiment, respond with “Positive”. If it is negative, respond with “Negative”.

Here is a example input with an ideal response:
<sample_input>
Great game tonight!
</sample_input>
<ideal_output>
Positive
</ideal_output>

Be especially careful with tweets that contain sarcasm.
For example:
<sample_input>
Oh yeah, I really needed a flight delay tonight! Excellent!
</sample_input>
<ideal_output>
Negative
</ideal_output>
```

To add in an example, we will very directly tell Claude that we are about to give it some example input and an ideal perfect world kind of response. We'll almost always wrap these inputs and outputs inside of some XML tags just to better structure our prompt and make it super clear to Claude what the purpose of the input and output are.

So in this particular example, I have given a sample input of great game tonight, which I would say is definitely positive in nature. So right after that, I would then put in an ideal output of simply positive. This gives Claude a concrete objective example of how to deal with some kind of input. So now Claude knows that if it ever sees some kind of input like this again in the future, well, it should probably label it as positive because that's how it was done in the past.

We can make use of multi-shot prompting. That's where we provide multiple different examples whenever we want to handle corner cases and dealing with sarcastic tweets like this is definitely a corner case that we kind of want to highlight to Claude. When adding examples that highlight corner cases, add in some context to Claude and tell it that it should be especially aware of certain scenarios. So for example, we might say, be especially careful with tweets that contain some sarcasm and then provide an immediate example of that.

So now in this case, I've got a example tweet or a sample input of, oh yeah, I really needed a flight delayed tonight. Excellent. If you didn't understand the concept of sarcasm, this would seem like a positive sentiment tweet, but of course we can probably understand that this is sarcasm. And so it probably is actually negative.

Once again, Claude can take a look at this example when grading our provided input up here, the original input, and Claude will have a better chance of recognizing that, oh yeah, this looks like it's sarcasm too. This is also probably negative in nature. Now, multi-shot prompting like this can be used not only for capturing corner cases or giving a little bit more clarity to Claude, but also helping Claude understand more complex output formats. So if you ever need to generate a JSON object that is rather complex in nature, you might provide a sample input and an example output and show that kind of complex JSON structure to Claude.

And now it will have a better idea of the exact structure of output that it is going for. Providing examples is especially effective whenever you are doing prompt evals, as we currently are. Remember, whenever you run a prompt eval using our little framework inside the notebook, it creates an HTML file inside the same directory. So we can hunt through this file until we find a perfect 10 or hopefully just a test case with a rather high score.

<!-- diagram from video at 03:45 -->
*(on screen at 03:45: browser tab "Prompt Evaluation Report" showing the local file `output.html`; three summary tiles at the top, then a table with the columns "Prompt Inputs", "Scenario", "Solution Criteria", "Output", "Score", "Reasoning")*

| Total Test Cases | Average Score | Pass Rate (≥7) |
| --- | --- | --- |
| 50 | 7.8 / 10 | 84.0% |

| Prompt Inputs | Scenario | Solution Criteria | Output | Score | Reasoning |
| --- | --- | --- | --- | --- | --- |
| Athlete seeking creative ways to incorporate vegetables, female, 50kg | **height:** 165<br/>**weight:** 50<br/>**goal:** Maintain current weight and improve energy levels for daily training.<br/>**restrictions:** None | • Provides a one-day meal plan with breakfast, lunch, dinner, and at least two snacks.<br/>• The meal plan creatively incorporates vegetables into at least three meals or snacks.<br/>• The meal plan is calorie-appropriate for a 50kg athlete with moderate activity levels (approximately 1800-2200 calories).<br/>• The meal plan includes a variety of food groups (protein, carbohydrates, and fats).<br/>• The meal plan is concise and easy to understand.<br/>• The meal plan is practical and can be easily prepared with common ingredients. | Here is a one-day meal plan for an athlete, aiming for approximately 2000 calories, 100g protein, 67g fat, and 267g carbs.<br/><br/>Breakfast (7:00 AM): Oatmeal (50g dry weight) with 200ml milk, 30g berries, and 25g nuts. Calories: ~400, Protein: ~15g, Fat: ~20g, Carbs: ~45g<br/>Mid-Morning Snack (10:00 AM): Greek yogurt (150g) with 20g honey. Calories: ~200, Protein: ~20g, Fat: ~2g, Carbs: ~25g<br/>Lunch (1:00 PM): Chicken breast (120g) with 150g brown rice and 100g mixed vegetables. Calories: ~500, Protein: ~40g, Fat: ~10g, Carbs: ~60g<br/>Afternoon Snack (4:00 PM): Apple (1 medium) with 30g peanut butter. Calories: ~300, Protein: ~10g, Fat: ~20g, Carbs: ~25g<br/>Dinner (7:00 PM): Salmon (120g) with 150g sweet potato and 100g broccoli. Calories: ~600, Protein: ~25g, Fat: ~15g, Carbs: ~112g | 7 | The meal plan is well-structured and includes a variety of foods. However, it lacks a total daily caloric count and macronutrient breakdown, which is a key requirement. The individual meal breakdowns are helpful, but the overall summary is missing. |

If I scroll through, I will find a 10 right here. Now, you might not have any 10s inside of your output. If you don't, that's totally fine. Just try to find the record with the highest score.

So this is an example of where we had some input and output that was gauged to be pretty much as good as we're going to get by our model greater. So we might decide to provide this as an example inside of our prompt, and hopefully that will guide Claude to producing output that looks like this a little bit more often. Let's try this out. I'm going to copy this input right here.

<!-- diagram from video at 04:22 -->
*(on screen at 04:22: the report row with the score 10, its second cell selected for copying; the "Output" cell holds the meal plan that is pasted into the notebook below)*

| Prompt Inputs | Scenario | Solution Criteria | Score | Reasoning |
| --- | --- | --- | --- | --- |
| Athlete with high cholesterol, female, 70kg, heart-healthy fats | height: 170<br/>weight: 70<br/>goal: Maintain fitness and improve cholesterol levels<br/>restrictions: High cholesterol | • The meal plan is a 1-day plan.<br/>• The meal plan is concise and easy to follow.<br/>• The meal plan is suitable for a female athlete weighing 70kg.<br/>• The meal plan includes meals and snacks.<br/>• The meal plan incorporates heart-healthy fats (e.g., avocado, nuts, olive oil).<br/>• The meal plan is low in saturated and trans fats.<br/>• The meal plan is moderate in protein.<br/>• The meal plan includes fiber-rich foods (e.g., whole grains, fruits, vegetables).<br/>• The meal plan avoids excessive cholesterol-rich foods (e.g., egg yolks, red meat).<br/>• The meal plan provides approximately 2000-2500 calories (adjust based on activity level).<br/>• Example acceptable meal: Breakfast - Oatmeal with berries and nuts. Lunch - Salad with grilled chicken or fish and avocado. Dinner - Baked salmon with roasted vegetables and quinoa. Snacks - Apple with almond butter, Greek yogurt.<br/>• The plan is presented in a clear and organized format (e.g., bullet points or a table).<br/>• The output is less than 400 tokens. | 10 | The meal plan is well-structured, provides detailed information on food choices and quantities, and aligns with the athlete's goals and restrictions. It meets all the specified criteria. |

Go back over to my prompt. I'm going to scroll underneath the guidelines section, and I'm going to explicitly tell Claude that I'm about to provide an example that's going to contain a sample input and an ideal output. So I'll say here is a, or an example with a sample input and an ideal output. I'll then put in my sample input inside of XML tags.

And a ideal output.

<!-- diagram from video at 04:56 -->
*(on screen at 04:56: VS Code notebook `002_prompting_completed.ipynb`, the `run_prompt` cell; lines typed under the "Guidelines:" list of the prompt, the `ideal_output` tags are still empty)*

```text
    Here is an example with a sample input and an ideal output:
    <sample_input>
    height: 170
    weight: 70
    goal: Maintain fitness and improve cholesterol levels
    restrictions: High cholesterol
    </sample_input>
    <ideal_output>

    </ideal_output>
```

And inside of those tags, I'm going to go back over and copy paste the output from right here. I'll then paste it in like so and fix some indentation. Before we rerun our eval, there's one last thing I want to show you.

This last step is completely optional, but I personally have had great success with it. It's often very beneficial to help Claude understand exactly why this is ideal output. If we go back over to our report, remember, we have this last column over here that explains exactly why the grader thought that this was some ideal output. So we can copy just the kind of first half of some message over here where it says, or lists out why this is a good response.

Take that back over. And then underneath the closing ideal output tag, we could paste in that reasoning and then maybe update the grammar just a little bit to say, this example meal plan is well-structured, blah, blah, blah.

<!-- diagram from video at 05:52 -->
*(on screen at 05:52: the finished `run_prompt` cell with the pasted example output and the reasoning line under the closing tag; the cell is taller than the window, so this is assembled from several scroll positions; the first lines down to "- Goal" are scrolled out of view in these frames and are taken from the cell as it stood at the end of the previous video)*

```python
# Define and run the prompt you want to evaluate, returning the raw model output
# This function is executed once for each test case
def run_prompt(prompt_inputs):
    prompt = f"""
    Generate a one-day meal plan for an athlete that meets their dietary restrictions.

    <athlete_information>
    - Height: {prompt_inputs["height"]}
    - Weight: {prompt_inputs["weight"]}
    - Goal: {prompt_inputs["goal"]}
    - Dietary restrictions: {prompt_inputs["restrictions"]}
    </athlete_information>

    Guidelines:
    1. Include accurate daily calorie amount
    2. Show protein, fat, and carb amounts
    3. Specify when to eat each meal
    4. Use only foods that fit restrictions
    5. List all portion sizes in grams
    6. Keep budget-friendly if mentioned

    Here is an example with a sample input and an ideal output:
    <sample_input>
    height: 170
    weight: 70
    goal: Maintain fitness and improve cholesterol levels
    restrictions: High cholesterol
    </sample_input>
    <ideal_output>
    Here is a one-day meal plan for an athlete aiming to maintain fitness and improve cholesterol levels:

    *   **Calorie Target:** Approximately 2500 calories
    *   **Macronutrient Breakdown:** Protein (140g), Fat (70g), Carbs (340g)

    **Meal Plan:**

    *   **Breakfast (7:00 AM):** Oatmeal (80g dry weight) with berries (100g) and walnuts (15g). Skim milk (240g).
        *   Protein: 15g, Fat: 15g, Carbs: 60g
    *   **Mid-Morning Snack (10:00 AM):** Apple (150g) with almond butter (30g).
        *   Protein: 7g, Fat: 18g, Carbs: 25g
    *   **Lunch (1:00 PM):** Grilled chicken breast (120g) salad with mixed greens (150g), cucumber (50g), tomato (50g), and a light vinaigrette dressing (30g). Whole wheat bread (60g).
        *   Protein: 40g, Fat: 15g, Carbs: 70g
    *   **Afternoon Snack (4:00 PM):** Greek yogurt (170g, non-fat) with a banana (120g).
        *   Protein: 20g, Fat: 0g, Carbs: 40g
    *   **Dinner (7:00 PM):** Baked salmon (140g) with steamed broccoli (200g) and quinoa (75g dry weight).
        *   Protein: 40g, Fat: 20g, Carbs: 80g
    *   **Evening Snack (9:00 PM):** Small handful of almonds (20g).
        *   Protein: 8g, Fat: 12g, Carbs: 15g

    This meal plan prioritizes lean protein sources, whole grains, fruits, and vegetables, while limiting saturated and trans fats to support healthy cholesterol levels.
    </ideal_output>
    This example meal plan is well-structured, provides detailed information on food choices and quantities, and aligns with the athlete's goals and restrictions.
    """

    messages = []
    add_user_message(messages, prompt)
    return chat(messages)
```

So now Claude has a better idea of exactly why this is considered to be ideal output. And it's going to better reinforce the idea that Claude needs to return a well-structured output that contains some detailed information on the food choices and quantities, and most importantly, matches the athlete's goals and restrictions.

Okay. So let's now run that cell and then rerun our eval and see how we are doing. So I'm going to rerun this and are we going to go up or down? We end up going up just a little bit to 7.96.

<!-- diagram from video at 06:18 -->
*(on screen at 06:18: the eval cell of the same notebook and its output after the run)*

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
Average score: 7.96
```

Well, let's wrap things up. As a reminder, this technique is often referred to as one shot or multi-shot prompting. One shot is where you provide a single example. Multi-shot is where you provide multiple examples.

And this is a technique you're going to very often use anytime you want to make sure Claude handles corner cases, or especially when you want Claude to make sure it matches some kind of complex output format.

### Lesson notes

Providing examples in your prompts is one of the most effective prompt engineering techniques you'll use. This approach, known as "one-shot" or "multi-shot" prompting, involves giving Claude sample input/output pairs to guide its responses.

### How Examples Work

Let's look at a sentiment analysis example. Say you want Claude to categorize whether a tweet is positive or negative:

![The prompt for the tweet quoted below: it wraps the tweet in input_tweet tags and asks for "Positive" or "Negative".](images/07550ea11708.png)

The challenge here is sarcasm. A tweet like "Yeah, sure, that was the best movie I've seen since 'Plan 9 from Outer Space'" appears positive on the surface, but it's actually sarcastic and negative (Plan 9 is famously one of the worst movies ever made).

### Adding Examples to Handle Corner Cases

To solve this, you can add examples that show Claude how to handle tricky cases:

![The sentiment prompt, now with two examples: "Great game tonight!" to "Positive" and a sarcastic tweet to "Negative".](images/d9149d7ef35a.png)

The improved prompt includes:

- A clear positive example: "Great game tonight!" → "Positive"
- A sarcastic example: "Oh yeah, I really needed a flight delay tonight! Excellent!" → "Negative"
- Context explaining why sarcasm should be treated carefully

Notice how the examples are wrapped in XML tags like `<sample_input>` and `<ideal_output>`. This structure makes it crystal clear to Claude what each part represents.

### When to Use Examples

Examples are particularly useful for:

- Capturing corner cases or edge scenarios
- Defining complex output formats (like specific JSON structures)
- Showing the exact style or tone you want
- Demonstrating how to handle ambiguous inputs

### One-Shot vs Multi-Shot

**One-Shot** : Provide a single example to establish the pattern

**Multi-Shot** : Provide multiple examples to cover different scenarios

Use multi-shot when you need to handle various edge cases or want to show different types of valid responses.

### Finding Good Examples from Evaluations

When running prompt evaluations, look for your highest-scoring outputs to use as examples:

![Prompt Evaluation Report, each row giving a meal plan test case, its criteria, Claude's output and a score, here 10 and 8.](images/fd159d6bcdc2.png)

Find responses that scored 10 (or your highest available score) and use those input/output pairs as examples in your prompt. This helps Claude understand what "perfect" output looks like for your specific use case.

### Adding Context to Examples

Don't just provide the input/output pair - explain why the output is good:

```
<ideal_output>
[Your example output here]
</ideal_output>

This example is well-structured, provides detailed information 
on food choices and quantities, and aligns with the athlete's 
goals and restrictions.
```



This additional context helps Claude understand the reasoning behind good responses, not just the format.

### Best Practices

- Always use XML tags to structure your examples clearly
- Be explicit about what you're showing: "Here is an example input with an ideal response"
- Include examples that address your most common failure cases
- Explain why your example outputs are considered ideal
- Keep examples relevant to your specific task

Examples are especially powerful because they show rather than tell. Instead of trying to describe exactly what you want in words, you demonstrate it directly. This makes your prompts much more reliable and helps Claude understand subtle requirements that might be hard to express in instructions alone.
