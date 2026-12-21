# Multi-Turn conversations with tools

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/multi-turn-conversations-with-tools · 9 min

### Video: Multi-Turn conversations with tools

The next thing I want to show you is how to have a long-running conversation that includes tool use. You'll notice that I collapsed the cell that has our run tools implementation just to make things a little bit easier to read. And as we saw at the end of the last video, right now everything works just fine. But I want you to notice what happens if I change the original query right here.

And if I instead say something like, what is 1 plus 1? So if I run that, I will get back a response really quickly. I'll then add in the result of running tools to messages and print out messages, and let's see what happens. So in this scenario, we got back a response from the assistant that did not include any tool use requests.

So we kind of erroneously added in this completely empty message right here.

<!-- diagram from video at 00:38 -->
*(on screen at 00:38: notebook `001_tools.ipynb`; the query in the first cell was changed to `add_user_message(messages, "What is 1+1?")` and the cells were rerun; the cell `add_user_message(messages, run_tools(parts))` / `messages` prints this output, whose last entry, the empty user message, the instructor selects)*

```text
[{'role': 'user', 'content': [{'text': 'What is 1+1?'}]},
 {'role': 'assistant',
  'content': [{'text': "To answer your question about what 1+1 equals:\n\n1+1 = 2\n\nThis is a basic arithmetic calculation that equals 2. I don't need to use any tools to provide this answer since it's a simple mathematical fact."}]},
 {'role': 'user', 'content': []}]
```

In order to have a long-running conversation that includes tools, what we should really do is take a look at the stop reason that comes back inside of a response. Remember, whenever we get a response back from Claude, it's going to include a stop reason.

<!-- diagram from video at 00:55 -->
*(on screen at 00:55: slide "Stop Reason"; at the top the banner of five chevron steps "Write a tool function", "Write a JSON Schema", "Call Claude with JSON Schema", "Run Tool", "Add Tool Result and call Claude again", the last two greyed out; below it a two-column table)*

| Stop Reason | |
| --- | --- |
| “tool_use” | The model has decided that it needs to call a tool |
| “end_turn” | Model has finished generating it’s assistant message |
| “max_tokens” | The model has hit its output limit and can’t generate any more output |
| “stop_sequence” | The model has encountered one of your provided stop sequences |

We should really consider the stop reason in deciding whether or not we need to process any tool use requests.

So let's do a little refactor here. Back inside of my notebook, I'm going to first do a little bit of code cleanup. I'm going to find the example conversation we had right here. I'm going to delete that cell.

I'm going to delete this example one right here and this one right here. Next up, I'm going to go up to the very top where we have our helper functions defined. Inside of here, we can find the chat function. Now, remember, we did refactor here just a little bit ago to always return text and parts.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: the example cells at the bottom were deleted; the helper cell at the top, scrolled to the end of the `chat` function as it was before this change (the visible lines; the start of the function is above the window))*

```python
    if system:
        params["system"] = [{"text": system}]

    if tools:
        params["toolConfig"] = {"tools": tools, "toolChoice": {"auto": {}}}

    response = client.converse(**params)
    text = response["output"]["message"]["content"][0]["text"]
    parts = response["output"]["message"]["content"]

    return text, parts
```

But now, I also want to return the stop reason. And we could add in another multiple return element right here. So I could just put in stop reason if we wanted to. But that's starting to get a little bit challenging to work with.

So I'm going to change the return structure of this chat function just a little bit. First, I'm going to delete text right there. I'm still going to keep parts. And now, I'm going to return a dictionary that is going to have the list of parts.

I'm going to return a stop reason, which will come from response stop reason with a capital R. And then, I will still return text. And I'm going to do a little fix here on text at the same time. You see, what we had previously, we always tried to access the first part of a message.

And we always assumed it was a text part. That's not necessarily always going to be true. So to fix things up just a little bit, I'm going to scan through the list of parts. I'm going to find all the text parts and just join all the text together.

So I'll put in a new line. And I'm going to join on a comprehension with P, text, for P in parts, if text in P, like so. All right, so now we are getting a list of parts. We got the text and our stop reason.

We could at this point kind of just return the entire response object, but doing this pre-processing, just kind of a nice little thing to add in. Now I'm going to rerun that cell.

<!-- diagram from video at 02:50 -->
*(on screen at 02:50: the end of the `chat` function after the change: the `text = ...` line is gone and the function returns a dictionary with "parts", "stop_reason" and "text" (the page block under "Improving the Chat Function" below shows the same return statement in a shortened function))*

```python
    response = client.converse(**params)
    parts = response["output"]["message"]["content"]

    return {
        "parts": parts,
        "stop_reason": response["stopReason"],
        "text": "\n".join([p["text"] for p in parts if "text" in p])
    }
```

And now let me show you how we are going to use that improved chat function. I'm going to add a new code block here at the bottom.

And inside of here, we are going to make a new function that's going to handle a multi-turn conversation for us that involves tool use. So I'm going to make a new function called run conversation. It's going to take in a list of messages and inside of here, I'll do a while true. And I'll say result will come from calling chat with the list of messages and my list of tools right now.

So now we only have one tool schema, which is get current date time schema. Then I'm going to add assistant message to messages with result parts. So that's where we are taking all those tool use parts and potentially text parts and adding them into our message history as an assistant message. I'm then going to print out whatever result text we got back just so we can kind of monitor the conversation.

If the results stop reason is not equal to tool use, then I'm going to break out of the while loop. So in other words, if we're not asking for a tool, that means we must have hit some other reason to stop the conversation and we don't need to continue inside this while loop anymore. Otherwise, if we continue, that means that we must have a need to run some tools. So I'm going to get my tool result parts by calling run tools and pass in those parts and add that as a user message to messages.

And that's it. So now whenever we run this function, we'll pass in a list of messages. We're going to get back a result. If we have need of calling any tools, we will do so and continue inside of the while loop again.

Until we finally get a response back that does not ask us to do any kind of tool use at the very bottom here, outside of the while loop. I will return messages.

<!-- visual at 05:08 skipped: code illustration, new notebook cell with the finished `run_conversation(messages)` function, same code as the page block under "Building a Conversation Loop" below -->

So I'm going to run this and let's do a test down here. I'll ask.

Oh, we need to make our list of messages first. My mistake. I'll add a user message. Of what time is it?

And call run conversation. With the messages. So now let's test this and see how we're doing. And we should see the conversation kind of progress as Claude figures out what is going on.

Okay. So there we go. We've got first. I can help you figure out the current time.

Let me use a tool to figure out the current time for you. I then get the current time and then I see my entire log of messages right here.

<!-- diagram from video at 05:50 -->
*(on screen at 05:50: new cell `messages = []` / `add_user_message(messages, "What time is it?")` / `run_conversation(messages)`; its output: the two printed texts, then the returned list of four messages)*

```text
I can help you find out the current time. Let me get that for you.
The current time is 13:11:22 (1:11:22 PM).

[{'role': 'user', 'content': [{'text': 'What time is it?'}]},
 {'role': 'assistant',
  'content': [{'text': 'I can help you find out the current time. Let me get that for you.'},
   {'toolUse': {'toolUseId': 'tooluse_zy-hB3PlTX6su2LqdQ6vCA',
     'name': 'get_current_datetime',
     'input': {'date_format': '%H:%M:%S'}}}]},
 {'role': 'user',
  'content': [{'toolResult': {'toolUseId': 'tooluse_zy-hB3PlTX6su2LqdQ6vCA',
     'content': [{'text': '"13:11:22"'}],
     'status': 'success'}}]},
 {'role': 'assistant',
  'content': [{'text': 'The current time is 13:11:22 (1:11:22 PM).'}]}]
```

And you can absolutely go through this and just verify that we have the correct ordering of messages. We've got our original user.

We've got the tool use request. We've got the tool results being sent back to Claude. And then a final assistant message coming back that does not ask for any tools. So the nice thing about this approach is it should very easily also support questions that don't require tool use at all.

So if I ask what is one plus one, we should just about immediately see a response back. And yes, there we go.

<!-- diagram from video at 06:20 -->
*(on screen at 06:20: the same cell with the query changed to `add_user_message(messages, "What is 1+1?")` and rerun; its output: the printed text, then the returned list of two messages)*

```text
I don't need to use any tools to answer this simple math question.

1+1 = 2

This is a basic addition operation where we add the number 1 to itself, resulting in 2.

[{'role': 'user', 'content': [{'text': 'What is 1+1?'}]},
 {'role': 'assistant',
  'content': [{'text': "I don't need to use any tools to answer this simple math question.\n\n1+1 = 2\n\nThis is a basic addition operation where we add the number 1 to itself, resulting in 2."}]}]
```

All right. So this is excellent.

The last thing we really have to do to finish up this section is go through adding in multiple tools. Because right now we just have one, just adds in the current time, not super useful. So we're going to add in those last little pieces in just a moment.

### Lesson notes

Building multi-turn conversations with tool use requires handling different response types from Claude. When Claude responds, it might need to use a tool, or it might provide a direct answer. Your code needs to handle both scenarios gracefully.

### The Problem with Simple Tool Integration

If you just add tool results to every conversation, you'll run into issues. When Claude answers a simple question like "What is 1+1?", it doesn't need any tools. But if your code always tries to process tool results, you'll end up adding empty messages to your conversation history.

The solution is to check the `stop_reason` that comes back with every Claude response. This tells you why Claude stopped generating - whether it finished naturally or because it wants to use a tool.

### Stop Reasons

![Table of the four stop reasons listed below, with the workflow step bar highlighting "Call Claude with JSON Schema".](images/a461bfa198f9.png)

Claude can stop for several reasons:

- `"tool_use"` - The model wants to call a tool
- `"end_turn"` - Model finished generating its response
- `"max_tokens"` - Hit the output limit
- `"stop_sequence"` - Encountered a stop sequence you provided

### Improving the Chat Function

First, update your chat function to return more information. Instead of just returning text and parts separately, return a dictionary with everything you need:

```python
def chat(messages, tools=None, system=None, **kwargs):
    # ... existing code ...
    
    return {
        "parts": parts,
        "stop_reason": response["stopReason"],
        "text": "\n".join([p["text"] for p in parts if "text" in p])
    }
```

This approach extracts all text content from the response parts, which is more robust than assuming the first part is always text.

### Building a Conversation Loop

Create a function that handles the full conversation flow:

```python
def run_conversation(messages):
    while True:
        result = chat(messages, tools=[get_current_datetime_schema])
        
        add_assistant_message(messages, result["parts"])
        print(result["text"])
        
        if result["stop_reason"] != "tool_use":
            break
            
        tool_result_parts = run_tools(result["parts"])
        add_user_message(messages, tool_result_parts)
    
    return messages
```

This loop continues until Claude stops for a reason other than tool use. Each iteration:

1. Sends the current messages to Claude
2. Adds Claude's response to the message history
3. Checks if Claude wants to use a tool
4. If so, runs the tools and adds results back to the conversation
5. If not, exits the loop

### Testing the Implementation

This approach handles both tool-requiring and simple questions:

```python
# Tool-requiring question
messages = []
add_user_message(messages, "What time is it?")
run_conversation(messages)

# Simple question  
messages = []
add_user_message(messages, "What is 1+1?")
run_conversation(messages)
```

For time questions, Claude will use the datetime tool. For math questions, it responds directly without any tool calls. The conversation loop adapts automatically based on Claude's stop reason.

This pattern scales well when you add more tools - the same loop handles any combination of tool use and direct responses, making your conversational AI more robust and natural.
