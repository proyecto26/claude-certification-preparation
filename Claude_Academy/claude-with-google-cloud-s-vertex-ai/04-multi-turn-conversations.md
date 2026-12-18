# Multi-turn conversations

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/multi-turn-conversations · 7 min

### Video: Multi-turn conversations

The code that we've written out so far simulates a very simple exchange with our model, and we can kind of visualize this conversation inside of a chat box like this.

<!-- visual at 00:00 skipped: live editor view of the notebook exactly as the previous lesson left it (request cell and its output), on screen for 6 seconds, nothing new -->

We sent in a request asking something like, what's quantum computing? Answer in one sentence. And we got a very simple single sentence reply. Naturally, we might want to continue this conversation at some point in time.

So we might want to be able to send in a follow-up asking something like, write another sentence. And we would then expect to get back a response that expands on quantum computing in some way.

<!-- diagram from video at 00:22 -->
*(on screen at 00:22: a chat window mock-up with an empty input field and a "Send" button. The first two bubbles are on screen first, then the second two are added)*

| Chat window | |
| --- | --- |
| **You** | What’s quantum computing? Answer in one sentence. |
| **AI** | Quantum computing is a type... |
| **You** | Write another sentence |
| **AI** | The applications of quantum... |

To have a multi-message conversation like this, there's something really critical that you need to understand around the Anthropik API and CLAUDE itself. And that is that the Anthropik API and CLAUDE do not store any messages that you send to it.

<!-- diagram from video at 00:39 -->
```mermaid
flowchart TB
    A["The Anthropic API and Claude<br/>do not store<br/>any messages"]
    B["To have a ‘conversation’, you need to:"]
    B --- C1["Manually maintain a<br/>list of messages in<br/>your code"]
    B --- C2["Provide that list of<br/>messages with each<br/>follow up request"]
```

None of the messages you send get stored in any way. And none of the responses that you get back are stored in any way. So if you ever want to have some kind of conversation going on where you have multiple messages that kind of maintain a context or a flow, then there are two things that you need to do. You need to manually inside of your code, maintain a list of all the messages that you are exchanging.

And second, you need to make sure that you provide that entire list of messages with every follow-up request that you make. So let's go into some detail on this entire idea, just to make sure it's really clear and you understand what's going on here. The first thing I want to do is write out a little bit of sample code just to prove to you that CLAUDE doesn't store any messages or anything like that. And I'm going to prove this by trying to simulate this kind of conversation, where I first ask what quantum computing is and then ask write another sentence.

<!-- visual at 01:24 skipped: same illustration as the chat window slide at 00:22, shown again unchanged -->

So back inside of my notebook, I'm going to go to the cell where I initially asked what is quantum computing, and I'm going to paste in a second request to CLAUDE that I wrote out ahead of time. So in this second request, I'm asking CLAUDE to write another sentence, and I'm going to print out the text inside of that follow-up request.

<!-- diagram from video at 01:40 -->
*(on screen at 01:40: notebook `001_requests.ipynb`, the cell "# Make a request". This second request is pasted under the first one, in the same cell)*

```python
message = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=[
        {
            "role": "user",
            "content": "Write another sentence",
        }
    ],
)
message.content[0].text
```

So now we've kind of got a simulation of what's going on right here, where we ask that first question and then send in a follow-up. And we're going to see that we don't get back any kind of legible or any usable text here.

So I'm going to run this, and we'll see what happens. So back over here, I'm going to run that cell now, and we're going to see that we get back something that has absolutely nothing to do with quantum computing at all.

<!-- diagram from video at 02:05 -->
*(on screen at 02:05: output of the cell, the answer to the second request)*

```text
'The vibrant sunset painted the sky with hues of orange and purple, casting a warm glow over the peaceful countryside.'
```

So again, to make sure that it's really clear why we are seeing this result and not seeing something about quantum computing, let's go over a couple of diagrams. All right, so in this diagram, I'm going to first show you exactly what's going on with the current code that I've written out, where we are getting back a response that has nothing to do with quantum computing.

So initially, I make a single request to CLAUDE, where I have one user message, and I'm asking CLAUDE to define quantum computing in one sentence.

<!-- diagram from video at 02:18 -->
```mermaid
flowchart LR
    subgraph MR["Messages In Request"]
        U1["user<br/>Define quantum<br/>computing in one<br/>sentence"]
    end
    CL["Claude"]
    MR --> CL
    CL --> A1["assistant<br/>Quantum computing<br/>is a method..."]
    A1 --> MR
```

I then get back a response that is exactly what I would expect. CLAUDE gives me back a one-sentence definition of quantum computing. Then I make a second request, where I have only one message inside the body, and the only message is asking CLAUDE to write another sentence.

<!-- diagram from video at 02:41 -->
```mermaid
flowchart LR
    subgraph MR["Messages In Request"]
        U1["user<br/>Write another<br/>sentence"]
    end
    CL["Claude"]
    MR --> CL
    CL --> A1["assistant<br/>???"]
    A1 --> MR
```

When I send this in, CLAUDE has no memory of any past conversation or any previous messages that I exchanged with it. So CLAUDE is just going to do the best it can to fulfill my request. It's going to write out some sentence, but it definitely is probably not going to be about quantum computing. So now let me show you what we need to do to fix this problem.

Here's how we're going to solve the issue. First, we're going to once again, make that initial request with just one user message.

<!-- visual at 03:10 skipped: same illustration as the diagram at 02:18 (first request with one user message), shown again unchanged -->

Then we're going to take that assistant message that we get back and append it into a list of messages. So we're going to take the assistant right there, and we can imagine we're going to add it into our list on the left-hand side.

<!-- diagram from video at 03:23 -->
```mermaid
flowchart LR
    subgraph MR["Messages In Request"]
        U1["user<br/>Define quantum<br/>computing in one<br/>sentence"]
        A1["assistant<br/>Quantum computing<br/>is a method..."]
    end
    CL["Claude"]
    MR --> CL
    CL --> MR
```

Then when we want to follow up on this conversation or continue it in some way, we're going to append on a user message at the bottom.

<!-- diagram from video at 03:32 -->
```mermaid
flowchart LR
    subgraph MR["Messages In Request"]
        U1["user<br/>Define quantum<br/>computing in one<br/>sentence"]
        A1["assistant<br/>Quantum computing<br/>is a method..."]
        U2["user<br/>Write another<br/>sentence"]
    end
    CL["Claude"]
    MR --> CL
    CL --> MR
```

So now we can read this as like a real conversation. I asked to find quantum computing, I got back a response, and now I'm adding in another question or another query that I want to ask CLAUDE. In this case, write another sentence.

Now when I send in this list of messages to CLAUDE, it will have the entire context and history of the whole conversation. It's seen all the previous messages that we've exchanged around this line of questioning, and hopefully CLAUDE will be able to give us back a more reasonable answer.

<!-- diagram from video at 03:58 -->
```mermaid
flowchart LR
    subgraph MR["Messages In Request"]
        U1["user<br/>Define quantum<br/>computing in one<br/>sentence"]
        A1["assistant<br/>Quantum computing<br/>is a method..."]
        U2["user<br/>Write another<br/>sentence"]
    end
    CL["Claude"]
    MR --> CL
    CL --> A2["assistant<br/>The applications of<br/>quantum computing..."]
    A2 --> MR
```

Hopefully a one-sentence follow-up that's going to extend its previous answer a little bit more.

To see this entire flow in action, I'm going to go back over to my notebook, and we're going to try to write out some code that will allow us to maintain the full context for a conversation. Back inside of my notebook, I'm going to get started by making three different helper functions that are going to aid us in maintaining the history or context of a conversation.

We're going to end up using these helper functions quite a bit throughout the remainder of this course. So in this cell right here, I'm going to give myself a little bit of space at the top, and then define our first helper function that will aid us in maintaining this history. I'm going to name this function, add user message.

It's going to take in a list of messages and some text. I'm then going to make a variable of user message. That's going to have a role of user and some content of whatever text we pass in. And then I'm going to append this new user message into the list of messages.

Next, I'm going to add in a second helper function that's going to specialize in adding in assistant messages to a history. So I'm going to copy this function right here just to save a little bit of time. I'll rename it to add assistant message. And I'll go through and wherever I see the word user, I'm going to change it out to assistant.

So right there, right there, and right there. Okay, now on to our third helper function. I'm going to take our messages.create function call down here, and I'm going to rename it to chat. Whenever I call chat, I'm going to pass in a list of messages.

So this is going to be like my message history. Then I'm going to indent our call right here. I'm going to replace messages with the messages argument. And then return from this function is going to be message content at zero dot text.

All right, so here are the three helper functions.

<!-- visual at 05:52 skipped: code illustration, same code as the page block "def add_user_message(messages, text):" below (the three helper functions; the notebook only has two blank lines between them) -->

And again, we're going to use these quite a bit throughout the remainder of this entire course. These helper functions are going to make it significantly easier for us to have a conversation that maintains some history or context over time. So now let me give you a demonstration of how we're going to put them to use.

All right, so down here in the next cell down, I'm going to write in a couple of comments that's just going to guide us through the process of maintaining a conversation that has some history tied to it. I'll first begin by making an empty list of messages. So this messages variable right here, we can imagine is storing our entire conversation history. Over time, we're going to add in a collection of different user and assistant messages to it.

Next, I'm going to add in my initial user message. So I will call the add user message function. I'll pass in the list of messages that I'm appending messages to. And then my user text is going to be defined quantum computing in one sentence.

Now, just to make sure we're going down the right path here, I'm going to print out the list of messages and run the cell.

<!-- diagram from video at 06:50 -->
*(on screen at 06:50: a new cell in `001_requests.ipynb`. The six comments are written first, then the code under the first two; a temporary `messages` line prints the list. The output follows)*

```python
# Make a starting list of messages
messages = []

# Add in the initial user question of "Define quantum computing in one sentence"
add_user_message(messages, "Define quantum computing in one sentence")

messages
# Pass the list of messages into 'chat' to get an answer

# Take the answer and add it as an assistant message into our list

# Add in the user's follow-up question

# Call chat again with the list of messages to get a final answer
```

```text
[{'role': 'user', 'content': 'Define quantum computing in one sentence'}]
```

And we can see right away that we have a correct structure of messages. So I have a list. It has a dictionary inside of it with a role of user and a content that contains something that I want to feed into Claude.

So now we can easily call Claude by making use of that chat function that we just put together. I'm going to call chat and pass in my list of messages. And then out of that, we'll get back some kind of answer. I'm going to print out the answer and run the cell again.

<!-- diagram from video at 07:17 -->
*(on screen at 07:17: the same cell, the lines added under the third comment and the output of the cell)*

```python
# Pass the list of messages into 'chat' to get an answer
answer = chat(messages)

answer
```

```text
'Quantum computing is a form of computing that leverages quantum mechanical phenomena such as superposition and entanglement to perform calculations using quantum bits (qubits) that can exist in multiple states simultaneously, potentially solving certain problems exponentially faster than classical computers.'
```

So when we get the response, we should see a sentence here about quantum computing. So now we are in this situation. We have sent an initial message into Claude and gotten an assistant message back in response.

<!-- visual at 07:23 skipped: same illustration as the diagram at 02:18 (first request with one user message), shown again unchanged -->

Now we need to take this answer and append it into our conversation history.

So we need to add it in or append it in by making use of the add assistant message function that we just defined. So back over here, I'm going to call add assistant message. I want to add into our list of messages and I want to add in specifically the content out of the answer that we just got back. So now let's do another check and make sure that our list of messages is looking correct.

If I print out messages, I should see my user message, then the follow-up assistant with the content that we got back from Claude.

<!-- diagram from video at 08:00 -->
*(on screen at 08:00: the same cell, the lines added under the fourth comment and the new output. The cell ran again, so the answer text is a new one)*

```python
# Take the answer and add it as an assistant message into our list
add_assistant_message(messages, answer)

messages
```

```text
[{'role': 'user', 'content': 'Define quantum computing in one sentence'},
 {'role': 'assistant',
  'content': 'Quantum computing is a type of computation that harnesses quantum mechanical phenomena such as superposition and entanglement to perform operations on data in ways that classical computers cannot efficiently achieve.'}]
```

Okay, so that looks good. So now onto the last step.

<!-- visual at 08:04 skipped: same illustration as the diagram at 03:32 (three messages in the request, return arrow empty), shown again unchanged -->

We're going to append in one last user message and send the entire conversation history into Claude once again.

So for that, I'll do another add user message with my list of messages. And then my follow-up question here, or my follow-up request is going to be write another sentence. I'm then going to call chat again with the updated list of messages. I'll assign that to answer and then I will print answer out.

So let's now run this and see how we are doing.

<!-- diagram from video at 08:36 -->
*(on screen at 08:36: the finished cell and its output. Its comments and the variable name `answer` differ from the page block below; the top of the cell is scrolled out of view at this point)*

```python
# Make a starting list of messages
messages = []

# Add in the initial user question of "Define quantum computing in one sentence"
add_user_message(messages, "Define quantum computing in one sentence")

# Pass the list of messages into 'chat' to get an answer
answer = chat(messages)

# Take the answer and add it as an assistant message into our list
add_assistant_message(messages, answer)

# Add in the user's follow-up question
add_user_message(messages, "Write another sentence")

# Call chat again with the list of messages to get a final answer
answer = chat(messages)
answer
```

```text
'Leveraging the bizarre properties of quantum physics, these advanced machines manipulate qubits that can exist in multiple states simultaneously, potentially solving complex problems like cryptography, optimization, and molecular simulation that would remain practically impossible for traditional computers.'
```

All right. After a brief pause, we get what is definitely a follow-up message that is definitely still about quantum computing. And so it appears that we have correctly maintained our entire conversation history.

All right. So this is looking pretty good. We now have three reusable helper functions that we're going to continue to make use of throughout the remainder of the course.

<!-- visual at 08:48 skipped: code illustration, same code as the page block "def add_user_message(messages, text):" below, the three helper functions shown again -->

### Lesson notes

When working with the Anthropic API and Claude, there's a crucial concept you need to understand: **Claude doesn't store any of your conversation history** . Each request you make is completely independent, with no memory of previous exchanges.

![Chat window: a user asks "What's quantum computing? Answer in one sentence." then "Write another sentence", each answered.](images/9c1dc4368828.png)

This means if you want to have a multi-turn conversation where Claude remembers context from earlier messages, you need to handle the conversation state yourself.

### The Problem with Stateless Conversations

Let's say you ask Claude "What is quantum computing?" and get a good response. Then you follow up with "Write another sentence" - Claude has no idea what you're referring to. It will write a sentence about something completely random because it has no memory of the quantum computing discussion.

![The Anthropic API and Claude do not store any messages, so to have a "conversation" you need the two things listed below.](images/299a47c5bc9d.png)

### How Multi-Turn Conversations Work

To maintain conversation context, you need to do two things:

- Manually maintain a list of all messages in your code
- Send the complete message history with every request

![A user message goes to Claude, whose assistant reply starting "Quantum computing is a method" joins the message list.](images/f3234489c464.png)

Here's the flow that actually works:

1. Send your initial user message to Claude
2. Take Claude's response and add it to your message list as an assistant message
3. Add your follow-up question as another user message
4. Send the entire conversation history to Claude

![Messages in request: the user question, Claude's assistant reply and the follow-up user message all go to Claude at once.](images/54d53af2c82f.png)

### Building Helper Functions

To make conversation management easier, you can create three helper functions:

```python
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)

def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)

def chat(messages):
    message = client.messages.create(
        model=model,
        max_tokens=1000,
        messages=messages,
    )
    return message.content[0].text
```

### Putting It All Together

Here's how you use these functions to maintain a conversation:

```python
# Start with an empty message list
messages = []

# Add the initial user question
add_user_message(messages, "Define quantum computing in one sentence")

# Get Claude's response
answer = chat(messages)

# Add Claude's response to the conversation history
add_assistant_message(messages, answer)

# Add a follow-up question
add_user_message(messages, "Write another sentence")

# Get the follow-up response with full context
final_answer = chat(messages)
```

Now Claude will understand that "Write another sentence" refers to expanding on the quantum computing definition, because you've provided the complete conversation context.

### Key Takeaways

Remember that every API call to Claude is independent. If you want conversational context, you must:

- Store all messages locally in your application
- Send the complete message history with each request
- Properly format messages with "user" and "assistant" roles

These helper functions will be essential throughout your work with Claude, making it much easier to build applications that feel like natural conversations rather than isolated question-and-answer exchanges.
