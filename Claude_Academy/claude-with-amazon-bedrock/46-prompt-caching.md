# Prompt caching

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/prompt-caching · 2 min

### Video: Prompt caching

The next feature that we are going to focus on is prompt caching.

<!-- visual at 00:00 skipped: title card "Prompt Caching" on a dark background -->

Prompt caching is used to speed up Claude's response and decrease the cost of text generation. To help you understand how prompt caching works, we're going to walk through what happens inside of Claude during a typical request that we make without any kind of prompt caching enabled at all.

<!-- diagram from video at 00:10 -->
```mermaid
flowchart LR
    H["This is what usually happens during a request"]
    OS["Our Server"] --> M["User Message<br/>Summarize this long text: #lt;text#gt;"] --> C["Claude"]
```

So again, this is just a normal request.

Now we've already spoken a little bit about normal requests in the entire flow, but don't worry, this time I'm going to add in a little bit of detail on what happens inside of Claude itself. As usual, everything begins with us sending a message off to Claude. And when Claude receives this message before actually generating any output text at all, it does a tremendous amount of work on the input message.

<!-- diagram from video at 00:32 -->
```mermaid
flowchart LR
    M["User Message<br/>Summarize this long text: #lt;text#gt;"] --> C
    subgraph C["Claude"]
        B["Well, I guess I better get started on generating a response...<br/><br/>Before generating anything, I need to do a LOT of work to analyze the user’s input"]
    end
```

In other words, Claude is going to internally create a tremendous number of internal data structures and do a tremendous number of calculations solely on the input text.

<!-- diagram from video at 00:47 -->
```mermaid
flowchart LR
    M["User Message<br/>Summarize this long text: #lt;text#gt;"] --> C
    subgraph C["Claude"]
        subgraph W["Work done on the input message only"]
            S1["Tokenize the prompt"]
            S2["Create embeddings for each token"]
            S3["Add context based on surrounding text"]
        end
        S4["Generate output text"]
    end
    C --> A["Assistant Message<br/>#lt;Summary#gt;"]
```

It will then eventually generate the output text using all that earlier work it did, and then send a response back to us in the form of some assistant message. After the response is sent off to us, Claude is going to then take the output text and the result of all those earlier calculations that were done on the input message, and just throw them all into the trash. Away it all goes. We see all that work kind of go up in smoke entirely.

Once Claude has gone through all that cleanup, it declares to the world, I am ready to process the next request.

<!-- diagram from video at 01:15 -->
```mermaid
flowchart LR
    subgraph C["Claude"]
        B["I’m ready to process the next request!"]
    end
    subgraph T["Trash"]
        S1["Tokenize the prompt"]
        S2["Create embeddings for each token"]
        S3["Add context based on surrounding text"]
        S4["Generate output text"]
    end
```

Now, let's imagine for a moment that after making this initial request, we then make a follow-up request. And in this follow-up request, let's just imagine that we are continuing this conversation. So we're going to attach a list of messages.

The first one will be the exact same message we had sent in a moment ago, and then the assistant message response we got back, and then some new user message that we're going to attach just to further the conversation along.

<!-- diagram from video at 01:40 -->
```mermaid
flowchart LR
    N["Same message we sent a moment ago"] --> M1
    subgraph F["Follow Up Request"]
        M1["User Message<br/>Summarize this long text: #lt;text#gt;"]
        M2["Assistant Message<br/>#lt;Summary#gt;"]
        M3["User Message<br/>The summary needs more focus on..."]
    end
    F --> C["Claude"]
```

So we're going to take all these messages and send them into Claude. And internally, Claude is probably going to be a little bit frustrated when it sees that first message. Because Claude is going to see that first message and think to itself, of course, this isn't quite what happens.

<!-- diagram from video at 01:54 -->
```mermaid
flowchart LR
    subgraph F["Follow Up Request"]
        M1["User Message<br/>Summarize this long text: #lt;text#gt;"]
        M2["Assistant Message<br/>#lt;Summary#gt;"]
        M3["User Message<br/>The summary needs more focus on..."]
    end
    F --> C
    subgraph C["Claude"]
        B["Hey, wait, I just processed that message a moment ago!<br/><br/>Why did I throw away all the work I did, I could have reused it :("]
    end
    B --> M1
```

We can imagine this is kind of what's going on behind the scenes. Claude is going to see that first message and say, I just saw this message. I just did so much work to process it, and then I threw away all those calculations. And Claude is going to think to itself, I really wish I could reuse all that work that I did just 10 seconds ago and threw away.

If Claude had saved that work that it threw away just a moment ago, it would probably be able to send us back a response much more quickly. Because it doesn't have to repeat all that work. So now that we have seen this problem, let's think of some possible way to solve it. Well, here's one possible way that we could handle this problem.

Maybe we could say that whenever we make an initial request off to Claude and Claude goes through all that initial work on our user message that we are sending in, rather than taking the results of all that analysis and throwing into the trash. Maybe we could instead cash all that work or put it into some temporary data store.

<!-- diagram from video at 02:56 -->
```mermaid
flowchart LR
    subgraph I["Initial Request"]
        M["User Message<br/>Summarize this long text: #lt;text#gt;"]
    end
    M --> C
    subgraph C["Claude"]
        S4["Generate output text"]
    end
    C --> A["Assistant Message<br/>#lt;Summary#gt;"]
    T["Trash"]
    subgraph K["Cache"]
        S1["Tokenize the prompt"]
        S2["Create embeddings for each token"]
        S3["Add context based on surrounding text"]
    end
```

Then if we ever make a follow-up request and we include the exact same input user message, Claude could go into its cache. And say, hey, I just saw this exact same message a moment ago.

And I saved the work of all the analysis around that particular message.

<!-- diagram from video at 03:05 -->
*(on screen at 03:05: a box titled "Cache" containing a two-column table with one row)*

| If I ever see this message again... | ...I’ll reuse this work I already did |
| --- | --- |
| User Message: Summarize this long text: `<text>` | Tokenize the prompt; Create embeddings for each token; Add context based on surrounding text |

So rather than reanalyze the message again, it could reuse all the work that it did previously. And hopefully this would dramatically speed up the process of generating some amount of text. Because again, we are reusing some work that we had already done.

This idea of saving some work from a request to be used later on is exactly what prompt caching is all about.

<!-- diagram from video at 03:23 -->
```mermaid
flowchart LR
    subgraph IR["Initial Request"]
        P1["Please summarize this..."] --> C1
        subgraph C1["Claude"]
            W1["Work done to process message"]
        end
        subgraph K1["Cache"]
            X1["Write processing work here"]
        end
    end
    subgraph FR["Follow up Request"]
        P2["Please summarize this..."] --> C2
        subgraph C2["Claude"]
            R2["Read previously processed work here"]
        end
        subgraph K2["Cache"]
            W2["Work done to process message"]
        end
    end
```

So let's come back in just a moment and we're going to walk through some of the implementation details of prompt caching and really understand how it is implemented by Claude.

### Lesson notes

Prompt caching is a feature that speeds up Claude's responses and reduces the cost of text generation by reusing computational work from previous requests. To understand how this works, let's first look at what normally happens inside Claude during a typical request.

### How Claude Normally Processes Requests

When you send a message to Claude, a lot happens behind the scenes before you get a response back. Claude doesn't just immediately start generating text - it first does extensive work on your input message.

![A usual request: our server sends Claude one user message, "Summarize this long text:" plus a text placeholder.](images/0b475b8de7b1.png)

Here's what Claude does with your message:

- Tokenize the prompt
- Create embeddings for each token
- Add context based on surrounding text
- Generate output text

![Diagram marking the first three of Claude's four steps as work done on the input message only, before it returns a summary.](images/a89e1005631d.png)

All of this preprocessing work happens before Claude generates any actual response. Once Claude finishes processing your request and sends back the response, it throws away all the computational work it just did.

![The four processing steps selected inside the Claude box, ready to be dragged into an empty dashed box labeled "Trash".](images/b31f901cebc4.png)

### The Problem with Throwing Away Work

This creates an inefficiency when you're having conversations with Claude. Let's say you make a follow-up request that includes the same message from earlier, plus Claude's previous response, plus a new message to continue the conversation.

![Follow up request with the same "Summarize this long text" message, Claude's summary, then "The summary needs more focus on".](images/c42f17f540a9.png)

When Claude sees that original message again, it has to redo all the same computational work it just threw away moments earlier. Claude essentially thinks: "I just processed this exact message and did all this work, then threw it away. Now I have to do it all over again."

![In the follow-up request, Claude points back to the repeated first user message "Summarize this long text" it just processed.](images/23a082b372fe.png)

### How Prompt Caching Solves This

Prompt caching addresses this inefficiency by saving the computational work instead of discarding it. Here's how it works:

![Initial request passing through Claude's four steps to a summary reply, next to an empty Trash box and empty Cache box.](images/48e26c950efb.png)

When Claude processes your initial request, instead of throwing away all the preprocessing work, it stores that work in a cache. The cache acts like a lookup table that maps specific input messages to their corresponding computational results.

![Cache entry pairing the user message starting "Summarize this long text" with the three preprocessing steps to reuse.](images/9919962f137b.png)

When you make a follow-up request that includes the same content, Claude can check its cache and reuse the previous work instead of starting from scratch.

### Key Benefits and Limitations

![Claude writes the work done on the prompt "Please summarize this" to the cache, then reads it on the follow-up request.](images/c6e44e4688cb.png)

Prompt caching offers several advantages:

- Requests that use cached content are cheaper and faster to execute
- Initial request will write to the cache
- Follow up requests can read from the cache
- Cache lives for 5 minutes
- Only useful if you're repeatedly sending the same content (but this happens extremely frequently)

The cache has a 5-minute lifespan, so it's most beneficial for conversations or workflows where you're making multiple requests with overlapping content within a short timeframe. This pattern is actually very common in real applications - think about chatbots, document analysis tools, or any system that maintains conversation context.

Prompt caching is particularly valuable because many AI applications do repeatedly send the same content. Whether it's system prompts, conversation history, or large documents being analyzed, the same text often appears across multiple requests in a session.
