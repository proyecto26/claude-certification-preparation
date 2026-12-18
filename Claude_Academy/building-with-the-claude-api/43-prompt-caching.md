# Prompt caching

> Source: https://academy.claude.com/courses/building-with-the-claude-api/prompt-caching · 2 min

### Video: Prompt caching

The next feature that we are going to focus on is prompt caching. Prompt caching is used to speed up Claude's response and decrease the cost of text generation.

<!-- visual at 00:00 skipped: title card "Prompt Caching" on a dark background with the Anthropic wordmark, on screen for the first 10 seconds -->

To help you understand how prompt caching works, we're going to walk through what happens inside of Claude during a typical request that we make without any kind of prompt caching enabled at all. So again, this is just a normal request.

<!-- diagram from video at 00:10 -->
```mermaid
flowchart LR
    T["This is what usually<br/>happens during a request"]
    OS["Our Server"] --> UM["User Message<br/>Summarize this long text:<br/>#lt;text#gt;"]
    UM --> C["Claude"]
```

Now we've already spoken a little bit about normal requests in the entire flow, but don't worry, this time I'm going to add in a little bit of detail on what happens inside of Claude itself. As usual, everything begins with us sending a message off to Claude. And when Claude receives this message before actually generating any output text at all, it does a tremendous amount of work on the input message.

<!-- diagram from video at 00:32 -->
```mermaid
flowchart LR
    UM["User Message<br/>Summarize this long text: #lt;text#gt;"] --> C
    subgraph C["Claude"]
        B["Well, I guess I better get<br/>started on generating a<br/>response...<br/><br/>Before generating<br/>anything, I need to do a<br/>LOT of work to analyze<br/>the user’s input"]
    end
```

In other words, Claude is going to internally create a tremendous number of internal data structures and do a tremendous number of calculations solely on the input text.

It will then eventually generate the output text using all that earlier work it did, and then send a response back to us in the form of some assistant message.

<!-- diagram from video at 00:47 -->
```mermaid
flowchart LR
    UM["User Message<br/>Summarize this long text: #lt;text#gt;"] --> C
    subgraph C["Claude"]
        subgraph W["Work done on the input message only"]
            S1["Tokenize the prompt"]
            S2["Create embeddings for<br/>each token"]
            S3["Add context based on<br/>surrounding text"]
        end
        S4["Generate output text"]
    end
    C --> AM["Assistant Message<br/>#lt;Summary#gt;"]
```

After the response is sent off to us, Claude is going to then take the output text and the result of all those earlier calculations that were done on the input message, and just throw them all into the trash. Away it all goes. We see all that work kind of go up in smoke entirely.

Once Claude has gone through all that cleanup, it declares to the world, I am ready to process the next request.

<!-- diagram from video at 01:15 -->
*(on screen at 01:15: from one minute in, a dashed box "Trash" appears next to "Claude" and the four step cards move out of "Claude" into it; then Claude shows a speech bubble. No arrows are drawn)*

```mermaid
flowchart LR
    subgraph C["Claude"]
        B["I’m ready to process<br/>the next request!"]
    end
    subgraph TR["Trash"]
        S1["Tokenize the prompt"]
        S2["Create embeddings for each<br/>token"]
        S3["Add context based on<br/>surrounding text"]
        S4["Generate output text"]
    end
```

Now, let's imagine for a moment that after making this initial request, we then make a follow-up request. And in this follow-up request, let's just imagine that we are continuing this conversation. So we're going to attach a list of messages.

The first one will be the exact same message we had sent in a moment ago, and then the assistant message response we got back, and then some new user message that we're going to attach just to further the conversation along. So we're going to take all these messages and send them into Claude.

<!-- diagram from video at 01:30 -->
```mermaid
flowchart LR
    N["Same message we<br/>sent a moment ago"] --> M1
    subgraph FU["Follow Up Request"]
        M1["User Message<br/>Summarize this long text:<br/>#lt;text#gt;"]
        M2["Assistant Message<br/>#lt;Summary#gt;"]
        M3["User Message<br/>The summary needs more<br/>focus on..."]
    end
    FU --> C["Claude"]
```

And internally, Claude is probably going to be a little bit frustrated when it sees that first message. Because Claude is going to see that first message and think to itself, of course, this isn't quite what happens.

We can imagine this is kind of what's going on behind the scenes. Claude is going to see that first message and say, I just saw this message. I just did so much work to process it, and then I threw away all those calculations.

<!-- diagram from video at 01:54 -->
```mermaid
flowchart LR
    subgraph FU["Follow Up Request"]
        M1["User Message<br/>Summarize this long text:<br/>#lt;text#gt;"]
        M2["Assistant Message<br/>#lt;Summary#gt;"]
        M3["User Message<br/>The summary needs more<br/>focus on..."]
    end
    FU --> C
    subgraph C["Claude"]
        B["Hey, wait, I just processed<br/>that message a moment<br/>ago!<br/><br/>Why did I throw away all<br/>the work I did, I could<br/>have reused it :("]
    end
    B --> M1
```

And Claude is going to think to itself, I really wish I could reuse all that work that I did just 10 seconds ago and threw away.

If Claude had saved that work that it threw away just a moment ago, it would probably be able to send us back a response much more quickly. Because it doesn't have to repeat all that work. So now that we have seen this problem, let's think of some possible way to solve it. Well, here's one possible way that we could handle this problem.

<!-- diagram from video at 02:33 -->
*(on screen at 02:33: the request flow again, titled "Initial Request", now with two empty boxes on the right: a dashed box "Trash" and a solid box "Cache")*

```mermaid
flowchart LR
    subgraph IR["Initial Request"]
        UM["User Message<br/>Summarize this<br/>long text: #lt;text#gt;"]
    end
    UM --> C
    subgraph C["Claude"]
        S1["Tokenize the prompt"]
        S2["Create embeddings<br/>for each token"]
        S3["Add context based on<br/>surrounding text"]
        S4["Generate output text"]
    end
    C --> AM["Assistant Message<br/>#lt;Summary#gt;"]
    TR["Trash"]
    CA["Cache"]
```

Maybe we could say that whenever we make an initial request off to Claude and Claude goes through all that initial work on our user message that we are sending in, rather than taking the results of all that analysis and throwing into the trash. Maybe we could instead cash all that work or put it into some temporary data store.

<!-- diagram from video at 03:00 -->
*(on screen at 03:00: the three input-processing cards have moved out of "Claude" into the "Cache" box; "Generate output text" stays in "Claude" and "Trash" stays empty)*

```mermaid
flowchart LR
    subgraph IR["Initial Request"]
        UM["User Message<br/>Summarize this<br/>long text: #lt;text#gt;"]
    end
    UM --> C
    subgraph C["Claude"]
        S4["Generate output text"]
    end
    C --> AM["Assistant Message<br/>#lt;Summary#gt;"]
    TR["Trash"]
    subgraph CA["Cache"]
        S1["Tokenize the prompt"]
        S2["Create embeddings<br/>for each token"]
        S3["Add context based on<br/>surrounding text"]
    end
```

Then if we ever make a follow-up request and we include the exact same input user message, Claude could go into its cache. And say, hey, I just saw this exact same message a moment ago.

<!-- diagram from video at 03:03 -->
*(on screen at 03:03: slide "Cache", a two-column table; the left cell holds the message card, the right cell the three step cards)*

| If I ever see this message again... | ...I’ll reuse this work I already did |
| --- | --- |
| User Message: Summarize this long text: \<text\> | Tokenize the prompt<br/>Create embeddings for each token<br/>Add context based on surrounding text |

And I saved the work of all the analysis around that particular message. So rather than reanalyze the message again, it could reuse all the work that it did previously. And hopefully this would dramatically speed up the process of generating some amount of text. Because again, we are reusing some work that we had already done.

This idea of saving some work from a request to be used later on is exactly what prompt caching is all about. So let's come back in just a moment and we're going to walk through some of the implementation details of prompt caching and really understand how it is implemented by Claude.

<!-- diagram from video at 03:35 -->
*(on screen at 03:35: summary slide "Prompt Caching", shown for the last second of the video; bullets on the left, with the words set in bold or italics on the slide marked the same way here)*

- **Requests that use cached content are cheaper and faster to execute**
- Initial request will *write* to the cache
- Follow up requests can *read* from the cache
- Cache lives for one hour
- **Only useful if you’re repeatedly sending the same content** (but this happens *extremely* frequently)

<!-- diagram from video at 03:35 -->
```mermaid
flowchart LR
    subgraph IR["Initial Request"]
        P1["Please<br/>summarize this..."]
    end
    P1 --> C1["Claude"]
    subgraph K1["Cache"]
        W1["Work done to<br/>process message"]
    end
    subgraph FR["Follow up Request"]
        P2["Please<br/>summarize this..."]
    end
    P2 --> W2
    subgraph C2["Claude"]
        W2["Work done to<br/>process message"]
    end
    K2["Cache"]
```


### Lesson notes

Prompt caching is a feature that speeds up Claude's responses and reduces the cost of text generation by reusing computational work from previous requests. Instead of throwing away all the processing work after each request, Claude can save and reuse it when you send similar content again.

### How Claude Normally Processes Requests

To understand prompt caching, let's first look at what happens during a typical request without caching enabled.

![A typical request: our server sends Claude a user message, "Summarize this long text:" then a text placeholder.](images/f34cfa8bf918.jpg)

When you send a message to Claude, it doesn't immediately start generating a response. Instead, Claude does a tremendous amount of preprocessing work on your input:

![The first three of the steps below are work done on the input message only; the fourth generates the summary Claude returns.](images/2c5fc9b8ab85.jpg)

- Tokenizes the prompt into smaller pieces
- Creates embeddings for each token
- Adds context based on surrounding text
- Only then generates the actual output text

After sending you the response, Claude throws away all this computational work - the tokenization, embeddings, and context analysis all get discarded.

![Claude says "I'm ready to process the next request!" while the four steps listed above sit in a dashed box labeled "Trash".](images/c5670ac3a856.jpg)

### The Problem with Discarding Work

This becomes inefficient when you make follow-up requests that include the same content. For example, in a conversation where you're asking Claude to refine a summary of the same long text:

![Follow up request sends Claude the same summarize message as before, its summary, and a user message asking for more focus.](images/162ab5f5fd0c.jpg)

Claude has to repeat all the same preprocessing work on content it just analyzed moments ago. As Claude might think to itself: "I just processed that message and threw away all the work I did - I could have reused it!"

![Follow-up request of three messages: a user request to summarize a long text, the summary, then a request for more focus.](images/3e5343f6f094.jpg)

### How Prompt Caching Solves This

Prompt caching changes this workflow by saving the preprocessing work instead of discarding it:

![Claude's preprocessing steps, such as tokenizing the prompt, now sit in the Cache box, and the Trash box is empty.](images/c53467e87036.jpg)

When you make an initial request, Claude performs all the usual preprocessing but stores the results in a cache instead of throwing them away. The cache acts like a lookup table that says "If I ever see this message again, I'll reuse this work I already did."

![Cache table pairing a user message that asks Claude to summarize a long text with the three preprocessing steps it saves.](images/4bbeab1fdbfa.jpg)

### Key Benefits and Limitations

Prompt caching offers several advantages:

- **Faster responses:** Requests using cached content execute more quickly
- **Lower costs:** You pay less for the cached portions of your requests
- **Automatic optimization:** The initial request writes to the cache, follow-up requests read from it

However, there are important limitations to keep in mind:

- **Cache duration:** By default, cached content lives for 5 minutes, and each reuse refreshes that timer at no extra cost. You can optionally extend the lifetime to 1 hour, which carries a higher cache-write price.
- **Limited use cases:** Only beneficial when you're repeatedly sending the same content
- **High frequency requirement:** Most effective when the same content appears extremely frequently in your requests

Prompt caching works best for scenarios like document analysis workflows, where you're asking multiple questions about the same large document, or iterative editing tasks where the base content remains constant while you refine specific aspects.
