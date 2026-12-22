# Multi-turn conversations with tools

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/multi-turn-conversations-with-tools · 10 min

### Video: Multi-turn conversations with tools

We've now gone through an example of wiring up one single tool to Claude, but as a reminder, the goal of this project is to wire up multiple different tools to Claude, so we want to have three different tools in total.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    subgraph T["Tools We Need"]
        A["Get the current date time<br/>Claude needs to know the current date and time"]
        B["Add duration to date time<br/>Claude isn’t perfect with date time addition"]
        C["Set a reminder<br/>Need a way to set a reminder"]
    end
```

I want to think about what's going to happen inside of our code when we wire up three different tools to Claude, so let's go through a quick example. Let's imagine that we submit a user message to Claude asking it what day is 103 days from today. Now, to answer this, Claude needs to use two separate tools. First, it needs to use getCurrentDateTime to figure out what the current date is, and then it needs to use addDurationToDateTime to add 103 days to that.

So here's what's going to go on behind the scenes. Initially, Claude is going to immediately respond back to us with a tool use block asking us to call getCurrentDateTime. We will call that function and then respond back to Claude telling it what the current date is. After that, Claude is going to realize that it doesn't quite have enough information to answer the user's original question.

It now needs to take the current date and add 103 days to it. So Claude is then going to respond to us with another separate tool use block asking us to call addDurationToDateTime. We will call it and then pass the response back on to Claude. And now Claude has enough information to respond to our actual query.

<!-- diagram from video at 01:08 -->
```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: User Message: What day is 103 days from today?
    C->>S: Assistant Message, ToolUse Block: Request to call get_current_datetime
    S->>C: User Message, ToolResult Block: Result of get_current_datetime
    Note right of C: Claude realizes it doesn’t have enough info to answer yet!
    C->>S: Assistant Message, ToolUse Block: Request to call add_duration_to_datetime
    S->>C: User Message, ToolResult Block: Result of add_duration_to_datetime
    Note over S,C: Note: Omitting full message history for clarity
```

Now here's why I am showing you this example in particular. If we are getting our input for our original user message from an actual user, like an actual person, we can't always predict exactly what they are going to be asking of Claude. So a user might ask some wild query that's going to require multiple different tool calls in order to actually answer. So when we add tool calling into our application, we really need to allow for this kind of situation.

Whenever we submit some query to Claude, we need to assume that Claude might want to use multiple tools in a row. And whenever Claude responds to us, we need to take a look at the response and see if Claude is asking to use a tool. If it isn't, then we know that we have a final response that we can finally deliver back to our user.

<!-- diagram from video at 01:33 -->
```mermaid
sequenceDiagram
    participant A as Client App
    participant S as Our Server
    participant C as Claude
    A->>S: What day is 103 days from today?
    S->>C: User Message: What day is 103 days from today?
    S<<->>C: Repeat back and forth until Claude stops asking for tool calls
    C->>S: No more tools required! Final answer is ready!
    S->>A: March 18th is 103 days
```

Here's a pseudocode example of how we might implement this.

We could make a function called something like run conversation that would take in an initial list of messages. Then inside of a while loop, we'll reach out to Claude, get a response back. We'll then take a look at that response. And if Claude is not asking for a tool use, then we know that we have some response we're ready to send back to a user.

Otherwise, if Claude does want to use a tool, we can run the tool, get the resulting tool result blocks, add them into a user message, and then run Claude all over again.

<!-- diagram from video at 01:50 -->
*(on screen at 01:50: slide "Conversation with tools", bullets on the left; the code panel on the right is the pseudo code of the page block "def run_conversation(messages):" below, except for the two lines shown here: the slide calls `add_user_message` where the page has `add_assistant_message(messages, response)`, and leaves out `messages` where the page has `add_user_message(messages, tool_result_blocks)`)*

- Provide an initial list of messages
- Feed messages into Claude
- **If Claude isn’t asking for a tool use**, then we must have a final answer to send back to our user
- **If Claude wants to use a tool**, then we will run the tool, put the results into a user message, and run Claude again

```python
        add_user_message(messages, response)
```

```python
        add_user_message(tool_result_blocks)
```

Still inside of the while loop in the remainder of this video, we are going to spend some time to refactor our notebook to build up a function just like this. So we are going to build out a function like run conversation. That's going to go through the exact same series of operations in order to put this function together.

However, we are going to have to do a little bit of work. We're going to have to do a little bit of a refactor on our add user message and add assistant message helpers and the chat function as well. I've put together a list of all the things that we're going to do inside of our notebook to get ready for defining this run conversation function.

<!-- diagram from video at 02:47 -->
```mermaid
flowchart TD
    T["Tool Use Improvements"]
    A["Ensure ‘add_user_message’ and ‘add_assistant_message’ can handle multiple message blocks"] ~~~ B["Allow ‘chat’ to receive a list of tools. Also, return the full generated message, not text"]
    B ~~~ C["Add a ‘text_from_message’ function to extract all text from text blocks from a message"]
    C ~~~ D["Add support for multiple tool calls in a conversation"]
```

*(on screen: the steps are stacked boxes with one arrow running down beside them, first to last; there are no arrows between consecutive boxes)*

In step one, we are going to upgrade our add user message and add assistant message helper functions so that they can better deal with multiple message blocks.

Remember that whenever we start working with tools, we are going to get back responses from Claude that might have multiple different blocks inside them.

<!-- diagram from video at 03:02 -->
*(on screen at 03:02: the sequence diagram from the previous video, under the step bar "Write a tool function", "Write a JSON Schema", "Call Claude with JSON Schema", "Run Tool", "Add Tool Result and call Claude again")*

```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    C->>S: Assistant Message<br/>Text Block: Sure, I can look that up for you<br/>ToolUse Block: ~Request to call a tool~
    S->>C: Tool Schema: Helps Claude understand how to call our tool functions<br/>User Message, Text Block: Whats the current time?<br/>Assistant Message, Text Block: Sure, I can look that up for you<br/>Assistant Message, ToolUse Block: ~Request to call a tool~<br/>User Message, ToolResult Block: ~Result of function call~
```

And at present, our add user message and add assistant message helper functions are entirely set up, always assuming that we are always working with a plain text block and nothing else. So let's take care of that back inside of our notebook right away. Back over here, I'm still inside of the exact same notebook we have been working on.

I just deleted a couple of the cells at the bottom that had some of the example tool calls just so you can better see what I'm doing on the screen. All right, so I'm going to expand the helper function cell. I'm going to find add user message and add assistant message. So once again, right now, we are assuming that we are always getting back some piece of text and we are assigning that directly to the content property.

<!-- diagram from video at 03:40 -->
*(on screen at 03:40: notebook `001_tools.ipynb`, the helper functions cell before the change)*

```python
# Helper functions
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)


def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)
```

So now we want to allow for a little bit more flexibility here. So here's how we are going to do it. At the top of the cell, I'm going to add an import from anthropic dot types. I will import message then I'm going to rename the second argument right here.

Instead of text, I'm going to call it message. I'm going to expand this dictionary like so, and I'm going to update text to be message dot content. If is instance message capital M message, else message. And then I'm going to repeat the same refactor on add assistant message as well.

So down here, I'm going to rename that to message. I will expand the dictionary and then to save time, I will copy that statement right there to right there.

<!-- diagram from video at 04:32 -->
*(on screen at 04:32: the two helpers after the change; same code as the page block "from anthropic.types import Message" below, except that on screen both "content" lines end with a trailing comma)*

```python
        "content": message.content if isinstance(message, Message) else message,
```

All right. So now I'm going to rerun the cell and I'll show you what this refactor is going to do for us.

So back down here, I'm going to add in a quick example call like so. So I'm just asking Claude to print out the current time in our minute second format and I'm providing our get current date time tool.

<!-- diagram from video at 04:52 -->
*(on screen at 04:52: new cell at the bottom of the notebook)*

```python
messages = []

add_user_message(messages, "Whats the current time in HH:MM:SS format?")
response = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=messages,
    tools=[get_current_datetime_schema]
)

response
```

I'm then going to print out the message or response we get back. So if I run this, we'll see that we get the usual message like so.

And inside there is the content property that has both a text block and a tool use block.

<!-- diagram from video at 05:00 -->
*(on screen at 05:00: output of the cell)*

```
Message(id='msg_01BHuUnnQ6L5qEzLXoAcCMxL', content=[TextBlock(citations=None, text='I can get
the current time in HH:MM:SS format for you using the get_current_datetime tool.',
type='text'), ToolUseBlock(id='toolu_01FmCeEPKCsybHrCW4pd3NF9', input={'date_format':
'%H:%M:%S'}, name='get_current_datetime', type='tool_use')], model='claude-3-7-sonnet-
20250219', role='assistant', stop_reason='tool_use', stop_sequence=None, type='message',
usage=Usage(cache_creation_input_tokens=0, cache_read_input_tokens=0, input_tokens=613,
output_tokens=88))
```

So now to very easily add this in to my message history as a assistant message, I would call add assistant message with messages. And then I can now put in that entire response, the entire message that I just got back. So I'll call that and then print out messages on the next cell down.

And there we go. I've got my entire message history being built up.

<!-- diagram from video at 05:24 -->
*(on screen at 05:24: the last line of the cell replaced by this call, a new cell `messages` below it, and its output)*

```python
add_assistant_message(messages, response)
```

```python
messages
```

```
[{'role': 'user', 'content': 'Whats the current time in HH:MM:SS format?'},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text="I'll get the current time in HH:MM:SS format for
you.", type='text'),
   ToolUseBlock(id='toolu_01A1xexWKLqcpTmd7FMwXSYg', input={'date_format': '%H:%M:%S'},
name='get_current_datetime', type='tool_use')]}]
```

Another way that I could run this is to put in response dot content like so. This will work just as well.

So if I do that and then print out messages, I still get the correct thing.

<!-- diagram from video at 05:37 -->
*(on screen at 05:37: the call changed to `response.content`, both cells re-run, output of `messages`)*

```python
add_assistant_message(messages, response.content)
```

```
[{'role': 'user', 'content': 'Whats the current time in HH:MM:SS format?'},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text='I can get the current time for you in HH:MM:SS
format. Let me fetch that for you.', type='text'),
   ToolUseBlock(id='toolu_01XifoZeN5JKTL4fJxL1xHU4', input={'date_format': '%H:%M:%S'},
name='get_current_datetime', type='tool_use')]}]
```

And then of course, if I want to, I could always put in a plain string here as well. And print out messages. And we'll see that, yep, still building up that response history.

<!-- diagram from video at 05:45 -->
*(on screen at 05:45: the call changed to a plain string, both cells re-run, output of `messages`)*

```python
add_assistant_message(messages, "response from ai")
```

```
[{'role': 'user', 'content': 'Whats the current time in HH:MM:SS format?'},
 {'role': 'assistant', 'content': 'response from ai'}]
```

So now we have a much more flexible helper function in add user message and add assistant message. We could put in a plain string or a list of blocks or an entire message and it will just store the thing for us. This is going to make dealing with a message that has some tool use blocks inside of it much easier down the line. On to step two of our refactor.

We are going to update the chat function to receive a list of tool schemas. And we'll take that list of schemas and pass it through to the client messages create function call. In addition, from the chat function, we are no longer going to return plain text out of the first block that comes inside of the assistant message. Instead, we will return the entire message that we got back from Claude.

Once again, this is because we are now anticipating getting back responses from Claude that have multiple blocks inside them. And at present, our chat function is always assuming that we are only ever getting back one block, just a single text block and nothing else. So back over here, here's the chat function. I'm going to add in a tools that will be defaulted to be none.

And then we are going to wire it up in the same way that we did system right here. So we'll say if there are any tools that were passed in, we will add that in as the tools parameter. Next up, I'm going to go down to the return statement. So right here, as I just mentioned a moment ago, our chat function is currently set up, assuming that we're always going to get back a single block from Claude.

And that the block is always going to be a text block. That's why we have this code right here. We are making a really big assumption that we're always getting back that one single block. And it's always going to contain some text because we are now making use of tools.

That is no longer the case. We might get back a message that has multiple blocks inside of it. So multiple entries inside of this content list. One of them might be a text block, but we don't necessarily have a guarantee.

So rather than always making this assumption, I'm now going to return the entire message.

<!-- visual at 07:42 skipped: code illustration, same code as the page block "def chat(messages, system=None, temperature=1.0, stop_sequences=[], tools=None):" below -->

This is going to be a little bit less convenient for us because now if we ever want to get access to the text, we're going to have to do a little bit more work. But it's definitely a lot safer because again, this really reflects reality. Okay, that's that.

So now on that same kind of note, we're going to now add in a little helper function. We're going to call it text from message. And the goal here is to take a look at a message, take a look at all the blocks, find all the text blocks, and just extract the text from those. So this is kind of replacing the functionality that we just removed.

It's going to make it a lot easier to extract all the text out of a given message. So I'm going to add in that helper function right underneath chat. I'll call it text from message. It's going to receive a message.

And inside of here, I'm going to return a new line that is going to join together a comprehension with block.text for block in message.content if block.type is equal to text.

<!-- visual at 08:36 skipped: code illustration, same code as the page block "def text_from_message(message):" below -->

So this is going to take a look at all the different blocks inside of a message. And if the block is a text block, then we're going to just extract the block's text and then join all the block text together and return it. So again, just a helper function to make it a little bit easier to get all the text out of a particular message.

All right, so we've taken care of most of our refactor. So now the last step, which we're going to take care of in just a moment, is add in support for multiple tool calls inside of a single conversation. So essentially, we need to implement a function like this. We need to make a function that's going to take in the list of messages and then continue calling Claude until we get back a sign that Claude doesn't want to call a tool anymore.

### Lesson notes

When building applications with multiple tools, you need to handle scenarios where Claude might need to call several tools in sequence to answer a single user question. For example, if a user asks "What day is 103 days from today?", Claude needs to first get the current date, then add 103 days to it.

![Four messages between our server and Claude, with the full message history omitted for clarity, described below.](images/b0e37c02f440.png)

This creates a multi-turn conversation pattern where Claude makes multiple tool requests before providing a final answer. Your application needs to handle this automatically.

### The Multi-Turn Tool Pattern

Here's what happens behind the scenes when Claude needs multiple tools:

1. User asks: "What day is 103 days from today?"
2. Claude responds with a tool use block requesting `get_current_datetime`
3. Your server calls the function and returns the result
4. Claude realizes it needs more information and requests `add_duration_to_datetime`
5. Your server calls that function and returns the result
6. Claude now has enough information to provide the final answer

![Diagram of the steps above as five messages between your server and Claude, using ToolUse and ToolResult blocks.](images/1af13eec2b4e.png)

### Building a Conversation Loop

To handle this pattern, you need a conversation loop that continues until Claude stops requesting tools:

```python
def run_conversation(messages):
    while True:
        response = chat(messages)

        add_assistant_message(messages, response)

        # Pseudo code
        if response isn't asking for a tool:
            break

        tool_result_blocks = run_tools(response)
        add_user_message(messages, tool_result_blocks)
        
    return messages
```

![The loop in the code above: if Claude isn't asking for a tool we have the final answer, otherwise run the tool and repeat.](images/f34e1f4fc8ab.png)

### Refactoring Helper Functions

Before implementing the conversation loop, you need to update your helper functions to handle multiple message blocks properly.

#### Updating Message Handlers

Your `add_user_message` and `add_assistant_message` functions currently assume they're always working with plain text. Update them to handle full message objects:

```python
from anthropic.types import Message

def add_user_message(messages, message):
    user_message = {
        "role": "user",
        "content": message.content if isinstance(message, Message) else message
    }
    messages.append(user_message)

def add_assistant_message(messages, message):
    assistant_message = {
        "role": "assistant",
        "content": message.content if isinstance(message, Message) else message
    }
    messages.append(assistant_message)
```

This allows you to pass in either a string, a list of blocks, or a complete message object.

#### Updating the Chat Function

Modify your chat function to accept a list of tools and return the full message instead of just text:

```python
def chat(messages, system=None, temperature=1.0, stop_sequences=[], tools=None):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences,
    }
    
    if tools:
        params["tools"] = tools
        
    if system:
        params["system"] = system
        
    message = client.messages.create(**params)
    return message
```

#### Extracting Text from Messages

Since the chat function now returns full messages instead of just text, add a helper to extract text when needed:

```python
def text_from_message(message):
    return "\n".join(
        [block.text for block in message.content if block.type == "text"]
    )
```

This function finds all text blocks in a message and joins them together, which is useful when you need to display the final response to users.

### Why These Changes Matter

These refactoring steps prepare your code for the reality of tool-enabled conversations:

- **Multiple blocks per message** - Claude's responses can contain both text and tool use blocks
- **Flexible message handling** - Your functions can now work with various message formats
- **Full message preservation** - You maintain all the information Claude provides, not just the text portions
- **Tool list support** - Your chat function can now receive and use multiple tools

With these foundations in place, you're ready to implement the full conversation loop that handles multiple tool calls automatically, creating a seamless experience where Claude can use whatever tools it needs to answer user questions completely.
