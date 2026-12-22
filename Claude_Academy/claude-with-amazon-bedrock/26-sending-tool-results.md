# Sending tool results

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/sending-tool-results · 7 min

### Video: Sending tool results

On to the very last step. We are going to take that list of tool result parts that we just generated, add them all into a user message, and then take the entire conversation history and send it all off to Claude.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    subgraph STEPS[" "]
        direction LR
        S1["Write a tool function"] ~~~ S2["Write a JSON Schema"] ~~~ S3["Call Claude with JSON Schema"] ~~~ S4["Run Tool"] ~~~ S5["Add Tool Result and call Claude again"]
    end
    subgraph OS["Our Server"]
        R["We run code to get that extra data"]
    end
    subgraph MSG[" "]
        direction TB
        M1["User Message<br/>Text Part: “What time is it?”"]
        M2["Assistant Message<br/>Text Part: “I can help you find out the current time. Let me find that for you”<br/>ToolUse Part: toolUse data"]
        M3["User Message<br/>ToolResult Part: toolResult data"]
    end
    R --> C["Claude"]
```

*(on screen: the steps are chevrons in this order; there are no arrows between them)*

So let's go back over to our notebooks and test this out really quickly. First, I'm going to scroll up to the cell right above.

Now right up here, we called chat and we got our list of parts, but we never actually added them into our message history. So in other words, right now, we do not have this part of the conversation inside of our list of messages.

<!-- diagram from video at 00:26 -->
*(on screen at 00:26: the same slide slides in over the notebook; the "Assistant Message" table ("Text Part" and "ToolUse Part" rows) is outlined with a selection box, nothing else changes)*

So I'm going to fix that really quickly. I will add in a add assistant message and put in the big list of parts.

I'm then going to rerun that cell.

<!-- diagram from video at 00:42 -->
*(on screen at 00:42: notebook `001_tools.ipynb`, the cell that calls `chat`, now with a new last line `add_assistant_message(messages, parts)`; the cell is being rerun)*

```python
messages = []

add_user_message(messages, "What time is it?")

text, parts = chat(messages, tools=[get_current_datetime_schema])

add_assistant_message(messages, parts)
```

Okay. Next up, I'm going to go down. In the cell that we were just working in a moment ago, we had a call to run tools.

Now it's really fine to leave that in there, but I only have it in there for debug purposes. So I'm going to remove that call just to clean up my code in here. And then underneath, I'm going to take a look at messages and just verify that I do in fact have the original user message along with the follow-up assistant that has the tool use request. And there it is right there.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: the debug call `run_tools(parts)` under the `run_tools` function has been removed; a new cell containing only `messages` prints the history (cell output shown here): the user message and the assistant message with its text part and toolUse part)*

```text
[{'role': 'user', 'content': [{'text': 'What time is it?'}]},
 {'role': 'assistant',
  'content': [{'text': 'I can check the current time for you. Let me retrieve that information.'},
   {'toolUse': {'toolUseId': 'tooluse_YgXKBs2PQKicYzzR3x-40g',
     'name': 'get_current_datetime',
     'input': {'date_format': '%Y-%m-%d %H:%M:%S'}}}]}]
```

So that definitely looks good. Next up, I'm going to add in a new code cell and call add user message. And to my list of messages, I'm going to pass in run tools with all the parts that we got out of our initial response.

<!-- visual at 01:27 skipped: code illustration, new notebook cell `add_user_message(messages, run_tools(parts))`, same code as the page block under "Adding Tool Results to the Conversation" below -->

So this is where we are going to run all those individual tools and it's going to generate our list of tool result parts.

And we're going to add those all into our conversation history inside of a user message.

<!-- diagram from video at 01:36 -->
*(on screen at 01:36: the same slide again; this time the last table, "User Message" / "ToolResult Part" / "toolResult data", is outlined with a selection box)*

So once again, I'm going to run the cell and print out messages. So now I should see I've got my user, the assistant and user. And inside the assistant, I have my tool use requests.

And inside the user message, I have my tool result responses.

<!-- diagram from video at 01:53 -->
*(on screen at 01:53: the cell is now `add_user_message(messages, run_tools(parts))` followed by a line `messages`; its output (shown here) has three messages: user, assistant (toolUse) and user (toolResult))*

```text
[{'role': 'user', 'content': [{'text': 'What time is it?'}]},
 {'role': 'assistant',
  'content': [{'text': 'I can check the current time for you. Let me retrieve that information.'},
   {'toolUse': {'toolUseId': 'tooluse_YgXKBs2PQKicYzzR3x-40g',
     'name': 'get_current_datetime',
     'input': {'date_format': '%Y-%m-%d %H:%M:%S'}}}]},
 {'role': 'user',
  'content': [{'toolResult': {'toolUseId': 'tooluse_YgXKBs2PQKicYzzR3x-40g',
     'content': [{'text': '"2025-04-03 12:54:00"'}],
     'status': 'success'}}]}]
```

So now the very last thing we have to do is just take this list of messages and send it all off to Claude. So I'm going to add one more cell down here. And I'll get text and parts from calling chat with messages.

And when we do this follow-up, we do have to include all the original tool schemas as well. If we don't include those tool schemas, Claude will end up being really confused and say, hey, wait a minute. I tried to call some tool named get current date time, but where's the actual definition for that? So we need to make sure that we include that same list of schemas.

So in other words, this right here, I'm going to copy that and just make sure that I added in. And then finally, I will print out text and run this and we'll see what we get. And hey, it worked.

<!-- diagram from video at 02:50 -->
*(on screen at 02:50: last cell: the line `text, parts = chat(messages, tools=[get_current_datetime_schema])` (same as the page block under "Final Call to Claude" below) followed by a line `text`; only the cell output is shown here)*

```text
'The current date and time is 2025-04-03 12:54:00.'
```

So I was able to print out the current date and time.

Now, as we said at the very start of this series of videos, well, Claude already knows the current date, but it doesn't know the time. And so this is evidence that our tool is working absolutely correctly. We are 100% getting our time in there.

### Lesson notes

Now we're at the final step of the tool use workflow. After running our tools and getting the results, we need to send everything back to Claude so it can provide a complete response to the user.

![Our server sends Claude "What time is it?", the assistant text and tool use part, then a user message with the tool result.](images/d86caccabc4e.png)

The process is straightforward: take all the tool result parts we generated, package them into a user message, and send the entire conversation history back to Claude along with the original tool schemas.

### Adding the Assistant Message

First, we need to make sure our conversation history is complete. After Claude's initial response with the tool use request, we need to add that response to our message history using `add_assistant_message()`.

![The assistant message, holding a text part and a toolUse part, highlighted in the history our server sends to Claude.](images/324a7d4f8396.png)

This ensures we have the complete conversation flow: user question → assistant tool request → tool results → final assistant response.

### Running Tools and Creating Tool Results

The `run_tools()` function processes all the tool use requests from Claude's response and creates properly formatted tool result parts. Each tool result includes:

- The tool use ID (matching the original request)
- The actual output from running the tool
- A status indicating success or error

![Notebook code calling run_tool in a try block and putting json.dumps of the output, or the error text, into each toolResult.](images/c79e6ca88e19.png)

The function handles both successful tool executions and errors gracefully, wrapping everything in the correct JSON structure that Claude expects.

### Adding Tool Results to the Conversation

Once we have our tool results, we add them to the conversation using `add_user_message()`:

```python
add_user_message(messages, run_tools(parts))
```

This creates a user message containing all the tool result parts. The conversation now has the complete back-and-forth needed for Claude to provide a final response.

![The printed messages list has three messages, ending in a user tool result "2025-04-03 12:54:00" with status "success".](images/77b78dbac304.png)

### Final Call to Claude

The last step is sending everything back to Claude. This requires two important elements:

- The complete message history (user → assistant → user)
- The original tool schemas

```python
text, parts = chat(messages, tools=[get_current_datetime_schema])
```

Including the tool schemas is crucial. Without them, Claude would be confused about the tool references in the conversation history and wouldn't understand what `get_current_datetime` actually does.

![The messages list ends with the tool result "2025-04-03 12:54:00" and status "success", then the cell calls chat again.](images/a4ccdcec50f5.png)

### Success

When everything works correctly, Claude receives the tool results and can provide a complete, informed response. In our example, Claude successfully retrieved the current time and formatted it in a natural response: "The current date and time is 2025-04-03, 12:54:00."

This demonstrates that our tool integration is working properly. While Claude knows the current date, it doesn't have access to real-time information like the exact current time - which is exactly what our tool provided.

The complete tool use cycle is now working: Claude requests a tool, we execute it, return the results, and Claude incorporates that information into its final response to the user.
