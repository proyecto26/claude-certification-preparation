# Structured data

> Source: https://academy.claude.com/courses/building-with-the-claude-api/structured-data · 15 min

This lesson works with Claude Haiku 4.5, the model this course uses. Claude 4.6 and later models return an error when a request ends with a prefilled assistant message. On those models, use [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) to get JSON.

### Video: Structured data

Stop sequences and assistant message pre-filling can be combined together in a really powerful way. Something that you're probably going to end up doing rather frequently anytime you need to generate some kind of structured data. So to help you understand how these things work together, let me walk you through a really quick example. Let's imagine that we are building a web app like the one you see on the screen.

<!-- diagram from video at 00:15 -->
*(on screen at 00:15: mock-up of a browser window with a web app: a heading, a text input holding the prompt, a "Generate" button and, below, an empty dark output panel with a copy-to-clipboard icon in its top right corner)*

```text
EventBridge Rule Generator
Rule to monitor EC2 instances
Generate
```

This is a web app that's going to generate event bridge rules based upon some user input. If you're not familiar with them, event bridge rules are used in AWS. They're essentially little JSON snippets. So user is going to enter in some prompt like this and then click on generate.

And chances are the user is going to want to see some generated rule just up here that they can very easily select right away or click on this little copy button and go use somewhere else.

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: the same mock-up; the output panel now shows only this JSON (no indentation on screen, the "detail-type" line wraps))*

```json
{
"source": ["aws.ec2"],
"detail-type": ["EC2 Instance State-change Notification"],
"detail": {
"state": ["running", "stopped"]
}
}
```

The point there is that part of the critical user experience here is that we want to show just the JSON for the generated rule and nothing else. So if we instead displayed a response that looks like this, it would definitely not be as helpful for our users.

<!-- diagram from video at 01:00 -->
*(on screen at 01:00: the same mock-up; the output panel now shows the response in the form of the page block under "The Problem with Default Responses" below: a header line, an opening json code-fence line, the JSON, a closing fence line and a commentary sentence. A little later the narrator selects only the JSON lines with the mouse. The lines that differ from the page block)*

```text
# EventBridge Rule
"state": ["running", "stopped"]
This rule captures EC2 instance state changes when instances start running or stop.
```

We're still generating the rule, but now it also has this header up top and this commentary footer down at the bottom.

So now a user can't really use this copy all button. They would have to go in and manually select that JSON right there. So this is an example where we really don't want Claude to be that helpful and explain its work. We want just some very particular data and nothing else.

Now, to be clear, this is not a problem that is just limited to generating JSON. It turns out that anytime you are using Claude to generate any kind of structured data, so it could be JSON or it could be Python or even just a bulleted list of text items.

<!-- diagram from video at 01:34 -->
```mermaid
flowchart LR
    T["In each case, we want<br/>only the content<br/>we’re asking for and<br/>nothing else."]
    U[" "] -->|"Generate a user profile as JSON"| C["Claude"]
    C -->|"JSON"| U
    U -->|"Generate a bulleted list of tasks"| C
    C -->|"Bulleted list of tasks"| U
    U -->|"Generate Python for data analysis"| C
    C -->|"Python"| U
```

Claude is very often going to try to insert a header or a footer or some additional kind of commentary. And in many of these scenarios, you don't want that additional commentary.

You just want the raw content that you asked Claude to create. So to help keep Claude on track here and only give us the raw content that we're asking for and no additional header or footer or commentary or anything like that, we can use our stop sequence in combination with a pre-filled assistant message. Let me show you how I'm going to go back over to my notebook.

I'm going to continue on by making a new cell down here. I'm going to again, make a list of messages. I'll add in a user message and I'll say something like generate a very short event ridge rule as JSON. I'll then pass that off like so, and then let's just see what we get with this kind of initial take.

<!-- diagram from video at 02:33 -->
*(on screen at 02:33: VS Code, notebook `004_Controlling_Output.ipynb`: a new cell and its output; above it the last cell of the previous lesson is still visible, a chat call with stop_sequences=["5", "3, 4"] and the output '1, 2, ')*

```python
messages = []

add_user_message(messages, "Generate a very short event bridge rule as json")

chat(messages)
```

```text
'```json\n{\n  "source": ["aws.ec2"],\n  "detail-type": ["EC2 Instance State-change Notification"],\n  "detail": {\n    "state": ["running"]\n  }\n}\n```'
```

So right away, we can see that we do get back some JSON, but it has unfortunately that little backtick, backtick, backtick, backtick JSON right there, and then a matching closing one over there. And just to make sure it's super clear, these backticks are in place to format this all as markdown. So it gets formatted very nicely if you were to render it as markdown text.

But in our case, we don't want any of those additional characters. We want just the raw JSON by itself. So to do so, we can do two things. We're going to use both an assistant message and a stop sequence.

For right now, we're just going to write out the code to do so, and then I'll show you a diagram that explains how it all works. First, I'm going to pre-fill an assistant message. So let's say add assistant message. And my pre-fill message will be backtick, backtick, backtick JSON.

And then on my chat call, I'll add in stop sequences. And anytime we see a backtick, backtick, backtick, I want to immediately stop generation. So let's now run the cell and see what we get back. Okay, so now we get just the JSON by itself.

<!-- diagram from video at 03:33 -->
*(on screen at 03:33: the same cell with an add_assistant_message line and a stop sequence added: the code of the page block "messages = [] … add_assistant_message(…) … text = chat(…)" below, except that the last line is not assigned to a variable yet; that line and the new output)*

```python
chat(messages, stop_sequences=["```"])
```

```text
'\n{\n  "source": ["aws.ec2"],\n  "detail-type": ["EC2 Instance State-change Notification"],\n  "detail": {\n    "state": ["running"]\n  }\n}\n'
```

You will notice that there are some new line characters in here, but that's totally fine. We can very easily remove those extra new lines by just parsing the response as JSON or by doing a strip call. So I could say text is chat, I'll print out text, and then on the next cell down, I might import JSON and do a JSON loads with text and strip on text as well. And if I run that, yes, we definitely get back some very well-formatted JSON here that we can access in any way that we expect.

<!-- diagram from video at 04:03 -->
*(on screen at 04:03: the first cell now ends with the two lines "text = chat(messages, stop_sequences=[…])" and "text" (same output as before); below it a new cell and its output)*

```python
import json

json.loads(text.strip())
```

```text
{'source': ['aws.ec2'],
 'detail-type': ['EC2 Instance State-change Notification'],
 'detail': {'state': ['running']}}
```

All right, so what exactly is going on with the assistant message and the stop sequence? Well, let me show you a diagram just to break it all down and make sure it is super clear. So once again, we are doing our user message. We are providing a pre-filled assistant and a stop sequence.

<!-- diagram from video at 04:14 -->
```mermaid
flowchart LR
    subgraph REQ[" "]
        direction TB
        R1["Stop Sequences<br/>[“ #96;#96;#96; “]"]
        R2["User Message<br/>Generate an Event<br/>Bridge rule as JSON"]
        R3["Assistant Message<br/>#96;#96;#96;json"]
    end
    N["We put this in to guide<br/>Claude’s response"] --> R3
    subgraph CL["Claude"]
        direction TB
        B1["OK, I need to write a full<br/>rule and describe it"]
        B2["Oh, I’ve already started<br/>the JSON part!"]
        B3["OK, all done with the<br/>json, I’ll close it with #96;#96;#96;"]
    end
    B1 --> R2
    B2 --> R3
    REQ --> CL
    CL --> RES["Assistant Message<br/>..."]
```

Claude is going to take a look at all the different parts of this request. It's going to initially take a look at that user message content and say, all right, it's very clear that I need to write a full rule and I should probably also describe it. So maybe put on a header and a footer because that's kind of what Claude naturally wants to do.

It wants to explain the work that it is doing. But then it's going to encounter that assistant message. And just as we learned in the last video, Claude is going to assume that it already wrote that out in its response. So it's going to say, oh, I've already started the JSON part.

So now all I have to do is write out the actual JSON. It's then going to write out all of this JSON in the response.

<!-- visual at 04:56 skipped: brief cut back to the live editor: the json.loads output of the notebook, selected with the mouse, same text as at 04:03 -->

And then as it gets to the very end, it's going to naturally want to close off that markdown code block that it thought it created earlier. So Claude is going to want to put in a closing backtick, backtick, backtick.

As soon as it does so, however, it's going to encounter the stop sequence, which stops the generation entirely and immediately sends us back the response.

<!-- diagram from video at 05:15 -->
*(on screen at 05:15: the same diagram again; the narrator selects the request table, which gets a thick grey outline, and the three backticks in the "Stop Sequences" row are highlighted in blue)*

So you can really imagine that what's really going on here is we're kind of saying start with this and with that and just give us everything in between. And that results in us just getting back the part we really care about, just the JSON by itself.

<!-- visual at 05:29 skipped: live editor shown again until the end of the video: the same notebook cells and outputs as at 04:03, nothing new typed -->

And like I mentioned, this is a really powerful technique that we're going to use very often. Anytime we want to generate some kind of structured data and get just that data with nothing else besides it. And remember this technique can be used for any kind of structured data. It is not limited just being used on JSON.

So anytime we have any kind of very specific content, we want to generate and get just that content with no additional commentary on it. We're going to take a look at using assistant message, pre-filling along with stop sequences.

### Lesson notes

When you need Claude to generate structured data like JSON, Python code, or bulleted lists, you'll often run into a common problem: Claude wants to be helpful and add explanatory text around your content. While this is usually great, sometimes you need just the raw data with nothing else.

Consider building a web app that generates AWS EventBridge rules. Users enter a description, click generate, and expect to see clean JSON they can immediately copy and use. If Claude returns the JSON wrapped in markdown code blocks with explanatory text, users can't simply copy the entire response - they have to manually select just the JSON portion.

![EventBridge Rule Generator app: input "Rule to monitor EC2 instances", a Generate button, and clean JSON with a copy button.](images/f9a2ebeaa891.png)

### The Problem with Default Responses

By default, when you ask Claude to generate JSON, you might get something like this:

````markdown
```json
{
  "source": ["aws.ec2"],
  "detail-type": ["EC2 Instance State-change Notification"],
  "detail": {
    "state": ["running"]
  }
}
```

This rule captures EC2 instance state changes when instances start running.
````

The JSON is correct, but it's wrapped in markdown formatting and includes explanatory text. For a web app where users need to copy the raw JSON, this creates friction in the user experience.

### The Solution: Assistant Message Prefilling + Stop Sequences

You can combine assistant message prefilling with stop sequences to get exactly the content you want. A stop sequence is a string that ends the response as soon as Claude generates it, so first let the `chat` function take a list of them:

```python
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

    message = client.messages.create(**params)
    return message.content[0].text
```

Here's how the two work together:

```python
messages = []

add_user_message(messages, "Generate a very short event bridge rule as json")
add_assistant_message(messages, "```json")

text = chat(messages, stop_sequences=["```"])
```

This technique works by:

1. The user message tells Claude what to generate
2. The prefilled assistant message makes Claude think it already started a markdown code block
3. Claude continues by writing just the JSON content
4. When Claude tries to close the code block with ```` ``` ````, the stop sequence immediately ends generation

![A stop sequence and a prefilled assistant message that opens a json block make Claude write only the JSON, not a description.](images/d46178d7619b.png)

The result is clean JSON with no extra formatting:

```json
{
  "source": ["aws.ec2"],
  "detail-type": ["EC2 Instance State-change Notification"],
  "detail": {
    "state": ["running"]
  }
}
```

### Processing the Response

You might notice some extra newline characters in the response. These are easy to handle:

```python
import json

# Clean up and parse the JSON
clean_json = json.loads(text.strip())
```

### Beyond JSON

This technique isn't limited to JSON generation. Use it anytime you need structured data without commentary:

- Python code snippets
- Bulleted lists
- CSV data
- Any formatted content where you want just the content, not explanations

The key is identifying what Claude naturally wants to wrap your content in, then using that as your prefill and stop sequence. For code, it's usually markdown code blocks. For lists, it might be different formatting markers.

This approach gives you precise control over Claude's output format, making it much easier to integrate AI-generated content into applications where clean, structured data is essential.
