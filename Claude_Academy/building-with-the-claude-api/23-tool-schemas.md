# Tool schemas

> Source: https://academy.claude.com/courses/building-with-the-claude-api/tool-schemas · 7 min

### Video: Tool schemas

Now that we've got our tool function put together, we are going to move on to step two, which is where we are going to write out a JSON schema.

<!-- visual at 00:00 skipped: transition, the previous video's slide "Tool Function" for the first three seconds -->

We are going to eventually send all this configuration off to Claude. Claude is going to use it to understand the different tool functions that are available and the different arguments that must be provided to these tool functions as well. The first thing I want you to understand here is exactly what JSON schema is all about.

So this entire object you see on the right-hand side, this is not technically a JSON schema per se.

<!-- diagram from video at 00:03 -->
*(on screen at 00:03: slide "Write a JSON Schema spec to describe your function": bullets on the left, a code box on the right, a progress bar across the top)*

- The JSON Schema helps Claude understand what arguments your function requires
- JSON Schema is not just a LLM thing - this is a commonly used for data validation
  - There are tons of tools online that can help you generate a JSON Schema
- **Best practices**
  - Explain what the tool does, when to use it, and what it returns
  - Aim for 3 to 4 sentences
  - Provide super detailed descriptions.

```json
{
  "name": "get_weather",
  "description": "Retrieves current weather…",
  "input_schema": {
    "type": "object",
    "properties": {
      "location": {
        "type": "string",
        "description": "The location for which…"
      }
    },
    "required": [
      "location"
    ]
  }
}
```

<!-- diagram from video at 00:03 -->
```mermaid
flowchart LR
    S1["Write a tool function"] ~~~ S2["Write a JSON<br/>Schema"] ~~~ S3["Call Claude with<br/>JSON Schema"] ~~~ S4["Run Tool"] ~~~ S5["Add Tool Result and<br/>call Claude again"]
```

*(on screen: the steps are chevrons in this order; there are no arrows between them)*

Instead, at the very top, there is a name and a description. And I'll tell you what those are about in just a little bit. Underneath that, there is a key of input schema.

And then assigned to that is that dictionary right there. What I've now highlighted, that is technically what a JSON schema is.

<!-- diagram from video at 00:30 -->
```mermaid
flowchart LR
    A["Name and description of this tool.<br/><br/>Helps Claude understand when to<br/>use it"] --- ND["name<br/>description"]
    B["This part is the actual schema that<br/>describes the tool function’s<br/>arguments."] --- IS["input_schema"]
```

So again, let me give you a little bit more background. The idea of JSON schema is not specifically tied to language models or tool calling or anything like that.

JSON schema is a data validation specification. So it is a set of rules that can be used to validate any kind of JSON data. So again, it is not specifically tied to language models or tools or anything like that. The language model community decided at some point in time that JSON schema is just a really convenient way of wiring up and handling tool calls.

This is a widely understood technology that has been around for many, many years. Now, at this point, I still haven't really explained what the JSON schema spec is all about. So in total, this thing is used to inform Claude about the different tools that are available to it. We are going to provide a name for the tool.

So in this case, it might be get weather and then a description for the tool. This description is meant to tell Claude what the tool does, when to use it, and what kind of data it is going to return. Best practice is to make sure you have a description around three to four sentences long. So even though right here, I'm showing only retrieves current weather.

In reality, I would definitely want to have a much longer description than this. Then, under this input schema key, is going to be the actual JSON schema spec. This is going to describe the different arguments that should be passed into our function. So in this example back over here, if I had a get weather function that received just a location, I would put in input schema with location right here.

<!-- visual at 01:57 skipped: transition back to the slide "Tool Function" with the get_weather function for a few seconds, same slide as in the previous lesson's video -->

It needs to be a string, and here's a description of the purpose of that argument. Again, we would want this description of the argument to also be about three to four sentences long, and help Claude understand exactly what this argument controls and how it affects the overall function call. Now, like I mentioned, it might be a little bit intimidating to think that you have to write out all this configuration on your own.

Luckily, I've got a trick that is going to help you write out a almost perfect JSON schema spec for every tool you ever put together. So let me show you the trick. First, I'm going to go back over to my editor, and I'm going to find our tool function. So for us, it is the get current date time function.

<!-- visual at 02:38 skipped: live editor, the get_current_datetime function from the previous video is selected in the notebook and copied -->

I'm then going to take this over to a Claude window. So I'm at Claude.ai here. I'm going to write out a very simple prompt. I'm going to ask Claude to write a valid JSON schema spec for the purposes of tool calling for this function.

And then I will also ask Claude to follow the best practices listed in the attached documentation. Then I'm going to put in my tool function, like so. And then here's the real trick. I'm going to go over to the Anthropic API documentation.

In the user guide section, there is an entire page on tool use with Claude.

<!-- visual at 03:13 skipped: live product, the Anthropic documentation page "Tool use with Claude" (User Guides, Tool use (function calling), Overview) in a browser; the narrator selects the whole page and copies it -->

This entire page has a lot of different best practices and examples of good tool descriptions and bad tool descriptions. So I'm going to just copy all the text here, go back over to my Claude window, paste it in as an attachment, and run this.

<!-- diagram from video at 03:32 -->
*(on screen at 03:32: the message box of a new chat on claude.ai, model picker "Claude 3.7 Sonnet"; the typed prompt and the pasted function are below, and the copied documentation sits under the box as an attachment card labeled "PASTED")*

```text
Write a valid JSON schema spec for the purposes of tool calling for this function.
Follow the best practices listed in the attached documentation.

def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    if not date_format:
        raise ValueError("date_format cannot be empty")
    return datetime.now().strftime(date_format)
```

Claude is then going to respond with probably a very strong JSON schema spec.

<!-- diagram from video at 03:36 -->
*(on screen at 03:36: Claude's answer in the chat, titled "JSON Schema for Date/Time Formatting Tool"; the text before the JSON block is below, the JSON block itself holds the schema of the page block "def get_current_datetime(date_format=..." below, with its two long description strings running off the right edge)*

```text
I'll create a JSON schema specification for the get_current_datetime function following the best practices in the documentation. This will be suitable for tool calling with Claude.

Here's the JSON schema for your function:
```

So I'm now going to copy this, take it back over to my editor, and I'm going to paste it in right underneath my existing GetCurrentDateTime function. So we'll say GetCurrentDateTime schema.

<!-- visual at 04:00 skipped: code illustration, same code as the page block "def get_current_datetime(date_format=..." below (the function with get_current_datetime_schema pasted under it; on screen the two long description strings run off the right edge of the editor) -->

Like so. Now as a little naming pattern that I like to use here, I'll give my tool function whatever name I want, and then the schema to match up with it will be underscore schema.

So the same name, underscore schema. And it makes it a lot easier to keep track of my different schemas. There's one last thing I'm going to do. At the top of this cell, I'm going to add in an import from anthropic.types.

I will import toolparam. I'm then going to take this toolparam and wrap it around this entire dictionary. So I'll put in right here, toolparam, opening parenthesis, and then a closing parenthesis down here at the bottom.

<!-- diagram from video at 04:36 -->
*(on screen at 04:36: the same cell after the last edit; three lines differ from the pasted code and are shown in order: the new first line of the cell, the opening line of the schema, and its closing line)*

```python
from anthropic.types import ToolParam

get_current_datetime_schema = ToolParam({

})
```

Adding in this toolparam thing is not strictly necessary.

In other words, our code is still going to work without it, but it's going to prevent a type error later on when we eventually take this schema. and make use of it.

### Lesson notes

After writing your tool function, the next step is creating a JSON schema that tells Claude what arguments your function expects and how to use it. This schema acts as documentation that Claude reads to understand when and how to call your tools.

### Understanding JSON Schema

JSON Schema isn't specific to AI or tool calling - it's a widely-used data validation specification that's been around for years. The AI community adopted it because it's a convenient way to describe function parameters and validate data.

![JSON schema for a get_weather tool: input_schema is an object with a required string property "location".](images/7b614d403e97.png)

The complete tool specification has three main parts:

- **name** - A clear, descriptive name for your tool (like "get_weather")
- **description** - What the tool does, when to use it, and what it returns
- **input_schema** - The actual JSON schema describing the function's arguments

### Writing Effective Descriptions

Your tool description is crucial for helping Claude understand when to use your function. Best practices include:

- Aim for 3-4 sentences explaining what the tool does
- Describe when Claude should use it
- Explain what kind of data it returns
- Provide detailed descriptions for each argument

![Annotated get_weather tool schema with name, description and an input_schema describing a required location string.](images/770cad2cbde3.png)

### The Easy Way to Generate Schemas

Instead of writing JSON schemas from scratch, you can use Claude itself to generate them. Here's the process:

1. Copy your tool function code
2. Go to Claude and ask it to write a JSON schema for tool calling
3. Include the Anthropic documentation on tool use as context
4. Let Claude generate a properly formatted schema following best practices

The prompt should be something like: "Write a valid JSON schema spec for the purposes of tool calling for this function. Follow the best practices listed in the attached documentation."

![Claude.ai new chat with the prompt and get_current_datetime function in the message box, and a tool use documentation tab.](images/99b70132340d.png)

### Implementing the Schema in Code

Once Claude generates your schema, copy it into your code file. Here's a good naming pattern to follow:

```python
def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    if not date_format:
        raise ValueError("date_format cannot be empty")
    return datetime.now().strftime(date_format)

get_current_datetime_schema = {
    "name": "get_current_datetime",
    "description": "Returns the current date and time formatted according to the specified format",
    "input_schema": {
        "type": "object",
        "properties": {
            "date_format": {
                "type": "string",
                "description": "A string specifying the format of the returned datetime. Uses Python's strftime format codes.",
                "default": "%Y-%m-%d %H:%M:%S"
            }
        },
        "required": []
    }
}
```

Use the pattern of `function_name` followed by `function_name_schema` to keep your schemas organized and easy to match with their corresponding functions.

### Adding Type Safety

For better type checking, import and use the `ToolParam` type from the Anthropic library:

```python
from anthropic.types import ToolParam

get_current_datetime_schema = ToolParam({
    "name": "get_current_datetime",
    "description": "Returns the current date and time formatted according to the specified format",
    # ... rest of schema
})
```

While not strictly necessary for functionality, this prevents type errors when you use the schema with Claude's API and makes your code more robust.
