# Making a request

> Source: https://academy.claude.com/courses/building-with-the-claude-api/making-a-request · 15 min

This course uses Claude Haiku 4.5 and the `anthropic` package below version 1. Copy the install command and model from the code blocks on this page. Claude Sonnet 4 is retired, so requests to it fail. Installing `anthropic` without `<1` gets a newer version, which breaks the code in "Temperature" and many later lessons.

### Video: Making a request

We're going to learn how to make a simple and basic request off to the Anthropic API. I'm going to walk you through four setup steps.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart TB
    H["Getting Started"]
    S1["Install the Anthropic Python SDK and ‘python-dotenv’"]
    S2["Use ‘python-dotenv’ to store and load your API key<br/>Directions for creating API key in previous lecture"]
    S3["Create a client to make requests to the Anthropic API"]
    S4["Make a request and examine the response!"]
    S1 ~~~ S2 ~~~ S3 ~~~ S4
```

*(on screen: the steps are stacked boxes with one arrow running down beside them, first to last; there are no arrows between consecutive boxes)*

So step one, we're going to open up a Jupyter notebook and install the Anthropic Python SDK along with a package called python.env.

To get started, I'm going to open up a notebook on my own. I've already added in some comments to my notebook just to guide myself through this process. In step one up here, I'm going to add in a magic install command. So percent pip install Anthropic Python.env.

<!-- diagram from video at 00:34 -->
*(on screen at 00:34: notebook `001_requests.ipynb` in VS Code, four code cells that each start with a comment; the install command is typed into the first cell. Unlike the page block below, it has no version pin)*

```python
# Install dependencies
%pip install anthropic python-dotenv

# Load env variables

# Create an API client

# Make a request
```

If you're writing your notebook inside Visual Studio Code as I am, you might notice a red syntax error coming from the percent over here. If you see that syntax error, it is totally fine. You can ignore it. Once I've written out this command, I'm going to run it to install these packages.

<!-- diagram from video at 00:48 -->
*(on screen at 00:48: output of the install cell, a long list of lines like these; the narrator clears it a few seconds later)*

```text
Requirement already satisfied: anthropic in ./.venv/lib/python3.9/site-packages (0.50.0)
Requirement already satisfied: python-dotenv in ./.venv/lib/python3.9/site-packages (1.1.0)
Requirement already satisfied: anyio<5,>=3.5.0 in ./.venv/lib/python3.9/site-packages (from anthropic) (4.9.0)
Requirement already satisfied: distro<2,>=1.7.0 in ./.venv/lib/python3.9/site-packages (from anthropic) (1.9.0)
```

I'm then going to clear the output just so you can see what's going on my screen a little bit more easily. Next, we are going to use that python.env package to store and load our API key.

<!-- visual at 00:53 skipped: same illustration as the slide "Getting Started" at 00:00, shown again unchanged -->

As a reminder, I put in some directions on creating an API key in the previous lecture. So if you did not create an API key, I would encourage you to go back to the previous lecture and find those directions.

To store this key, inside of my editor, I'm going to create a file in the same directory as my notebook with a very special name. I'm going to name this file .env and then inside of here, I'm going to place the API key that I generated a moment ago. I will write out exactly anthropic_api_key and then an equal sign. And then inside of double quotes, I will put in that key.

<!-- diagram from video at 01:31 -->
*(on screen at 01:31: VS Code editor, file `.env`, one line; the real API key shown in the video is redacted here)*

```bash
ANTHROPIC_API_KEY="[redacted]"
```

As a quick side note, the whole reason that we are creating this file and putting our key inside of here is so that we can now ignore this file. When we are making use of version control so that we do not accidentally commit this file, say to Git, and then accidentally push it up to some public repository where anyone can see this file. So again, if you're making use of Git or a similar version control system, I would encourage you to make sure that you ignore this file anytime you are committing your work. Now back inside of my notebook, I can securely load up that environment variable.

<!-- diagram from video at 01:58 -->
*(on screen at 01:58: notebook `001_requests.ipynb`, second cell)*

```python
# Load env variables
from dotenv import load_dotenv

load_dotenv()
```

Then onto set number three, where we will create our API clients using the anthropic package. Inside the cell, I'm also going to declare a variable name model. This will be a string. It's going to contain the name of the model that we want to run inside of the anthropic API.

We are going to use Claude Sonnet 4.

<!-- diagram from video at 02:14 -->
*(on screen at 02:14: notebook `001_requests.ipynb`, third cell. The model string differs from the page block below)*

```python
# Create an API client
from anthropic import Anthropic

client = Anthropic()
model = "claude-sonnet-4-0"
```

Now onto the last step where we are going to actually make a request using that client that we just created. Before we write out any code, however, I want to show you a little bit of terminology, just some stuff that's going to make things a little bit easier down the line. So the first thing to understand here is that we are going to access Claude by using the create function inside the anthropic SDK.

<!-- diagram from video at 02:28 -->
```mermaid
flowchart LR
    H["The ‘create’ function<br/>Generates text by making a request to Claude"]
    N1["Name of the model to use<br/>for generating text"]
    N2["Caps the length of the<br/>response to 1000 tokens"]
    N3["Input to the model"]
    subgraph CODE["client.messages.create("]
        C1["model=model,"]
        C2["max_tokens=1000,"]
        C3["messages=[<br/># List of messages to send<br/>]<br/>)"]
    end
    N1 --- C1
    N2 --- C2
    N3 --- C3
```

This function requires three different keyword arguments, a model, max tokens, and messages. The model keyword argument is just going to be the name of the model we want to run. We already defined that variable ahead of time in our previous cell. The second required keyword argument is max underscore tokens.

This sets a maximum budget on the number of tokens that Claude can generate. For example, if we pass in a max tokens of 1000, if Claude tries to generate anything longer than that, then the generation will be automatically stopped. And we will receive back the first 1000 tokens that were generated. One thing to note here is that Claude doesn't try to target your number of max tokens.

In other words, Claude won't try to write a response of 1000 tokens. It'll just write whatever response it thinks is appropriate. And as such, you should really view max tokens as being like a safety mechanism to ensure that you're not generating too much text. Finally, messages.

And this is the part that I really want to focus on because messages are going to be a huge focus for us in the coming videos. To understand what messages are all about. I would like you to think back to the chat application we discussed a moment ago. So a user might type in some question to Claude and then expect to get an answer back.

The messages that we're talking about when we pass these things into this create function are meant to represent exchanges like this. There are two types of messages, a user message and assistant message.

<!-- diagram from video at 03:55 -->
```mermaid
flowchart LR
    AM["Assistant Message<br/>Content the model has<br/>produced"] --> AI
    subgraph CH[" "]
        Y["You<br/>What is quantum computing?"]
        AI["AI<br/>Quantum computing is a form of<br/>computing that uses quantum<br/>mechanical phenomena to<br/>perform operations on data in<br/>ways that can solve some<br/>problems much faster than<br/>classical computers."]
        SEND["Send"]
    end
    UM["User Message<br/>Content we want to<br/>feed into the model"] --> Y
```

User messages contain text that we want to feed into Claude. The content inside of a user message is text that either a user or you and I as developers have authored.

So in other words, a user message will contain text that has been written by some person. The second type of message is an assistant message. These messages contain text that have been produced by a model and sent back to us. Now, at this point, I think we have enough knowledge to at least make our first request.

So let's do that and then discuss messages a little bit more. Back inside of my notebook in the very last cell, I'm going to declare a variable of message. Now we'll come from client messages, create, and I'm going to pass in those different arguments that we just discussed. So I'll put in a model of model, a max tokens, and I'll use 1,000 here, which I think is definitely a safe limit, and then a list of input messages.

So inside of here, I'm going to put in one single user message and it will contain my question or my query that I want to send off to Claude. To create a user message, we'll create a dictionary that will have a role of user and then a content that will contain the actual string that we want to send into Claude. So in this case, I'm going to ask Claude to define quantum computing with something like, what is quantum computing? Answer in one sentence.

<!-- visual at 05:18 skipped: code illustration, same code as the page block "message = client.messages.create(" below; the notebook cell only has one more first line, the comment "# Make a request" -->

Then I'm going to run this. It will take a moment or two to run because we are actually accessing Claude here. And then in the next cell down, I'm going to try to print out the message variable. We'll see what we get.

<!-- diagram from video at 05:29 -->
*(on screen at 05:29: a new cell `message` and its output)*

```python
message
```

```text
Message(id='msg_01DMrPLrVkvabMuZNig3btyc', content=[TextBlock(citations=None, text='Quantum computing is a type of computation that leverages quantum mechanics principles like superposition and entanglement to process information using quantum bits (qubits), potentially solving certain complex problems exponentially faster than classical computers.', type='text')], model='claude-3-7-sonnet-20250219', role='assistant', stop_reason='end_turn', stop_sequence=None, type='message', usage=Usage(cache_creation_input_tokens=0, cache_read_input_tokens=0, input_tokens=16, output_tokens=47))
```

All right, so inside of here, we can see there's a lot of stuff coming out, but noticeably, we have a definition right around here of what quantum computing actually is. So inside of this message variable that we got back, our text is kind of deeply nested. We very often want to get just the text that Claude has generated, and very often we don't really care about any of these other properties that are contained inside this thing. So to access just the generated text, we would write out message dot content, zero dot text like so.

And if I run that cell again, now we'll see just the generated text and nothing else.

<!-- visual at 06:00 skipped: code illustration, same code as the page block "message.content[0].text" below; the cell output is the sentence quoted in the page text under that block -->

### Lesson notes

Making your first request to the Anthropic API is straightforward once you understand the basic setup and structure. This guide walks through the essential steps to get Claude responding to your prompts using Python.

### Setting Up Your Environment

Before making any API calls, you need to install the required packages and configure your API key securely.

First, install the necessary dependencies in your Jupyter notebook:

```bash
%pip install "anthropic<1" python-dotenv
```

Next, create a `.env` file in the same directory as your notebook to store your API key securely:

```bash
ANTHROPIC_API_KEY="your-api-key-here"
```

This approach keeps your API key out of your code and prevents accidentally committing it to version control. Always add `.env` to your `.gitignore` file.

Load the environment variables and create your API client:

```python
from dotenv import load_dotenv
load_dotenv()

from anthropic import Anthropic

client = Anthropic()
model = "claude-haiku-4-5"
```

Keep this model and package version for the whole course. Newer ones reject settings that later lessons teach, such as `temperature` and prefilled assistant messages.

### The Create Function

The core of making API requests is the `client.messages.create()` function. This function requires three key parameters:

![The client.messages.create call with callouts labeling its three parameters, model, max_tokens and messages, listed below.](images/55f119c1083e.png)

- **model** - The name of the Claude model you want to use
- **max_tokens** - A safety limit on response length (not a target)
- **messages** - The conversation history you're sending to Claude

The `max_tokens` parameter acts as a safety mechanism. If you set it to 1000, Claude will stop generating after 1000 tokens even if it has more to say. Claude doesn't try to reach this limit - it just writes what it thinks is appropriate and stops if it hits the maximum.

### Understanding Messages

Messages represent the conversation between you and Claude, similar to a chat application. There are two types of messages:

![Chat window where the user message asks "What is quantum computing?" and the assistant message is the AI reply defining it.](images/2c405eb7735d.png)

- **User messages** - Content you want to send to Claude (written by humans)
- **Assistant messages** - Responses that Claude has generated

Each message is a dictionary with a `role` (either "user" or "assistant") and `content` (the actual text).

### Making Your First Request

Here's a complete example of making a request to Claude:

```python
message = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "What is quantum computing? Answer in one sentence"
        }
    ]
)
```

When you run this code, Claude will process your request and return a response object containing the generated text along with metadata about the request.

### Extracting the Response

The response object contains a lot of information, but you usually just want the generated text. Access it using:

```python
message.content[0].text
```

This gives you clean, readable output like: "Quantum computing is a type of computation that leverages quantum mechanics principles like superposition and entanglement to process information using quantum bits (qubits), potentially solving certain complex problems exponentially faster than classical computers."

With these basics in place, you can start experimenting with different prompts and building more complex interactions with Claude.
