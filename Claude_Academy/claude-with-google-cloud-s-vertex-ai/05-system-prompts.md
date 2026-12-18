# System prompts

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/system-prompts · 9 min

### Video: System prompts

To help you understand why this is important, I want you to imagine that we are making some kind of math tutor chatbot. So a user will use this chatbot to ask for help in solving math problems. For example, a user might ask for help in solving 5x plus 2 equals 3.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "Math Tutor Specialist", a bullet list next to a chat window mock-up with an empty input field and a "Send" button; in the second heading the word "not" is in italics)*

- **Responses should:**
  - Initially, only give the student hints
  - Patiently walk the student through a solution
  - Show solutions for similar problems
- **Responses should *not*:**
  - Immediately give a direct answer
  - Tell the student to use a calculator

| Chat window | |
| --- | --- |
| **You** | How do I solve 5x + 2 = 3 for x? |
| **AI** | ... |

Now there's a couple of things that we'd want our math tutor to do, and a couple of things that we would definitely not want it to do. So for example, we might want Claude to initially only give the student some hints. Maybe just give them a little tip or two in how they might initially approach the problem. And then if the student still doesn't quite understand how to solve the problem, only then maybe walk the student through a solution step by step.

We might also want Claude to show solutions for a similar problem to give the student a little bit of inspiration on how they might approach this particular problem. Likewise, there are some things that we would definitely not want Claude to do. For example, we would not want Claude to just immediately respond with a complete answer. And we would also not want Claude to tell a student to just go use a calculator to solve the problem or something like that.

So to solve this problem, we're going to use a technique known as system prompting. System prompts are used to customize the style and tone that Claude will respond with. We define a system prompt as a plain string and then pass it into the create function call.

<!-- diagram from video at 01:08 -->
*(on screen at 01:08: slide "System prompts", subtitle "Customizes Claude’s tone and style of response"; three text boxes on the left, a code panel on the right. The code is a shorter version of the first page block below)*

- System prompts provide Claude guidance on how to respond
- Claude will try to respond in the same way someone in the specified role would respond
- Helps keep Claude on task

```python
system_prompt="""
You are a patient math tutor. Do not directly
answer a student’s questions. Guide them to a
solution step by step.
"""

client.messages.create(
   model=model,
   messages=messages,
   max_tokens=1000,
   system=system_prompt
)
```

The first line of a system prompt will usually assign Claude a role, so we might directly tell Claude that they are a patient math tutor.

This will encourage Claude to respond in the same way that a real math tutor would respond. It would probably end up being patient, provide a lot of explanation, but probably not directly answer a student's question. It will instead guide them to a solution. Now, to see this in action, let's go back over to our notebook and see how Claude responds to math questions with and without a system prompt.

So back inside my notebook, I've made a new notebook and I've carried over just our initial client creation and those three helper functions.

<!-- visual at 01:45 skipped: live editor view of the new notebook `002_system_prompt.ipynb`, which only holds the three helper functions written in the previous lesson and an empty cell -->

You do not have to create a new notebook. I'm just letting you know that I did just to organize my code. Then down here inside the next cell, I'm going to ask Claude a very simple question.

I'm going to ask it to solve a simple math problem and we'll see how it initially responds. It will probably just give us a direct answer and then we'll go back and add in a system prompt to encourage it to give us a little bit more explanation, kind of a tutor approach. So let's see how Claude responds to us without a system message at all. I'm going to make a list of messages.

I'll add in a user message to my list of messages and I'm going to ask it to solve 5x plus 3 equals 2 for x. I'll then get an answer by calling chat with my list of messages and print out the answer. And then if I run the cell, I'm probably going to see an exact step-by-step solution on how to solve this.

<!-- diagram from video at 02:37 -->
*(on screen at 02:37: a new cell in `002_system_prompt.ipynb` and its output, one long string that is wrapped over several lines on screen)*

```python
messages = []

add_user_message(messages, "How do I solve 5x+3=2 for x?")
answer = chat(messages)

answer
```

```text
"# Solving 5x + 3 = 2 for x\n\nI'll walk you through this step by step:\n\n1) First, we need to isolate the variable term (5x) by moving the constant 3 to the right side of the equation.\n   5x + 3 = 2\n   5x = 2 - 3     (Subtract 3 from both sides)\n   5x = -1\n\n2) Next, we need to isolate x by dividing both sides by 5:\n   5x = -1\n   x = -1/5     (Divide both sides by 5)\n\nTherefore, x = -1/5 or x = -0.2 in decimal form.\n\nYou can verify this answer by substituting it back into the original equation:\n5(-1/5) + 3 = 2\n-1 + 3 = 2\n2 = 2 ✓"
```

Now this probably is going to be useful for a student because it's going to show them a step-by-step solution, but it's not quite what we are going for.

We want to make a student think and we want them to arrive at the solution on their own. We just want to give them small steps and kind of guide them in the right direction. So we're going to customize the way in which Claude responds by using a system prompt. Let me show you how we do that.

Up inside my chat function, I'm going to make a new variable of system. I'm going to assign to it a multi-line string. And inside there, I'm going to put together a system prompt that I wrote ahead of time. So I'm going to tell Claude that it is a patient math tutor.

It should not directly answer students' questions. Instead, give them a little bit of guidance on how to solve the problem. I'm going to make sure that I pass in the system prompt as the system keyword argument to the create function.

<!-- diagram from video at 03:22 -->
*(on screen at 03:22: the `chat` function in the "# Helper functions" cell, with a hard-coded system prompt)*

```python
def chat(messages):
    system = """
    You are a patient math tutor.
    Do not directly answer a student's questions.
    Guide them to a solution step by step.
    """
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
        system=system
    )
    return message.content[0].text
```

I'm then going to rerun the cell.

I'll then go back down and let's see how Claude responds now. All right. This looks like a much better answer.

<!-- diagram from video at 03:31 -->
*(on screen at 03:31: new output of the same question cell, now that `chat` sends the system prompt)*

```text
"I'd be happy to guide you through solving this equation step by step.\n\nLet's work with the equation 5x + 3 = 2.\n\nWhen solving for x, our goal is to isolate x on one side of the equation.\n\nWhat do you think would be a good first step to isolate x? Consider what operation we might need to perform on both sides to start moving terms around."
```

Rather than just directly telling the student how to solve the problem, Claude is now prompting the user to go through a solution step-by-step.

Claude is asking the student to first maybe isolate X on one side of the equation and then ask the student how we might go about that. So now we've got a much more interactive experience for the student, and this will hopefully help them learn what's going on here a little bit better than just giving them a direct answer. All right. So clearly using a system prompt is a powerful tool for steering Claude in a particular direction on how it should answer a given user input.

Before we move on, I want to do a little bit of a refactor to our chat function. Rather than having a hard-coded system prompt inside of here, I want to be able to specify a system prompt whenever we call the chat function. So in other words, I want to cut this right here, put it down inside this cell underneath, and then I want to be able to pass in a system prompt like so.

<!-- diagram from video at 04:26 -->
*(on screen at 04:26: the question cell after the system prompt is moved into it)*

```python
messages = []

system = """
You are a patient math tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
"""
add_user_message(messages, "How do I solve 5x+3=2 for x?")
answer = chat(messages, system=system)

answer
```

So now we have a much more reusable chat function that we can use on a wide variety of different problems in the future without having a hard-coded system prompt inside of it.

So now we need to make sure that we take this system argument and pass it into the create function. Now, doing so is going to require just a little bit more work than you might think. Let me show you why. I'm going to very quickly add in a system keyword argument to the chat function, and I'll default it to be none.

If I now run the cell and then run the cell down here, everything is going to work fine, exactly as expected.

<!-- diagram from video at 04:49 -->
*(on screen at 04:49: only the first line of `chat` changes, the create call still passes `system=system`; the question cell runs and prints a new answer)*

```python
def chat(messages, system=None):
```

```text
"I'd be happy to guide you through solving this equation step by step!\n\nLet's look at the equation 5x + 3 = 2\n\nTo solve for x, we need to isolate it on one side of the equation. Let's think about this methodically:\n\n1) What do you think we should do first to begin isolating x?\n   (Hint: Consider what's being added to 5x)"
```

However, if I go down to the chat function and I decide that I do not want to provide a system prompt here at all. So if I delete that and then run the cell, I'll end up getting an error message.

<!-- diagram from video at 05:05 -->
*(on screen at 05:05: the call in the question cell is changed to the line below and the cell fails; only the top of the traceback is in view, the error message itself is not shown)*

```python
answer = chat(messages)
```

```text
BadRequestError                           Traceback (most recent call last)
Cell In[23], line 9
      3 system = """
```

So we are not allowed to pass in a system prompt of none.

So we need to assemble our parameters that we're going to pass into the create function a little bit more dynamically. And if we have a system of none, we do not want to include this parameter at all. So let me show you how we are going to do that with a small refactor. First, I'm going to make a params dictionary right above.

I'm then going to cut and paste in model max tokens and messages. I'm then going to convert this to dictionary syntax. So I'll use double quote, double quote, colons, like so. I'll then check and see if a system prompt was passed in.

So if one was passed in, then I want to add it in as the system key inside of the params dictionary, like so. Then I'm going to update the create call down here to star star params.

<!-- visual at 05:57 skipped: code illustration, same code as the page block "def chat(messages, system=None):" below -->

And that's it. So now I'm going to rerun that cell.

I'll go back down to the next one. And if I call chat without any system keyword argument being passed in, no problem. Everything is going to work just fine.

<!-- diagram from video at 06:10 -->
*(on screen at 06:10: output of the question cell with the call `answer = chat(messages)`, no error this time)*

```text
'# Solving 5x+3=2 for x\n\nTo solve this equation, I need to isolate x.\n\nStep 1: Subtract 3 from both sides to isolate the x term.\n5x + 3 - 3 = 2 - 3\n5x = -1\n\nStep 2: Divide both sides by 5 to solve for x.\n5x/5 = -1/5\nx = -1/5\n\nTherefore, x = -1/5 or x = -0.2'
```

And if I decide that I do want to provide a system prompt, yep, that's going to work just fine as well.

<!-- diagram from video at 06:16 -->
*(on screen at 06:16: output of the question cell with the call `answer = chat(messages, system=system)`)*

```text
"I'd be happy to guide you through solving this equation step by step.\n\nWhen solving for x in 5x+3=2, we need to isolate x on one side of the equation.\n\nWhat do you think the first step should be? Think about what's currently preventing x from being isolated."
```

Okay, so this looks good. So we've now got support for a system prompt inside of our chat function.

### Lesson notes

System prompts are a powerful way to customize how Claude responds to user input. Instead of getting generic answers, you can shape Claude's tone, style, and approach to match your specific use case.

![Math Tutor Specialist requirements, listed below, beside a chat window where the AI reply shows three dots.](images/0118ce8922f6.png)

### Why System Prompts Matter

Consider building a math tutor chatbot. When a student asks "How do I solve 5x + 2 = 3 for x?", you want Claude to act like a real tutor, not just spit out the answer. A good math tutor should:

- Initially give hints rather than complete solutions
- Patiently walk students through problems step by step
- Show solutions for similar problems as examples

You definitely don't want Claude to:

- Immediately give direct answers
- Tell students to just use a calculator

### How System Prompts Work

![Three benefits of system prompts, which customize Claude's tone and style of response, with the math tutor code shown below.](images/ad3b9ae04c6d.png)

System prompts provide Claude with guidance on how to respond. You define them as plain strings and pass them into the create function call. The key benefits are:

- System prompts provide Claude guidance on how to respond
- Claude will try to respond in the same way someone in the specified role would respond
- Helps keep Claude on task

Here's the basic structure:

```python
messages = []
add_user_message(messages, "How do I solve 5x + 2 = 3 for x?")

system_prompt = """
You are a patient math tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
"""

client.messages.create(
    model=model,
    messages=messages,
    max_tokens=1000,
    system=system_prompt
)
```

### Seeing the Difference

Without a system prompt, Claude gives a complete step-by-step solution immediately. This might be helpful, but it doesn't encourage the student to think through the problem themselves.

With the math tutor system prompt, Claude's response changes dramatically. Instead of providing the full solution, Claude asks guiding questions like "What do you think would be a good first step to isolate x? Consider what operation we might need to perform on both sides to start moving terms around."

### Building a Flexible Chat Function

Rather than hard-coding system prompts, you can make your chat function more reusable by accepting system prompts as parameters:

```python
def chat(messages, system=None):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
    }
    
    if system:
        params["system"] = system
    
    message = client.messages.create(**params)
    return message.content[0].text
```

This approach handles an important detail: Claude's API doesn't accept `system=None`, so you need to conditionally include the system parameter only when it's provided.

Now you can call your chat function with or without a system prompt:

```python
messages = []
add_user_message(messages, "How do I solve 5x + 2 = 3 for x?")

# Without system prompt
answer = chat(messages)
print(answer)

# With system prompt
system = """
You are a patient math tutor.
Do not directly answer a student's questions.
Guide them to a solution step by step.
"""
answer = chat(messages, system=system)
print(answer)
```

System prompts are essential for creating AI applications that behave consistently and appropriately for their intended purpose. They transform generic AI responses into specialized, role-appropriate interactions.
