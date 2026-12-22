# Generating test datasets

> Source: https://academy.claude.com/courses/building-with-the-claude-api/generating-test-datasets · 20 min

### Video: Generating test datasets

We're going to be writing out a prompt and then writing out some code to evaluate how well it performs.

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
        R0["Responses"]
        R1["2 + 2 = 4"]
        R2["Add hot water to dry oatmeal."]
        R3["The Moon is about 384,400 KM away."]
    end
    subgraph S4["Feed Through a Grader"]
        G["Grader"] --> AV["7.66<br/>Averaged<br/>scores"]
    end
    subgraph S5["Change Prompt and Repeat"]
        P2["prompt = f#quot;#quot;#quot;<br/>Please answer the user's<br/>question:<br/>{question}<br/>Answer the question with<br/>ample detail<br/>#quot;#quot;#quot;"]
    end
    S1 ~~~ S2 ~~~ S3 ~~~ S4 ~~~ S5
```

*(on screen: the steps are chevrons in this order; there are no arrows between them)*

So let's first focus on making a prompt. The goal of our prompt is to help users in writing out some code specific for AWS use cases.

<!-- diagram from video at 00:11 -->
*(on screen at 00:11: slide "Goal" with the bullets below; on the right a code panel titled "Prompt v1" with the same code as the page block "prompt = f… Please provide a solution to the following task: {task}" below)*

- Write a prompt that will assist users in writing Python code, JSON config, or Regular Expressions focused on AWS-specific use cases
- Input
  - User will request code for a specific task
- Output
  - Python, JSON, or a regular expression without any explanation

So we're going to allow user to enter in some kind of task that they need help with. And then we're going to respond with one of three types of output. We're either going to output Python, JSON configuration, or a raw, just plain, regular expression. Those are our three possible outputs.

So we need to make sure that whenever a user asks for us to complete some kind of task, we give them some output in one of these three particular outputs without any other kind of explanation or header or footer or anything like that. So that's the overall goal. Now, the first step of our goal is, of course, to write out a draft prompt.

Now, I've kind of already done that for us on the right-hand side here. I've got V1 of our prompt, where it just says, please provide a solution to the following task. Then we'll put the user's task in there. Step two is to assemble a data set.

Remember that a data set is going to contain some number of inputs that we're going to feed into our prompt. And then we're going to run our prompt for every combination of prompt and input. For our particular case, we're going to have an array of JSON objects, where every object has a task property.

<!-- diagram from video at 01:21 -->
*(on screen at 01:21: slide with a code panel titled "Sample Dataset" on the left and the heading "Eval Dataset" with bullets on the right (the second bullet has one sub-bullet); panel text first, then the bullets)*

```text
[
 {
   "task": "Create a Python function to extract
            the AWS account ID from an ARN"
 },
 {
   "task": "Write a JSON policy document that
            allows read-only access to a specific
            S3 bucket"
 }
 …many more…
]
```

- Each object contains a “task” that we will merge into the prompt
- Can assemble by hand or with Claude
  - If using Claude, consider Haiku!

These tasks are going to describe something that we want to be done by Claude.

So we're going to take each of these tasks, put them into our prompt, and then feed the result into Claude. Remember that when we make a data set, we can either assemble it by hand, or we can generate it automatically with Claude. Now, as a side note, if you're using Claude for something like this, this would be a really good opportunity to use a faster model like Haiku. And that's what we're going to be doing here.

Let's go back over to Jupiter. We're going to open up our notebook and we're going to write out a little bit of code. That's going to generate a sample data set. Like the one you see on the left-hand side using Haiku.

Back over here, I've created a new notebook as a lot of the same code that we've been working on throughout the course. So I'm creating a client inside the top cell and also loading some environment variables. And then I create those same three helper functions that we've been developing.

<!-- diagram from video at 01:56 -->
*(on screen at 01:56: VS Code, notebook `001_prompt_evals.ipynb`: a collapsed first cell "# Load env variables and create client", then a cell that starts with the comment "# Helper functions" and holds the three helpers)*

```python
# Helper functions
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)


def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


def chat(messages, system=None, temperature=1.0, stop_sequences=[]):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences,
    }

    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message.content[0].text
```

Then a little bit lower, I've defined a function called generate data set.

And inside of here, I put together a rather large prompt to get us started.

<!-- diagram from video at 02:11 -->
*(on screen at 02:11: the next cell: the code of the page block "import json … def generate_dataset(): prompt = …" below. The long lines of the prompt run past the right edge of the window, and on screen its first sentence starts "Generate a evaluation dataset")*

Now I've taken this notebook and attached it to this lecture. So I would encourage you to download this notebook and copy the prompt right here, or just use this notebook directly to save yourself a whole bunch of typing. This prompt is going to ask Claude to go ahead and generate some different test cases for us.

Our test cases are going to be represented by an array of JSON objects, and each object is going to have a task property that describes the task to be done. For right now, I'm just asking Claude to generate three such objects. This is enough to definitely get us started and make sure that we can actually create a data set. So now let's add in some code to this generate data set function that we are in.

That will actually take this prompt, send it off to Claude, get back a list of tasks, and then parse them as JSON. To parse the JSON, we're going to make sure that we use that same pre-filling and stop sequence method we spoke about a little bit ago. So let's get to it. Down here, inside of the function, so I'm going to make sure that I do indent in, I will declare a list of messages.

I will add a user message of that prompt. I'll then add in an assistant message, and I'm going to put in backtick, backtick, backtick, JSON. I'll then call chat with our list of messages and some stop sequences. In this case, our only stop sequence is going to be backtick, backtick, backtick.

And then finally, I will return JSON.loads, text.

<!-- visual at 03:50 skipped: code illustration, same code as the page block "messages = [] … return json.loads(text)" below -->

Okay, so I'm going to run the cell to make sure that function gets defined, and we'll test it out down here really quickly. And then let's print up that data set, just to make sure that we are getting back some realistic looking data. Okay, there we go.

<!-- diagram from video at 03:56 -->
*(on screen at 03:56: a new cell below the function and its output (the output wraps in the notebook))*

```python
dataset = generate_dataset()

dataset
```

```text
[{'task': 'Create a Python function to extract the AWS region from an ARN (Amazon Resource Name)'},
 {'task': 'Write a JSON configuration for an AWS Lambda function that defines basic environment variables and memory settings'},
 {'task': 'Develop a regular expression to validate an AWS S3 bucket name (lowercase, alphanumeric, between 3-63 characters)'}]
```

So there's our three different test cases. We are getting a case in which we are going to get a Python function, write some JSON configuration, and then write a regular expression. So let's say this is a good start. Next, I would like to take this data set and write it into a file so we can very easily load it up later on when we start to evaluate our prompt.

To do so, we will open up a file in my write mode. I'm going to call the file dataset.json, and then json.dump with an indent of two. So I'm going to run this again.

<!-- diagram from video at 04:32 -->
*(on screen at 04:32: the same cell rewritten to save the dataset to a file; it runs without printing output)*

```python
dataset = generate_dataset()

with open("dataset.json", "w") as f:
    json.dump(dataset, f, indent=2)
```

After that cell runs, inside the same directory as my notebook, I should find a dataset.json file, and inside there should be our list of tasks.

<!-- diagram from video at 04:39 -->
*(on screen at 04:39: editor tab `dataset.json`; the file explorer on the left lists `.env`, the notebook and `dataset.json`. The three "task" lines are cut off at the right edge of the window)*

```text
[
  {
    "task": "Create a Python function that extracts the AWS region from a given ARN
  },
  {
    "task": "Write a JSON configuration for an AWS Lambda function that sets up env
  },
  {
    "task": "Develop a regular expression to validate an AWS EC2 instance ID format
  }
]
```

Okay, this is a good start. We've got our eval dataset put together.

<!-- visual at 04:44 skipped: closing transition back to the slide "Sample Dataset" / "Eval Dataset", same content as at 01:21 -->

### Lesson notes

The notebooks for this course aren't available here.

Building a custom prompt evaluation workflow starts with creating a solid prompt and then generating test data to see how well it performs. Let's walk through setting up an evaluation system for a prompt that helps users write AWS-specific code.

### Setting Up the Goal

Our prompt needs to assist users in writing three specific types of output for AWS use cases:

- Python code
- JSON configuration files
- Regular expressions

The key requirement is that when a user requests help with a task, we return clean output in one of these formats without any extra explanations, headers, or footers.

![The goal, input and output for the AWS code prompt, and the prompt labeled Prompt v1, which is shown in the code below.](images/6d85c55bc852.png)

Here's our starting prompt (version 1):

```python
prompt = f"""
Please provide a solution to the following task:
{task}
"""
```

### Creating an Evaluation Dataset

An evaluation dataset contains inputs that we'll feed into our prompt. For each combination of prompt and input, we'll run the prompt and analyze the results.

Our dataset will be an array of JSON objects, where each object contains a "task" property describing what we want Claude to accomplish. We can either create this dataset by hand or generate it automatically using Claude.

![JSON array of task objects, such as "Create a Python function to extract the AWS account ID from an ARN", then many more.](images/3cd11bc1bff4.png)

Since we're generating test data, this is a perfect opportunity to use a faster model like Haiku instead of the full Claude model.

### Generating Test Data with Code

Let's create a function that automatically generates our test dataset. First, we'll need our helper functions for working with Claude:

```python
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages, system=None, temperature=1.0, stop_sequences=[]):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature
    }
    if system:
        params["system"] = system
    if stop_sequences:
        params["stop_sequences"] = stop_sequences
    
    response = client.messages.create(**params)
    return response.content[0].text
```

Now we'll create our dataset generation function:

````python
import json

def generate_dataset():
    prompt = """
Generate an evaluation dataset for a prompt evaluation. The dataset will be used to evaluate prompts that generate Python, JSON, or Regex specifically for AWS-related tasks. Generate an array of JSON objects, each representing task that requires Python, JSON, or a Regex to complete.

Example output:
```json
[
  {
    "task": "Description of task",
  },
  ...additional
]
```

* Focus on tasks that can be solved by writing a single Python function, a single JSON object, or a single regex
* Focus on tasks that do not require writing much code

Please generate 3 objects.
"""
````

To properly parse the JSON response, we'll use prefilling and stop sequences:

```python
    messages = []
    add_user_message(messages, prompt)
    add_assistant_message(messages, "```json")
    text = chat(messages, stop_sequences=["```"])
    return json.loads(text)
```

### Testing the Dataset Generation

Let's run our function and see what kind of test cases we get:

```python
dataset = generate_dataset()
print(dataset)
```

This should return three different test cases covering our target outputs - Python functions, JSON configurations, and regular expressions for AWS-specific tasks.

### Saving the Dataset

Once we have our dataset, we'll save it to a file so we can easily load it later during evaluation:

```python
with open('dataset.json', 'w') as f:
    json.dump(dataset, f, indent=2)
```

This creates a `dataset.json` file in the same directory as your notebook, containing your list of tasks ready for prompt evaluation.

With this foundation in place, you now have a systematic way to generate test data for evaluating how well your prompts perform across different types of AWS-related coding tasks.
