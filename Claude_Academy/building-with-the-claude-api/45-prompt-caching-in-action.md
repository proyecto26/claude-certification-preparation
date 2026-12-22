# Prompt caching in action

> Source: https://academy.claude.com/courses/building-with-the-claude-api/prompt-caching-in-action · 7 min

### Video: Prompt caching in action

Time to get our hands dirty with prompt caching. I've created a new notebook called 003 caching. You will of course find it attached to this lecture. Inside of here you'll find a section called prompt with 6k tokens. So this is meant to serve as a system prompt. We're going to use it in a little bit. In addition, there is a tool schema section. It has several different tool schemas to find inside of it. All these different tool schemas put together total up to about 1.7k tokens.

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: notebook `003_caching.ipynb` in VS Code; four collapsed cells, shown here by their first comment line, and the last cell open)*

```python
# Load env variables and create client
# Helper functions
# Prompt with ~6k Tokens
# Tool Schemas, ~1.7k tokens

tools = [
    db_query_schema,
    add_duration_to_datetime_schema,
    set_reminder_schema,
    get_current_datetime_schema,
]
messages = []

add_user_message(messages, "what's 1+1?")

chat(messages)
```

We're going to work on updating our chat function, which is inside the cell up here called helper functions.

We're going to make sure that our chat function always enables prompt caching for our tool schemas and our system prompt by default. So let me show you how you would do that. Inside the helper function cell, I'm going to scroll down to our chat function. Here it is right here. I'm going to scroll down a little bit further and you'll notice I added in two to-do items. First, if a tools list is provided, I want to always cache the list of tools.

Secondly, if we provide a system prompt, I want to cache that as well.

<!-- diagram from video at 00:46 -->
*(on screen at 00:46: the "# Helper functions" cell, scrolled to the lower part of the `chat` function, with the two TODO comments; the lines above `params` are off screen)*

```python
    params = {
        "model": model,
        "max_tokens": 4000,
        "messages": messages,
        "temperature": temperature,
        "stop_sequences": stop_sequences,
    }

    if thinking:
        params["thinking"] = {
            "type": "enabled",
            "budget_tokens": thinking_budget,
        }

    if tools:
        # TODO: always cache tools
        params["tools"] = tools

    if system:
        # TODO: always cache the system prompt
        params["system"] = system

    message = client.messages.create(**params)
    return message
```

Remember that we can have multiple different cache breakpoints inside of a single request. So if we end up passing both a system prompt and a list of tools, we're going to set two different cache breakpoints. Let's first take care of caching our list of tools.

Now to do so, remember we need to modify the very last tool schema that we pass into Claude. We need to, in particular, add on that cache control field. So we could do something like this. We could just say tools, negative one, and then set a cache control field on it of type ephemeral, like so.

<!-- diagram from video at 01:33 -->
*(on screen at 01:33: the first TODO comment replaced by a line that changes the last tool schema in place, the version the narrator then replaces)*

```python
    if tools:
        tools[-1]["cache_control"] = {"type": "ephemeral"}
        params["tools"] = tools
```

This would definitely work, but it's not the best coding technique. You see, this will actually modify our tool schema by adding in the cache control field to it. There might be some scenario in our application where we later on decide to change the order of our tool schemas that we're passing in. And if we did so, we would then end up with multiple different cache breakpoints being set up inside of our tool schema, which might not be exactly what we desire.

So a little bit better way of doing this would be to first create a copy of our tools list. Then we will clone the last tool schema inside there and add the cache control field to it. So let me show you how to do that. I'm going to make a new variable called tools clone, which will come from calling tools.copy.

So that's going to make a total copy of the list. Next, I'm going to copy the very last tool inside there. I'm then going to add on the cache control field to the last tool schema. So that will be type ephemeral.

Then I'm going to overwrite the last element inside tools clone with the tool schema copy that I just made. Tools clone at negative one will be the last tool. And I'm going to assign my tools clone to the tools param.

<!-- visual at 02:50 skipped: code illustration, same code as the page block "Setting Up Tool Schema Caching" below (the finished `if tools:` branch with `tools_clone` and `last_tool`, indented one level inside `chat`) -->

Now, just to repeat here really quickly, all this copy logic I have inside of here, it's not strictly necessary.

It's just good practice. Again, in case we ever decide to change our list of tools at some point in time. Next up, we'll take care of the second to do. So if we pass in a system prompt, I want to make sure that we always set a cache breakpoint on it.

To do so, I'm going to remove the comment. I will replace system with a list. We're going to put inside of here a text block. So it will be a dictionary with a type of text, text of system.

And then finally a cache control type ephemeral.

<!-- visual at 03:32 skipped: code illustration, same code as the page block "System Prompt Caching" below (the finished `if system:` branch, indented one level inside `chat`) -->

And that's it. All right. So let's now run the cell.

We're going to go down to the very bottom and test out this caching that we have set up. So down here at the very bottom, I've already defined a list of tools. These are tool schemas that are defined inside the cell right above. We've also got that very large system prompt right here of code prompt.

So let's first try just passing in nothing at all. So no list of tools, no prompt whatsoever. And we're just going to see the number of tokens that are used to process the message of what's one plus one and generate a response. So if I run this, I'll get back an output and we can notice that there is a usage field inside of here.

So it looks like we sent in 14 tokens and we got 11 out.

<!-- diagram from video at 04:07 -->
*(on screen at 04:07: output of the last cell, which still ends with `chat(messages)`; run number `[30]`, 0.9s)*

```text
Message(id='msg_01TVySrgZQ2emwySFR2mS7sX', content=[TextBlock(citations=None, text='1+1 = 2',
type='text')], model='claude-3-7-sonnet-latest', role='assistant', stop_reason='end_turn',
stop_sequence=None, type='message', usage=Usage(cache_creation_input_tokens=0,
cache_read_input_tokens=0, input_tokens=14, output_tokens=11, server_tool_use=None))
```

Let's now try adding in our list of tools. So when I add that in and run this, we're now going to see a very different usage field. Now our usage has a cache creation input tokens of 1700.

<!-- diagram from video at 04:22 -->
*(on screen at 04:22: the last line of the cell changed to the call below, and its output; run number `[31]`, 2.1s; "cache_creation_input" is selected with the mouse)*

```python
chat(messages, tools=tools)
```

```text
Message(id='msg_01Q6UQ5GYYtMP123rbeGNPXX', content=[TextBlock(citations=None, text='The
question "what\'s 1+1?" is a basic arithmetic calculation. The answer is 2.\n\nThis is a
simple mathematical addition that doesn\'t require using any of the specific tools available
in this environment. If you have other questions or need assistance with database queries,
datetime calculations, or setting reminders, I\'d be happy to help with those using the
appropriate tools.', type='text')], model='claude-3-7-sonnet-latest', role='assistant',
stop_reason='end_turn', stop_sequence=None, type='message',
usage=Usage(cache_creation_input_tokens=1773, cache_read_input_tokens=0, input_tokens=152,
output_tokens=80, server_tool_use=None))
```

That means that Claude has seen that we want to do cache our schemas. So it has written into the cache a total of about 1700 tokens. So now if we make a follow-up request immediately without changing anything about it, we'll see that we are now going to read a certain number of tokens out of our cache.

So now we've got a cache read of 1700.

<!-- diagram from video at 04:42 -->
*(on screen at 04:42: the same cell run again without changes; run number `[32]`, 1.8s; part of "cache_read_input_tokens" is selected)*

```text
Message(id='msg_01MworVhN4ApVej7xs3wkMbQ', content=[TextBlock(citations=None, text="I don't
need to use any specialized tools to answer this simple arithmetic question.\n\n1+1 =
2\n\nThis is a basic addition problem that doesn't require database queries, datetime
manipulation, or reminders. Is there anything else I can help you with?", type='text')],
model='claude-3-7-sonnet-latest', role='assistant', stop_reason='end_turn',
stop_sequence=None, type='message', usage=Usage(cache_creation_input_tokens=0,
cache_read_input_tokens=1773, input_tokens=152, output_tokens=58, server_tool_use=None))
```

That means that we have successfully stored our schemas inside of a cache and then retrieve them at some point in time in the future. Now, if we change our user message here in any way, maybe by deleting that question mark at the end and then rerun this, we are still going to read out of the cache because remember the caching order is the list of tools, then our system prompt, and then our different messages.

So we'll still read out of the cache like so.

<!-- diagram from video at 05:05 -->
*(on screen at 05:05: the question mark removed from the user message, and the new output; run number `[33]`, 2.5s)*

```python
add_user_message(messages, "what's 1+1")
```

```text
Message(id='msg_013d7LXcyo1ikdmtaeQwnnmc', content=[TextBlock(citations=None, text='To answer
a basic arithmetic question like "what\'s 1+1", I don\'t need to use any of the available
tools. This is a simple calculation I can answer directly:\n\n1+1 = 2\n\nThis is a fundamental
arithmetic operation where we\'re adding the number 1 to itself, which equals 2.',
type='text')], model='claude-3-7-sonnet-latest', role='assistant', stop_reason='end_turn',
stop_sequence=None, type='message', usage=Usage(cache_creation_input_tokens=0,
cache_read_input_tokens=1773, input_tokens=151, output_tokens=72, server_tool_use=None))
```

However, if we change any of our tools in any way whatsoever, we're going to invalidate the cache. So if I go up to my list of tools, I'm going to change the description on the very first tool. I'm going to remove the S on the word adds.

So now it's just add a specified duration.

<!-- diagram from video at 05:22 -->
*(on screen at 05:22: the "# Tool Schemas, ~1.7k tokens" cell opened; the first word of the first description was changed from "Adds" to "Add"; long lines run past the right edge of the window, marked with … here, and the cell continues below)*

```python
# Tool Schemas, ~1.7k tokens
from anthropic.types import ToolParam

add_duration_to_datetime_schema = ToolParam(
    {
        "name": "add_duration_to_datetime",
        "description": "Add a specified duration to a datetime string and returns the resulting…
        "input_schema": {
            "type": "object",
            "properties": {
                "datetime_str": {
                    "type": "string",
                    "description": "The input datetime string to which the duration will be add…
```

Now, if I rerun the cell, I've changed my tool schema. And that means that the cache breakpoint that we have applied to all of our different tools is no longer going to apply. If I run the very bottom cell again, we'll see an updated value of usage.

So now we're going to have a cache write once again.

<!-- diagram from video at 05:40 -->
*(on screen at 05:40: the last cell run again after the tool schema change; run number `[35]`, 2.6s)*

```text
Message(id='msg_019sXbeCDUku1hBrMNUuHetZ', content=[TextBlock(citations=None, text='The
question "what\'s 1+1" is a simple arithmetic calculation. The answer is 2.\n\nThis is a basic
mathematical addition that doesn\'t require any of the specific tools I have available. The
tools I have access to are for database queries, datetime operations, setting reminders, and
getting the current date and time - none of which are needed to answer this arithmetic
question.', type='text')], model='claude-3-7-sonnet-latest', role='assistant',
stop_reason='end_turn', stop_sequence=None, type='message',
usage=Usage(cache_creation_input_tokens=1772, cache_read_input_tokens=0, input_tokens=151,
output_tokens=82, server_tool_use=None))
```

So we're no longer reading. We're now back to writing because we have sent in a list of tools that as far as Claude is concerned is completely different. All right.

So now let's try adding in our system prompt. I'm going to go to our chat function and I'll add in system code prompt. So now when we make this request, remember the order of caching. It is tools, then the system prompt, and then our list of messages.

Because we are leaving our list of tools completely identical, but we are changing the system prompt, I would expect to see a partial cache read and then a cache write at the same time. The cache read that we're going to see is because we are making use of the same list of tools. And the cache write is going to because we are setting up a new cache breakpoint by sending in this new prompt.

So I'm going to run this. And now we should see a, there we go, a cache read of 1700 and a cache write of 6.3.

<!-- diagram from video at 06:30 -->
*(on screen at 06:30: the call with the system prompt added, and its output; run number `[36]`, 1.9s; "cache_read_input_tokens=1772," is selected with the mouse)*

```python
chat(messages, tools=tools, system=code_prompt)
```

```text
Message(id='msg_019RxhDv9BPfrgQhyug5Wjbf', content=[TextBlock(citations=None, text="That's a
simple mathematical calculation. 1+1 equals 2.", type='text')], model='claude-3-7-sonnet-
latest', role='assistant', stop_reason='end_turn', stop_sequence=None, type='message',
usage=Usage(cache_creation_input_tokens=6332, cache_read_input_tokens=1772, input_tokens=147,
output_tokens=19, server_tool_use=None))
```

Now, just like our list of tools, if we go up to our system prompt and we change this prompt in any way, maybe by just removing the word builder at the very end here and then rerunning that cell.

<!-- diagram from video at 06:42 -->
*(on screen at 06:42: the "# Prompt with ~6k Tokens" cell opened; the word "Builder" at the end of the first heading is selected, about to be deleted; long lines run past the right edge of the window, marked with … here, and the prompt continues below)*

```python
# Prompt with ~6k Tokens
code_prompt = """
# Javascript Code Generator for Document Analysis Flow Builder

You are an expert Javascript code generator. Your specialty is creating code for a document ana…

Your Goal: Generate functional Typescript code that defines both the logic and user interface f…

Think of this as writing code for a very specific, constrained platform.  Standard web developm…

## Constraints and Environment Details:

1. Sandboxed Javascript (QuickJS) Environment:

Your code operates within a QuickJS sandbox.  This means you have a restricted set of pre-defin…
```

Now, once again, as far as Claude is concerned, if we send in another request, this will be a completely different system prompt. So we are going to lose out on all the cache data we had previously around the system prompt. So now I'll send this again, and we will once again see a cache read of about 1.7. There we go.

And then we are once again writing this brand new system prompt. So that's another 6.3.

<!-- diagram from video at 07:06 -->
*(on screen at 07:06: the last cell run again after the prompt change; run number `[38]`, 1.8s; "cache_creation_input_tokens=6331," is selected with the mouse)*

```text
Message(id='msg_01W9BHiw7UVm1JbLHWFyrp7S', content=[TextBlock(citations=None, text="The answer
to 1+1 is 2.\n\nThis is a basic arithmetic addition. Is there anything else you'd like to know
or any specific document analysis workflow you'd like me to help you create?", type='text')],
model='claude-3-7-sonnet-latest', role='assistant', stop_reason='end_turn',
stop_sequence=None, type='message', usage=Usage(cache_creation_input_tokens=6331,
cache_read_input_tokens=1772, input_tokens=147, output_tokens=47, server_tool_use=None))
```

All right, my friends, that is prompt caching. Again, you're going to very often use prompt caching anytime you are sending in identical content, either in the form of the same list of messages, the same tool schemas, or the same system prompt.

<!-- diagram from video at 07:20 -->
*(on screen at 07:20: the slide "Prompt Caching" from the previous lessons, shown for the last seconds of the video; bullets on the left with the words set in bold or italics on the slide marked the same way here, and the diagram below on the right)*

- **Requests that use cached content are cheaper and faster to execute**
- Initial request will *write* to the cache
- Follow up requests can *read* from the cache
- Cache lives for one hour
- **Only useful if you’re repeatedly sending the same content** (but this happens *extremely* frequently)

<!-- diagram from video at 07:20 -->
```mermaid
flowchart LR
    subgraph IR["Initial Request"]
        P1["Please<br/>summarize this..."]
    end
    P1 --> W1
    subgraph C1["Claude"]
        W1["Work done to<br/>process message"]
    end
    subgraph K1["Cache"]
        H1["Write processing<br/>work here"]
    end
    subgraph FR["Follow up Request"]
        P2["Please<br/>summarize this..."]
    end
    P2 --> H2
    subgraph C2["Claude"]
        H2["Read previously<br/>processed work here"]
    end
    subgraph K2["Cache"]
        W2["Work done to<br/>process message"]
    end
```


### Lesson notes

The notebooks for this course aren't available here.

Prompt caching is a powerful optimization feature that makes your API requests both faster and cheaper when you're repeatedly sending the same content to Claude. Let's explore how to implement it effectively in your applications.

### How Prompt Caching Works

When you enable prompt caching, the first request writes content to a cache with a 5-minute default lifetime, and each time the cached content is used, that window refreshes at no extra cost. If you need a longer window, you can opt into a 1-hour cache duration for an additional cost. Follow-up requests read from this cache instead of processing the same content again. This is particularly valuable when you're sending:

- Large system prompts (like a 6K token coding assistant prompt)
- Complex tool schemas (like detailed definitions for several tools)
- Repeated message content

The key insight is that caching only helps if you're repeatedly sending identical content - but in many applications, this happens extremely frequently.

### Setting Up Tool Schema Caching

To cache your tool schemas, you need to add a cache control field to the last tool in your list. Here's the proper way to do it without modifying your original tool definitions:

```python
if tools:
    tools_clone = tools.copy()
    last_tool = tools_clone[-1].copy()
    last_tool["cache_control"] = {"type": "ephemeral"}
    tools_clone[-1] = last_tool
    params["tools"] = tools_clone
```

This approach creates copies of both the tools list and the last tool schema before adding the cache control field. While you could directly modify `tools[-1]["cache_control"]`, the copying approach prevents issues if you later reorder your tools.

### System Prompt Caching

For system prompts, you need to structure them as a text block with cache control:

```python
if system:
    params["system"] = [
        {
            "type": "text",
            "text": system,
            "cache_control": {"type": "ephemeral"}
        }
    ]
```

This converts your system prompt from a simple string into a structured format that supports caching.

### Understanding Cache Behavior

When you run requests with caching enabled, you'll see different usage patterns in the response:

- **First request:** `cache_creation_input_tokens` shows how many tokens were written - Claude writes to cache
- **Follow-up requests:** `cache_read_input_tokens` shows the same number of tokens read back - Claude reads from cache
- **Changed content:** New cache creation tokens appear

The cache is extremely sensitive - changing even a single character in your tools or system prompt invalidates the entire cache for that component.

### Cache Ordering and Breakpoints

You can set multiple cache breakpoints in a single request. The order matters:

1. Tools (if provided)
2. System prompt (if provided)
3. Messages

If you change your system prompt but keep the same tools, you'll see a partial cache read (for tools) and a cache write (for the new system prompt). You only get that partial read when the tools alone reach the minimum length, because a cache breakpoint whose content up to that point is under the minimum doesn't write anything. This granular caching means you only pay for processing the parts that actually changed.

### Practical Considerations

Prompt caching is most effective when you have:

- Consistent tool schemas across requests
- Stable system prompts
- Applications that make multiple requests with similar context

Remember that the default cache lasts 5 minutes (refreshed on each use), with a 1-hour option available at additional cost, so it's designed for applications with relatively frequent API usage rather than long-term storage.
