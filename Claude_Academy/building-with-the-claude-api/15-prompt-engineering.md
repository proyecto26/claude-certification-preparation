# Prompt engineering

> Source: https://academy.claude.com/courses/building-with-the-claude-api/prompt-engineering · 15 min

### Video: Prompt engineering

Now that we've got a handle on prompt evaluation, we're going to move on to the world of prompt engineering.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    PE["Prompt Evaluation<br/>Automated testing to measure how well your prompts work<br/>• Test against expected answers<br/>• Compare different versions of the same prompt<br/>• Review outputs for errors"] --> PG["Prompt Engineering<br/>Set of best practices and guidance to improve your prompts<br/>• Being clear<br/>• Being specific<br/>• Output formatting<br/>• Structuring with XML tags<br/>• Multishot prompting"]
```

Remember, prompt engineering is all about taking a prompt that we've written and improving it in some way to get more reliable outputs and higher quality outputs. To understand prompt engineering, we're going to go through a series of videos in this module, and I want to very quickly help you understand how the module is set up. In this video and the next, we're going to write out an initial prompt, and then in the coming videos, we're going to try to improve it step by step by implementing new prompt engineering techniques on that original prompt. So in short, in this video, we're going to set a goal, so something we want our prompt to do.

<!-- diagram from video at 00:27 -->
*(on screen at 00:27: slide "How We’ll Learn Prompt Engineering", the two bullets on the left half; the file name is in italics)*

- We’ll write an initial prompt, then improve it step by step while learning new techniques
- **Note:** I made an improved version of the eval pipeline, you can find it in the “*001_prompting.ipynb*” file. Be sure to use this file!

<!-- diagram from video at 00:28 -->
*(on screen: the five boxes are stacked with one arrow running down beside them, first to last; the only arrow between boxes is "Repeat")*

```mermaid
flowchart TB
    A["Set a goal"] ~~~ B["Write an initial prompt"]
    B ~~~ C["Eval the prompt"]
    C ~~~ D["Apply a prompt engineering technique"]
    D ~~~ E["Re-eval to verify better performance"]
    E -->|"Repeat"| D
```

We're then going to write an initial version of that prompt, so kind of like a really poor first attempt. We will then eval the prompt, and then we're going to see right away that we get a very poor evaluation score. And then, as I mentioned in the coming videos, we're going to learn about and apply some different prompt engineering techniques.

And as we apply each of these, we're going to run our evaluation again and see that we are getting better performance with every single improvement we make. Now, to run these evals, we're going to use that same kind of eval pipeline that we put together in the previous module. Just one little twist here, something you really need to be aware of if you want to follow along and code with me. I took our original eval pipeline that we put together in the last module, and I made a couple of different improvements to it to make sure that it can work with just about any prompt, as opposed to the very specific prompt we were working on previously.

So, to get this updated notebook that has this more flexible evaluation pipeline, make sure you download the accompanying notebook named 001 underscore prompting. Before we open up that notebook, however, I want to very quickly tell you about the goal of our prompt, so this initial prompt that we're going to write, and exactly what it is intended to do.

<!-- diagram from video at 01:46 -->
*(on screen at 01:46: slide with one grey card in the centre, heading "Goal:")*

> **Goal:**
> Write a prompt that generates a 1-day meal plan for an athlete based upon their height, weight, goal, and dietary restrictions

All right, so we're going to make a prompt that's going to hopefully generate a one-day meal plan for an athlete based upon their height, weight, some kind of physical goal that they might have, and any dietary restrictions they might have. So, you can imagine that we are going to take in some kind of sample input that describes an athlete, maybe their height, weight, goal, and dietary restrictions.

<!-- diagram from video at 02:00 -->
```mermaid
flowchart LR
    subgraph SI["Sample Input"]
        H["Height: 180cm"]
        WT["Weight: 75kg"]
        G["Goal: Maintain weight and improve power"]
        D["Dietary restrictions: Lactose intolerance"]
    end
    SI --> OP["Our Prompt"]
    OP --> IO["Ideal Output"]
```

We're then going to interpolate all those inputs into our prompt, and then we're going to send that off to our model. And hopefully, we'll get back some kind of output, like what you see on the right-hand side.

<!-- diagram from video at 02:14 -->
*(on screen at 02:14: the text in the dark "Ideal Output" panel on the right of this slide)*

```text
Here is a one-day meal plan for an athlete aiming to
maintain weight and improve power.

Daily Caloric Total: Approximately 3000 calories
(calculated based on height, weight, and goal).

Macronutrient Breakdown:
*   Protein: 150g (20%)
*   Carbohydrates: 413g (55%)
*   Fats: 83g (25%)

Meal Plan:
*   Meal 1 (7:00 AM):
    *   Oatmeal: 80g (dry weight)
    *   Lactose-Free Protein Powder: 30g
    *   Berries: 100g
*   Meal 2 (10:00 AM):
    *   Whole Wheat Bread: 2 slices (60g)
    *   Turkey Breast: 120g
    *   Lettuce and Tomato: 50g
*   Meal 3 (1:00 PM):
    *   Brown Rice: 180g (cooked weight)
    *   Chicken Breast: 150g
    *   Mixed Vegetables: 100g
```

This is what we're really going for. This is our ideal output.

In the first version of our prompt, we're going to get some output that looks nothing like what you see here on the right-hand side, but through a variety of different prompt engineering techniques, we're going to eventually refine the prompt, and eventually hopefully get something that looks almost exactly like this. All right, so now that we understand our goal, let's open up that new notebook.

<!-- visual at 02:39 skipped: transition, the deck is flipped back past the "Goal:" slide to the slide "How We’ll Learn Prompt Engineering" (unchanged), then the notebook opens -->

So, remember 001 prompting. I'm going to give you a very quick tour of it, because a couple of things have changed compared to the last module, and just make sure everything inside there is super clear.

We'll then use the notebook to generate our initial data set. All right, so I've opened up that notebook. Right away, you'll notice there are a couple of collapsed cells at the top, so this is a lot of different setup code. Just make sure you execute those cells at least one time.

So, I'm going to do so right away. Next up, you'll see that I'm creating an instance of something called a prompt evaluator.

<!-- diagram from video at 03:00 -->
*(on screen at 03:00: editor, notebook `001_prompting.ipynb`: four collapsed cells titled `# Imports`, `# # Client initialization and helper functions`, `# Report Builder` and `# PromptEvaluator Implementation`, then this cell)*

```python
# Create an instance of PromptEvaluator
# Increase `max_concurrent_tasks` for greater concurrency, but beware of rate limit errors!
evaluator = PromptEvaluator(max_concurrent_tasks=1)
```

Prompt evaluator is a class I created that wraps up all the data set generation, all the model grading, just about everything is wrapped up inside of this class. The class takes one argument, max concurrent tasks.

So, this class supports concurrency. We can make multiple API calls at the same time. The upside to this is that it's going to dramatically speed up our eval process and the data set generation process as well. But I do need you to be aware that depending upon your service quota, you may or may not very quickly start to run into some rate limit errors.

So, if you see any rate limit errors at all as you go through this module, I would highly encourage you to change this value right here all the way down to the default of 1, which means no concurrency at all. For me personally, I have super high rate limits, so I'm going to dial this all the way up to a concurrency of 50. Chances are you are not going to be able to use 50. So, don't try 50.

I would really recommend maybe starting off at 3. And then if you see any rate limit errors, start to go down to 2 or 1. Again, I'm going to use 50 just so you can see some immediate feedback on my screen as I run all these different steps. Now, I'm going to make sure I run that cell.

<!-- diagram from video at 04:22 -->
*(on screen at 04:22: editor, the same cell after his edits: he first types 3 as the recommended value, then sets `evaluator = PromptEvaluator(max_concurrent_tasks=50)` and runs the cell)*

And then let's get started on generating our actual data set. So, to generate the data set, I've added this new generate data set method for us.

<!-- diagram from video at 04:24 -->
*(on screen at 04:24: editor, the next cell as it comes with the notebook, before he fills it in)*

```python
dataset = evaluator.generate_dataset(
    # Describe the purpose or goal of the prompt you're trying to test
    task_description="",
    # Describe the different inputs that your prompt requires
    prompt_inputs_spec={

    },
    # Where to write the generated dataset
    output_file="dataset.json",
    # Number of test cases to generate (recommend keeping this low if you're getting rate limit errors)
    num_cases=3,
)
```

To use this method, we're going to describe the overall purpose of our prompt. So, kind of what our prompt is supposed to do.

For you and I, we're trying to work on a prompt. That is going to write a compact, concise, one-day meal plan for a single athlete. And then inside of this prompt input spec, we're going to have a dictionary that's going to list out all the different inputs that our prompt requires. As we saw just a moment ago, our prompt is going to require a height, a weight, a goal, and some dietary restrictions.

<!-- visual at 04:57 skipped: transition, the slides "Goal:" and "Sample Input" / "Our Prompt" / "Ideal Output" are shown again for a few seconds, unchanged -->

So, these are some extra properties that are going to be generated as a part of the data set. And eventually, we're going to take them, test case by test case, and interpolate them into our prompt. So, I'm going to fill out all four of these different properties. My height is going to be the height in CM.

And just to be clear, I'll put in athlete's height. And I'm going to duplicate that because it's going to be just about the same. We're going to do our weight in kilograms. My goal is going to be the goal of the athlete.

And my restrictions will be dietary restrictions of the athlete. Now, last input for you to be aware of is number of test cases to generate. I would really recommend that you just leave this at three because it's going to allow you to get through this module way faster because the evals are going to run much more quickly. Just remember, as I mentioned many times, whenever we do an eval, in reality, we want to have a really solid, really large number of test cases.

So, I'm going to dial mine personally way up. I do not recommend you do this. I recommend you leave it at like two or three, just to make sure all your evals run very quickly. But again, I'm going to dial mine all the way up to 50.

<!-- diagram from video at 06:22 -->
*(on screen at 06:22: editor, the cell just before he runs it; he uses 50 test cases, the page block under "Generating Test Data" below keeps 3 and has no comments)*

```python
dataset = evaluator.generate_dataset(
    # Describe the purpose or goal of the prompt you're trying to test
    task_description="Write a compact, concise 1 day meal plan for a single athlete",
    # Describe the different inputs that your prompt requires
    prompt_inputs_spec={
        "height": "Athlete's height in cm",
        "weight": "Athlete's weight in kg",
        "goal": "Goal of the athlete",
        "restrictions": "Dietary restrictions of the athlete",
    },
    # Where to write the generated dataset
    output_file="dataset.json",
    # Number of test cases to generate (recommend keeping this low if you're getting rate limit errors)
    num_cases=50,
)
```

Once I put this all together, I'm going to run the cell and that's going to generate my data set. Once I have generated my data set, I can open up the dataset.json file, which should be created in the same directory. And we're going to see all these different individual data sets have been generated.

<!-- diagram from video at 06:35 -->
*(on screen at 06:35: editor, the generated file `dataset.json`; the first test case is selected with the mouse, a second one (height 165, weight 60) starts below it)*

```json
[
  {
    "prompt_inputs": {
      "height": "160",
      "weight": "50",
      "goal": "Weight gain",
      "restrictions": "None"
    },
    "solution_criteria": [
      "Provides a 1-day meal plan.",
      "Meal plan is calorie-dense and suitable for weight gain.",
      "Total caloric intake is approximately 2500-2700 calories.",
      "Includes sufficient protein intake (around 100-120g) for muscle growth.",
      "Includes a variety of food groups (carbohydrates, proteins, fats).",
      "Meal plan is practical and easy to follow.",
      "The meal plan is safe and does not promote unhealthy eating habits."
    ],
    "task_description": "Write a compact, concise 1 day meal plan for a single athlete",
    "scenario": "Athlete focusing on weight gain, female, 50kg, calorie surplus"
  },
```

So, they have a pretty similar structure to what we were doing on our previous module when we were talking about prompt evals.

I'm going to go back over to my notebook and then scroll down a little bit to the run prompt function. This is where we are going to write out our prompt and then eventually improve it over time.

<!-- diagram from video at 06:50 -->
*(on screen at 06:50: editor, back in the notebook: above the cell the last output lines of the dataset run, "Generated 40/50 test cases" and "Generated 50/50 test cases"; then the `run_prompt` cell with an empty prompt; below it a cell `results = evaluator.run_evaluation(run_prompt_function=run_prompt, dataset_file="dataset.json")`)*

```python
# Define and run the prompt you want to evaluate, returning the raw model output
# This function is executed once for each test case
def run_prompt(prompt_inputs):
    prompt = f"""

    """

    messages = []
    add_user_message(messages, prompt)
    return chat(messages)
```

This function gets called one time for every test case that you generated. Whenever this function is called, it's going to receive your test case's prompt inputs as its only argument.

So, in other words, prompt inputs right there is going to be that dictionary and then that function is going to be called again and it will be that dictionary and then again and it will be that dictionary and so on. So, we're going to take this dictionary and we're going to interpolate those inputs into this prompt that we're going to write out right here. Let's immediately write out a first version of our prompt and it's going to be very simple, very naive. We're going to get a very bad eval score, but it will at least get us started.

So, I'm going to write in my initial starting prompt here and I'm going to use a very bad prompt. I'll say, what should this person eat? And then I'm going to list out their height, their weight, their goal, and dietary restrictions. And then for each of these, I'm going to interpolate in a value from prompt inputs.

So, the first one will be the height and I'm going to copy paste that just to save a little bit of time and update the keys on each one. So, make sure you have first height and then we want the weight and then our goal and then restrictions.

<!-- visual at 08:20 skipped: code illustration, the `run_prompt` cell with the finished starter prompt: same code as the page block under "Writing Your Initial Prompt" below, with the two comment lines from the empty cell still above the function; on screen the lines inside the prompt string are indented by four spaces -->

All right. Once we have our starter prompt in here, I'm going to run that cell and then let's do our eval.

So, we can run our eval down here at the very bottom. Now, before we run our eval, I want you to know that this function that's going to actually kick off the evaluation process, it takes in one additional keyword argument that I'm not showing here. It's called extra criteria.

It's going to be a string. This string is going to be used during the model grading process. This extra criteria thing just allows you and I as developers to put in some extra criteria that the model should consider whenever it's doing some grading. So, I'm going to say specifically to make sure that the output should include a daily caloric total, a macro nutrient breakdown, and meals with exact foods, portions, and timing.

<!-- visual at 09:18 skipped: code illustration, the `results = evaluator.run_evaluation(...)` cell with the `extra_criteria` string he typed: same code as the page block under "Adding Evaluation Criteria" below; on screen the lines inside the `extra_criteria` string are indented by four spaces -->

Again, this is just going to add in a little bit of extra validation or a little bit of extra grading criteria. Alright, so now, let's run our evaluation for the first version of our prompt and see how we're doing. Alright, we get a absolutely terrible score. I get a 2.32.

<!-- diagram from video at 09:33 -->
*(on screen at 09:33: output of the evaluation cell after 4.5s; he selects the last line with the mouse)*

```text
Graded 10/50 test cases
Graded 20/50 test cases
Graded 30/50 test cases
Graded 40/50 test cases
Graded 50/50 test cases
Average score: 2.32
```

Now, just so you know, you are probably going to end up getting a much better score than I get. The reason I have a very bad score here is that I'm using a model behind the scenes that is not super smart. So, it's going to tend to give me really bad output unless I'm very specific in how I prompt it. I am using this very bad model just so you can see the increase in score over time as we go throughout this module and add in all these different prompt engineering techniques.

So, again, you are probably going to get a better score. That's totally fine. Now, before we move on, there's one last thing I want to mention really quickly. Whenever you run an evaluation, a file will be created in the same directory as your notebook called output.html.

<!-- diagram from video at 10:03 -->
*(on screen at 10:03: a Finder window of the folder "07" opens over the notebook; it holds four files: `001_prompting.ipynb`, `dataset.json`, `output.html` and `output.json`)*

If you open up that file inside of your browser with a simple drag and drop, you're going to see a really nicely formatted report that gives you output on every single test case that was executed, along with the score, the reasoning, solution criteria, and so on.

<!-- diagram from video at 10:12 -->
*(on screen at 10:12: browser tab "Prompt Evaluation Report" with the local file `/Users/[user]/code/enablements/prod/07/output.html`: three summary tiles, then a table with one row per test case. The first two rows are fully visible and transcribed here, a third one (older athlete, female, 60kg, maintaining bone density, score 1) is cut off at the bottom. The score is shown in a red badge)*

**Prompt Evaluation Report**

| Total Test Cases | Average Score | Pass Rate (≥7) |
| --- | --- | --- |
| 50 | 2.3 / 10 | 0.0% |

| Prompt Inputs | Scenario | Solution Criteria | Output | Score | Reasoning |
| --- | --- | --- | --- | --- | --- |
| Athlete needing increased vitamin D, male, 80kg, incorporating it | **height:** 180<br/>**weight:** 80<br/>**goal:** Increase Vitamin D intake while maintaining current fitness level<br/>**restrictions:** None | • Provides a 1-day meal plan with breakfast, lunch, dinner, and snacks.<br/>• Meal plan is concise and easily understandable.<br/>• Includes at least three food sources high in Vitamin D (e.g., salmon, fortified milk, eggs).<br/>• Total caloric intake is appropriate for an 80kg male athlete maintaining fitness (approximately 2500-3000 calories).<br/>• Macronutrient balance (protein, carbs, fats) is reasonable for an athlete (e.g., protein around 1.2-1.7g/kg).<br/>• Meal plan is practical and uses readily available foods.<br/>• Avoids excessive saturated fat or added sugars. | To increase Vitamin D intake while maintaining current fitness:<br/><br/>* Fatty fish: Salmon, tuna, mackerel<br/>* Egg yolks<br/>* Fortified foods: Milk, yogurt, cereal, orange juice<br/>* Vitamin D supplement (if needed, consult a doctor)<br/><br/>Maintain current diet with these additions. | 2 | The solution only lists food sources of Vitamin D without creating a comprehensive meal plan. It misses crucial details like portion sizes, timing, caloric intake, and macronutrient breakdown, failing to meet the core requirements of the task. |
| Athlete needing increased potassium, male, 75kg, dietary sources | **height:** 180<br/>**weight:** 75<br/>**goal:** Increase dietary potassium intake<br/>**restrictions:** None | • Meal plan is a 1-day plan.<br/>• Meal plan is concise and easily followed.<br/>• Meal plan is tailored for an athlete (provides sufficient calories and macronutrients).<br/>• Meal plan includes at least 3 meals (breakfast, lunch, dinner).<br/>• Meal plan includes specific food items and portion sizes.<br/>• Meal plan prioritizes potassium-rich foods (e.g., bananas, sweet potatoes, spinach, beans).<br/>• Meal plan provides a reasonable estimate of total potassium intake for the day (at least 3500mg).<br/>• Meal plan is realistic and uses readily available food items.<br/>• Instructions are clear and easy to understand. | To increase potassium intake, this person should eat more of the following:<br/><br/>* Sweet potatoes<br/>* White potatoes (with skin)<br/>* Beans (white, kidney, lima)<br/>* Dark leafy greens (spinach, chard)<br/>* Dried apricots and prunes<br/>* Bananas<br/>* Avocados<br/>* Cantaloupe and honeydew melon<br/>* Tomatoes and tomato sauce | 1 | The response only provides a list of potassium-rich foods, failing to deliver a comprehensive 1-day meal plan with specific meals, portions, timing, and nutritional information as requested. It does not meet the core requirements of the task. |

You can also see the actual output, too. So, I'm going to use this little dashboard quite a bit in order to take a look at the output of the eval and understand how I actually need to improve my prompt. All right, I apologize for the long video here, but now hopefully you have an idea of some of the setup that we're doing inside of this module.

So, now all we really have to do, as you can see, we have a really bad score right now. All we have to do is start to improve our prompt.

### Lesson notes

The notebooks for this course aren't available here.

Prompt engineering is about taking a prompt you've written and improving it to get more reliable, higher-quality outputs. This process involves iterative refinement - starting with a basic prompt, evaluating its performance, then systematically applying engineering techniques to improve it.

![Prompt evaluation, automated testing of prompts, leads to prompt engineering practices such as structuring with XML tags.](images/135340165a55.png)

### The Iterative Improvement Process

The approach follows a clear cycle that you can repeat until you achieve your desired results:

![Five prompt engineering steps, repeating the last two, and a note to use the improved eval pipeline in 001_prompting.ipynb.](images/c932d83fda99.png)

1. **Set a goal** - Define what you want your prompt to accomplish
2. **Write an initial prompt** - Create a basic first attempt
3. **Evaluate the prompt** - Test it against your criteria
4. **Apply prompt engineering techniques** - Use specific methods to improve performance
5. **Re-evaluate** - Verify that your changes actually improved the results

You repeat the last two steps until you're satisfied with the performance. Each iteration should show measurable improvement in your evaluation scores.

### Setting Up Your Evaluation Pipeline

To demonstrate this process, we'll work with a practical example: creating a prompt that generates one-day meal plans for athletes. The prompt needs to take into account an athlete's height, weight, goals, and dietary restrictions, then produce a comprehensive meal plan.

![Input height 180cm, weight 75kg, goal "maintain weight and improve power", lactose intolerance, output about 3000 calories.](images/38a6bdc804f9.png)

The evaluation setup uses a `PromptEvaluator` class that handles dataset generation and model grading. When creating your evaluator instance, you can control concurrency with the `max_concurrent_tasks` parameter:

```python
evaluator = PromptEvaluator(max_concurrent_tasks=5)
```

Start with a low concurrency value (like 3) to avoid rate limit errors. You can increase it if your API quota allows for faster processing.

### Generating Test Data

The evaluation system can automatically generate test cases based on your prompt requirements. You define what inputs your prompt needs:

```python
dataset = evaluator.generate_dataset(
    task_description="Write a compact, concise 1 day meal plan for a single athlete",
    prompt_inputs_spec={
        "height": "Athlete's height in cm",
        "weight": "Athlete's weight in kg", 
        "goal": "Goal of the athlete",
        "restrictions": "Dietary restrictions of the athlete"
    },
    output_file="dataset.json",
    num_cases=3
)
```

Keep the number of test cases low (2-3) during development to speed up your iteration cycle. You can increase this for final validation.

### Writing Your Initial Prompt

Start with a simple, naive prompt to establish a baseline. Here's an example of a deliberately basic first attempt:

```python
def run_prompt(prompt_inputs):
    prompt = f"""
What should this person eat?

- Height: {prompt_inputs["height"]}
- Weight: {prompt_inputs["weight"]}
- Goal: {prompt_inputs["goal"]}
- Dietary restrictions: {prompt_inputs["restrictions"]}
"""
    
    messages = []
    add_user_message(messages, prompt)
    return chat(messages)
```

This basic prompt will likely produce poor results, but it gives you a starting point to measure improvement against.

### Adding Evaluation Criteria

When running your evaluation, you can specify additional criteria that the grading model should consider:

```python
results = evaluator.run_evaluation(
    run_prompt_function=run_prompt,
    dataset_file="dataset.json",
    extra_criteria="""
The output should include:
- Daily caloric total
- Macronutrient breakdown  
- Meals with exact foods, portions, and timing
"""
)
```

This helps ensure your prompt is evaluated against the specific requirements that matter for your use case.

### Analyzing Results

After running an evaluation, you'll get both a numerical score and a detailed HTML report. The report shows you exactly how each test case performed, including the model's reasoning for each score.

![Prompt Evaluation Report with 50 test cases, average score 2.3 of 10 and a 0.0 percent pass rate, then a row per case.](images/2fd0f9ee259e.png)

Don't be discouraged by low initial scores - a score of 2.3 out of 10 is typical for a first attempt. The goal is to see consistent improvement as you apply engineering techniques.

![Prompt Evaluation Report with 50 test cases, average score 2.3 of 10 and a 0.0 percent pass rate, then a row per case.](images/5c83046a90e6.png)

The detailed evaluation report helps you understand exactly where your prompt is failing and what improvements are needed. Use this feedback to guide your next iteration.

### Next Steps

With your baseline established, you're ready to start applying specific prompt engineering techniques. Each technique you learn should result in measurable improvement in your evaluation scores, gradually transforming your basic prompt into a reliable, high-performing tool.

Remember that prompt engineering is an iterative process. The key is to make one change at a time, evaluate the impact, and build on what works. This systematic approach ensures you understand which techniques provide the most value for your specific use case.
