# Code based grading

> Source: https://academy.claude.com/courses/building-with-the-claude-api/code-based-grading · 15 min

### Video: Code based grading

Next up, we need to implement our code grader.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart TB
    F["Format<br/>Should return only Python, JSON, or Regex without explanation"] --- CG["Code Grader"]
    V["Valid Syntax<br/>Produced Python, JSON, and Regex should have valid syntax"] --- CG
    T["Task Following<br/>Response should directly and clearly address the user’s task<br/>Generated code should be accurate"] --- MG["Model Grader"]
```

So our code grader is going to take in some output from the model and make sure that we get back just plain Python, JSON, or regular expression without any kind of explanation. In addition, we should also make sure that we have valid syntax for whatever type of code we actually got. You might be kind of curious, how are we going to validate the syntax of, say, Python at all?

Well, we use a little trick for this. We're going to define three helper functions.

<!-- visual at 00:24 skipped: code illustration, three dark code panels with `validate_json`, `validate_python` and `validate_regex`: same code as the three functions in the page block under "Syntax Validation Functions" below (the panels have no import lines) -->

One will be called validate.json, another validate.python, and another validate.regex.

<!-- diagram from video at 00:25 -->
*(on screen at 00:25: the caption under each of the three code panels of this slide)*

| `validate_json(text)` | `validate_python(text)` | `validate_regex(text)` |
| --- | --- | --- |
| **Parse output as JSON** | **Parse output to a Python Abstract Syntax Tree** | **Compile output as a Regex** |
| Get an error? Output must be invalid! | Get an error? Output must be invalid! | Get an error? Output must be invalid! |

Then inside of each of those, we're going to take whatever output we got from the model and try to either parse it as JSON.

We'll try to parse it as a Python abstract syntax tree, or AST, or we'll try to compile it as a regular expression. And then for each of these, if we successfully parse or load or whatever else, we'll return a full score of 10. Otherwise, if we get an error during this parsing operation, we'll assume that we completely failed the syntax check and return a zero. There is one other thing to be aware of here.

In order to know which of these different validators or these kind of grading functions to run, we need our test case data set to include the expected format that we're going to get back for each output. So, in other words, back here inside of our data set, on our first task, for me at least, I was expecting to get back a Python function, and then JSON, and then a regex.

<!-- diagram from video at 01:13 -->
*(on screen at 01:13: editor, file `dataset.json` with the three test cases generated earlier; each task line runs past the right edge of the window and is cut where the `…` is)*

```text
[
  {
    "task": "Create a Python function to validate an AWS IAM username follows the naming conv…
  },
  {
    "task": "Design a JSON configuration object that describes the basic settings for an AWS …
  },
  {
    "task": "Write a regex pattern to extract the AWS account ID from an ARN (Amazon Resource…
  }
]
```

So, we need to update our data set to include something like a format key that will say, hey, this output should probably be Python, this one should be JSON, and this one a regex.

<!-- diagram from video at 01:28 -->
*(on screen at 01:28: editor, `dataset.json`: to show the idea he types a second line `"format": "python"` under the first task (the missing comma is underlined in red), then removes it again and leaves the file unchanged)*

Now, of course, I could just edit this file manually, but instead, we will update our prompt that is generating our data set so that we can eventually generate really large data sets for testing purposes.

Now, in total, to do all this stuff, a couple of different steps we have to go through. So, just to help you understand the code side of it and keep everything in line, I came up with this quick checklist of items that we're going to go through.

<!-- diagram from video at 01:46 -->
*(on screen: the boxes are stacked with one arrow running down beside them, first to last; there are no arrows between the boxes)*

```mermaid
flowchart TB
    A["Add functions to validate JSON/Python/Regex"] ~~~ B["Make sure our dataset test cases indicate the type of generated content (JSON, Python, or Regex)"]
    B ~~~ C["Update our draft prompt to make it clear we only want the relevant JSON/Python/Regex"]
    C ~~~ D["Merge the scores from the model grader and the code grader"]
```

So, our first item, add in functions to validate JSON, Python, and regular expressions. For this, I'm going to flip back over to my notebook.

I'm going to find the run test case cell. I'm going to add a new cell right above it. And then inside there, I'm going to add those three functions that you just saw inside that diagram. Once again, to save a little bit of time, I'm going to paste them in here.

You can always copy the completed code out of the finished version of this notebook. So, at the top of the cell, I'm importing these two helper modules.

<!-- diagram from video at 02:20 -->
*(on screen at 02:20: editor, notebook `001_Prompt_Evals.ipynb`, new cell above `run_test_case`: the pasted cell starts with two imports, followed by the three validator functions exactly as on the slide. While he pastes, a caption overlay reads "You can copy these functions from the notebook attached to this lecture")*

```python
import re
import ast
```

I've then got the three different validator functions that we just saw. And then at the bottom, I have kind of a general purpose function to figure out which of these different validators to use.

So, I've got grade syntax right here.

<!-- diagram from video at 02:31 -->
*(on screen at 02:31: editor, the bottom of the same cell; the function takes `response` as its first parameter and uses `elif`/`else`, unlike the shorter page block under "Combining Scores" below)*

```python
def grade_syntax(response, test_case):
    format = test_case["format"]
    if format == "json":
        return validate_json(response)
    elif format == "python":
        return validate_python(response)
    else:
        return validate_regex(response)
```

That's going to take a look at the test case. It's going to look at the format in particular. So, we need to make sure our test cases have that format property that I just mentioned a moment ago.

And then depending upon that, we're going to call the appropriate format function. Okay. That is step one.

<!-- visual at 02:56 skipped: transition back to the checklist slide from 01:46, unchanged -->

Now, step two, we need to update our data set to make sure we include that format key.

So, for that, we'll scroll up a little bit. And find our data set. Here it is right here. So, generate data set.

And I'm going to add on to the example output. On task, I'm going to add a comma at the very end. And I'll add in a format key. And inside of here, we'll say simply JSON or Python or regex.

<!-- diagram from video at 03:22 -->
*(on screen at 03:22: editor, the prompt inside `generate_dataset()`: in the example output he adds a comma after the task line and a new `format` line; the rest of the prompt is unchanged)*

```text
        "task": "Description of task",
        "format": "json" or "python" or "regex"
```

That's really all we have to do. So, now if I rerun that cell. And rerun the cell underneath it. That actually generates the data set.

There we go. Now, I'll go back over to my data set file. And I'll see, yes. I did, in fact, get the format inside there.

<!-- diagram from video at 03:41 -->
*(on screen at 03:41: editor, `dataset.json` after the dataset was generated again: every test case now has a `format`; the task lines are cut at the right edge of the window where the `…` is)*

```text
[
  {
    "task": "Create a JSON configuration for an AWS S3 bucket policy that allows read-only ac…
    "format": "json"
  },
  {
    "task": "Write a Python function to validate an AWS EC2 instance tag name follows a speci…
    "format": "python"
  },
  {
    "task": "Design a regular expression to extract the AWS account ID from an ARN (Amazon Re…
    "format": "regex"
  }
]
```

And it looks like it matches up with the task perfectly. So, the first task is create a JSON configuration. Got JSON. Write Python.

Got Python. And then write a regular expression. And I got regex. Okay.

On to step number three.

<!-- visual at 03:56 skipped: transition back to the checklist slide from 01:46, unchanged -->

Now, this, we're going to update our draft prompt template. Just to make sure that it's really clear that we only want JSON, Python, or regular expression. Because right now, our draft prompt just kind of says, yeah, try to solve the task.

So, inevitably, we're going to get back some non-JSON or non-Python content. And we'll always be failing the actual validation check. So, we're just going to give our prompt a little help here. Give it some work that we know that it needs.

So, for step three, we'll go back down to our run prompt, which is where our draft prompt is. And I'm going to update the prompt just a little bit. I'm going to add in some notes. And I'll ask it to respond only with Python, JSON, or a plain regex.

And do not add any comments or commentary or explanation. Next up, I'm going to make sure that we get back just that raw content that we really care about. And once again, to do so, we'll use a pre-filled assistant message along with a stop sequence. So, I'll add in an assistant message right here.

And my assistant message, in this case, I'm going to put in three backticks. And then usually, as we saw previously, we might put in something like JSON or Bash or Python right here. But in this particular case, we don't really know ahead of time the exact format that we expect to get back. We don't know if we're going to get back Python or JSON or regex.

So, one little cheat code here, one little workaround, we could just put in code. And that kind of pre-fills the assistant message and tells Claude, hey, you're going to put some code inside of here. Without us having to specifically say this is going to be Python or JSON or regex. I'm then going to add on the closing stop sequence with backticks like so.

<!-- diagram from video at 05:50 -->
*(on screen at 05:50: editor, the finished `run_prompt` cell: two note lines added to the prompt, a pre-filled assistant message and a stop sequence)*

```python
def run_prompt(test_case):
    """Merges the prompt and test case input, then returns the result"""
    prompt = f"""
Please solve the following task:

{test_case["task"]}

* Respond only with Python, JSON, or a plain Regex
* Do not add any comments or commentary or explanation
"""

    messages = []
    add_user_message(messages, prompt)
    add_assistant_message(messages, "```code")
    output = chat(messages, stop_sequences=["```"])
    return output
```

Lastly, we need to actually merge the scores from our model grader and the code grader together.

<!-- visual at 05:56 skipped: transition back to the checklist slide from 01:46, unchanged -->

So, for that, back over here, I'm going to scroll down once again. And we will find our run test case function. So, this is where we are running our model grader.

Right underneath it, I'm going to put together the syntax grader or code grader, whichever you want to call it. So, I'll say my syntax score is grade syntax. We need to pass in the output and our test case. And then, finally, we're going to merge the syntax score together with the model score.

I'm going to first rename score right here to model score, just to be clear. And I'm going to take the average of these two scores. So, I'll say score is going to be model score plus syntax score divided by 2.

<!-- diagram from video at 06:41 -->
*(on screen at 06:41: editor, the finished `run_test_case` cell)*

```python
def run_test_case(test_case):
    """Calls run_prompt, then grades the result"""
    output = run_prompt(test_case)

    model_grade = grade_by_model(test_case, output)
    model_score = model_grade["score"]
    reasoning = model_grade["reasoning"]

    syntax_score = grade_syntax(output, test_case)

    score = (model_score + syntax_score) / 2

    return {
        "output": output,
        "test_case": test_case,
        "score": score,
        "reasoning": reasoning,
    }
```

And that should be it.

So, that's all it took to add in a little bit of code grading. So, last thing to do is test this all out. To do so, we'll go down just a little bit here. So, right underneath the run eval function is where we actually call run eval and calculate our overall average score.

So, I'm going to rerun this. And remember, it usually takes a decent number of seconds to complete. And after a short pause, I get a final score of 8.166.

<!-- diagram from video at 07:06 -->
*(on screen at 07:06: output under the cell that calls `results = run_eval(dataset)`, after 16.0s (before the rerun it showed 7.333333333333333))*

```text
Average score: 8.166666666666666
```

So, now the question is, is this good or not?

Well, the real answer to that is that we just don't know. The only way we're going to know is if we now try to change our prompt in some way and hopefully get a better score.

### Lesson notes

The notebooks for this course aren't available here.

When evaluating AI models that generate code, you need more than just checking if the response makes sense. You also need to verify that the generated code actually has valid syntax and follows the correct format. This is where code-based grading comes in.

### How Code Grading Works

Code grading validates two key aspects of AI-generated responses:

![Format and Valid Syntax grouped under the code grader and Task Following under the model grader, described below.](images/3c6bf7193334.png)

- **Format** - The response should return only the requested code type (Python, JSON, or Regex) without explanations
- **Valid Syntax** - The generated code should actually parse correctly as the intended language
- **Task Following** - The response should directly address what was asked and be accurate

The first two criteria are handled by the code grader, while task following is evaluated by the model grader. Together, they provide a comprehensive evaluation.

### Syntax Validation Functions

To check if generated code has valid syntax, you can create three helper functions that attempt to parse the output:

![The three validators below parse output as JSON, parse it to a Python abstract syntax tree, or compile it as a regex.](images/e7c24c3b0c71.png)

```python
import ast
import json
import re

def validate_json(text):
    try:
        json.loads(text.strip())
        return 10
    except json.JSONDecodeError:
        return 0

def validate_python(text):
    try:
        ast.parse(text.strip())
        return 10
    except SyntaxError:
        return 0

def validate_regex(text):
    try:
        re.compile(text.strip())
        return 10
    except re.error:
        return 0
```

Each function tries to parse the text as its respective format. If parsing succeeds, it returns a perfect score of 10. If it fails with an error, the syntax is invalid and returns 0.

### Dataset Format Requirements

For the code grader to know which validator to use, your test cases need to specify the expected output format:

```json
{
    "task": "Create a Python function to validate an AWS IAM username",
    "format": "python"
}
```

You can update your dataset generation prompt to automatically include this format field by adding it to the example output structure.

### Improving Prompt Clarity

To get better results from your AI model, make your prompt instructions more specific about the expected output format:

```
* Respond only with Python, JSON, or a plain Regex
* Do not add any comments or commentary or explanation
```

You can also use a pre-filled assistant message with code blocks to encourage the model to return just the raw code:

```python
add_assistant_message(messages, "```code")
output = chat(messages, stop_sequences=["```"])
```

This tells Claude to start generating code content without having to specify whether it's Python, JSON, or Regex ahead of time.

### Combining Scores

First, pick the validator that matches each test case:

```python
def grade_syntax(output, test_case):
    if test_case["format"] == "json":
        return validate_json(output)
    if test_case["format"] == "python":
        return validate_python(output)
    return validate_regex(output)
```

The final step is merging the model grader score with the code grader score. A simple approach is to take the average inside `run_test_case`:

```python
model_grade = grade_by_model(test_case, output)
model_score = model_grade["score"]
syntax_score = grade_syntax(output, test_case)

score = (model_score + syntax_score) / 2
```

This gives equal weight to both content quality and technical correctness. You might adjust these weights based on what matters more for your specific use case.

### Testing Your Implementation

Once you've implemented code grading, run your evaluation to get a baseline score. The score itself isn't inherently good or bad - what matters is whether you can improve it by refining your prompts. This gives you a quantitative way to measure prompt engineering progress rather than relying on subjective assessment.
