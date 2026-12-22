# Running the eval

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/running-the-eval · 15 min

### Video: Running the eval

With our dataset generation complete, we now need to take every record in that dataset, which we're going to refer to as a test case. So we're going to take each test case and merge it with a prompt. We're then going to take the result and feed it into Claude.

<!-- diagram from video at 00:00 -->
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
        I1["Please answer the<br/>user's question:<br/>What's 2+2?"] --> C["Claude"]
        I2["Please answer the<br/>user's question:<br/>How do I make oatmeal?"] --> C
        I3["Please answer the<br/>user's question:<br/>How far away is the<br/>Moon?"] --> C
        C --> A1["2 + 2 = 4"]
        C --> A2["Add hot water to dry<br/>oatmeal."]
        C --> A3["The Moon is about<br/>384,400 KM away."]
    end
    S1 ~~~ S2 ~~~ S3
```

*(on screen: the steps are chevrons in this order; there are no arrows between them)*

And then once we have all these different outputs, we're going to feed them through our grader.

Remember, we have not discussed graders just yet. Don't worry, that's going to come up very quickly. And once again, just to save a little bit of time, I've written out a little bit of code here just to help guide this next phase of our workflow. I put together three separate functions with a very clear comment on what each one does.

<!-- diagram from video at 00:37 -->
*(on screen at 00:37: VS Code, notebook `001_Prompt_Evals.ipynb`: below the cell that wrote the dataset file, three cells with one function stub each)*

```python
def run_prompt(test_case):
    """Merges the prompt and test case input, then returns the result"""
    pass


def run_test_case(test_case):
    """Calls run_prompt, then grades the result"""
    pass


def run_eval(dataset):
    """Loads the dataset and calls run_test_case with each case"""
    pass
```

The first one that's easiest to understand is the run prompt function. This is going to be called with a test case. And those JSON objects that we generated just a moment ago, each of these is a test case.

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: editor tab `dataset.json`; the three "task" lines are cut off at the right edge of the window)*

```text
[
  {
    "task": "Create a Python function to validate an AWS access key ID format, ensuring it st
  },
  {
    "task": "Write a JSON schema to validate the structure of an AWS Lambda function configur
  },
  {
    "task": "Develop a regex pattern to extract the AWS region from an ARN (Amazon Resource N
  }
]
```

So you can imagine that each of these, one by one, are going to flow into the run prompt function.

So inside of here, our goal is to merge that task that we generated with our prompt, generate some text with Claude, and then return the result. So let's do that right away. I'm going to put in my V1 prompt right here, which is very simple.

Remember, we are starting off as simple as possible here. So it'll just say something like, please solve the following task. And I want this to be a F string. And I'm going to put in test case task.

Next up, we want to send this off to Claude. So I'll make a list of messages. I'll add in a user message. I'm then going to pass this off to Claude by calling chat.

And we're going to get back some resulting text, some result, or maybe we'll call it output this time around. And then for right now, I'll just return the output.

<!-- visual at 01:52 skipped: code illustration, same code as the page block "def run_prompt(test_case):" below -->

Now, remember, we don't have any kind of formatting included or any formatting instructions inside the prompt right now. So we're going to probably get back a lot more output than we ever asked for.

The real goal of our prompt is to make sure that we get just Python or JSON or that regular expression. And we don't have anything for that right now. So we'll almost definitely have to come back and make some improvements. But for right now, we at least have a start to run prompt.

The next thing we're going to work on is run test case. The goal of this function is to take in one of those individual cases, call the run prompt function we just put together, get some output from Claude, and then grade the result and return a dictionary describing everything that happened there.

Now, that sounds really complicated, but in reality, it's going to be surprisingly simple. So let me show you all we have to do here. We're going to put in output.

That's going to come from calling the function that we were just working on a moment ago. So this run prompt function. Put in our test case. And then we're going to do some grading right here.

That's going to be a to-do. For right now, I'll just say that we have a hard-coded score of 10. So we definitely have to come back and do a lot of heavy lifting right there. And then at the bottom, we're just going to return some information that summarizes everything about running this test case.

So I will return a dictionary with some output. It's going to be whatever we got back from Claude. I'll include the test case. And then our score.

<!-- visual at 03:37 skipped: code illustration, same code as the page block "def run_test_case(test_case):" below -->

And then one final step here, we have to implement run eval. So this function is going to load up our data set or receive it as an argument. Either one is fine. And then we're going to loop through that data set.

And for every test case, we will call run test case, and then just assemble all the results together. So for our implementation here, I'll say results. It's going to start off as an empty list.

And for every test case in data set, I'm going to get our result from calling run test case and passing the test case to it, and then add that into our list of results. And then down here, I'm just going to print up all of our results. Actually, you know what?

Let's actually just go ahead and return results.

<!-- visual at 04:22 skipped: code illustration, same code as the page block "def run_eval(dataset):" below -->

I think that's a little bit better. Okay, so there's the outline for our three major functions. Now, believe it or not, this is like a vast majority of what a eval pipeline is.

We just put together the vast majority with the obvious exception of grading. So as you can see, there's not a whole lot of code that goes into this. Let's now test this out. So down here in the next cell down, I'm going to open up our data set JSON file.

And parse it as JSON. And then call the run eval function. That's the one that we were just putting together right here with the entire data set. Finally, I'm going to assign the results of that to results.

I'm going to rerun all the cells above, just to make sure that I executed all of them. And then I'm going to run the cell. We'll see what happens. And just so you know, the first time you run this, it is going to take a pretty good amount of time, even if you are using Haiku.

It's going to end up taking me about 31 seconds to complete this with Haiku.

<!-- visual at 05:22 skipped: code illustration, same code as the page block "with open(…) as f: … results = run_eval(dataset)" below; the cell's timer reads 31.2s -->

I'm going to show you some techniques for speeding up our eval runtime. But for right now, we're just going to have it take a little bit longer. But don't worry, we will speed it up.

So now let's take a look at results and see what we have. Results is going to be a rather large JSON object. So I'm going to print it out really nicely with a print. JSON dumps with results and an indent of two.

<!-- diagram from video at 05:52 -->
*(on screen at 05:52: a new cell with the same code as the page block "print(json.dumps(results, indent=2))" below, and the start of its long output. The first "output" string goes on for many wrapped lines (a Python function with test cases); only its beginning is copied here)*

```text
[
  {
    "output": "Here's a Python function that validates an AWS IAM username based on the specified naming convention:\n\n```python\nimport re\n\ndef validate_aws_iam_username(username):\n
```

There we go. So now we get an array of objects. Every object represents the output from one of our individual test cases. I've got the output right here.

That's the output coming from Claude. And we can see there is a lot of stuff generated here. And if I scroll down a little bit, I'll see the definition of the test case that this was based upon. And then the score, which again, right now is just hard-coded at 10.

<!-- diagram from video at 06:07 -->
*(on screen at 06:07: the output scrolled down to the end of the first object: its "test_case" (selected with the mouse) and "score", then the start of the second object, whose "output" string also goes on for many lines)*

```text
    "test_case": {
      "task": "Create a Python function to validate an AWS IAM username follows the naming convention (start with a letter, can include letters, numbers, plus these specific characters: =,.@-)",
      "type": "Python"
    },
    "score": 10
  },
  {
    "output": "Here's a comprehensive JSON configuration object for an AWS S3 bucket:\n\n```json\n{\n  \"bucketName\": \"my-company-data-bucket\",\n
```

And then that's just going to repeat over and over again. All right. So at this point in time, we have successfully gone through this step right here. We merged together our data set with our test prompt, and we got some output from Claude.

And we kind of collated all this stuff together.

<!-- visual at 06:20 skipped: slide illustration shown again for a few seconds, the same "Feed Through Claude" diagram as at 00:00 -->

So now the last thing we really have to do here is take the input and the result that we got out of Claude and feed it into one of these different graders.

<!-- diagram from video at 06:27 -->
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

So this finally is the time where we're going to start to learn about graders.

### Lesson notes

Now that we have our evaluation dataset ready, it's time to build the core evaluation pipeline. This involves taking each test case, merging it with our prompt, feeding it to Claude, and then grading the results.

![A prompt with a question placeholder, three test questions such as "What's 2+2?", and Claude's replies such as "2 + 2 = 4".](images/64d40e95dac4.png)

The evaluation process follows a clear workflow: we take our dataset of test cases, combine each one with our prompt template, send it to Claude for processing, and then evaluate the output using a grader system.

### Building the Core Functions

The evaluation pipeline consists of three main functions, each with a specific responsibility. Let's start with the simplest one - the function that handles individual prompts.

### The run_prompt Function

This function takes a test case and merges it with our prompt template:

```python
def run_prompt(test_case):
    """Merges the prompt and test case input, then returns the result"""
    prompt = f"""
Please solve the following task:

{test_case["task"]}
"""
    
    messages = []
    add_user_message(messages, prompt)
    output = chat(messages)
    return output
```

Right now, we're keeping the prompt extremely simple. We're not including any formatting instructions, so Claude will likely return more verbose output than we need. We'll refine this later as we iterate on our prompt design.

### The run_test_case Function

This function orchestrates running a single test case and grading the result:

```python
def run_test_case(test_case):
    """Calls run_prompt, then grades the result"""
    output = run_prompt(test_case)
    
    # TODO - Grading
    score = 10
    
    return {
        "output": output,
        "test_case": test_case,
        "score": score
    }
```

For now, we're using a hardcoded score of 10. The grading logic is where we'll spend significant time in upcoming sections, but this placeholder lets us test the overall pipeline.

### The run_eval Function

This function coordinates the entire evaluation process:

```python
def run_eval(dataset):
    """Loads the dataset and calls run_test_case with each case"""
    results = []
    
    for test_case in dataset:
        result = run_test_case(test_case)
        results.append(result)
    
    return results
```

This function processes every test case in our dataset and collects all the results into a single list.

### Running the Evaluation

To execute our evaluation pipeline, we load our dataset and run it through our functions:

```python
with open("dataset.json", "r") as f:
    dataset = json.load(f)

results = run_eval(dataset)
```

The first time you run this, expect it to take some time - even with Claude Haiku, it can take around 30 seconds to process a full dataset. We'll cover optimization techniques later.

### Examining the Results

The evaluation returns a structured JSON array where each object represents one test case result:

```python
print(json.dumps(results, indent=2))
```

![A prompt with a question placeholder, three test questions such as "What's 2+2?", and Claude's replies such as "2 + 2 = 4".](images/732c8965fcee.png)

Each result contains three key pieces of information:

- **output** : The complete response from Claude
- **test_case** : The original test case that was processed
- **score** : The evaluation score (currently hardcoded)

As you can see in the output, Claude generates quite verbose responses since we haven't provided specific formatting instructions yet. This is exactly the kind of issue we'll address as we refine our prompts.

![Grader stage of the eval pipeline highlighted: the three question and answer pairs go into a grader, scored 10, 4 and 9.](images/540a756ccda5.png)

### What We've Accomplished

At this point, we've successfully built the core evaluation pipeline. We can take our dataset, process it through Claude, and collect structured results. The major missing piece is the grading system - that hardcoded score of 10 needs to be replaced with actual evaluation logic.

This pipeline represents the foundation of most AI evaluation systems. While it may seem simple, you've just built the majority of what an eval pipeline actually does. The complexity comes in the details - better prompts, sophisticated grading, and performance optimizations.

Next, we'll dive into the critical topic of graders, which will transform our hardcoded scores into meaningful evaluations of Claude's performance.
