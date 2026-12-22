# Implementing multiple turns

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/implementing-multiple-turns · 15 min

### Video: Implementing multiple turns

Now that we are done with that refactor, we are going to start to implement a function like this run conversation function. In reality, our real implementation is going to look almost identical to what you see here on the right hand side.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Conversation with tools", bullets on the left and a code panel with pseudo code on the right; the two `add_user_message` lines are written as on the slide)*

- Provide an initial list of messages
- Feed messages into Claude
- **If Claude isn’t asking for a tool use**, then we must have a final answer to send back to our user
- **If Claude wants to use a tool**, then we will run the tool, put the results into a user message, and run Claude again

```python
def run_conversation(messages):
    while True:
        response = chat(messages)

        add_user_message(messages, response)

        # Pseudo code
        if response isn't asking for a tool:
            break

        tool_result_blocks = run_tools(response)
        add_user_message(tool_result_blocks)

    return messages
```

Remember, the entire goal of this function is to keep calling Claude until it no longer asks to use a tool. When it doesn't ask to use a tool anymore, that is a sign to us that Claude has a final response that is ready for us to send back to our users.

And the first thing for us to really understand here is how we know if Claude wants to use a tool or not. We could just take a look at the response message and see if there's a tool use block inside there, but there's a little bit more convenient way of doing this. Back inside my notebook, I'm going to run that little sample again, where I'm making use of client messages create directly, not using our chat function. I'm going to run that, and here's my message response.

Now buried inside of here, you'll notice that there is a field named stop reason, and it is set to a string of tool underscore use.

<!-- diagram from video at 00:52 -->
*(on screen at 00:52: notebook `001_tools.ipynb`, output of the sample cell from the previous video; the narrator selects `stop_reason='tool_use'`)*

```
Message(id='msg_013bpUZqHJjPmubU5bbcv71s', content=[TextBlock(citations=None, text='I can tell
you the current time in HH:MM:SS format. Let me get that for you.', type='text'),
ToolUseBlock(id='toolu_01QNu2jFagvYQDqNiP3VNpKh', input={'date_format': '%H:%M:%S'},
name='get_current_datetime', type='tool_use')], model='claude-3-7-sonnet-20250219',
role='assistant', stop_reason='tool_use', stop_sequence=None, type='message',
usage=Usage(cache_creation_input_tokens=0, cache_read_input_tokens=0, input_tokens=613,
output_tokens=86))
```

So let me tell you about that field just a little bit. This field tells us about why Claude decided to stop generating any more text. Our current value of tool use is a sign to us that Claude has decided that it needs to call a tool.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: slide "Stop Reason" with the subtitle "Tells us why Claude stopped generating text"; "it’s" is spelled that way on the slide)*

| Stop Reason | Tells us why Claude stopped generating text |
| --- | --- |
| “tool_use” | Claude has decided that it needs to call a tool |
| “end_turn” | Claude has finished generating it’s assistant message |
| “max_tokens” | Claude has hit the token output limit and can’t generate any more output |
| “stop_sequence” | Claude has encountered one of your provided stop sequences |

So if our response message, the assistant message that we get back from Claude, has a stop reason of tool use, that is a very clear and immediate sign that Claude wants to use a tool. There are some other possible values of stop reason, and we could definitely check for these, but definitely the one you're going to check for the most is probably going to be tool use. So that's how we're going to implement that little if statement right there. All right.

So let's go back over to our notebook. We're going to start to implement this run conversation function. So back over here, I'm going to clear out that cell. It was just there for demonstration purposes.

I'm going to define my run conversation function. It's going to take in a list of messages, and then we will set up our loop. Inside of here, we will get a response from calling Claude through our newly upgraded chat function, which now supports tools. So I'll pass in my list of messages, along with some tools that Claude can call.

In this case, we currently only have one tool. So I'll add in right here. It's our get current date time schema. Then I'm going to take that response I get back and add it into my message conversation history using the newly upgraded add assistant message function.

I'm then going to print out that response using the text from message function we just put together. I'm printing it out just so we have an understanding of what Claude is currently doing. So I will print out text from message with response. Okay, now here is the part where we are going to use the stop reason.

We need to take a look at the message that we just got back from Claude and understand whether or not Claude wants to use a tool. If it doesn't want to use a tool, then we want to immediately break out of this while loop. So we'll say if response.stop underscore reason is not equal to tool underscore use, then that is a sign that Claude is all done and it doesn't need to make use of any more tools. So we will immediately break.

If we get past that if statement, then we know that Claude wants to call a tool. So we're going to put together a new function in just a moment. We're going to call it run tools. We're going to pass in the message that we just got back from Claude.

<!-- visual at 03:08 skipped: code illustration, the first lines of the page block "def run_conversation(messages):" below, ending for now with a bare call `run_tools(response)` -->

The goal of run tools is to take a look at all the tool use blocks inside this message and run the appropriate tool for each one. I'm going to define the run tools function in a new cell right above run conversation. So up here, I will put together a new function called run tools, and this is going to take in a single message. Now this function is going to be just a little tricky to put together because we have to write it out assuming that there might be multiple tool calls inside of here.

So let me show you a diagram to just make sure it's really clear what needs to happen inside of run tools. As a very quick reminder, whenever Claude gives us back an assistant message, it can possibly have more than one tool use block inside of it. And we took a look at this earlier. So if we asked Claude initially to add together 10 plus 10 and 30 plus 30, it can send back to us two separate tool use blocks.

One might ask us to run a calculator tool to evaluate 10 plus 10, and the second tool use block might ask us to evaluate 30 plus 30.

<!-- diagram from video at 03:41 -->
*(on screen at 03:41: slide "There might be multiple ‘ToolUse’ blocks!"; a table, with each ToolUse block shown as a code panel)*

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

So we need to set up this run tools function, assuming that we might have more than one tool use block. So here's how this function is going to work. We're going to take a look at that message that we just got, specifically the content property on it.

Note that content property is going to be a list of blocks inside there. We might have a text block that tells us what Claude is currently thinking or what it's currently doing.

<!-- diagram from video at 04:20 -->
*(on screen at 04:20: diagram; a few seconds later the narrator deletes the TextBlock panel and the rest stays)*

```mermaid
flowchart TD
    subgraph MC["message.content list of blocks"]
        TB["TextBlock(<br/>text=”I’ll solve these”,<br/>type=text'<br/>)"]
        T1["ToolUseBlock(<br/>id='ab3',<br/>input={'expression': '10 + 10'},<br/>name='calculator',<br/>type='tool_use'<br/>)"]
        T2["ToolUseBlock(<br/>id='po9',<br/>input={'expression': '30 + 30'},<br/>name='calculator',<br/>type='tool_use'<br/>)"]
    end
    MC --> A["For each ToolUseBlock…"]
    A ~~~ B["Run the specified tool with the given inputs"]
    B ~~~ C["Take the output from the tool and put it into a ToolResultBlock"]
    C ~~~ D["Return all the ToolResultBlocks"]
```

*(on screen: one thick arrow leaves the "message.content" box and runs down beside the four grey boxes; there are no arrows between the boxes)*

We don't really care about that text block too much. So I'm going to delete it out of this diagram.

And then we're left with just the two separate or possibly more for that matter, tool use blocks. So inside of this run tools function, we are going to iterate over all the different tool use blocks we got. And for each one, we're going to run the specified tool with a given inputs. So we'll take a look at this name field right here.

We'll find the appropriate tool function to run, and we will run it with the given input. Then we're going to take all the outputs from each of these different tool runs, and we're going to assemble them into separate tool result blocks. Remember, a tool result block is how we communicate the result of running a tool back over to Claude. Once we have assembled all these different tool result blocks, we're going to put them all together into a list and return them from the run tools function.

Okay, so let's try to implement this. I know it's confusing. I know there's a lot going on here, but the code itself is actually not as bad as it might seem initially. So back over here, inside of run tools, first thing I'm going to do is take a look at this messages content property.

That is the list of blocks, and I'm going to extract only the tool use blocks. So I'll say tool requests is block for block in message.content if block.type is equal to tool use. So again, a little bit of a filter operation here. We are getting just the tool use blocks because those are the only ones that we care about.

And I'm calling this specifically tool requests because I think it makes a little bit more sense than tool use. These are requests by Claude for us to use a tool. Then I'm going to make a empty list called tool result blocks. This is going to eventually contain all the different tool results that we create.

Then I'm going to iterate over all these different tool requests. So for tool request in tool requests.

<!-- visual at 06:17 skipped: code illustration, same code as the page block "def run_tools(message):" under "Handling Multiple Tool Calls" below -->

So now we are iterating over each individual tool request. So this is where we now need to run a specified tool with the given inputs.

And we know which tool we want to run based upon this name property. So we will say if tool request.name is equal to currently the only tool that we have, which is get current date time. Then I want to run the get current date time function with the star star inputs from the tool request. So tool request dot input.

That's going to give me some tool output. And I'm now going to take this tool output and use it to assemble a brand new tool result block. It has been a while since we have made use of a tool result block. So let me just give you a quick reminder on what these things are.

All right. So on the left-hand side is a tool use block. This is what we are currently working with. This is Claude's request to use a tool on the right-hand side is a tool result block.

<!-- diagram from video at 07:07 -->
```mermaid
flowchart LR
    subgraph TU["ToolUseBlock<br/>Claude’s request to use a tool"]
        U1["id<br/>ID of this tool use"]
        U2["input<br/>Dictionary with the arguments to the tool"]
        U3["name<br/>Name of the tool to run"]
        U4["type<br/>Type of this block (“tool_use”)"]
    end
    subgraph TR["ToolResultBlock<br/>Response to Claude’s tool request"]
        R1["tool_use_id<br/>ID of this tool use"]
        R2["content<br/>Output from the tool call, encoded as a string"]
        R3["is_error<br/>True if an error occurred"]
        R4["type<br/>Type of this block (“tool_result”)"]
    end
    U1 --> R1
```

So this is the response that we are formulating to Claude's request to run a tool. Remember that a tool result block has a couple of different properties that we need to assign to it. First, it's going to have a tool use ID. This needs to be exactly equal to the ID from the tool use block that is causing us to run a particular tool.

Note here that the ID field over here on the left-hand side, it's called ID. And then on the tool result block, it's a totally different property. It's tool use ID, but they need to be exactly equal. Then content is going to be the output from our tool run.

So the actual tool function, we need to make sure we just encode it as a string. No problem there. We can then also add on that optional is error property if an error occurred when we ran the tool. And then finally, we also need to add in a type of tool underscore result.

All right. So back over here, now that we have our tool output, we're going to assemble our tool result block. And it's going to have all those properties I just pointed out to you. It will have a type of tool result, a tool use ID of the tool request dot ID.

It will have a content and I'm going to take whatever I get out of my tool and I'm going to encode it as JSON using JSON dump string. I need to make sure that I import JSON, so I'll do that at the top of this cell. There we go. And then finally, the is error.

I'm going to set that to false for right now. And we're going to add in a little bit more robust error handling in just a moment. So now that we have created our tool result block, we're going to add it into our list of tool result blocks. So I'll then do a tool result.

Blocks. Append in tool result block. And then finally, outside of the for loop, I will return tool result blocks.

<!-- diagram from video at 09:36 -->
*(on screen at 09:36: the `run_tools` cell, first complete version, before error handling and before `run_tool`)*

```python
import json

def run_tools(message):
    tool_requests = [
        block for block in message.content if block.type == "tool_use"
    ]
    tool_result_blocks = []

    for tool_request in tool_requests:
        if tool_request.name == "get_current_datetime":
            tool_output = get_current_datetime(**tool_request.input)
            tool_result_block = {
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": json.dumps(tool_output),
                "is_error": False
            }

            tool_result_blocks.append(tool_result_block)

    return tool_result_blocks
```

Okay.

So this is the start to our run tools function. So we've at least got kind of an idea of what it does for us. We're going to filter out all the different tool use blocks for each one. We're going to run some given tool function and then put the result into a tool result block, assemble all the results and return that list.

So now we're going to add in two quick improvements to this function. First, we're going to add in a little bit better error handling. So we are currently always saying that there is no error. That's definitely not accurate.

There might be a scenario where we run into some kind of error when we are running our tool function. So I'm going to immediately make a small improvement here to capture any error that might occur as we run our tool. To do so, I'm going to wrap that with a try, except statement.

I'm going to fix my indentation like so. And then if I get down into the except statement down here, I still want to put together a tool result block and add it into this list. But now I want to have an is error of true. And I probably want to take the error message and put it into the content field right here.

So that Claude gets some better understanding of what error just occurred. So I'm going to copy tool result block right here, paste it down inside of the except statement. I'm going to change is error to true. And then for content, I'm going to put in an F string where I put an error with E.

<!-- diagram from video at 10:52 -->
*(on screen at 10:52: the `try` / `except` of the page block "import json" below, but still inside the `if` and still calling the tool function directly; only these lines differ)*

```python
        if tool_request.name == "get_current_datetime":
            try:
                tool_output = get_current_datetime(**tool_request.input)
```

So again, I'm providing some information back to Claude, helping you understand why an error occurred. And remember, whenever an error does occur, Claude might try to run your tool again with some better arguments or better formed arguments. Okay. So that's our first improvement.

Now, the second improvement I want to make right now, we only are considering one single type of tool, the get current date time tool. Remember later on, we might have multiple different tools.

<!-- visual at 11:06 skipped: transition, two earlier diagrams flash by while the narrator flips to the next slide -->

So besides just get current date time, we're going to eventually support add duration to date time and set a reminder.

<!-- diagram from video at 11:14 -->
```mermaid
flowchart LR
    subgraph T["Tools We Need"]
        A["Get the current date time<br/>Claude needs to know the current date and time"]
        B["Add duration to date time<br/>Claude isn’t perfect with date time addition"]
        C["Set a reminder<br/>Need a way to set a reminder"]
    end
```

And honestly, we're going to add in another one, even after that.

So using this pattern right here, where we have an if statement, that's just checking for get current date time, not really going to scale too well. So to figure out what tool to run and actually run it, I'm going to make another helper function right above run tools. And I'm going to call it run tool. This is going to take in a tool name and an input to that tool.

And then inside of here, this is where we are going to do a series of if statements or any kind of check to figure out which tool function we need to run and then actually run it and return the result. So if tool name is get current date time, then I'm going to return get current date time with star star tool input.

<!-- diagram from video at 12:00 -->
*(on screen at 12:00: new helper above `run_tools`; the page block "def run_tool(tool_name, tool_input):" below adds an `elif` for another tool)*

```python
def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
```

So now with this approach, if we ever add in additional tools, we can just put in additional if checks right here. So if tool name is whatever other tool we have, we can run that particular tool function.

So we are going to very shortly come back to run tool and add in some additional tools in just a little bit. All right. So now to make use of that function, I'll come back down here. I'm going to indent that block right there.

So the try the except and the tool results. I'm going to remove the if statement and then replace get current date time right here with run tool. And I'm going to pass into it our tool request dot name and tool request dot input.

<!-- visual at 12:44 skipped: code illustration, same code as the page block "import json def run_tools(message):" under "Error Handling" below -->

There we go.

Okay. So this was a little bit of a painful refactor, but this is our run tools function. No more changes required. It's going to work pretty well.

And then we've also got our run tool function put together also working pretty well. So now the very last thing we need to do is go back down to our conversation function and make use of run tools. So here's our call to run tools right here. So run tools is now going to return our list of tool result blocks.

So I'll get tool results. I'm going to add that into my conversation history. So add user message with messages and tool results. Then outside of the while loop.

So I'm making sure that I'm outside of while. I'll return the list of messages and that's it.

<!-- visual at 13:29 skipped: code illustration, same code as the page block "def run_conversation(messages):" below -->

Okay. So now this run conversation function captures that entire loop that we discussed.

So whenever we go into a run conversation, we're going to call Claude. We're going to get back some assistant message. If the assistant message is asking for any tools, then we're going to continue on past the if statement. We're going to run those tools, get the results and add them in as a user message to our list of messages.

Then we're going to go back up to the top of the while loop again and call Claude another time with the list of tool results inside of those messages. And we're going to repeat this process over and over again until Claude doesn't ask for a tool use anymore. So now here's the point where hopefully everything's going to work. We'll do a quick test down here.

So I'm going to make a list of messages. I'll add a user message to it. And I'm going to ask Claude to do something that's going to probably require two separate tool calls. So I'm going to ask Claude what the current time is in hour, hour, minute, minute format, and then same thing for second format.

So in theory, Claude is probably going to break this up into two separate tool calls. I will then call run conversation and pass in the list of messages.

<!-- diagram from video at 14:30 -->
*(on screen at 14:30: test cell below `run_conversation`)*

```python
messages = []
add_user_message(
    messages,
    "What is the current time in HH:MM format? Also, what is the current time in SS format?"
)
run_conversation(messages)
```

I'm going to rerun all the cells inside this notebook because we have now changed a tremendous amount. So I'll do a run all.

And then we'll take a look at the response we get. So it looks like it definitely is the right answer right here, but I want to take a look at the list of messages to really understand what is happening.

<!-- diagram from video at 14:44 -->
*(on screen at 14:44: output of the test cell after "Run All": the printed text of each response, then the returned list of messages)*

```
I can help you get the current time in the requested formats. Let me fetch that for you.

The current time in HH:MM format is 11:16.
The current time in SS format (seconds only) is 30.
```

```
[{'role': 'user',
  'content': 'What is the current time in HH:MM format? Also, what is the current time in SS
format?'},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text='I can help you get the current time in the
requested formats. Let me fetch that for you.', type='text'),
   ToolUseBlock(id='toolu_013M9HM18jyBXPLTTWieH2GV', input={'date_format': '%H:%M'},
name='get_current_datetime', type='tool_use')]},
 {'role': 'user',
  'content': [{'type': 'tool_result',
    'tool_use_id': 'toolu_013M9HM18jyBXPLTTWieH2GV',
    'content': '"11:16"',
    'is_error': False}]},
 {'role': 'assistant',
  'content': [ToolUseBlock(id='toolu_01Dv5RUxjEpxCzav4ZAseRVZ', input={'date_format': '%S'},
name='get_current_datetime', type='tool_use')]},
 {'role': 'user',
  'content': [{'type': 'tool_result',
    'tool_use_id': 'toolu_01Dv5RUxjEpxCzav4ZAseRVZ',
    'content': '"30"',
    'is_error': False}]},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text='The current time in HH:MM format is 11:16.\nThe
current time in SS format (seconds only) is 30.', type='text')]}]
```

So initially we have our user message. We then get the initial response back from Claude.

It has a text block and a tool use block. So once again, a message with multiple blocks inside of it. And this is why it's so critical now to make sure that all of our code will correctly handle multiple different blocks. Inside this first message, we have a tool use block where Claude is trying to get the current time in hour, minute, format.

We then respond with a tool result. And then here's the interesting part. Claude then decides to make a second tool call back to us. So in the second tool call, we don't have a text part anymore.

Once again, highlighting the importance of correctly handling multiple different tool parts inside of a single message. Inside this second message, we've now got a tool use block where Claude is now going to try to call get current date time in seconds format. We then send the result back to Claude and then we get a final response from Claude that has just a text block that says, here's the answer to your original query. So this is a perfect result that definitely highlights every step that we just went through.

The entire process of running our conversation until we have a response that is not asking for tool use. And inside of our run tools function, the importance of taking a look at all the different blocks we get back, pulling out just the tool use blocks, and then running a tool for each of those blocks. Formulating the response into a tool results, and then sending all the different tool results back into Claude. This video has been long and probably rather confusing, but we've now got an excellent example of multi-turn tool calling.

So now the last thing for us to do inside of this project is make sure that we can support multiple different tools. We need to add in support for the add duration to date time tool and the set reminder tool as well.

### Lesson notes

Building a conversation system with tools requires implementing a loop that keeps calling Claude until it stops requesting tool usage. When Claude no longer asks for tools, that signals it has a final response ready for the user.

### Detecting Tool Requests

The key to knowing whether Claude wants to use a tool lies in the `stop_reason` field of the response message. When Claude decides it needs to call a tool, this field gets set to `"tool_use"`. This gives us a clean way to check if we need to continue the conversation loop:

```python
if response.stop_reason != "tool_use":
    break  # Claude is done, no more tools needed
```

### The Conversation Loop

The main conversation function follows a simple pattern:

```python
def run_conversation(messages):
    while True:
        response = chat(messages, tools=[get_current_datetime_schema])
        add_assistant_message(messages, response)
        print(text_from_message(response))
        
        if response.stop_reason != "tool_use":
            break
            
        tool_results = run_tools(response)
        add_user_message(messages, tool_results)
    
    return messages
```

This loop continues until Claude provides a final answer without requesting any tools.

### Handling Multiple Tool Calls

Claude can request multiple tools in a single response. The message content contains a list of blocks, and we need to process each tool use block separately:

![message.content holds a TextBlock and ToolUseBlocks for "10 + 10" and "30 + 30", each run and returned as a ToolResultBlock.](images/619afcdd851e.png)

The `run_tools` function handles this by filtering for tool use blocks and processing each one:

```python
def run_tools(message):
    tool_requests = [
        block for block in message.content if block.type == "tool_use"
    ]
    tool_result_blocks = []
    
    for tool_request in tool_requests:
        # Process each tool request...
```

### Tool Result Blocks

For each tool use block, we need to create a corresponding tool result block. These blocks have specific required fields:

![Notebook cell where run_tools calls get_current_datetime when the tool name matches, then builds a tool result block.](images/20a806103af1.png)

The tool result block must include the same ID as the original tool use block, but in the `tool_use_id` field:

```python
tool_result_block = {
    "type": "tool_result",
    "tool_use_id": tool_request.id,
    "content": json.dumps(tool_output),
    "is_error": False
}
```

### Error Handling

Robust tool execution requires handling potential errors. When a tool fails, we still need to return a tool result block, but with error information:

```python
import json

def run_tools(message):
    tool_requests = [
        block for block in message.content if block.type == "tool_use"
    ]
    tool_result_blocks = []

    for tool_request in tool_requests:
        try:
            tool_output = run_tool(tool_request.name, tool_request.input)
            tool_result_block = {
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": json.dumps(tool_output),
                "is_error": False
            }
        except Exception as e:
            tool_result_block = {
                "type": "tool_result",
                "tool_use_id": tool_request.id,
                "content": f"Error: {e}",
                "is_error": True
            }

        tool_result_blocks.append(tool_result_block)

    return tool_result_blocks
```

### Scalable Tool Routing

To support multiple tools, create a separate routing function instead of hardcoding tool names:

```python
def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    elif tool_name == "other_tool":
        return other_tool_function(**tool_input)
    # Add more tools as needed
```

This approach makes it easy to add new tools without modifying the core conversation logic.

### Complete Workflow

The complete multi-turn conversation works like this:

- Send user message to Claude with available tools
- Claude responds with text and/or tool use blocks
- Execute any requested tools and create tool result blocks
- Send tool results back to Claude as a user message
- Repeat until Claude provides a final response without tool requests

This creates a seamless experience where Claude can make multiple tool calls across several conversation turns to gather all the information needed before providing a comprehensive final answer to the user.
