# Tool functions

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/tool-functions · 5 min

### Video: Tool functions

To learn more about tools, we are going to set ourselves a little goal. This is going to be a small project that we implement inside of a Jupyter Notebook. We are going to try to teach Claude how to set reminders that occur at some point in time in the future. This is going to require us to implement several different tools. And for right now, we're just going to focus on one tool at a time, but just know that we're going to eventually have to deal with multiple tools. So I want to eventually be able to send a message to Claude of something like, set a reminder for my doctor's appointment, it's a week from Thursday.

And I want Claude to respond with something like, okay, I will remind you at that point in time. When you first look at this task, you might think it seems really easy, but it turns out that there are actually several different challenges that we're going to need to tackle, and we're going to solve all of them through the use of tools. So in particular, Claude does know the current date. In other words, if you open up a prompt right now, you could ask it what the current date is, and it will give you an exactly correct answer. However, Claude doesn't always know the exact time of day. So if we were to ask Claude to do something like, set a reminder for 24 hours from now, expecting it to be exactly 24 hours, Claude doesn't really know what 24 hours from now actually is, because it doesn't know the current time.

Secondly, Claude does not always perfectly handle time-based addition. So if I were to ask it, what is 379 days from January 13th, 1973, Claude will very often give you the correct answer, but sometimes it will get that addition incorrect. And finally, Claude just doesn't know what it means to set a reminder. It has no concept of it. It does know conceptually what setting a reminder is, but there's no mechanism inside of Claude whatsoever for setting reminders in the future. To solve each of these issues, we are going to make a dedicated tool. So we have three issues right here. We are going to make three separate tools, one at a time. Here's what each tool is going to do. We're going to have a very simple tool that we're going to get started with. It's going to help us understand what tool calling is all about.

Its only job is to get the current date time. So that means the current date plus the time. The second tool we will make will add a duration to a date time. So this will allow us to say something like, take the current date and add 20 days to it. And what would the resulting day be? And then finally, we will make a reminder setting tool as well. The first tool that we are going to create and test is the get current date time tool. There are several different steps that go into making one of these tools and I've listed them all out at the very top of this diagram. So we're on step one right now, writing out a tool function.

If we go back over to this diagram, we had looked at previously, we are currently in this step over here, where we are going to write out a function that will eventually be called on our server at some point in time. So for these tool functions, we're going to write out a plain Python function. And it will be called automatically at some point in time, there are several best practices around these functions that we'll go into very shortly. But for right now, let's go over to our Jupyter notebook and get started on this get current date time function. And again, it's going to be really easy for us to put together. All right, so back over here, I am inside of a new notebook, I've called it 001 tools. It has a lot of very familiar code, I would really recommend you download this copy or that kind of the starter version of this notebook, regardless, because I have added in a rather long function down here, just to save us a whole lot of time, it's called add duration to date, this is going to be one of our critical functions later on. But as you can see, it has a lot of code for it.

So I did not want you to have to write it all out yourself. So make sure you download this kind of starter version of the notebook. I'm going to add in a new cell, and we are going to immediately start to implement our tool function. So this is a function that will be called automatically at some point in time, I'm going to call it get current date time. I'm going to take in an argument of date format, and I will give this a default value of percent capital Y, percent lowercase M, percent D, and then just a little bit more percent capital H percent capital M percent capital S. Then inside of here, I'm going to return date time dot now, S-T-R-F time, and I will put in that date format string.

I'm then going to test this out very quickly by calling a get current date time. And Hey, sure enough. There we go. There is my date time.

Whenever we write out these tool functions, there are a couple of best practices. I really recommend you follow first off and by far the most important, I really recommend you use well-named and descriptive arguments. You're going to see later on that this step is really important. Secondly, if possible, validate the inputs that are passed into the function and raise an error if they fail validation.

So in the case of this get weather example on the right hand side, if we get a empty location, so just an empty string, well, that's probably a mistake. We can't really get weather for a unknown location, so we might want to immediately raise an error and just say, sorry, but the location can't be empty. In our particular case with the get current date time function, we could just validate the date format input to make sure that it is a string. But beyond that, technically, we could put in any string here and everything's going to work out okay.

And there are scenarios where you would want to allow strings like this. So I would be a little bit hesitant to try to strictly validate the input string in this particular case. Well, we've got our first tool function put together. Let's come back in just a moment and understand how to write out a JSON schema spec to describe this tool function.

### Lesson notes

The notebooks for this course aren't available here.

Building tools for Claude requires solving several challenges that aren't immediately obvious. When you want Claude to set reminders for future dates, you quickly discover that while Claude knows the current date, it doesn't always know the exact time, struggles with complex date arithmetic, and has no built-in way to actually set reminders.

![In a chat, a user asks for a reminder for a doctor's appointment a week from Thursday, a goal that takes 3 to 4 custom tools.](images/59f1421b35b9.png)

The solution is to create custom tools that handle these specific tasks. For a reminder system, you'll need three separate tools: one to get the current date and time, another to add durations to dates, and a third to actually set the reminder.

### Why This Is Challenging

Claude has some limitations when it comes to time-based tasks:

- Claude might know the current date, but not the exact time
- Claude doesn't always handle time-based addition well, especially when looking many days into the future
- Claude doesn't know how to set a reminder

![A user asks "Set a reminder for my doctor's appointment. It's a week from Thursday." and AI replies "OK, I will remind you".](images/a7c479969f35.png)

### The Tools You Need

To solve these problems, you'll create three dedicated tools:

- **Get the current date time** - Claude needs to know the current date and time
- **Add duration to date time** - Claude isn't perfect with date time addition
- **Set a reminder** - Need a way to set a reminder

![The three tools needed for a reminder system and the reason for each, listed above.](images/ab568fe7efa0.png)

### How Tool Functions Work

The tool system follows a specific flow between your server and Claude. You write functions that Claude can call when it needs additional information, and Claude receives the results to help formulate its response.

![Tool use flow marked with the code for each step, in order: JSON schema, ToolUse part, tool function, ToolResult part.](images/5b0bb0502e2b.png)

The process involves several steps: writing the tool function, creating a JSON schema specification, calling Claude with that schema, running the tool when Claude requests it, and providing the results back to Claude.

![Example get_weather tool function: it raises a ValueError if location is empty, then returns a weather API response as JSON.](images/493213de9630.png)

### Writing Tool Functions

Tool functions are plain Python functions that get executed when Claude decides it needs additional information to help the user. Here's how to write them effectively:

#### Best Practices

- Use well-named, descriptive arguments (this becomes important later)
- Validate the inputs, raising an error if they fail validation
- Return meaningful errors - Claude will try to call your function a second time if it gets an error

![Notebook cells that create a boto3 client for bedrock-runtime, then define add_user_message, add_assistant_message and chat.](images/ab8e2ed3a5d1.png)

### Creating Your First Tool

Let's start with the simplest tool - getting the current date and time. This function takes a date format parameter and returns the current timestamp:

```python
from datetime import datetime, timedelta

def get_current_datetime(date_format="%Y-%m-%d %H:%M:%S"):
    return datetime.now().strftime(date_format)
```

This function is straightforward but follows the key principles: it has a descriptive name, takes a well-named parameter with a sensible default, and returns exactly what it promises.

### JSON Schema Specification

Once you have your function, you need to write a JSON Schema that describes it to Claude. This schema tells Claude what arguments the function requires and helps it understand when and how to use the tool.

![Notebook cell calling get_current_datetime with the date format "lkajsflkajsfd", whose output is "lkajsflkajsfd".](images/6ea349aba9b6.png)

The JSON Schema serves two purposes: it helps Claude understand what arguments your function requires, and it's not just an LLM concept - JSON Schema is commonly used for data validation across many programming contexts. There are plenty of online tools to help you generate schemas.

#### Schema Best Practices

- Explain what the tool does, when to use it, and what it returns
- Aim for 3 to 4 sentences in your descriptions
- Provide detailed descriptions for parameters

With your tool function written and schema defined, you're ready to integrate it with Claude and start building more sophisticated AI interactions that can handle real-world tasks like setting reminders.
