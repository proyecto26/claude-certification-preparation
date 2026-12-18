# Batch tool use

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/batch-tool-use · 9 min

### Video: Batch tool use

Now, I first want to begin by reminding you something I told you about earlier on inside this module.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart RL
    subgraph B["Batch Tool Use"]
        direction TB
        B1["Claude can natively run multiple tools at the same time, but some versions don’t take advantage of this as much as you might wish"]
        B2["You can greatly increase the chances of Claude making multiple tool calls in a single message by implementing a batch tool"]
    end
    subgraph MSG[" "]
        direction TB
        M1["User Message<br/>Text Part: “What is March 12th, 2025 + 50 days? Also, what is March 12th, 2025 + 100 days?”"]
        M2["Assistant Message<br/>ToolUse Part: Name: add_duration Input: March 12th + 50 days<br/>ToolUse Part: Name: add_duration Input: March 12th + 100 days"]
    end
    C["Claude"] --> MSG
```

Whenever Claude sends us back some tool use parts inside of a message, so essentially tool requests, there can potentially be more than one tool use part inside of one single message. So take this example I have on the right-hand side really quickly.

If I sent in an initial query of something like, what is March 12th plus 50 days, also, what is March 12th plus 100 days, then Claude, in theory, could send us back two separate tool use parts inside of one single message. The first one might try to calculate March 12th plus 50 days, and the second one, March 12th plus 100. These are two operations, or two tool calls, that are absolutely parallelizable. They can be executed at the same time without any issue whatsoever.

Now, Claude sometimes will try to do this in parallel, but it turns out that some versions of Claude don't try to call tools in parallel quite as much as you might wish. So there's a way that we can kind of trick Claude, and that is by implementing another tool called the batch tool. This is another tool that will be implemented in the exact same way as the others. That means that we still have to write out a tool spec, and we also have to make some kind of function to handle whenever that tool gets called.

Now, the easiest way to understand the batch tool is to just walk through the implementation, so let's do that right away. The first thing I want to do is show you what happens if we put in that exact query that I just wrote out inside of that diagram. So what happens if we put in that March 12th plus 50 and plus 100? If I run this, I sometimes might see two parallel calls, but almost always I'm going to see two separate calls.

So when I get some output back, if I scroll down a little bit and look at the message log, I will see in fact that I've got role of assistant right here. So this contains one tool use request where I put in March 12th plus 50 days. I then sent back a tool result, and then right underneath that is a separate second call for the same tool, this time with 100 days. So very clear that Claude did not try to parallelize these calls, even though it absolutely could.

<!-- diagram from video at 02:15 -->
*(on screen at 02:15: notebook `001_tools.ipynb`, test cell `messages = []` / `add_user_message(messages, "What is March 12th, 2025 + 50 days? Also, what is March 12th, 2025 + 100 days?")` / `run_conversation(messages)`; its printed output and the returned message log, scrolled through (lines that wrap on screen are joined here): two separate assistant toolUse messages, each followed by its own toolResult)*

```text
I'll calculate those dates for you by adding the specified durations to March 12th, 2025.

Here are the results:

- March 12th, 2025 + 50 days = Thursday, May 1st, 2025
- March 12th, 2025 + 100 days = Friday, June 20th, 2025

[{'role': 'user',
  'content': [{'text': 'What is March 12th, 2025 + 50 days? Also, what is March 12th, 2025 + 100 days?'}]},
 {'role': 'assistant',
  'content': [{'text': "I'll calculate those dates for you by adding the specified durations to March 12th, 2025."},
   {'toolUse': {'toolUseId': 'tooluse_tr-OKQM6QbiM4GzU_sXuiA',
     'name': 'add_duration_to_datetime',
     'input': {'datetime_str': '2025-03-12',
      'duration': 50,
      'input_format': '%Y-%m-%d',
      'unit': 'days'}}}]},
 {'role': 'user',
  'content': [{'toolResult': {'toolUseId': 'tooluse_tr-OKQM6QbiM4GzU_sXuiA',
     'content': [{'text': '"Thursday, May 01, 2025 12:00:00 AM"'}],
     'status': 'success'}}]},
 {'role': 'assistant',
  'content': [{'toolUse': {'toolUseId': 'tooluse_8jeEoPu5Q_exuMJ736C2Dg',
     'name': 'add_duration_to_datetime',
     'input': {'duration': 100,
      'unit': 'days',
      'datetime_str': '2025-03-12',
      'input_format': '%Y-%m-%d'}}}]},
 {'role': 'user',
  'content': [{'toolResult': {'toolUseId': 'tooluse_8jeEoPu5Q_exuMJ736C2Dg',
     'content': [{'text': '"Friday, June 20, 2025 12:00:00 AM"'}],
     'status': 'success'}}]},
 {'role': 'assistant',
  'content': [{'text': 'Here are the results:\n\n- March 12th, 2025 + 50 days = Thursday, May 1st, 2025\n- March 12th, 2025 + 100 days = Friday, June 20th, 2025'}]}]
```

All right, so now that we've seen that, yeah, it doesn't always work quite as expected, let's take a look at how we implement that batch tool. So first thing we would need is a spec. Once again, I have provided a spec for you inside of an earlier code cell. So if you scroll way up to that code cell that starts off with the date time imports, expand that thing, and then go all the way down to the bottom.

And here's the spec for the batch tool.

<!-- diagram from video at 02:46 -->
*(on screen at 02:46: the cell that starts with the datetime imports, scrolled to its end: the provided `batch_tool_schema`. It is the spec of the page block under "How the Batch Tool Works" below, written as a Python assignment, and on screen the nested keys under "items" read "types" (not "type"). The closing lines after the `}` of "invocations" are below the window)*

```python
batch_tool_schema = {
    "toolSpec": {
        "name": "batch_tool",
        "description": "Invoke multiple other tool calls simultaneously",
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "invocations": {
                        "type": "array",
                        "description": "The tool calls to invoke",
                        "items": {
                            "types": "object",
                            "properties": {
                                "name": {
                                    "types": "string",
                                    "description": "The name of the tool to invoke",
                                },
                                "arguments": {
                                    "types": "string",
                                    "description": "The arguments to the tool, encoded as a JSON string",
                                },
                            },
                            "required": ["name", "arguments"],
                        },
                    }
```

Again, I'm providing these for you because it would just be a ton of typing if we were to walk through it together. So this tool is super simple in nature. It just tells Claude that it can run other tool calls simultaneously.

And the input arguments to it is a list called invocations. Inside this list, there will be a variety of different objects, and each object is going to have the name of some other tool to invoke and the arguments to pass to it. So we need to take each of these different invocation objects. We need to loop through it.

We need to find each of the listed tools and call each one with the provided arguments. One other thing to notice here, the arguments are encoded as a JSON string. So we will have to do a little bit of JSON parsing as well. Once we call each of these different tools, we'll then assemble all the results and pass it back as though it were a single call to a single tool called the batch tool.

So let me show you how we implement that. All right. So to get started, I'm going to go to the very bottom of the notebook once again and scroll up a little bit and find where we put together all the run tools code. At the top of the cell, I'm going to find the run tool function and I'm going to add in another case here.

I'll say if tool name is batch tool, then I want to return the result of calling run batch. And I'm going to pass in the tool input. And this time I'm not going to use the splat. So I'm not going to put in the star star.

I'm just going to pass in the tool input directly.

<!-- visual at 04:16 skipped: code illustration, `run_tool` with the new branch `elif tool_name == "batch_tool":` / `return run_batch(tool_input)` added before `else:`, same code as the page block under "Adding to run_tool" below -->

I'm then going to define this new run batch function right above run tool. And this will receive that tool input argument. Then inside of here, we're going to loop over all the different invocations.

So for invocation in tool input invocations. Now remember invocation, we just saw the structure of this object or what this thing should really be inside of our tool spec. So inside of there, we should have a tool name, which will be the name property and some list of arguments, which should be invocation arguments. And remember what I told you just a moment ago, arguments is designated inside of that JSON spec as being a JSON encoded string.

So we need to parse that with a JSON load string. So now we have everything we need to run the correct tool with the appropriate arguments. We can do so by just reusing the run tool function. So watch how we're going to do this.

It's going to be going to be surprisingly simple. We'll say tool output. And that will be run tool. And we will pass in the tool name that we want to run and the arguments for it.

And then finally, we need to collect all these different tool outputs. So I'm going to make a list up here. I'll call it batch output. And I'm going to append into that.

And we will add in tool name with the tool name and the output that we got from it. And then finally down here at the bottom, I will return batch output like so.

<!-- visual at 06:01 skipped: code illustration, the finished `run_batch(tool_input)` function above `run_tool`, same code as the page block under "The run_batch Function" below -->

Okay, so that should be it. We've now got a function to run a bunch of other tools by just delegating to the function we already had.

So it was not that hard to implement. And now I'm going to rerun the cell. And let's go back down to our test function. So run conversation right here.

We just need to make sure that we add in the run batch schema. So it's actually called batch tool schema, I believe.

<!-- diagram from video at 06:28 -->
*(on screen at 06:28: `run_conversation` cell, the `chat(` call with a fourth schema, `batch_tool_schema`, in the tools list)*

```python
        result = chat(
            messages,
            tools=[
                get_current_datetime_schema,
                add_duration_to_datetime_schema,
                set_reminder_schema,
                batch_tool_schema
            ],
        )
```

There we go. And now it's time for us to do a test.

And now if we take a look at the message log output, hopefully we're going to see one single tool request. And in fact, we do. So take a look at this. It really is quite interesting.

We've got the initial user message. We then have our assistant message where it asks to use a tool. And in this case, it asks to use the batch tool. And the invocations that it wants to run.

So kind of the sub tools. It's going to be a call to add duration to date time and add duration to date time. The first one has the duration of 50. Second has 100.

<!-- diagram from video at 07:05 -->
*(on screen at 07:05: the test cell rerun (same question); the returned message log (wrapped lines joined): a single assistant toolUse for `batch_tool` with two invocations, and a single toolResult)*

```text
[{'role': 'user',
  'content': [{'text': 'What is March 12th, 2025 + 50 days? Also, what is March 12th, 2025 + 100 days?'}]},
 {'role': 'assistant',
  'content': [{'text': 'I can calculate those future dates for you by adding the specified number of days to March 12th, 2025.'},
   {'toolUse': {'toolUseId': 'tooluse_5up93AJISOC1AUf7H48-bA',
     'name': 'batch_tool',
     'input': {'invocations': [{'name': 'add_duration_to_datetime',
        'arguments': '{"datetime_str": "2025-03-12", "duration": 50, "input_format": "%Y-%m-%d", "unit": "days"}'},
       {'name': 'add_duration_to_datetime',
        'arguments': '{"datetime_str": "2025-03-12", "duration": 100, "input_format": "%Y-%m-%d", "unit": "days"}'}]}}}]},
 {'role': 'user',
  'content': [{'toolResult': {'toolUseId': 'tooluse_5up93AJISOC1AUf7H48-bA',
     'content': [{'text': '[{"tool_name": "add_duration_to_datetime", "output": "Thursday, May 01, 2025 12:00:00 AM"}, {"tool_name": "add_duration_to_datetime", "output": "Friday, June 20, 2025 12:00:00 AM"}]'}],
     'status': 'success'}}]},
 {'role': 'assistant',
  'content': [{'text': 'Here are the results of your calculations:\n\n1. March 12th, 2025 + 50 days = Thursday, May 01, 2025\n2. March 12th, 2025 + 100 days = Friday, June 20, 2025'}]}]
```

So by just adding in this tool, we've kind of trick clawed into calling multiple tools in parallel. So this is a technique that I highly recommend you keep in mind anytime that you need to run multiple tools at the same time.

### Lesson notes

Claude can natively run multiple tools at the same time, but some versions don't take advantage of this as much as you might wish. You can greatly increase the chances of Claude making multiple tool calls in a single message by implementing a batch tool.

![Claude returns one assistant message with two ToolUse parts, both add_duration: March 12th + 50 days and + 100 days.](images/76c7f6ecd92f.png)

When Claude sends back tool use parts in a message, there can be more than one tool request in a single response. For example, if you ask "What is March 12th, 2025 + 50 days? Also, what is March 12th, 2025 + 100 days?", Claude could theoretically send back two separate tool use parts - one for each calculation. These operations are completely parallelizable since they don't depend on each other.

However, Claude doesn't always try to parallelize tool calls as much as you'd expect. Instead of making both calls simultaneously, it often makes them sequentially, which is less efficient.

### How the Batch Tool Works

The batch tool is implemented just like any other tool - you need a tool specification and a function to handle when it gets called. The key idea is to create a tool that can invoke multiple other tools simultaneously.

Here's the basic structure of the batch tool specification:

```json
{
  "toolSpec": {
    "name": "batch_tool",
    "description": "Invoke multiple other tool calls simultaneously",
    "inputSchema": {
      "json": {
        "type": "object",
        "properties": {
          "invocations": {
            "type": "array",
            "description": "The tool calls to invoke",
            "items": {
              "type": "object",
              "properties": {
                "name": {
                  "type": "string",
                  "description": "The name of the tool to invoke"
                },
                "arguments": {
                  "type": "string",
                  "description": "The arguments to the tool, encoded as a JSON string"
                }
              },
              "required": ["name", "arguments"]
            }
          }
        },
        "required": ["invocations"]
      }
    }
  }
}
```

The tool takes a list of invocations, where each invocation contains the name of a tool to call and its arguments (encoded as a JSON string).

### Implementation

The batch tool implementation involves two main functions:

#### The run_batch Function

```python
def run_batch(tool_input):
    batch_output = []
    for invocation in tool_input["invocations"]:
        tool_name = invocation["name"]
        args = json.loads(invocation["arguments"])
        
        tool_output = run_tool(tool_name, args)
        batch_output.append({"tool_name": tool_name, "output": tool_output})
    
    return batch_output
```

This function loops through each invocation, extracts the tool name and arguments, calls the appropriate tool using the existing `run_tool` function, and collects all the results.

#### Adding to run_tool

You also need to add a case to your main `run_tool` function:

```python
elif tool_name == "batch_tool":
    return run_batch(tool_input)
```

Note that unlike other tools, you pass `tool_input` directly without using the splat operator (`**`), since the batch tool needs to handle the raw input structure.

### Results

When you implement the batch tool and run the same date calculation query, instead of seeing two separate tool calls in the message log, you'll see a single call to the batch tool. This single call contains both date calculations as sub-invocations, effectively parallelizing the operations.

The batch tool is particularly useful when you have multiple independent operations that can be executed simultaneously. By "tricking" Claude into using this pattern, you can significantly improve the efficiency of your tool-calling workflows.
