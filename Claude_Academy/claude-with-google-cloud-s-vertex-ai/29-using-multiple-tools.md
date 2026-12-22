# Using multiple tools

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/using-multiple-tools · 7 min

### Video: Using multiple tools

The last thing we need to do is add in the Add Duration to Date Time tool and the Set and Reminder tool. Now this is going to be a little bit anticlimactic because last video was rather challenging. This one is going to be really easy, short, and straightforward. Turns out I've already put together a lot of the code that we need for this.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Tools We Need", three cards side by side)*

| Get the current date time | Add duration to date time | Set a reminder |
| --- | --- | --- |
| Claude needs to know the current date and time | Claude isn’t perfect with date time addition | Need a way to set a reminder |

Inside of the Tools and Schemas cell, you'll find that I've already got an implementation of Add Duration to Date Time put together inside of here.

<!-- diagram from video at 00:19 -->
*(on screen at 00:19: notebook `001_tools.ipynb`, the cell "# Tools and Schemas" expanded and scrolled from its top down to the end of `add_duration_to_datetime`)*

```python
# Tools and Schemas

from datetime import datetime, timedelta


def add_duration_to_datetime(
    datetime_str, duration=0, unit="days", input_format="%Y-%m-%d"
):
    date = datetime.strptime(datetime_str, input_format)

    if unit == "seconds":
        new_date = date + timedelta(seconds=duration)
    elif unit == "minutes":
        new_date = date + timedelta(minutes=duration)
    elif unit == "hours":
        new_date = date + timedelta(hours=duration)
    elif unit == "days":
        new_date = date + timedelta(days=duration)
    elif unit == "weeks":
        new_date = date + timedelta(weeks=duration)
    elif unit == "months":
        month = date.month + duration
        year = date.year + month // 12
        month = month % 12
        if month == 0:
            month = 12
            year -= 1
        day = min(
            date.day,
            [
                31,
                29
                if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
                else 28,
                31,
                30,
                31,
                30,
                31,
                31,
                30,
                31,
                30,
                31,
            ][month - 1],
        )
        new_date = date.replace(year=year, month=month, day=day)
    elif unit == "years":
        new_date = date.replace(year=date.year + duration)
    else:
        raise ValueError(f"Unsupported time unit: {unit}")

    return new_date.strftime("%A, %B %d, %Y %I:%M:%S %p")
```

And if you scroll down, you'll see I've also got our Set Reminder function put together. Now the Set Reminder doesn't actually set a reminder or anything like that. It's just going to print out a statement that says, hey, we set a reminder at this time with some given content.

<!-- diagram from video at 00:24 -->
*(on screen at 00:24: same cell, the function right below `add_duration_to_datetime`)*

```python
def set_reminder(content, timestamp):
    print(
        f"----\nSetting the following reminder for {timestamp}:\n{content}\n----"
    )
```

I've also provided us a Add Duration to Date Time schema and a Set Reminder schema.

<!-- diagram from video at 00:37 -->
*(on screen at 00:37: same cell, the two schemas below the functions, scrolled through until 00:46; the long "description" strings run past the right edge of the cell and are cut off where "…" is written; the scroll stops inside `set_reminder_schema`, right after the "type" of "content", so the rest of that schema is not shown)*

```python
add_duration_to_datetime_schema = {
    "name": "add_duration_to_datetime",
    "description": "Adds a specified duration to a datetime string and returns the resulting da…
    "input_schema": {
        "type": "object",
        "properties": {
            "datetime_str": {
                "type": "string",
                "description": "The input datetime string to which the duration will be added. …
            },
            "duration": {
                "type": "number",
                "description": "The amount of time to add to the datetime. Can be positive (for…
            },
            "unit": {
                "type": "string",
                "description": "The unit of time for the duration. Must be one of: 'seconds', '…
            },
            "input_format": {
                "type": "string",
                "description": "The format string for parsing the input datetime_str, using Pyt…
            },
        },
        "required": ["datetime_str"],
    },
}

set_reminder_schema = {
    "name": "set_reminder",
    "description": "Creates a timed reminder that will notify the user at the specified time wi…
    "input_schema": {
        "type": "object",
        "properties": {
            "content": {
                "type": "string",
```

So all we really need to do is pass these two schemas into Claude. And we also need to make sure that if Claude ever asked to use either tool, we call the appropriate tool function. So let's get to it.

Should be pretty straightforward. First off, I'm going to find the Run Conversation function. Inside of here, I'm going to find the list of tools, and I'm going to add into it Add Duration to Date Time schema and the Set Reminder schema as well. So now Claude is aware of the existence of these two other tools.

<!-- diagram from video at 01:05 -->
*(on screen at 01:05: the `run_conversation` cell after the edit; the `chat(...)` call with the three schemas is the same code as the page block below, here it is shown inside the whole function)*

```python
def run_conversation(messages):
    while True:
        response = chat(messages, tools=[
            get_current_datetime_schema,
            add_duration_to_datetime_schema,
            set_reminder_schema
        ])

        add_assistant_message(messages, response)
        print(text_from_message(response))

        if response.stop_reason != "tool_use":
            break

        tool_results = run_tools(response)
        add_user_message(messages, tool_results)

    return messages
```

Next, all I have to do is go up a little bit here to the Run tool function. So this is the function where we're going to get a tool name and some arguments. All we have to do is find the appropriate tool function to call, call it, and return the result. So adding into this thing is really easy.

We'll just add in an elif case. So we'll check and see if the tool name is Add Duration to Date Time. And if it is, we'll return a call to Add Duration to Date Time and star, star, tool, input. I'll then repeat that for the other tool.

So the tool name is Set Reminder, return Set Reminder with tool input. And that's it.

<!-- visual at 01:54 skipped: code illustration, same code as the page block "def run_tool(tool_name, tool_input):" below (the finished `run_tool` with the two new `elif` cases, in the cell that starts with `import json`) -->

So as soon as you put together this RunTools function and the RunConversation function, after that initial difficulty, everything around tool use starts to become really easy and straightforward. Because adding in additional tools is super simple.

Just update RunTool, add in a tool schema, add in an implementation for the actual tool function itself, and that's it. You're all done. So now let's test this out. I'm going to make sure I rerun that cell.

I'm going to rerun RunConversation. And then down here at the very bottom, let's update our query. I'm going to ask Claude to set a reminder, and I'm going to say that the reminder needs to be set 177 days after January 1st, 2050. This is definitely going to result in more than one tool call.

<!-- diagram from video at 02:42 -->
*(on screen at 02:42: the last cell of the notebook with the new query, before it is run)*

```python
messages = []
add_user_message(
    messages,
    "Set a reminder for my doctors appointment. Its 177 days after Jan 1st, 2050.",
)
run_conversation(messages)
```

Claude is going to first have to add a duration to date time, and then set a reminder after that. Let's then run this and see how it does. Claude initially tells us that it needs to figure out 177 days after January 1st. Once it figures that out, it's then going to attempt to set the reminder.

Then we see a log statement right here. This log statement is coming from the set reminder function. Remember, set reminder doesn't actually do anything. It just prints out the arguments that it's given.

<!-- diagram from video at 02:57 -->
*(on screen at 02:57: output of the cell, run in 6.4s; the four lines from the first "----" to the second "----" are selected with the mouse, they are the print of `set_reminder`)*

```text
I'll set a reminder for your doctor's appointment that's 177 days after January 1st, 2050. Let
me calculate that date first.
Now I'll set the reminder for your doctor's appointment on June 27, 2050:
----
Setting the following reminder for 2050-06-27T00:00:00:
Doctor's appointment
----
Your reminder has been set successfully! You will be reminded of your doctor's appointment on
Monday, June 27, 2050. If you need to set a specific time for this appointment rather than
midnight (12:00 AM), please let me know and I can adjust the reminder.
```

And then finally, we get a response from Claude telling us that our appointment has been set on the correct date of Monday, June 27th of 2050. We can also go down to the message conversation history.

<!-- diagram from video at 03:12 -->
*(on screen at 03:12: second output of the same cell, the returned `messages` list, scrolled down until 03:27; "TextBlock(" and then "ToolUseBlock" are selected with the mouse; the list continues below the last line shown here)*

```text
[{'role': 'user',
  'content': 'Set a reminder for my doctors appointment. Its 177 days after Jan 1st, 2050.'},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text="I'll set a reminder for your doctor's
appointment that's 177 days after January 1st, 2050. Let me calculate that date first.",
type='text'),
   ToolUseBlock(id='toolu_01XfWce6tvAzJnZF1pmdQ3RY', input={'datetime_str': '2050-01-01',
'duration': 177, 'unit': 'days'}, name='add_duration_to_datetime', type='tool_use')]},
 {'role': 'user',
  'content': [{'type': 'tool_result',
    'tool_use_id': 'toolu_01XfWce6tvAzJnZF1pmdQ3RY',
    'content': '"Monday, June 27, 2050 12:00:00 AM"',
    'is_error': False}]},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text="Now I'll set the reminder for your doctor's
appointment on June 27, 2050:", type='text'),
   ToolUseBlock(id='toolu_019UzXWzmxEm7rqXjdZYd2fq', input={'content': "Doctor's appointment",
'timestamp': '2050-06-27T00:00:00'}, name='set_reminder', type='tool_use')]},
 {'role': 'user',
  'content': [{'type': 'tool_result',
```

So once again, we've got the user message, the assistant right here that has a text block. And in addition to the text block, once again, a tool use block.

So yet again, we're seeing an example here of a message with multiple different blocks inside of it. We then respond with the tool results. We then get some follow-up. And from there, I think you understand the process.

All right. So that's it. We have wired in multiple different tools to our notebook. Excellent progress.

### Lesson notes

Adding multiple tools to your Claude implementation becomes straightforward once you have the core tool-handling infrastructure in place. This tutorial shows how to integrate additional tools by following a simple pattern.

![The three tools we need: get the current date time, add duration to date time and set a reminder, described below.](images/a717f46eec75.png)

### The Tools We're Adding

We need three main capabilities for our reminder system:

- **Get current date time** - Claude needs to know the current date and time
- **Add duration to date time** - Claude isn't perfect with date time addition
- **Set a reminder** - Need a way to set a reminder

The good news is that most of the implementation work is already done. The `add_duration_to_datetime` function handles various time units (seconds, minutes, hours, days, weeks, months) and returns properly formatted datetime strings.

![Notebook defining set_reminder, which prints the timestamp and content, then the start of add_duration_to_datetime_schema.](images/f585eb66f25d.png)

The `set_reminder` function is a simple placeholder that prints out confirmation details rather than actually setting system reminders.

### Adding Tools to the Conversation

The process follows the same pattern we established earlier. First, update the `run_conversation` function to include the new tool schemas:

```python
response = chat(messages, tools=[
    get_current_datetime_schema,
    add_duration_to_datetime_schema,
    set_reminder_schema
])
```

![Notebook cell where run_tool handles only get_current_datetime and run_tools calls it for each "tool_use" block in a message.](images/f321946e99ec.png)

This tells Claude about all available tools it can use during the conversation.

### Handling Tool Execution

Next, update the `run_tool` function to handle the new tool calls:

```python
def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    elif tool_name == "add_duration_to_datetime":
        return add_duration_to_datetime(**tool_input)
    elif tool_name == "set_reminder":
        return set_reminder(**tool_input)
```

![Notebook cell with the run_tool function shown above, then the start of run_tools, which collects tool_use blocks.](images/05708aae0b88.png)

The pattern is consistent: check the tool name, call the corresponding function with the provided input, and return the result.

### Testing Multiple Tool Usage

Let's test with a complex request that requires multiple tools: "Set a reminder for my doctors appointment. Its 177 days after Jan 1st, 2050."

This request forces Claude to:

1. Calculate the date 177 days after January 1st, 2050
2. Set a reminder for that calculated date

![Notebook output in which set_reminder prints "Setting the following reminder for 2050-06-27T00:00:00: Doctor's appointment".](images/d1666c8c7d26.png)

Claude handles this by first explaining what it needs to do, then using the `add_duration_to_datetime` tool to calculate June 27, 2050, and finally calling `set_reminder` with the correct date.

### Understanding the Message Flow

Looking at the conversation history reveals how Claude manages multiple tools in a single response. The assistant message contains both a text block explaining the process and a tool use block for the first calculation.

![Messages list with the add_duration_to_datetime call, its result "Monday, June 27, 2050 12:00:00 AM", then set_reminder.](images/6df4844f7527.png)

After receiving the tool result, Claude continues with another message containing both text and another tool use block for setting the reminder. This demonstrates how Claude can chain multiple tool calls together to complete complex tasks.

### Key Takeaways

Once you have the basic tool infrastructure set up, adding new tools follows a simple three-step process:

- Add the tool schema to the tools list in `run_conversation`
- Add a case for the new tool in the `run_tool` function
- Implement the actual tool function

The framework handles all the message passing, tool result formatting, and conversation flow automatically. This makes it easy to build sophisticated AI assistants that can perform multiple related tasks in sequence.
