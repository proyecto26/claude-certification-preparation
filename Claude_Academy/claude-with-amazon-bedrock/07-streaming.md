# Streaming

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/streaming · 7 min

### Video: Streaming

I want to think back to our original chat interface example just one more time. So remember, we've got a chat interface running on a website or maybe a mobile app. A user is going to submit a question. We're then going to take that text in our server, put it inside of a user message, send it off to Bedrock.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    APP["You: How do I host a Postgres database?<br/>AI: ...<br/>Send"]
    S["Our Server"]
    C["Claude"]
    APP -->|"How do I host a Postgres database?"| S
    S -->|"User Message"| C
    C -->|"Assistant Message"| S
    S -->|"Here’s a guide on hosting a Postgres database..."| APP
```

That's going to give us back an assistant message. We will extract some text from that and then potentially send it down to the browser where the actual generated text can be displayed to the user. Now this would all work, but there's one big downside to it. And that is that the time between sending that initial request with the user message and getting a response can sometimes take a really long time, depending upon the length of the response that is being generated.

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: the same diagram; a vertical arrow now runs on the "Claude" side from the "User Message" arrow down to the "Assistant Message" arrow, with an orange box next to it: "Can take 10-30s to generate a full response!")*

So it can take anywhere from maybe three seconds, but it could also take maybe 30 seconds. Most users' expectations are that whenever they enter in some kind of initial message, like how do I host a Postgres database, they want to immediately start seeing some content being generated on screen right away. They don't want to wait 30 seconds. So to implement this kind of immediate feedback, we can use a function that's kind of like converse.

It just works a little bit differently. And that is the converse stream function. Converse stream allows us to stream back a response. It streams back some generated text as it is being produced by our model.

Let me show you a couple of diagrams to make sure it's really clear how this thing works.

<!-- diagram from video at 01:15 -->
```mermaid
flowchart LR
    T["The ‘converse_stream’ Function"]
    APP["You: How do I host a Postgres database?<br/>AI: ...<br/>Send"]
    S["Our Server"]
    C["Claude"]
    APP -->|"How do I host a Postgres database?"| S
    S -->|"User Message"| C
    C -->|"Initial Response"| S
    C -->|"You can<br/>event"| S
    C -->|"host a<br/>event"| S
    C -->|"Postgres<br/>event"| S
    S --> APP
    S --> APP
    S --> APP
    N["All of these events are parts of a single request"]
```

So once again, we're going to have a user submitting an initial question to our server. We're then going to send a request off to bedrock this time using the converse stream function. Then the response we get back is going to be a little bit different in nature.

Right away. We're going to immediately get back an initial response. There's not going to be any generated text inside this initial response. It's really just going to be a message from bedrock that says, Hey, we received your request.

We are now generating some text. We're then going to start to receive a stream of events. We're going to go into more detail around exactly what these events are. But for right now, just understand that they contain pieces of the generated response that we want to send back eventually to our user.

We're going to get a number of different events. The number that we get depends upon how much text we are generating. Each event is going to contain just a little bit of the overall message that is being generated. So maybe this first event has the text you can, and then the next one, host a, and then the next one, postgres.

In theory, we would probably have some additional events after that to really flesh the message out. As we receive each event, we would take this generated text, send it down to the browser. And then hopefully our browser or mobile app would display that part of the generated message on the screen. And then we would repeat this process for each additional event.

So we'd take the text, send it down to the browser and show that on the screen. And eventually we would stream in each chunk. And so the user can start to read the response right away as soon as possible.

<!-- diagram from video at 02:50 -->
*(on screen at 02:50: the same slide "The ‘converse_stream’ Function"; the texts "You can", "host a" and "Postgres" have been dragged one by one off the three "event" arrows into the "AI" bubble of the chat window, which now reads "You can host a Postgres")*

Now I want to spend a lot of time discussing the exact nature of these events, because that's really the kind of challenging part of understanding how ConverseStream works.

But first let's write out a little bit of code just to get our hands on ConverseStream and really understand it. So back inside of a notebook, I've once again got an initial set of messages right here that starts off empty.

<!-- visual at 03:10 skipped: live editor, notebook `003_Streaming.ipynb` with the first two lines of the page block "Basic Implementation" below (`messages = []` and the `add_user_message` call) -->

I've added in one message that just says, write a one sentence description of a fake database. Now I'm going to get a response by calling client ConverseStream. I'm going to pass in my list of messages. And of course I still need to pass in my model ID.

And remember our model ID keyword is actually model capital ID, but our model ID that we specified earlier is model underscore ID. I'm then going to print out just the response for right now. And when I run the cell, you'll notice that it only takes about a second for me to get the initial response back.

<!-- diagram from video at 03:51 -->
*(on screen at 03:51: notebook `003_Streaming.ipynb`; the cell holds the first three lines of the page block "Basic Implementation" below, followed by `print(response)` instead of the loop; the cell ran in 0.9s and printed the output below)*

```python
print(response)
```

```text
{'ResponseMetadata': {'RequestId': 'f8b4dd02-85bf-4b67-8a6a-c28189a55a3f', 'HTTPStatusCode': 200, 'HTTPHeaders': {'date': 'Tue, 25 Mar 2025 18:45:03 GMT', 'content-type': 'application/vnd.amazon.eventstream', 'transfer-encoding': 'chunked', 'connection': 'keep-alive', 'x-amzn-requestid': 'f8b4dd02-85bf-4b67-8a6a-c28189a55a3f'}, 'RetryAttempts': 0}, 'stream': <botocore.eventstream.EventStream object at 0x113aa1490>}
```

So again, this is the initial response we saw in the diagrams, this thing right here. Inside of this initial response, there's not actually any generated text. Instead, we get this new key added inside of it of stream. Stream is an event stream object.

Essentially, it's a generator that we can iterate over. And each value that gets emitted or yielded by that generator is going to be one of these different event objects. So let's update our code here a little bit.

I'm going to change it to for event in response. And remember that thing is specifically at the stream key inside the response object. I'm then going to print out that event.

<!-- visual at 04:33 skipped: code illustration, same code as the page block "Basic Implementation" below -->

I'll then run this again.

Let's see what we end up getting. So now we start to get a stream of different events being printed out.

<!-- diagram from video at 04:48 -->
*(on screen at 04:48: output of the cell, which ran in 2.3s; the narrator scrolls through it and highlights `messageStart`, `contentBlockDelta` and `metadata`)*

```text
{'messageStart': {'role': 'assistant'}}
{'contentBlockDelta': {'delta': {'text': 'The'}, 'contentBlockIndex': 0}}
{'contentBlockDelta': {'delta': {'text': ' XenonLin'}, 'contentBlockIndex': 0}}
{'contentBlockDelta': {'delta': {'text': 'q-7 database is a'}, 'contentBlockIndex': 0}}
{'contentBlockDelta': {'delta': {'text': ' revolutionary, yet entirely'}, 'contentBlockIndex': 0}}
{'contentBlockDelta': {'delta': {'text': ' fictitious, data management'}, 'contentBlockIndex': 0}}
{'contentBlockDelta': {'delta': {'text': ' system that supposedly leverages quantum'}, 'contentBlockIndex': 0}}
{'contentBlockDelta': {'delta': {'text': ' entanglement for instant'}, 'contentBlockIndex': 0}}
{'contentBlockDelta': {'delta': {'text': 'aneous cross-dimensional'}, 'contentBlockIndex': 0}}
{'contentBlockDelta': {'delta': {'text': ' data retrieval.'}, 'contentBlockIndex': 0}}
{'contentBlockStop': {'contentBlockIndex': 0}}
{'messageStop': {'stopReason': 'end_turn'}}
{'metadata': {'usage': {'inputTokens': 18, 'outputTokens': 43, 'totalTokens': 61}, 'metrics': {'latencyMs': 2108}}}
```

And even though it's a little bit hard to see, you might notice that when you run the cell, you first see the first print or two, like the first event print.

And then you start to see the other start to trickle in with a little delay in between each one. So let me show you a diagram that's going to help you understand what these event things are all about.

<!-- diagram from video at 04:57 -->
*(on screen at 04:57: slide with the table "Common Events" on the left)*

| Event Type | Purpose |
| --- | --- |
| **messageStart** | A new message is being sent |
| **contentBlockStart** | Start of a new block, which contains a text message, tool use, or other |
| **contentBlockDelta** | Chunk related to the latest content block that was started |
| **contentBlockStop** | The current content block has been completed |
| **messageStop** | The current message is complete |
| **metadata** | Extra information about the request |

<!-- diagram from video at 04:57 -->
```mermaid
flowchart LR
    M["Many different types of events get yielded"]
    subgraph C["Claude"]
        E1["You can<br/>event"]
        E2["host a<br/>event"]
        E3["Postgres<br/>event"]
    end
    M --> C
```

So again, whenever we make our request off to Bedrock, we're going to get back a series of these different events.

There are several different kinds of events that are going to be yielded by that generator. And we can see these all being printed out when we run that cell. So we might see an event of type message start. We then might see an event of type content block start and then content block delta and so on.

If I go back over to Jupiter, I'll see those right here. So here's message start. I've then got some content block deltas. And if I scroll down, I eventually get a message stop and a metadata event.

Now, each of these different events has a different meaning in the context of our response. For right now, the only event that we're really going to be focused on is the content block delta. Each content block delta event contains a little piece of text that was generated by our model. And this is the actual text that we eventually want to probably show to a user or make use of in some way.

So if I again look at my log right here, I'll see that each of these content block deltas have nested inside them a delta and then a text. And then that is the actual text I care about. So for me, I would end up with a generated message here of the Xeon on Lin Q7 database is a revolutionary yet entirely blah, blah, blah, you see, so on and so on. You are always going to see these different events listed out in the same order.

<!-- diagram from video at 06:13 -->
```mermaid
flowchart TB
    C["Claude"]
    MS["messageStart<br/>A new message is being sent"]
    CBS["contentBlockStart<br/>Start of a new block, which contains text, tool use, or other"]
    subgraph G["These contain the actual generated text"]
        D1["contentBlockDelta<br/>Chunk related to the latest content block that was started"]
        D2["contentBlockDelta<br/>Chunk related to the latest content block that was started"]
        D3["contentBlockDelta<br/>Chunk related to the latest content block that was started"]
    end
    CBE["contentBlockStop<br/>The current content block has been completed"]
    ME["messageStop<br/>The current message is complete"]
    MD["metadata<br/>Extra information about the request"]
    C --- MS
    C --- CBS
    C --- D1
    C --- D2
    C --- D3
    C --- CBE
    C --- ME
    C --- MD
```

So we're always going to end up seeing a message start event first. We'll then see some number of content block delta events, then a content block stop, message stop, and metadata. Now, as we start to take a look at some more advanced features of our model, we might eventually see multiple content block start and stops. But for right now, when we're only generating text, we're only going to get back a single set of content block deltas and a single content block stop.

We're not even going to actually see a content block start, even though that is an event. So that is an event, but we're not actually going to see it if we're only generating text. It's only going to be relevant once we start to go into tool use, which we're going to cover a little bit later on. So again, for right now, the only event that we really care about when we only care about text is content block delta.

So with that in mind, let's update our for loop back inside of our code. I want to collect all the different content block delta events. Whenever we get one of these, I want to try to print out the text inside of that event. So here's how we would do it.

I'm going to update the contents of the for loop. And I'll say if content block delta. In event, so I'm just checking for the presence of that string inside of this event dictionary. Then I want to get the chunk text, which I'll call chunk.

And that's going to be event at content block, delta, delta text. And then I'll print out just that chunk.

<!-- diagram from video at 07:51 -->
*(on screen at 07:51: the loop of the cell, an intermediate step of the page block "Extracting the Text" below: the chunk is printed with a plain `print`, without `end=""`, and there is no `text` variable yet)*

```python
        print(chunk)
```

Whenever we print out a chunk using the print function in Python, it's going to automatically append a new line to the end of the print statement.

So it ends up being a little bit challenging to read like this.

<!-- diagram from video at 08:05 -->
*(on screen at 08:05: output of the run with the plain `print(chunk)`, one chunk per line; `end=""` has just been typed into the cell but not run yet)*

```text
Ex
istentialDB is a fictional
 quantum-entangled database that
 simultaneously stores all possible values for
 each data point until a user query
 forces the system to collapse
 into a definitive answer.
```

So I might recommend adding in the end keyword and passing in empty string. That's just going to remove the automatically added new line at the end of every print statement. And so now if I run this again, I'll see everything printed up a little bit easier to read.

<!-- diagram from video at 08:15 -->
*(on screen at 08:15: output of the run with `print(chunk, end="")`; the notebook wraps it over three lines)*

```text
A whimsical digital repository known as "CloudMirage" purportedly houses billions of records on extraterrestrial communications, though it's merely an elaborate fiction created to demonstrate database architecture concepts.
```

You'll also notice right away that, yeah, everything is kind of being streamed into us chunk by chunk. Now, last thing I really want to do here is collect all this text. So at the very end, we kind of have the entire message. So we can maybe store it in a database or do something with it.

If we want to have a record of all the text was streamed back to us. So I'm going to define text up here as an empty string. I'll then append on every chunk to that text variable. And then down here at the very end, I'm going to print out.

New line, new line, total message, new line. And then I'll just add on text to it. So let's try this out. Okay, there we go.

<!-- visual at 09:05 skipped: code illustration, same code as the page block "Extracting the Text" below (in the notebook it follows `messages = []` and the `add_user_message` call in the same cell) -->

<!-- diagram from video at 09:05 -->
*(on screen at 09:05: output of the final cell, which ran in 3.0s: the streamed chunks, then the collected text)*

```text
"SecureVault Pro is a fictional database management system that promises to organize your data with unparalleled efficiency while using proprietary quantum encryption algorithms that don't actually exist."

Total Message:
"SecureVault Pro is a fictional database management system that promises to organize your data with unparalleled efficiency while using proprietary quantum encryption algorithms that don't actually exist."
```

So we can see the chunks stream in. We are collecting all those chunks together and then eventually printing them out as one total message. Okay.

### Lesson notes

When building chat interfaces with AI models, users expect to see responses appear immediately rather than waiting 10-30 seconds for a complete response. The `converse_stream` function solves this by streaming text as it's generated, creating a much better user experience.

### How Streaming Works

Instead of waiting for the entire response to be generated, streaming sends back pieces of text as soon as they're available. Here's how the flow changes:

![Claude returns an initial response, then events "You can", "host a" and "Postgres", which our server passes to the chat app.](images/77791ffb43d5.png)

When you call `converse_stream`, you immediately get back an initial response that contains a `stream` object. This stream is a generator that yields events as the model generates text. Each event contains a small chunk of the overall response.

### Basic Implementation

Here's how to use `converse_stream` in your code:

```python
messages = []
add_user_message(messages, "Write a 1 sentence description of a fake database")
response = client.converse_stream(messages=messages, modelId=model_id)

for event in response["stream"]:
    print(event)
```

This will print out all the different events as they arrive. You'll see the response come in chunks rather than all at once.

### Understanding Stream Events

The stream yields several types of events, each serving a different purpose:

![Table of the purpose of six event types, such as contentBlockStart for a new block, plus Claude yielding text chunk events.](images/e652a5f85512.png)

For basic text generation, you only need to care about `contentBlockDelta` events. These contain the actual generated text chunks that you want to display to users.

![Notebook output: a messageStart event, then contentBlockDelta events with text such as "The" and "XenonLin".](images/97a9dc1ff5a0.png)

The events always arrive in a predictable order: `messageStart`, multiple `contentBlockDelta` events containing your text, then `contentBlockStop`, `messageStop`, and finally `metadata`.

### Extracting the Text

To get just the generated text from each chunk, filter for `contentBlockDelta` events and extract the text. You can read a stream only once, so make a new request first:

```python
response = client.converse_stream(messages=messages, modelId=model_id)

text = ""
for event in response["stream"]:
    if "contentBlockDelta" in event:
        chunk = event["contentBlockDelta"]["delta"]["text"]
        print(chunk, end="")
        text += chunk

print("\n\nTotal Message:\n" + text)
```

The `end=""` parameter removes the automatic newline that Python's print function adds, making the streaming text appear more naturally.

### Practical Applications

In a real application, instead of printing each chunk, you'd typically:

- Send each chunk to your frontend via WebSockets or Server-Sent Events
- Update the UI to display the growing response in real-time
- Store the complete message once streaming finishes
- Handle any errors that might occur during streaming

This streaming approach transforms the user experience from "submit and wait" to "submit and watch the response appear," making your AI-powered applications feel much more responsive and engaging.
