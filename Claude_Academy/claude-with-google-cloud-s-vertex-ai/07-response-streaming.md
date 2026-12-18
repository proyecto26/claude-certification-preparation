# Response streaming

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/response-streaming · 10 min

### Video: Response streaming

I want to think back to the original chat interface example that we looked at earlier on inside this section. So remember, the thought process here is that we've got a chat window running inside of a web app or a mobile app. A user is going to enter a question. That's going to be submitted to our server.

We're then going to stuff that into a user message and send it off to Claude. Claude is then going to send us back an assistant message. We are going to extract the text from it and send it back down to our mobile app or web app. And hopefully, that content is going to appear on the screen.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    subgraph APP[" "]
        Y["You<br/>What is quantum<br/>computing?"]
        AI["AI<br/>..."]
        SEND["Send"]
    end
    OS["Our Server"]
    C["Claude"]
    APP -->|"What is quantum<br/>computing?"| OS
    OS -->|"User Message"| C
    C -->|"Assistant Message"| OS
    OS -->|"Quantum computing is..."| APP
```

Now, this all sounds pretty straightforward and easy at this point in time, but there's one little issue here that we haven't really addressed just yet. You see, the time between sending that user message to Claude and then eventually getting an assistant message back can very easily take a lot more time than we expect. In some cases, it might take 10 seconds or all the way up to 30 seconds, depending upon the size of the input user message and the output assistant message.

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: the same diagram; a thick vertical arrow now runs at the "Claude" lifeline from the "User Message" arrow down to the "Assistant Message" arrow, next to an orange box with this text)*

```text
Can take 10-30s to generate a full response!
```

Now, during this entire time that the user is waiting for a response, we could just show a spinner on the screen, but that's not really a great user experience.

Most users' expectations are that whenever they enter in some kind of initial message, like what is quantum computing, they should almost immediately start to see some response up here on the screen. To get this better user experience, we are going to use a technique known as streaming. So let me tell you a little bit about how streaming works.

<!-- diagram from video at 01:15 -->
```mermaid
flowchart LR
    T["With streaming enabled"]
    subgraph APP[" "]
        Y["You<br/>What is quantum<br/>computing?"]
        AI["AI<br/>..."]
        SEND["Send"]
    end
    OS["Our Server"]
    C["Claude"]
    APP -->|"What is quantum<br/>computing?"| OS
    OS -->|"User Message"| C
    C -->|"Initial Response"| OS
    C -->|"Quantum<br/>event"| OS
    C -->|"computing<br/>event"| OS
    C -->|"is...<br/>event"| OS
    OS --> APP
    OS --> APP
    OS --> APP
    N["All of these events are<br/>parts of a single request"]
```

Our server is still going to send an initial user message off to Claude, but then Claude is going to almost immediately send back an initial response to us.

This initial response doesn't actually contain any text content. Instead, it is really just a sign to our server that Claude has received our initial request and that Claude is about to start to generate some amount of text. We are then going to start to receive a stream of events. We're going to go into a lot of detail around exactly what these events are, but for right now, just understand that they contain pieces of the generated response that we want to send back and eventually display to our users.

The number of events that we receive depends upon how much text we are generating. Each event is going to contain just a little bit of the overall message that is being generated. So maybe the first event just has the text quantum, and then the second one says computing, and the third one is, and so on. Now, each event doesn't just contain one word.

It might contain many words or even an entire sentence. It really just depends upon how much time it takes for Claude to generate each little bit of text. Now, as I mentioned, our server is going to receive these events, and our server can optionally take the text out of each event and immediately send it back down to our web app or mobile app or whatever else, where we can display that little chunk of text on the screen.

<!-- diagram from video at 02:30 -->
*(on screen at 02:30: the same diagram, edited live: the words "Quantum", "computing" and "is..." are dragged one by one from the event arrows into the "AI" chat bubble, which ends up reading "Quantum computing is...")*

We can then repeat this process for each additional event that we receive on our server. So the net effect is that a user is going to start to see some text start to appear chunk by chunk in the chat interface. Let's now go back over to our notebook, and we're going to write out a little bit of code to better understand how streaming works. All right, so back inside of my notebook, I still have these three helper functions put together.

<!-- diagram from video at 02:46 -->
*(on screen at 02:46: VS Code, notebook `004_streaming.ipynb`, the cell that starts with the comment "# Helper functions", scrolled through from top to bottom; an empty cell below it)*

```python
# Helper functions
def add_user_message(messages, text):
    user_message = {"role": "user", "content": text}
    messages.append(user_message)


def add_assistant_message(messages, text):
    assistant_message = {"role": "assistant", "content": text}
    messages.append(assistant_message)


def chat(messages, system=None, temperature=1.0):
    params = {
        "model": model,
        "max_tokens": 1000,
        "messages": messages,
        "temperature": temperature,
    }

    if system:
        params["system"] = system

    message = client.messages.create(**params)
    return message.content[0].text
```

Now, we are going to ignore the chat function inside of this video, because when we start to use streaming, it doesn't work quite so well with the chat function as we have implemented it. So I'm going to instead, down here, make a list of messages, and then manually call the client messages.create function. So I'm going to make an empty list of messages.

I'll add in a user message to messages, and I'm going to ask Claude to maybe write a one-sentence description of a fake database. I'm then going to call client messages.create. I will pass in the name of the model. Still need to provide a max tokens.

Provide our list of messages. And then finally, we'll put in an additional keyword argument here of stream is true. And this is going to give us back not a final answer, but instead, we're going to get a stream of different events. We can iterate through this thing because it is a normal iterator.

So we can say for event in stream, and then print out event.

<!-- visual at 03:52 skipped: code illustration, same code as the page block "messages = [] … for event in stream: print(event)" below -->

Now, if I run this, we're going to very quickly see a stream of different events up here on screen.

<!-- diagram from video at 03:59 -->
*(on screen at 03:59: output of that cell, one event per printed line (long lines wrap in the notebook; the narrator scrolls down to the end of the output))*

```text
RawMessageStartEvent(message=Message(id='msg_01Mqzv5yuvHDfhm3hmTMpc2c', content=[], model='claude-3-7-sonnet-20250219', role='assistant', stop_reason=None, stop_sequence=None, type='message', usage=Usage(cache_creation_input_tokens=0, cache_read_input_tokens=0, input_tokens=18, output_tokens=2)), type='message_start')
RawContentBlockStartEvent(content_block=TextBlock(citations=None, text='', type='text'), index=0, type='content_block_start')
RawContentBlockDeltaEvent(delta=TextDelta(text='"Re', type='text_delta'), index=0, type='content_block_delta')
RawContentBlockDeltaEvent(delta=TextDelta(text='almDB: A cutting-edge, quantum', type='text_delta'), index=0, type='content_block_delta')
RawContentBlockDeltaEvent(delta=TextDelta(text='-encrypted NoSQL database platform', type='text_delta'), index=0, type='content_block_delta')
RawContentBlockDeltaEvent(delta=TextDelta(text=' that leverages metacognitive', type='text_delta'), index=0, type='content_block_delta')
RawContentBlockDeltaEvent(delta=TextDelta(text=' algorithms and temporal sharding to process', type='text_delta'), index=0, type='content_block_delta')
RawContentBlockDeltaEvent(delta=TextDelta(text=' both past and future data simultaneously while', type='text_delta'), index=0, type='content_block_delta')
RawContentBlockDeltaEvent(delta=TextDelta(text=' requiring zero maintenance and infinite scalability."', type='text_delta'), index=0, type='content_block_delta')
RawContentBlockStopEvent(index=0, type='content_block_stop')
RawMessageDeltaEvent(delta=Delta(stop_reason='end_turn', stop_sequence=None), type='message_delta', usage=MessageDeltaUsage(output_tokens=48))
RawMessageStopEvent(type='message_stop')
```

So each of these represents a different little chunk of data that is being sent back to us by Claude. You'll notice that we start off with an event named raw message start event.

We then get a raw content block start, a raw content block delta. We get several of those, as a matter of fact. And then down towards the bottom, we eventually get a content block stop event, a message delta event, and a message stop event. So these are all events that are being sent back to us inside of the context of a single request, all coming from Claude.

Each of these different events has some meaning in the context of the overall response that we are getting back from Claude.

<!-- diagram from video at 04:27 -->
*(on screen at 04:27: slide "Common Events": the table below; to its right a box "Many different types of events get yielded" with an arrow pointing at a dashed frame around three event lines on the "Claude" lifeline ("Quantum event", "computing event", "is... event"). A few seconds later the row "RawContentBlockDeltaEvent" is highlighted in blue)*

| Event Type | Purpose |
| --- | --- |
| RawMessageStartEvent | A new message is being sent |
| RawContentBlockStartEvent | Start of a new block, which contains a text message, tool use, or other |
| RawContentBlockDeltaEvent | Chunk related to the latest content block that was started |
| RawContentBlockStopEvent | The current content block has been completed |
| RawMessageDeltaEvent | The current message is complete |
| RawMessageStopEvent | End of information about the current message |

However, there is one event type that we usually care about a little bit more than all the others. And that is the raw content block delta event. This event is what contains the actual text that is being generated by Claude and sent back to us chunk by chunk.

In practice, we usually end up getting the same sequence of events over and over.

<!-- diagram from video at 04:57 -->
```mermaid
flowchart TB
    C["Claude"]
    C --- E1["MessageStart<br/>A new message is being sent"]
    C --- E2["ContentBlockStart<br/>Start of a new block, which<br/>contains text, tool use, or other"]
    C --- E3["ContentBlockDelta<br/>Chunk related to the latest<br/>content block that was started"]
    C --- E4["ContentBlockDelta<br/>Chunk related to the latest<br/>content block that was started"]
    C --- E5["ContentBlockDelta<br/>Chunk related to the latest<br/>content block that was started"]
    C --- E6["ContentBlockStop<br/>The current content block has<br/>been completed"]
    C --- E7["MessageDelta<br/>The current message is<br/>complete"]
    C --- E8["MessageStop<br/>End of information about the<br/>current message"]
    N["These contain the<br/>actual generated text"] --- E3
    N --- E4
    N --- E5
```

So when we get a response back from Claude, we're almost always going to start off with getting a message start, then a content block start. And then we are going to get a sequence of content block deltas. And again, those are what contain the actual text.

So we usually want to collect all those different events and extract the text from them and send that text back down to our web app. Or mobile app or whatever else we are using now back inside of our notebook inside this for loop right here. We could add in a check to take a look and figure out what kind of event we are dealing with. And then if it is one of those raw content block delta events, we could reach into it and get the text we actually care about.

But that would require a lot of extra code from us. Thankfully, the anthropic SDK exposes a different way of creating a stream than what I'm showing to you right here. This alternative way of creating a stream, which I'm going to show you in just one moment, makes it a lot easier to just get the text out of the response. And again, the text is usually the part of the response that we really care about.

So let me show you an alternative way of streaming a response. I'm going to go down to the next code cell. So down here, I'm going to again, make a list of messages, add a user message with a write a one sentence description of a fake database. And then we're going to call a slightly different function and wrap it inside of a width block.

So we'll say width client messages dot stream. And inside of here, we will again put in our model, our max tokens and our messages. But we do not need to add in the stream to true argument. We'll then say as stream, colon, I'll then indent.

And inside of here, it will say for text in stream dot text stream, like so. So now text is going to be just the text part of those different events. So just the text we actually care about. Again, that's almost always the thing that we actually really care about when we are streaming a response from Claude.

Now to show you how this actually works, I'm going to add in a print statement and log out that text. I'm going to add in a end true of empty string and true of empty string. Just make sure that these print statements are not going to add in a new line character to the end of the print statement. So we'll see each bit of text logged out next to each other.

<!-- diagram from video at 06:57 -->
*(on screen at 06:57: a new notebook cell: the two lines below, followed by the same code as the page block "with client.messages.stream( … print(text, end="")" below)*

```python
messages = []

add_user_message(messages, "Write a 1 sentence description of a fake database")
```

Now I'm going to run this and it's going to occur really quickly, but you'll see that now we are getting a response streamed back to us chunk by chunk.

<!-- diagram from video at 07:12 -->
*(on screen at 07:12: output of the cell, appearing chunk by chunk)*

```text
The UnicornVault is an imaginary database that claims to securely store magical coordinates, mythical creature blueprints, and interdimensional travel logs using quantum encryption powered by pixie dust.
```

So let me do that again. So run again. I'll see chunk, chunk, chunk.

<!-- diagram from video at 07:27 -->
*(on screen at 07:27: output of the same cell after running it again)*

```text
The "QuantumVault" is a fictional database that claims to store data in quantum particles scattered across parallel dimensions, accessible only through special quantum entanglement algorithms that mysteriously never require maintenance or experience downtime.
```

There we go. You'll notice that each chunk contains multiple different words. So again, we're not guaranteed to just get back one single word inside of each event. We might get several.

There is one last feature here that I want to show you. Now, as I've mentioned, we very often want to stream a response back to a mobile app or a web app so that a user can see each chunk of text appear on the screen as soon as possible. But something else we very often want to do after completing a stream is take the entire message and maybe store it inside of a database. So we have a record of the entire conversation that was had with a particular user.

Let me show you how we can collect all these different events and present them all assembled together inside of one single final message. I'm going to replace this print statement right here with a pass, just so we don't have any printing there. And then after it, I'll do a stream dot get final message.

<!-- diagram from video at 08:12 -->
*(on screen at 08:12: the same cell edited. Unlike the page block under "Getting the Complete Message" below, the print call is commented out instead of replaced by a comment, and get_final_message() is called after the with block and not assigned to a variable; the changed end of the cell)*

```python
    for text in stream.text_stream:
        # print(text, end="")
        pass

stream.get_final_message()
```

And now if I run this again, we are still streaming back a response and we could print it if we wanted to.

But we're also going to take all the individual events we get back and assemble them together into one final message, which we could then store inside of a database or do whatever else we need to do with it.

<!-- diagram from video at 08:23 -->
*(on screen at 08:23: output of the cell: the assembled message (wrapped over several lines in the notebook))*

```text
Message(id='msg_01SV4Sv2rJKVXTBHpYrZBoRw', content=[TextBlock(citations=None, text='A comprehensive virtual repository called "ByteSync" seamlessly integrates non-existent data across illusory platforms while maintaining the appearance of robust functionality despite being entirely fabricated.', type='text')], model='claude-3-7-sonnet-20250219', role='assistant', stop_reason='end_turn', stop_sequence=None, type='message', usage=Usage(cache_creation_input_tokens=0, cache_read_input_tokens=0, input_tokens=18, output_tokens=40))
```

### Lesson notes

When building chat applications with Claude, there's a significant user experience challenge: responses can take 10-30 seconds to generate, leaving users staring at a loading spinner. The solution is response streaming, which lets users see text appear chunk by chunk as Claude generates it, creating a much more responsive feel.

![Chat app sends "What is quantum computing?" to our server, which relays it to Claude and gets an assistant message back.](images/b677fa9ad369.png)

### The Problem with Standard Responses

In a typical chat setup, your server sends a user message to Claude and waits for the complete response before sending anything back to the client. This creates an awkward delay where users have no feedback that anything is happening.

![Our server passes "What is quantum computing?" to Claude, which can take 10-30s, while the app's AI reply shows three dots.](images/75db72aa31a2.png)

### How Streaming Works

With streaming enabled, Claude immediately sends back an initial response indicating it has received your request and is starting to generate text. Then you receive a series of events, each containing a small piece of the overall response.

![Claude replies to "What is quantum computing?" with an initial response, then the events "Quantum", "computing" and "is".](images/383a3ef0267d.png)

Your server can forward these text chunks to your client application as they arrive, allowing users to see the response building up word by word. All of these events are part of a single request to Claude.

### Understanding Stream Events

When you enable streaming, Claude sends back several types of events:

- **MessageStart** - A new message is being sent
- **ContentBlockStart** - Start of a new block containing text, tool use, or other content
- **ContentBlockDelta** - Chunks of the actual generated text
- **ContentBlockStop** - The current content block has been completed
- **MessageDelta** - The current message is complete
- **MessageStop** - End of information about the current message

![The stream event types listed above arriving in order from Claude, with ContentBlockDelta repeated three times.](images/b05e5fa5712d.png)

The `ContentBlockDelta` events contain the actual generated text that you'll want to display to users.

### Basic Streaming Implementation

To enable streaming, add `stream=True` to your messages.create call:

```python
messages = []
add_user_message(messages, "Write a 1 sentence description of a fake database")

stream = client.messages.create(
    model=model,
    max_tokens=1000,
    messages=messages,
    stream=True
)

for event in stream:
    print(event)
```

![Notebook output for the streaming code above, starting with a RawMessageStartEvent and then a RawContentBlockStartEvent.](images/f3eb92bf758b.png)

### Simplified Text Streaming

Rather than manually parsing events, you can use the SDK's simplified streaming interface that extracts just the text content:

```python
with client.messages.stream(
    model=model,
    max_tokens=1000,
    messages=messages
) as stream:
    for text in stream.text_stream:
        print(text, end="")
```

This approach automatically filters out everything except the actual text content, which is usually what you need for displaying responses to users.

### Getting the Final Message

While streaming is great for user experience, you often need the complete message for storage or further processing. After streaming completes, you can get the assembled final message:

```python
with client.messages.stream(
    model=model,
    max_tokens=1000,
    messages=messages
) as stream:
    for text in stream.text_stream:
        pass  # Send to client in real application
    
    final_message = stream.get_final_message()
```

This gives you both the streaming capability for user experience and the complete message object for database storage or conversation history.

### Practical Considerations

Each text chunk in the stream can contain multiple words or even complete sentences - you're not guaranteed to receive exactly one word per event. The chunk size depends on how quickly Claude generates each portion of text.

In production applications, you'll typically forward these text chunks immediately to your client application through WebSockets or Server-Sent Events, allowing users to see responses appear in real-time while maintaining the complete conversation history on your server.
