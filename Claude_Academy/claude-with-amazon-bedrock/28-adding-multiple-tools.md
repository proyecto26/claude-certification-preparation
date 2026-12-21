# Adding multiple tools

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/adding-multiple-tools · 7 min

### Video: Adding multiple tools

You might recall that the original goal of this project was to add in three separate tools, and right now we have only done one, just the get current date time. So now in this video, we're going to add in those two remaining tools, add duration to date time, and set a reminder.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    subgraph T["Tools We Need"]
        direction LR
        A["Get the current date time<br/>Claude needs to know the current date and time"]
        B["Add duration to date time<br/>Claude isn’t perfect with date time addition"]
        C["Set a reminder<br/>Need a way to set a reminder"]
    end
```

Now I have already provided implementations of these other two functions for you, along with JSON schema specs, just to save us a lot of time with a lot of typing that we would need. So let's take a look at how we would wire up these additional functions along with their accompanying JSON schema specs.

Now as a reminder, I've already got these implemented inside of one of the earlier code cells. So right here is add duration to date time, and then if you scroll down a little bit, there is set reminder.

<!-- diagram from video at 00:35 -->
*(on screen at 00:35: notebook `001_tools.ipynb`, the cell that starts with `from datetime import datetime, timedelta` is expanded and scrolled through; the provided function `add_duration_to_datetime`, put together from three scroll positions)*

```python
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

All it does is print out the timestamp and some content.

<!-- diagram from video at 00:41 -->
*(on screen at 00:41: further down in the same cell, the provided function `set_reminder`; the instructor selects the text of the f-string)*

```python
def set_reminder(content, timestamp):
    print(
        f"----\nSetting the following reminder for {timestamp}:\n{content}\n----"
    )
```

So there's not an actual reminder system here, but you can kind of imagine a couple of different ways in which we might implement that.

And then underneath that, the existing schema, here is the add duration to date time schema. And then finally, the set reminder schema.

<!-- diagram from video at 00:54 -->
*(on screen at 00:54: still the same cell: below `get_current_datetime_schema` come `add_duration_to_datetime_schema` and the start of `set_reminder_schema`. The long "description" strings run off the right edge of the window; they are cut here with `…` where the window cuts them. The rest of `set_reminder_schema` (after `"content": {`) is not scrolled into view)*

```python
add_duration_to_datetime_schema = {
    "toolSpec": {
        "name": "add_duration_to_datetime",
        "description": "Adds a specified duration to a datetime string and returns the resulting datetime in a de…
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "datetime_str": {
                        "type": "string",
                        "description": "The input datetime string to which the duration will be added. This shoul…
                    },
                    "duration": {
                        "type": "number",
                        "description": "The amount of time to add to the datetime. Can be positive (for future da…
                    },
                    "unit": {
                        "type": "string",
                        "description": "The unit of time for the duration. Must be one of: 'seconds', 'minutes', …
                    },
                    "input_format": {
                        "type": "string",
                        "description": "The format string for parsing the input datetime_str, using Python's strp…
                    },
                },
                "required": ["datetime_str"],
            }
        },
    }
}

set_reminder_schema = {
    "toolSpec": {
        "name": "set_reminder",
        "description": "Creates a timed reminder that will notify the user at the specified time with the provide…
        "inputSchema": {
            "json": {
                "type": "object",
                "properties": {
                    "content": {
```

So again, all we really have to do is touch a couple of places to add in these schemas and wire the actual tool functions up to our run tools function. So let's get to it.

Step one, I'm going to find the run conversation function. Here it is right here. And I'm going to add in those two additional schema that we just saw. So I have add duration to date time schema.

And set reminder schema.

<!-- visual at 01:29 skipped: code illustration, the `run_conversation` cell where the `chat(` call now takes `messages,` and a `tools=[` list with `get_current_datetime_schema`, `add_duration_to_datetime_schema`, `set_reminder_schema`, same code as the page block under "Adding Tools to the Conversation" below -->

Then in the cell right above it. which is where we have all the tool running code. I will find the run tool function.

And we need to add in two additional cases to this if statement to handle the case where Claude asked to use those two additional functions that we were just looking at. So one will be Elif tool name is set reminder and if that's the case, then I'm going to return a call to set reminder. And then Elif tool name, add duration to date, time, and if that's the case, we will call it the appropriate function. And that should be it.

<!-- visual at 02:14 skipped: code illustration, the `run_tool` function with the two new `elif` branches for "set_reminder" and "add_duration_to_datetime", same code as the page block under "Wiring Up the Tool Functions" below -->

So now I'm going to make sure I rerun the cell. I will scroll down. I'll make sure I rerun run conversation. And now we should be able to test out the entire process of setting a reminder.

So I'm going to say, set a reminder to go to the doctor. The appointment is in 100 days. And run it. Now I might run into a rate limit here rather quickly because at present, I have a rather low service quota, but I should at least be able to see a couple of steps here.

Notice how right away Claude is giving us a great plan of what it needs to do. So it's going to try to get today's date. And that kind of like happens in between these two messages. We don't see it printed, but it does happen.

Then Claude says, I need to add a hundred days. So it's going to use the add duration to date time. And then finally, it calls the set reminder function as well. And so we see correctly right here, setting the following reminder for a hundred days from my current date, go to the doctor appointment.

<!-- diagram from video at 03:14 -->
*(on screen at 03:14: test cell `messages = []` / `add_user_message(messages, "Set a reminder to go to the doctor. The appointment is in 100 days.")` / `run_conversation(messages)`; its printed output (the returned message list below it is only partly visible))*

```text
I can help you set a reminder for your doctor's appointment in 100 days. To set this up accurately, I need to:

1. Get today's date
2. Add 100 days to it
3. Create the reminder with the calculated date

Let me do that for you:
Now I'll add 100 days to this date:
Now I'll set the reminder for your doctor's appointment:
----
Setting the following reminder for 2025-07-12T00:00:00:
Go to the doctor appointment
----
Your reminder has been set successfully! You will be reminded to go to your doctor appointment on Saturday, July 12, 2025. The reminder is set for midnight (12:00 AM) on that day - if you know the specific time of your appointment, please let me know and I can update the reminder with the exact time.
```

And that's it. So as you can see, once we write out all that kind of base code for implementing tool use, adding additional tools is really, really easy and straightforward. It's just that first little bit is a little bit challenging. And I hope you didn't lose your patience with me earlier on inside this module when we had to go over all that different message and part handling stuff.

### Lesson notes

Now that we have one tool working, it's time to add the remaining two tools to complete our project: `add_duration_to_datetime` and `set_reminder`. The good news is that once you have the foundation in place, adding new tools is straightforward.

![Three tools needed: get the current date time, add duration to date time, which Claude isn't perfect at, and set a reminder.](images/91f4fc5203e3.jpg)

### Pre-built Functions and Schemas

To save time, the implementations for both additional functions are already provided, along with their JSON schema specifications. You can find these in the earlier code cells:

- **add_duration_to_datetime** - Handles date arithmetic for various time units
- **set_reminder** - Creates reminders (currently just prints output, but could be extended to integrate with actual reminder systems)

![Notebook cell defining add_duration_to_datetime, with branches for units such as "seconds", "days" and "months".](images/ce5f610d33fa.jpg)

Each function comes with a corresponding JSON schema that defines the expected parameters and their types.

### Adding Tools to the Conversation

The first step is to include the new tool schemas in your conversation function. In the `run_conversation` function, add the additional schemas to the tools array:

```python
tools=[
    get_current_datetime_schema,
    add_duration_to_datetime_schema,
    set_reminder_schema
]
```

![The run_conversation cell passing the three schemas above to chat, then looping until the stop reason is not "tool_use".](images/57194c1c8700.jpg)

### Wiring Up the Tool Functions

Next, you need to update the `run_tool` function to handle the new tool names. Add two additional conditional branches:

```python
def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    elif tool_name == "set_reminder":
        return set_reminder(**tool_input)
    elif tool_name == "add_duration_to_datetime":
        return add_duration_to_datetime(**tool_input)
    else:
        raise Exception(f"Unknown tool name: {tool_name}")
```

![Notebook cell with the run_tool function shown above, followed by a run_tools function that collects toolUse parts.](images/2ff12ab3be55.jpg)

### Testing the Complete System

With all tools connected, you can now test complex workflows that require multiple tool calls. For example, asking Claude to "Set a reminder to go to the doctor. The appointment is in 100 days" will trigger a sequence of operations:

1. Get today's date using `get_current_datetime`
2. Add 100 days to that date using `add_duration_to_datetime`
3. Create the reminder using `set_reminder`

![Notebook output: Claude plans the steps, then prints the reminder "Go to the doctor appointment" for 2025-07-12T00:00:00.](images/dcbabb51d3ac.jpg)

Claude automatically breaks down the request into logical steps and explains its plan before executing each tool call. The output shows the complete workflow, including the calculated future date and confirmation of the reminder being set.

### Key Takeaway

Once you have the foundational tool use infrastructure in place, adding new tools requires just two simple steps: including the schema in your tools array and adding a case to handle the tool name in your routing function. The initial setup might feel complex, but scaling to multiple tools becomes very manageable.
