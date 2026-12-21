# Structure with XML tags

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/structure-with-xml-tags · 9 min

### Video: Structure with XML tags

The next topic we are going to examine is the idea of providing structure in your prompt by using XML tags.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Providing Structure" with the heading "Use XML tags to separate distinct portions of the prompt" and two bullets on the left, a prompt box on the right)*

- Most useful when including a lot of context
- Help serve as delimiters for Claude

```text
Write a one page decision report to troubleshoot why a sales team’s numbers have dropped 30% last quarter.

Here are the last 20 pages of our sales records:
{sales_records}

Follow these steps:
1. Compare current vs previous market metrics
2. Identify relevant industry changes
3. Analyze individual team member performance
4. Consider recent organizational changes
5. Review customer feedback
```

Now, let me give you a little bit of backstory on this. Very often, whenever we write out a prompt, we're going to interpolate some amount of content into it, and we've been doing that already. Inside of our example, we have been interpolating some height, weight, goal, and restrictions.

<!-- visual at 00:15 skipped: live editor, a few seconds of the notebook's run_prompt cell with the interpolated height, weight, goal and restrictions; the cell is transcribed at 03:26 below -->

Now, each of these values are rather small, but it's entirely possible that we might eventually write a prompt where we need to put in a lot of content into a prompt. For example, examine the prompt on the right-hand side. We might decide to paste in 20 pages of sales records and try to get CLAUDE to analyze them in some way. Whenever we dump a lot of content into a prompt, it can be a little bit challenging for CLAUDE to figure out exactly what text really means what, or how text is actually grouped together.

One way that we can make the structure of our prompt a little bit more obvious is by wrapping different pieces of content in XML tags. So, for example, I might provide a little bit more structure to this prompt on the right by wrapping the sales records right here with an XML tag of sales records. Like so.

<!-- diagram from video at 01:08 -->
*(on screen at 01:08: the same slide; the narrator types an opening and a closing tag around the interpolated records, the other lines of the prompt box are unchanged)*

```text
Here are the last 20 pages of our sales records:
<sales_records>
{sales_records}
</sales_records>
```

Now, there is no official XML tag called specifically sales records.

This is a name of a tag that I just made up that will probably give CLAUDE a little bit of insight into the nature of the content that exists inside these tags. I could have just as well called this records. Or perhaps even data. But of course, being a little bit more specific here is definitely better.

So, providing a tag of something like sales records would probably get us the best output. Now, I want to make sure it's really clear why XML tags like this are necessary. So, let me show you a little exaggerated example. In the prompt on the left-hand side, I have a leading line of debug my code below using the provided documentation.

<!-- diagram from video at 01:41 -->
*(on screen at 01:41: slide "Providing Structure" with a prompt box labeled "Not Great" on the left, an arrow pointing to a prompt box labeled "Better!" on the right; first the "Not Great" box, then the "Better!" box)*

```text
Debug my code below using the provided documentation.

from datavortex import Pipeline, DataSource

def process_data(input_file, output_file):
    pipeline = Pipeline()
    source = DataSource.from_csv(input_file)

# Creating a data source from data vortex
csv_source = DataSource.from_csv("data.csv")
```

```text
Debug my code below using the provided documentation.

<my_code>
from datavortex import Pipeline, DataSource

def process_data(input_file, output_file):
    pipeline = Pipeline()
    source = DataSource.from_csv(input_file)
</my_code>

<docs>
# Creating a data source from data vortex
csv_source = DataSource.from_csv("data.csv")
</docs>
```

So, this kind of implies two things. It implies that underneath this header statement right here, I have some amount of code that was written by me that is buggy and some amount of documentation as well. And if you just look at the code that's listed out here, it's absolutely not very clear what content is the code and what content is the actual documentation. One way that we could clarify this to CLAUDE would be to wrap each chunk of code with appropriate XML tags.

For example, on the right-hand side, I might wrap my code with some XML tags that simply say my code, being very direct and obvious. And then the code that represents some amount of documentation in a docs tag, again, being very clear and obvious. Now, it is much easier for CLAUDE to understand what code it is trying to debug and which code provides some source of documentation. Let's take this idea of providing structure via XML tags and try to use it to improve our prompt that we are working on back inside of our notebook.

Now, unfortunately, in this particular scenario, we don't really have a big blob of content that we really need to delineate in any way. All of our interpolated content, like the height, weight goal, and restrictions are sufficiently short that CLAUDE is probably not going to be confused by them in any way. Regardless, we can still use some XML tags to make it really clear that this is some kind of external input or maybe some information about the athlete that should be considered when generating the meal plan. So we might decide to wrap this entire block right here with some XML tags that just make it really clear that this is information about the athlete.

So I might put in tags like athlete information and then a closing tag on the other side.

<!-- diagram from video at 03:26 -->
*(on screen at 03:26: VS Code notebook `002_prompting_completed.ipynb`, the `run_prompt` cell after the two `athlete_information` tags are typed around the four interpolated lines)*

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
    """

    messages = []
    add_user_message(messages, prompt)
    return chat(messages)
```

Now, let's try to measure and see whether or not this has any kind of impact on the quality of output. So I'm going to rerun the cell. I'll go down to my eval cell and run this one.

And then you might recall that before adding in those XML tags, I had a score of 7.3. So let's see if we go up or down. And I end up going up quite a bit.

<!-- diagram from video at 03:56 -->
*(on screen at 03:56: the eval cell of the same notebook and its output after the run)*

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
Average score: 7.94
```

Now, you probably are not going to see an improvement quite this large.

As a reminder, I'm using a little bit more simple and basic model just so I get some exaggerated returns in these improvements to the prompt. So if you do not see quite a big A jump in quality, that is totally fine. you know.

### Lesson notes

When you're building prompts that include a lot of content, Claude can sometimes struggle to understand which pieces of text belong together or what different sections are supposed to represent. XML tags provide a simple way to add structure and clarity to your prompts, especially when you're interpolating large amounts of data.

### Why Structure Matters

Consider a prompt where you need to analyze 20 pages of sales records. Without clear boundaries, Claude might have trouble distinguishing between your instructions and the actual data you want analyzed.

![A prompt with no XML tags: it asks for a decision report, interpolates sales_records, then lists five numbered steps.](images/31cfcf31ba1b.png)

The example above shows how unclear boundaries can make it difficult for Claude to parse your intent. By wrapping the sales records in XML tags, you create clear separation between different parts of your prompt.

### Using XML Tags for Clarity

XML tags act as delimiters that help Claude understand the structure of your prompt. You can create custom tag names that describe the content they contain:

```
<sales_records>
{sales_records}
</sales_records>
```



The tag names don't need to follow any official XML specification - you're free to create descriptive names like `sales_records`, `data`, or `records`. More specific names generally work better than generic ones.

### A Practical Example

Here's a clear example of why XML tags make a difference. In the "Not Great" version, it's unclear what content represents the buggy code versus the documentation:

![The same debugging prompt twice: "Not Great" with code and docs run together, and "Better" with my_code and docs tags.](images/06552fb30df1.png)

The improved version uses XML tags to clearly separate the different types of content:

```
<my_code>
from datavortex import Pipeline, DataSource

def process_data(input_file, output_file):
    pipeline = Pipeline()
    source = DataSource.from_csv(input_file)
</my_code>

<docs>
# Creating a data source from data vortex
csv_source = DataSource.from_csv("data.csv")
</docs>
```



Now Claude can easily distinguish between the code that needs debugging and the documentation that should guide the debugging process.

### Applying Structure to Your Prompts

Even when your interpolated content isn't massive, XML tags can still improve clarity. For example, when generating meal plans, you can group athlete information together:

```
<athlete_information>
- Height: {prompt_inputs["height"]}
- Weight: {prompt_inputs["weight"]}
- Goal: {prompt_inputs["goal"]}
- Dietary restrictions: {prompt_inputs["restrictions"]}
</athlete_information>
```



This makes it crystal clear to Claude that this block contains external input about the athlete that should inform the meal plan generation.

### When to Use XML Tags

XML tags are most useful when:

- You're including large amounts of context or data
- Your prompt contains multiple distinct types of content
- You want to make the boundaries between different sections obvious
- You're interpolating content that might be confused with your instructions

While you might not see dramatic improvements with simple prompts, XML tags serve as delimiters that help Claude better understand your intent, leading to more consistent and accurate responses.
