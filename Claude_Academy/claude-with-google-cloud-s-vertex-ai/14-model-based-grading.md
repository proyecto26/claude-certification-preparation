# Model based grading

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/model-based-grading · 10 min

### Video: Model based grading

The next thing we're going to implement inside of our prompt evaluation workflow is a grading system.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: editor, notebook `001_Prompt_Evals.ipynb`: the `run_test_case` cell as it was left in the previous video, with a hard-coded score)*

```python
def run_test_case(test_case):
    """Calls run_prompt, then grades the result"""
    output = run_prompt(test_case)

    # TODO - Grading
    score = 10

    return {"output": output, "test_case": test_case, "score": score}
```

Now as a reminder, a grader is going to take in some output coming from our model. And then our hope is that the grader is going to give us some kind of objective signal. It might be a number or a true or false value.

<!-- diagram from video at 00:15 -->
```mermaid
flowchart LR
    subgraph S1["Draft a Prompt"]
        P["prompt = f#quot;#quot;#quot;<br/>Please answer the user's question:<br/>{question}<br/>#quot;#quot;#quot;"]
    end
    subgraph S2["Create an Eval Dataset"]
        Q0["Question"]
        Q1["What's 2+2?"]
        Q2["How do I make oatmeal?"]
        Q3["How far away is the Moon?"]
    end
    subgraph S3["Feed Through Claude"]
        R0["Responses"]
        R1["2 + 2 = 4"]
        R2["Add hot water to dry oatmeal."]
        R3["The Moon is about 384,400 KM away."]
    end
    subgraph S4["Feed Through a Grader"]
        G1["Question:<br/>What's 2+2?<br/>Answer:<br/>2 + 2 = 4"] --> GR["Grader"]
        G2["Question:<br/>How do I make oatmeal?<br/>Answer:<br/>Add hot water to dry oatmeal."] --> GR
        G3["Question:<br/>How far away is the Moon?<br/>Answer:<br/>The Moon is about 384,400 KM away."] --> GR
        GR --> N1["10"]
        GR --> N2["4"]
        GR --> N3["9"]
    end
    S1 ~~~ S2 ~~~ S3 ~~~ S4
```

It can be really anything, but very commonly, very frequently, you're going to see a number output between 1 and 10. Where 10 means that we got a very high quality output, and 1 means we got a very low quality output. Again, that's not a requirement, we don't have to get numbers out of these graders, but it's a very common practice that you're going to see very often. There's three different kinds of graders that we're going to discuss in this video.

<!-- visual at 00:34 skipped: transition, the slide "Sample Dataset" / "Eval Dataset" from an earlier lesson flashes for a moment while the deck moves to the next slide -->

Code, model, and human.

<!-- diagram from video at 00:35 -->
*(on screen at 00:35: slide "Graders", three columns, each with an icon: "Code" (a `</>` sign), "Model" (the Claude spark) and "Human" (a person silhouette))*

| Code | Model | Human |
| --- | --- | --- |
| Programmatically evaluate the result | Ask a model to assign a score to the output, or compare two versions | Ask a human to assign a score to the output, or compare two versions |
| **Useful for:** | **Useful for:** | **Useful for:** |
| Checking output length | Response quality | General response quality |
| Verifying output does/doesn’t have certain words | Quality of instruction following | Comprehensiveness |
| Syntax validation | Completeness | Depth |
| Readability scores | Helpfulness | Conciseness |
|  | Safety | Relevance |

Let's first figure out what code-based graders are all about. With a code-based grader, we're going to take the output from our model and feed it into a snippet of code that you and I author. Inside this code, we can do just about any kind of programmatic check you can imagine.

So we might verify to make sure that the output from the model was not too long or too short. We might make sure that the output does have or doesn't have certain words. If we are returning JSON or code, we can do syntax validation programmatically. And we can even do more complex checks, like implement a readability score, where we make sure that the generated text is at an appropriate reading level for our particular use case.

The only requirement here is that when we run this code, we return some kind of actual signal we can use. And again, usually that's going to be a number between one and 10, but that is not a hard requirement. The next kind of grader that you're going to see very often is a model-based grader. This is where we take the output from our original model call.

So the one that we already made, and we feed it into an additional model. So this is another API request when we use a model grader, we get a tremendous amount of flexibility. We can ask a model to evaluate a response based upon its general quality, maybe how well it followed prompt instructions, maybe the completeness of the response, really just about anything you can imagine. Once again, the only real requirement here is that the model gives us back some kind of hard objective signal.

Usually as a number between one and 10, and then finally human-based grading with human-based grading, we're going to take all the outputs from our model and then put them in front of an actual person. This person is then going to be in charge of evaluating these responses in some particular way. As you can imagine, humans are very flexible, so we can ask them to evaluate responses in just about any fashion or for any metric you can possibly imagine. The one big downside to human-based grading is that it generally does take a lot of time, and it's certainly very tedious work.

Now, no matter what style of grading you are using, you need to decide up front what your evaluation criteria is going to be. So in other words, exactly what aspects of these responses are you going to be focusing on? For our particular use case, I've centered on three different evaluation criteria.

<!-- diagram from video at 02:52 -->
*(on screen at 02:52: slide "Evaluation Criteria", subtitle "How will we know if our prompt is producing good outputs?", three cards side by side)*

| Format | Valid Syntax | Task Following |
| --- | --- | --- |
| Should return only Python, JSON, or Regex without explanation | Produced Python, JSON, and Regex should have valid syntax | Response should directly and clearly address the user’s task |
|  |  | Generated code should be accurate |

I think first off, we should evaluate the responses to make sure that we're only getting back Python, JSON, or regular expression without any additional explanation being provided by Claude.

Secondly, whenever we get that Python, JSON, or REGX, we should make sure that it has some valid syntax. So there should be no typos in there or anything like that. And then finally, we should probably do some general task following and make sure that the model clearly addressed the user's task and answered it with some generally accurate code that doesn't contain any major errors or logic mistakes.

So for these three different evaluation criteria, I think we can evaluate the first two with a code grader. So we can evaluate the format and make sure we got actual Python, JSON, or REGX with code. And we can also validate the syntax of that code using, well, additional code.

<!-- diagram from video at 03:37 -->
```mermaid
flowchart TB
    F["Format<br/>Should return only Python, JSON, or Regex without explanation"] --- CG["Code Grader"]
    V["Valid Syntax<br/>Produced Python, JSON, and Regex should have valid syntax"] --- CG
    T["Task Following<br/>Response should directly and clearly address the user’s task<br/>Generated code should be accurate"] --- MG["Model Grader"]
```

And then finally, the general response and making sure that the user's question was clearly addressed.

That would be more appropriate to address through a model grader, given its flexibility. All right, let's start to implement first the model grader, because that's, believe it or not, going to be the easiest one to put together. I'm going to first begin by going back over to my notebook. I'm going to find that to do we had put together right here inside of our run test case function.

And then right above that cell, I'm going to add a new cell with a function that I'm going to call grade by model. And I'm going to assume that I'm going to pass in my test case dictionary. Remember, the test case dictionary is essentially these objects right here. Each of these data set values, these are our test cases.

I'm also going to pass in the output from our original model call. And then inside of here, we're going to essentially make a call off to a model and ask it to grade the output. So for this, we usually end up writing a fairly long prompt. And again, just to save us a little bit of time, I'm going to copy paste a prompt in.

So here we go. I'm going to paste this in. And yes, it is a little bit long, but this is kind of the bare minimum of what we want.

<!-- diagram from video at 04:52 -->
*(on screen at 04:52: editor, a new cell above `run_test_case`: the function header he typed and the pasted grading prompt; a caption overlay reads "You can copy the full prompt from the notebook attached to this lecture". This prompt is longer than the one in the page block under "Implementing a Model Grader" below)*

```python
def grade_by_model(test_case, output):
    eval_prompt = f"""
You are an expert AWS code reviewer. Your task is to evaluate the following AI-generated solution.

Original Task:
<task>
{test_case["task"]}
</task>

Solution to Evaluate:
<solution>
{output}
</solution>

Output Format
Provide your evaluation as a structured JSON object with the following fields, in this specific order:
- "strengths": An array of 1-3 key strengths
- "weaknesses": An array of 1-3 key areas for improvement
- "reasoning": A concise explanation of your overall assessment
- "score": A number between 1-10

Respond with JSON. Keep your response concise and direct.
Example response shape:
{{
    "strengths": string[],
    "weaknesses": string[],
    "reasoning": string,
    "score": number
}}
    """
```

So this prompt is going to set a role.

It's then going to ask very clearly for the model to evaluate a AI generated solution. We're then going to print out the task. We're then going to list out the solution that was generated by the model. And then we're going to provide some directions on exactly how to respond.

In this particular case, I'm asking the model to give me a list of strengths and weaknesses of the AI generated solution, all along with some reasoning behind that and an actual score. Now we could just ask for a score by itself, but if you do so, you're going to see very often you tend to get scores of just six. So if you don't ask for any additional strengths or weaknesses or reasoning, you're going to very often just get very middling scores because the model kind of assumes, well, could be better, could be worse.

We'll give it a six. By asking the model to provide some reasoning, strengths and weaknesses, you really make it hone in and decide upon a more concrete score. So now that we have that prompt in here, I'm going to call our additional grading model. So right underneath it, I'll again, make a messages list.

I'll add in a user message. And then because we are getting back some JSON here, we need to, once again, make sure we extract that cleanly by using a pre-filled assistant message and a stop sequence. So we'll add a assistant message with backticks.json. And then I'll get back some eval text and we'll call chat with messages and a stop sequence or stop sequences of once again, closing backticks.

Now this eval text should be a JSON object with this kind of structure right here. So I'm going to parse that and just return it. So I'll return a JSON.loads with eval text.

<!-- diagram from video at 06:52 -->
*(on screen at 06:52: editor, the lines he typed below the prompt, which finish `grade_by_model`)*

```python
    messages = []
    add_user_message(messages, eval_prompt)
    add_assistant_message(messages, "```json")
    eval_text = chat(messages, stop_sequences=["```"])
    return json.loads(eval_text)
```

Okay, so that is our model grader.

That's really all it takes to at least get started. So now we need to make sure we actually call this grader. To call the grader, I'll go down to our to-do right here. I'm going to replace score with model grade.

And that's going to be coming from our grade by model function. And remember, we have to pass in the test case along with the output from actually running the prompt. And then from this, we're going to get a score. From model grade.

And I'm also going to extract from that dictionary that gets returned the reasoning behind the score. Inside of this model grade dictionary that we are returning, there is also going to be the strengths and weaknesses list. You could definitely extract those as well as you want, but I'm just going to keep our example a little bit more concise. I'm going to take the score and reasoning and put them into this final output dictionary.

So I will add in some additional keys here. I have score. Oh, I already have score right there. My mistake.

So I don't need that. But I do need reasoning. And that will be reasoning.

<!-- diagram from video at 08:11 -->
*(on screen at 08:11: editor, the finished `run_test_case` cell: the same statements as the page block under "Integrating Graders into Your Workflow" below. On screen the function keeps its docstring `"""Calls run_prompt, then grades the result"""`, the comment still reads `# TODO - Grading` instead of `# Call the model grader`, and there is a trailing comma after `"reasoning": reasoning`)*

Okay.

So that looks good. I'm now going to make sure I run these cells. So I'm going to run that one. Update run test case.

And then I'm going to rerun my actual evaluation. That is going to take a while to complete. For me, it takes about 22 seconds this time around. And now if I print out those results, let's see what we get.

So I've now got the generated output here. And if I scroll down a little bit, I can take a look at the score that was generated by the model and some reasoning behind that score. So in this case, I got an 8.

<!-- diagram from video at 08:37 -->
*(on screen at 08:37: output of the cell `print(json.dumps(results, indent=2))` after the evaluation was run again (22.8s): each result now has a score and a reasoning next to its long `output` and `test_case` strings. The first result ends with these two keys, the reasoning is selected with the mouse)*

```json
    "score": 8,
    "reasoning": "The solution effectively validates AWS IAM usernames using a robust regex pattern. It checks critical requirements like starting with a letter, allowed character sets, and length constraints. The test cases demonstrate thorough validation across different scenarios."
```

That's not bad.

And that's why I got the 8. And if I keep going down, the next one got a 7. And then finally, I got a 6. So the last thing we would probably want to do here is take all these scores, add them together, get an average, and print that out.

So we get a final, very objective score to tell us how well our prompt is currently functioning. So to average all these scores out and print the results, I'm going to find the run eval function right here. And I will calculate the average score with a comprehension of result, score, for result, and results. And I'm going to wrap that with a mean function call.

And then I will import the mean function from the statistics package. Oh, one last step. Let's make sure we actually print out that average score. We'll do a print.

Average score like so.

<!-- diagram from video at 09:35 -->
*(on screen at 09:35: editor, the finished `run_eval` cell: the same code as the page block that starts with `from statistics import mean` below, plus the docstring `"""Loads the dataset and calls run_test_case with each case"""` as the first line of the function)*

All right. Now, I'm going to run this code just one more time to make sure everything is working as expected. And after it runs, I see that I do get, in fact, an average score of 7.33.

<!-- diagram from video at 09:45 -->
*(on screen at 09:45: output under the cell that loads `dataset.json` and calls `results = run_eval(dataset)`, after 24.1s)*

```text
Average score: 7.333333333333333
```

Now, once again, this gives us, finally, an actual objective metric. Yeah, it's being graded by a model that might be a little bit capricious sometimes. And maybe we could give it better guidance on how to grade things. But at least we have a score that we can start to focus on and try to increase.

### Lesson notes

When building prompt evaluation workflows, grading systems provide objective signals about output quality. A grader takes model output and returns some kind of measurable feedback - typically a number between 1 and 10, where 10 represents high quality and 1 represents poor quality.

### Types of Graders

![Code, model and human graders compared; model and human graders can also compare two versions of an output, described below.](images/4ddd6988ba49.png)

There are three main approaches to grading model outputs:

- **Code graders** - Programmatically evaluate outputs using custom code
- **Model graders** - Use another AI model to assess the quality
- **Human graders** - Have people manually review and score outputs

#### Code Graders

Code graders let you implement any programmatic check you can imagine. Common uses include:

- Checking output length
- Verifying output does or doesn't contain certain words
- Syntax validation for JSON, Python, or regex
- Readability scores to ensure appropriate reading levels

#### Model Graders

Model graders offer tremendous flexibility by using an additional API call to evaluate outputs. They're useful for assessing:

- Response quality
- Quality of instruction following
- Completeness
- Helpfulness
- Safety

#### Human Graders

Human graders provide the most flexibility but come with significant downsides. While humans can evaluate responses for any criteria imaginable, the process is time-consuming and tedious.

### Defining Evaluation Criteria

!["How will we know if our prompt is producing good outputs?" answered by the three criteria described below.](images/73dbc7e22915.png)

Before implementing any grader, you need clear evaluation criteria. For a code generation prompt, you might focus on:

- **Format** - Should return only Python, JSON, or Regex without explanation
- **Valid Syntax** - Produced code should have valid syntax
- **Task Following** - Response should directly address the user's task with accurate code

!["Format" and "Valid Syntax" are grouped under a code grader and "Task Following" under a model grader, as explained below.](images/f105fac52c91.png)

The first two criteria work well with code graders, while task following is better suited for model graders due to their flexibility.

### Implementing a Model Grader

Model graders are often the easiest to implement. Here's a basic structure:

```python
def grade_by_model(test_case, output):
    eval_prompt = f"""
    You are an expert code reviewer. Evaluate this AI-generated solution.

    Task: {test_case["task"]}
    Solution: {output}

    Provide your evaluation as a structured JSON object with:
    - "strengths": An array of 1-3 key strengths
    - "weaknesses": An array of 1-3 key areas for improvement
    - "reasoning": A concise explanation of your assessment
    - "score": A number between 1-10
    """

    messages = []
    add_user_message(messages, eval_prompt)
    add_assistant_message(messages, "```json")
    eval_text = chat(messages, stop_sequences=["```"])
    return json.loads(eval_text)
```

![The grading prompt asks for "strengths" and "weaknesses" arrays of 1 to 3, "reasoning", and a "score" from 1 to 10.](images/d155671c3ade.png)

The grading prompt should be comprehensive and include:

- Clear role definition for the grader
- The original task
- The AI-generated solution to evaluate
- Specific output format requirements

Ask for more than just a score. Request strengths, weaknesses, and reasoning alongside the numerical score. This prevents the model from defaulting to middling scores like 6 and forces more thoughtful evaluation.

### Integrating Graders into Your Workflow

Once you have a grader function, integrate it into your test case runner:

```python
def run_test_case(test_case):
    output = run_prompt(test_case)
    
    # Call the model grader
    model_grade = grade_by_model(test_case, output)
    score = model_grade["score"]
    reasoning = model_grade["reasoning"]
    
    return {
        "output": output, 
        "test_case": test_case, 
        "score": score,
        "reasoning": reasoning
    }
```

After running all test cases, calculate an average score to get an objective metric for your prompt's performance:

```python
from statistics import mean

def run_eval(dataset):
    results = []
    for test_case in dataset:
        result = run_test_case(test_case)
        results.append(result)
    
    average_score = mean([result["score"] for result in results])
    print(f"Average score: {average_score}")
    
    return results
```

This gives you a concrete number to focus on improving. While model graders can be somewhat capricious and might benefit from better guidance, they provide a starting point for objective evaluation that you can iterate on and improve.
