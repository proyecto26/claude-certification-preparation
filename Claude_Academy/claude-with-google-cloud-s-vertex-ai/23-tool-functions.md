# Tool functions

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/tool-functions · 7 min

### Video: Tool functions

Before we go any further, I want you to know that I've created a new notebook for you to use.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    HD["Tools We Need"]
    subgraph T1["Get the current date time"]
        B1["Claude needs to know<br/>the current date and<br/>time"]
    end
    subgraph T2["Add duration to date time"]
        B2["Claude isn’t perfect<br/>with date time addition"]
    end
    subgraph T3["Set a reminder"]
        B3["Need a way to set a<br/>reminder"]
    end
```

This notebook is titled 001Tools, and it is attached to this lecture. Inside this notebook, you're going to find a lot of the same code we've already written out inside the course.

However, I've also added in a new cell down here, titled Tools and Schemas. Inside this cell, I've placed a tremendous amount of boilerplate code, just to save us a little bit of time later on. In particular, you're going to find the addDurationToDateTime function, which you are going to use a little bit later on.

<!-- diagram from video at 00:21 -->
*(on screen at 00:21: VS Code notebook `001_tools.ipynb`, the start of the cell "# Tools and Schemas"; the function continues below the bottom edge of the window with a branch that is cut off, so only the visible part is shown)*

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
```

So again, I would encourage you to download this notebook that is attached to this lecture and use it as the starting point.

<!-- visual at 00:36 skipped: live editor, a quick scroll up through the "# Helper functions" cell of the notebook (add_user_message, add_assistant_message, chat), not edited in this video -->

All right. So now, once again, we're going to be focused on implementing this first tool of get the current date time. I'm going to walk you through this entire process step by step. We're going to write out a lot of code inside of our notebook, and we're not going to use any of those helper functions that we've set up inside there.

The ones like addUserMessage and addAssistantMessage and so on. The reason for this is that you're going to see that we need to refactor those functions just a little bit to suit tools. So rather than trying to mix updating those helper functions and learn about tools at the same time, that would be really confusing. So we're going to instead just focus on making a tool call without using any helper functions as much as possible.

Okay, so let's get to it. I've broken down this entire process into several different steps. Step one, whenever we are adding in a tool to our implementation, is to write out a tool function.

<!-- diagram from video at 01:18 -->
```mermaid
flowchart LR
    S1["Write a tool function"] ~~~ S2["Write a JSON<br/>Schema"] ~~~ S3["Call Claude with<br/>JSON Schema"] ~~~ S4["Run Tool"] ~~~ S5["Add Tool Result and<br/>call Claude again"]
```

*(on screen: the steps are chevrons in this order; there are no arrows between them)*

A tool function is a plain Python function that is going to be executed automatically at some point in time when Claude decides that it needs to retrieve some extra information in order to help the user in some way.

I've got an example of a possible tool function on the right-hand side called getWeather.

<!-- diagram from video at 01:40 -->
*(on screen at 01:40: the slide "Tool Function" below the progress bar: bullets on the left, a code box on the right)*

- Plain Python function that will be executed when Claude decides it needs some additional information to help the user
- **Best practices**
  - Use well-named, descriptive arguments
  - Validate the inputs, raising an error if they fail validation
  - Return meaningful errors - Claude will try to call to use your function a second time!

```python
def get_weather(location):
    if not location or location.strip() == "":
        raise ValueError("Location cannot be empty")

    url = "https://fakeweatherapi.example.com/current"
    params = {
        "q": location,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()

    return response.json()
```

Claude might be able to make use of this tool function in order to retrieve the current weather at some particular location in the world. Now there's a couple of best practices around tool functions. First, we always want to use well-named and descriptive arguments.

So the actual function itself and the arguments they receive should be reasonably well-named and at least give us a hint of what they are about. Second, we want to validate these inputs and raise an error if anything is wrong with the input itself. So for example, if we fail to receive a location or if the location is an empty string, we would want to raise an error immediately. And then finally, whenever we do raise an error, we want to make sure that it contains some kind of meaningful error message.

In some cases, if Claude tries to call a tool function and it results in an error, Claude is going to see the exact error message. And Claude might decide to try to call your tool function again and call it in a slightly different way that attempts to correct for that error. So for example, you can imagine that if Claude tries to call this getWeather function and it passes in an empty string, the validation check at the very top would fail and we would raise an error.

Claude would see the error message of location cannot be empty. And Claude might then decide to try to call this tool function again, making sure that it passes in not an empty string anymore. All right. So let's go back over to our notebook and we're going to put together our first tool function.

Remember, the goal of the tool we are putting together is to get the current date time. So back over here, I'm going to add a new cell at the very bottom, and I will define a new function called get current date time. This is going to take in an argument that I will call date format. I will give it a default value.

It's going to be a little bit of a complicated string here. I'm going to put in percent capital Y, percent lowercase m, percent lowercase d, and then a space, a percent h, colon, percent m, colon, percent s. Now that string is a little bit complicated, so I would encourage you to pause the video right here and double check the string you've put in. Make sure it exactly matches what I have.

Then inside this function, I'm going to use that date format to get the current date time and format it in a way that matches this date format string. So I will return date time dot now string format time. And I'll pass in that date format.

<!-- diagram from video at 04:04 -->
*(on screen at 04:04: a new cell at the bottom of `001_tools.ipynb`, first version of the function, without the validation)*

```python
def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    return datetime.now().strftime(date_format)
```

So now as a quick example of how we would actually use this function, we could call get current date time.

And if we ran it just like this, we would get back a date time in the format of year, month, day, hour, minute, second. Or alternatively, I could put in a custom date format string of something like percent H, colon, percent, capital M. And that will print out just the hour and minute of my current time.

<!-- diagram from video at 04:28 -->
*(on screen at 04:28: a call added under the function in the same cell, first typed without an argument, then changed to the one below and run; the second block is the cell output)*

```python
get_current_datetime("%H:%M")
```

```text
'12:27'
```

A good improvement to this function would be to add in some validation of the date format argument.

Unfortunately, we can't very easily validate the exact structure and make sure that this thing is a valid string format time formatter. But we can at least check and make sure that we are not passing in an empty string. So I might decide to add in a little bit of validation here with a if not date format. And then if we fail that validation check, I might raise a value error and say something like date format cannot be empty.

So now if I tried to call get current date time with an empty string, I would end up getting an error message and it's going to tell me date format cannot be empty.

<!-- diagram from video at 05:04 -->
*(on screen at 05:04: the function now has the validation and is the same code as the page block "from datetime import datetime" below, without that import line; under it the call is changed to pass an empty string and the cell is run; the call, then the error output)*

```python
get_current_datetime("")
```

```text
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[7], line 6
      3         raise ValueError("date_format cannot be empty")
      4     return datetime.now().strftime(date_format)
----> 6 get_current_datetime("")

Cell In[7], line 3
      1 def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
      2     if not date_format:
----> 3         raise ValueError("date_format cannot be empty")
      4     return datetime.now().strftime(date_format)

ValueError: date_format cannot be empty
```

Now, to be honest with you, it's kind of unlikely that Claude is going to make this mistake of passing in an empty string here, but at least in the off chance that it does, we are providing some signal back to Claude and we are kind of telling it how it can fix up the error. It can try to call get current date time again and make sure that it passes in a date format that is not empty.

### Lesson notes

The notebooks for this course aren't available here.

When building AI applications with Claude, you'll often need to give it access to real-time information or the ability to perform actions. This is where tool functions come in - they're Python functions that Claude can call when it needs additional data to help users.

![Claude needs to know the current date and time, isn't perfect with date time addition, and we need a way to set a reminder.](images/dda5ecca119b.png)

The image above shows three essential tools we'll be implementing: getting the current date/time, adding duration to dates, and setting reminders. Let's start with the first one.

### What Are Tool Functions?

A tool function is a plain Python function that gets executed automatically when Claude determines it needs extra information to complete a task. For example, if a user asks "What time is it?", Claude would call your date/time tool to get the current time.

![The get_weather function: it raises a ValueError if location is empty, then calls a weather API and returns JSON.](images/e09d44852376.png)

Here's an example of a weather tool function. Notice how it validates inputs and provides clear error messages - these are key best practices we'll follow.

### Best Practices for Tool Functions

When writing tool functions, keep these guidelines in mind:

- **Use descriptive names:** Both your function name and parameter names should clearly indicate their purpose
- **Validate inputs:** Always check that required parameters are present and valid
- **Provide meaningful error messages:** If Claude gets an error, it might try calling your function again with corrected parameters

The error handling is particularly important because Claude can learn from failures. If you return a clear error message like "Location cannot be empty", Claude might retry the function call with a proper location value.

### Building Your First Tool Function

Let's create a function to get the current date and time. This function will accept a format string to control how the date appears:

```python
from datetime import datetime

def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    if not date_format:
        raise ValueError("date_format cannot be empty")
    return datetime.now().strftime(date_format)
```

The default format string `"%Y-%m-%d %H:%M:%S"` produces output like "2024-03-15 14:30:45". You can customize this by passing different format strings:

```python
# Get just the time
get_current_datetime("%H:%M")  # Returns "14:30"

# Get a different date format  
get_current_datetime("%B %d, %Y")  # Returns "March 15, 2024"
```

### Input Validation

The validation check `if not date_format:` ensures we don't try to format a date with an empty string. While Claude rarely makes this mistake, providing clear error messages helps the AI understand what went wrong and how to fix it.

When Claude encounters an error, it sees the exact error message. This feedback loop allows Claude to adjust its approach and try again with corrected parameters.

### Next Steps

This tool function is just the first step. Next, you'll need to create a JSON schema that describes this function to Claude, then integrate it into your chat system. The function itself is straightforward Python - the complexity comes in properly connecting it to Claude's tool-calling system.
