# Sending tool results

> Source: https://academy.claude.com/courses/building-with-the-claude-api/sending-tool-results · 10 min

### Video: Sending tool results

On to step four, where we run the tool function that Claude requested us to run. Remember, in the last step, we got back a response from Claude that included a tool use block.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Run Tool using the ‘ToolUse’ block", under a step bar "Write a tool function", "Write a JSON Schema", "Call Claude with JSON Schema", "Run Tool" (highlighted), "Add Tool Result and call Claude again"; a table, with the ToolUse block shown as a code panel)*

| Assistant Message’s Content List | |
| --- | --- |
| “Text” Part | “I can help you find out the current time. Let me find that information for you” |
| “ToolUse” Block | code panel, below |

```
ToolUseBlock(
   id='toolu_01QtKMDNkU1FBj73NP2FbF8w',
   input={'date_format': '%H:%M:%S'},
   name='get_current_datetime',
   type='tool_use'
)
```

Let's print that out inside of our notebook really quickly. So back over here, remember we've got this response variable.

I'm going to go down, create a new cell, and print out response. Now inside of here, we get back a message that has a content property, and the second block inside that list is a tool use block.

<!-- diagram from video at 00:20 -->
*(on screen at 00:20: notebook `001_tools.ipynb`, a new cell `response` and its output)*

```
Message(id='msg_01FSdTJyHxjBvkWNoTedBWTF', content=[TextBlock(citations=None, text="I'll
retrieve the current time for you formatted as HH:MM:SS.", type='text'),
ToolUseBlock(id='toolu_01BEbi7q7qzvwP8zSMBHp3BD', input={'date_format': '%H:%M:%S'},
name='get_current_datetime', type='tool_use')], model='claude-3-7-sonnet-20250219',
role='assistant', stop_reason='tool_use', stop_sequence=None, type='message',
usage=Usage(cache_creation_input_tokens=0, cache_read_input_tokens=0, input_tokens=624,
output_tokens=80))
```

So to access that thing, I would do response content at one. Then inside of here, we're given a input field.

This is the input, or the arguments, that Claude is requesting that we pass into the getCurrentDateTime function. So to get that dictionary right there, we would chain on a .input. Now when we add on the .input, you might end up getting a type error here.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: the cell and its output; `input` is underlined in red and a Pylance hover box reads `Cannot access attribute "input" for class "TextBlock"`, `Attribute "input" is unknown`, `Pylance(reportAttributeAccessIssue)`, and the same for class "ThinkingBlock")*

```python
response.content[1].input
```

```
{'date_format': '%H:%M:%S'}
```

We're going to ignore type errors just in this video, and we're going to come back very, very quickly and fix all the type errors.

But just so you know, if you see any type errors in this video, totally fine. Just ignore them for right now. So now our goal is to take this dictionary right here and provide it to our getCurrentDateTime function. Just one thing to be aware of here.

Remember, our getCurrentDateTime function, defined back up here, doesn't take in a dictionary. It takes in a keyword argument of date format.

<!-- diagram from video at 01:11 -->
*(on screen at 01:11: scrolled up to the cell that defines the tool function, above `get_current_datetime_schema = ToolParam(`)*

```python
def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    if not date_format:
        raise ValueError("date_format cannot be empty")
    return datetime.now().strftime(date_format)
```

So to convert that dictionary into a list of keyword arguments and apply them to the function, here's what we would do. I'm going to call getCurrentDateTime star star, and then responseContent1 input.

And now if I run that, I'll get back my current date time in the real world.

<!-- diagram from video at 01:28 -->
*(on screen at 01:28: the bottom cell and its output)*

```python
get_current_datetime(**response.content[1].input)
```

```
'14:41:05'
```

So for me, it's 241 or 1441. Besides the type error that we need to fix up, that ended up being pretty easy. So let's now move on to step five.

So in step five, we are now going to send a follow-up request back to Claude. This request is going to include our full conversation history. So we'll have our original user message. It will have the assistant message that we just processed with the tool use block.

And now we are going to append on to the very end, another user message.

<!-- diagram from video at 01:40 -->
*(on screen at 01:40: sequence diagram under the step bar, now with "Add Tool Result and call Claude again" highlighted as well)*

```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    C->>S: Assistant Message<br/>Text Block: Sure, I can look that up for you<br/>ToolUse Block: ~Request to call a tool~
    S->>C: Tool Schema: Helps Claude understand how to call our tool functions<br/>User Message, Text Block: Whats the current time?<br/>Assistant Message, Text Block: Sure, I can look that up for you<br/>Assistant Message, ToolUse Block: ~Request to call a tool~<br/>User Message, ToolResult Block: ~Result of function call~
```

This user message is going to have a new kind of block that we have not seen before called the tool result block. Let me tell you about how this block works. The tool result block is going to be placed inside of a user message.

The tool result is going to contain the result of running a tool. So we're essentially taking whatever we get back from the tool function that we just called, and we are feeding it right back into Claude. The tool result block is going to have a couple of different keys inside of it. And it's important for you to understand exactly what these keys are doing.

<!-- diagram from video at 02:02 -->
*(on screen at 02:02: slide "Tool Result Block", bullets on the left and a code panel on the right)*

- Placed in the ‘content’ list of a user message
- Communicates the results of running a tool function back to Claude
- **“tool_use_id”** - Must match the id of the ToolUse block that this ToolResult corresponds to
- **“content”** - Output from running your tool, serialized as a string
- **“is_error”** - True if an error occurred

```
{
 "tool_use_id": "toolu_01BEbi7q7qz",
 "type": "tool_result",
 "content": "12:47:13",
 "is_error": False
}
```

The first one is probably the trickiest to understand, the tool use ID. So let me very quickly tell you what the tool use ID is all about. I want you to imagine for just a moment that we create a new tool called calculator. And this tool is meant to evaluate a math expression.

And then maybe a user sends in a message of something like, what's 10 plus 10? Also, what's 30 plus 30?

<!-- diagram from video at 02:29 -->
```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: Tool Schema: Schema for a ‘calculator’ tool that evaluates math expressions<br/>User Message: What’s 10 + 10? Also, what’s 30 + 30?
```

In this case, Claude might want to make two separate calls to the calculator tool. One call to solve 10 plus 10, and a second to solve 30 plus 30.

To do so, Claude will respond with an assistant message that has multiple tool use blocks inside of it. So we might have tool use block one right here, where the expression that we need to evaluate is 10 plus 10. And then in the second, we might have an expression of 30 plus 30.

<!-- diagram from video at 02:50 -->
*(on screen at 02:50: slide "There might be multiple ‘ToolUse’ blocks!"; a table, with each ToolUse block shown as a code panel)*

| Assistant Message’s Content List | |
| --- | --- |
| Text Block | “I can help you add those numbers together” |
| ToolUse Block One | first code panel, below |
| ToolUse Block Two | second code panel, below |

```
ToolUseBlock(
   id='ab3',
   input={'expression': '10 + 10'},
   name='calculator',
   type='tool_use'
)
```

```
ToolUseBlock(
   id='po9',
   input={'expression': '30 + 30'},
   name='calculator',
   type='tool_use'
)
```

We would then execute our calculator tool twice, once for this expression and once for this expression.

And then we would send a follow-up request back to Claude. Inside of our follow-up request, we would add in a user message that has two separate tool result blocks. So we'd have tool result one and tool result two.

<!-- diagram from video at 03:12 -->
```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    C->>S: Assistant Message<br/>ToolUse One: Tool name: calculator, ID: ab3, input: 10 + 10<br/>ToolUse Two: Tool name: calculator, ID: po9, Input: 30 + 30
    S->>C: User Message<br/>ToolResult One: ID: po9, Output: 60<br/>ToolResult Two: ID: ab3, Output: 20
```

Now, when we send these back into Claude, Claude needs to be able to figure out which result belongs with which request.

So we've got request one and request two, and then result one and result two. Claude doesn't want to just rely upon these things being ordered in the same order. Instead, it's going to make use of IDs. So inside the original tool use, we have an ID up here of AB three.

And then in a second, we have a ID of P O nine. Inside of our follow-up requests that we send back to Claude, we need to make sure that the ID, so we put down here match up with the output. So in other words, P O nine being tied to 30 plus 30, then we wouldn't want to make sure that we have P O nine tied to 60 down here. And likewise, AB three with 10 plus 10, we'd want to have that tied to AB three with an output of 20.

So that's what the tool use ID is all about. It helps us tie tool use requests to tool result outputs. The other properties on here that you need to be aware of is content. So that's going to be whatever output you get from your tool function.

Even if your tool function returns something like a number or a dictionary or a list, you're just going to turn it into a string, usually by just converting into plain JSON. And then finally, optionally, we can also put in an is error field. If anything goes wrong with running your tool function, you will set this to be true. By default, it's always going to be false.

Now that we have a better idea of what this tool result block is all about, I want to give you a quick reminder of what we need to do next. So we just got back an assistant message from Claude that asked us to run a tool. We know that it was asking us to run a tool because it had a tool use block inside of it. We then executed our tool with the provided arguments.

So now that we have the results of the tool function, we need to make a follow-up request back to Claude. Inside of this request, we're going to include our full message history. So it's going to be our original user message, the assistant message with a tool use block inside of it. And now we are going to append in one additional message, a user message that has a tool result block.

That's what we just discussed. So it's this thing right here. Inside of this tool result block, it's going to have the result of the actual function call. So let's now go back over to our notebook and we're going to get our list of messages and add in this new user message with the tool result block inside of it.

All right. So back inside of my notebook, I'm going to get my list of messages. I'm going to append in a new message that has a role of user and then a content list that will contain just one block. It's going to have a tool result block.

So we'll give it a type of tool underscore results, a tool use ID that matches the ID of this tool use block right here. To get access to that ID right there, we will refer to response content one dot ID. And when I put that in, I'm going to once again, get a type error. Remember we are totally okay with type errors for right now.

We're going to ignore it and we'll fix it up very shortly. I'll then add in some content. So that's going to be the result of calling my function right here. So I'm going to assign the results of calling get current date time to how about just result.

I'm going to rerun that. And then I'll refer to content result. And then finally, when we ran this function, there was no error. So I will put in is error false, not strictly necessary because that is the default, but I'll put it in there anyways.

<!-- diagram from video at 06:42 -->
*(on screen at 06:42: the two finished notebook cells; the page code below uses `tool_use.id` and a literal time string instead)*

```python
result = get_current_datetime(**response.content[1].input)
```

```python
messages.append({
    "role": "user",
    "content": [
        {
            "type": "tool_result",
            "tool_use_id": response.content[1].id,
            "content": result,
            "is_error": False
        }
    ]
})
```

Okay. So now that we have updated our list of messages, I'm going to print out the list just to make sure we are doing everything correctly. So now we have our entire conversation history here. We have the original user request.

We've got Claude's request for us to use a tool. And now we have appended in a new user message that has a tool result block inside of it.

<!-- diagram from video at 07:02 -->
*(on screen at 07:02: output of the cell after adding a last line `messages`)*

```
[{'role': 'user', 'content': 'What is the exact time, formatted as HH:MM:SS?'},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text="I'll retrieve the current time for you formatted
as HH:MM:SS.", type='text'),
   ToolUseBlock(id='toolu_01BEbi7q7qzvwP8zSMBHp3BD', input={'date_format': '%H:%M:%S'},
name='get_current_datetime', type='tool_use')]},
 {'role': 'user',
  'content': [{'type': 'tool_result',
    'tool_use_id': 'toolu_01BEbi7q7qzvwP8zSMBHp3BD',
    'content': '15:04:22',
    'is_error': False}]}]
```

So now the last thing we need to do is take this list of messages and send it back into Claude. I'm going to add in another code cell down here at the bottom.

And once again, call client messages, create with my model, max tokens, the list of messages. And then whenever we make a follow-up request that includes some tool use, we need to also include the original tool schema. Even though we are not probably going to use any tools here, we still have to tell Claude about the existence of this tool because we are referring to it inside of the tool use block right here. So we need to make sure that we still include our list of tools, which would be a list of git current date time schema.

<!-- visual at 07:49 skipped: code illustration, same code as the page block "Making the Final Request" below -->

And that should be it. So now let's run this and we should see a final response out of Claude. And so there it is right there. Here's our final response.

We have a text block that says the current time is 15.04.

<!-- diagram from video at 08:02 -->
*(on screen at 08:02: output of the follow-up request cell)*

```
Message(id='msg_01AQjmLxwL9BmXaE9bWfuFi4', content=[TextBlock(citations=None, text='The
current time is 15:04:22.', type='text')], model='claude-3-7-sonnet-20250219',
role='assistant', stop_reason='end_turn', stop_sequence=None, type='message',
usage=Usage(cache_creation_input_tokens=0, cache_read_input_tokens=0, input_tokens=720,
output_tokens=15))
```

Well, that is a successful tool call. So we've gone through the entire process. Let's do a very quick review.

So everything began with us writing out a tool function and then writing a tool schema to describe it. The goal of the tool schema was to help Claude understand the different tools available to it and how to actually call those different tools. We have to include that tool schema with every request that we make from here on out. So that's why I'm showing it right here and down here as well.

<!-- diagram from video at 08:17 -->
```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: Tool Schema: Helps Claude understand how to call our tool functions<br/>User Message: What’s the current time?
    C->>S: Assistant Message<br/>Text Block: Sure, I can look that up for you<br/>ToolUse Block: ~Request to call a tool~
    S->>C: Tool Schema: Helps Claude understand how to call our tool functions<br/>User Message, Text Block: Whats the current time?<br/>Assistant Message, Text Block: Sure, I can look that up for you<br/>Assistant Message, ToolUse Block: ~Request to call a tool~<br/>User Message, ToolResult Block: ~Result of function~
```

When Claude responded to us, it sent back an assistant message that had two separate blocks inside of it. So a text block right here and a tool use block right here. The text block is intended to be displayed to a user so the user understands what's going on. And the tool use block includes some information about a tool that Claude wants to call.

So it includes the name of the tool it wants to call along with some input arguments to it. Then on our server, we executed the tool function and then we sent a follow-up request back to Claude. The follow-up request included the entire conversation history along with the list of tool schemas as well. The final message inside of our request was a user message that included a tool result block.

The tool result block is used to inform Claude about the result of running some tool function. So inside this block, we put the current time, which is what Claude was really asking for. Then Claude sent us one final result that was just an assistant message with only a text block. And it made use of the inputs that we fed into it through this tool result block.

### Lesson notes

After Claude requests a tool call, you need to execute the function and send the results back. This completes the tool use workflow by providing Claude with the information it requested.

### Running the Tool Function

When Claude responds with a tool use block, you extract the input parameters and call your function. Here's how to access the tool parameters:

```python
tool_use = next(b for b in response.content if b.type == "tool_use")
tool_use.input
```

Find the block by its type, not its position. Claude doesn't always write text before the tool use block, so a fixed index such as `response.content[1]` can raise an `IndexError`.

`tool_use.input` is a dictionary of the arguments Claude wants to pass to your function. Since your function expects keyword arguments rather than a dictionary, you use Python's unpacking syntax:

```python
get_current_datetime(**tool_use.input)
```

![Notebook cell running the unpacking call, which returns the time string "14:41:05".](images/e2516a817e8c.png)

### Tool Result Block

After running the tool function, you need to send the results back to Claude using a tool result block. This block goes inside a user message and tells Claude what happened when you executed the tool.

![Example tool result JSON with type "tool_result", content "12:47:13", is_error False and a matching tool_use_id.](images/9035ae652bff.png)

The tool result block has several important properties:

- **tool_use_id** - Must match the id of the ToolUse block that this ToolResult corresponds to
- **content** - Output from running your tool, serialized as a string
- **is_error** - True if an error occurred

### Handling Multiple Tool Calls

Claude can request multiple tool calls in a single response. For example, if a user asks "What's 10 + 10 and what's 30 + 30?", Claude might respond with two separate ToolUse blocks.

![Claude sends calculator tool use blocks ab3 for 10 + 10 and po9 for 30 + 30; results return as po9 output 60 then ab3 20.](images/eec25fde47ed.png)

Each tool call gets a unique ID, and you must match these IDs when sending back results. This ensures Claude knows which result corresponds to which request, even if the results arrive in a different order.

![Claude returns tool uses ab3 for 10 + 10 and po9 for 30 + 30; our server replies po9 output 60, then ab3 output 20.](images/72993e2545b7.png)

### Building the Follow-up Request

Your follow-up request to Claude must include the complete conversation history plus the new tool result. Here's the structure:

```python
messages.append({
    "role": "user",
    "content": [{
        "type": "tool_result",
        "tool_use_id": tool_use.id,
        "content": "15:04:22",
        "is_error": False
    }]
})
```

The complete message history now contains:

- Original user message
- Assistant message with tool use block
- User message with tool result block

### Making the Final Request

When sending the follow-up request, you must still include the tool schema even though you're not expecting Claude to make another tool call. Claude needs the schema to understand the tool references in your conversation history.

```python
client.messages.create(
    model=model,
    max_tokens=1000,
    messages=messages,
    tools=[get_current_datetime_schema]
)
```

![Our server sends Claude the tool schema, the question "Whats the current time?", the tool use and tool result blocks.](images/38aff0f2b767.png)

Claude will then respond with a final message that incorporates the tool results into a natural response for the user. The tool use workflow is now complete - you've successfully enabled Claude to access real-time information through your custom function.
