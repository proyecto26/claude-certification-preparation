# Prompt caching

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/prompt-caching · 2 min

### Video: Prompt caching

The next feature that we are going to focus on is prompt caching. Prompt caching is used to speed up Claude's response and decrease the cost of text generation. To help you understand how prompt caching works, we're going to walk through what happens inside of Claude during a typical request that we make without any kind of prompt caching enabled at all. So again, this is just a normal request.

Now we've already spoken a little bit about normal requests in the entire flow, but don't worry, this time I'm going to add in a little bit of detail on what happens inside of Claude itself. As usual, everything begins with us sending a message off to Claude. And when Claude receives this message before actually generating any output text at all, it does a tremendous amount of work on the input message. In other words, Claude is going to internally create a tremendous number of internal data structures and do a tremendous number of calculations solely on the input text.

It will then eventually generate the output text using all that earlier work it did, and then send a response back to us in the form of some assistant message. After the response is sent off to us, Claude is going to then take the output text and the result of all those earlier calculations that were done on the input message, and just throw them all into the trash. Away it all goes. We see all that work kind of go up in smoke entirely.

Once Claude has gone through all that cleanup, it declares to the world, I am ready to process the next request. Now, let's imagine for a moment that after making this initial request, we then make a follow-up request. And in this follow-up request, let's just imagine that we are continuing this conversation. So we're going to attach a list of messages.

The first one will be the exact same message we had sent in a moment ago, and then the assistant message response we got back, and then some new user message that we're going to attach just to further the conversation along. So we're going to take all these messages and send them into Claude. And internally, Claude is probably going to be a little bit frustrated when it sees that first message. Because Claude is going to see that first message and think to itself, of course, this isn't quite what happens.

We can imagine this is kind of what's going on behind the scenes. Claude is going to see that first message and say, I just saw this message. I just did so much work to process it, and then I threw away all those calculations. And Claude is going to think to itself, I really wish I could reuse all that work that I did just 10 seconds ago and threw away.

If Claude had saved that work that it threw away just a moment ago, it would probably be able to send us back a response much more quickly. Because it doesn't have to repeat all that work. So now that we have seen this problem, let's think of some possible way to solve it. Well, here's one possible way that we could handle this problem.

Maybe we could say that whenever we make an initial request off to Claude and Claude goes through all that initial work on our user message that we are sending in, rather than taking the results of all that analysis and throwing into the trash. Maybe we could instead cash all that work or put it into some temporary data store. Then if we ever make a follow-up request and we include the exact same input user message, Claude could go into its cache. And say, hey, I just saw this exact same message a moment ago.

And I saved the work of all the analysis around that particular message. So rather than reanalyze the message again, it could reuse all the work that it did previously. And hopefully this would dramatically speed up the process of generating some amount of text. Because again, we are reusing some work that we had already done.

This idea of saving some work from a request to be used later on is exactly what prompt caching is all about. So let's come back in just a moment and we're going to walk through some of the implementation details of prompt caching and really understand how it is implemented by Claude.

### Lesson notes

Prompt caching is a feature that speeds up Claude's responses and reduces the cost of text generation by reusing computational work from previous requests. Instead of throwing away all the processing work after each request, Claude can save and reuse it when you send similar content again.

### How Claude Normally Processes Requests

To understand prompt caching, let's first look at what happens during a typical request without caching enabled.

![A usual request: our server sends Claude one user message, "Summarize this long text:" plus a text placeholder.](images/f670a1e4bee7.png)

When you send a message to Claude, it doesn't immediately start generating a response. Instead, Claude performs extensive preprocessing work on your input:

![Diagram marking the first three of Claude's four steps as work done on the input message only, before it returns a summary.](images/6a0ffdf4274c.png)

- Tokenizes the prompt (breaks text into smaller units)
- Creates embeddings for each token (mathematical representations)
- Adds context based on surrounding text
- Only then generates the actual output text

![The four processing steps selected inside the Claude box, ready to be dragged into an empty dashed box labeled "Trash".](images/a9af83a25065.png)

After sending you the response, Claude discards all this computational work. Everything gets thrown away, and Claude declares itself ready for the next request.

### The Problem with Repeated Content

Here's where things get inefficient. Imagine you're having a conversation with Claude, so your follow-up request includes:

![Follow up request with the same "Summarize this long text" message, Claude's summary, then "The summary needs more focus on".](images/119df7860755.png)

- The same original user message from before
- Claude's previous response
- Your new follow-up message

![In the follow-up request, Claude points back to the repeated first user message "Summarize this long text" it just processed.](images/23a082b372fe.png)

Claude has to reprocess that original message all over again, even though it just analyzed the exact same content moments earlier. As Claude might think: "I just processed that message and threw away all the work I did. I could have reused it!"

### How Prompt Caching Solves This

Prompt caching changes this wasteful process. Instead of discarding the preprocessing work, Claude saves it in a cache.

![Initial request passing through Claude's four steps to a summary reply, next to an empty Trash box and empty Cache box.](images/eaa63fb826af.png)

Here's how it works:

1. **Initial request:** Claude processes your message and writes the computational work to a cache
2. **Follow-up requests:** When Claude sees the same content again, it reads the previously processed work from the cache instead of starting over

![Cache table pairing a user message that asks to summarize a long text with the saved tokenizing, embedding and context work.](images/cfa29c6ccc3b.png)

The cache acts like a lookup table: "If I ever see this message again, I'll reuse this work I already did."

### Key Benefits and Limitations

![Claude writes the work done on the prompt "Please summarize this" to the cache, then reads it on the follow-up request.](images/5f97d3d94b77.png)

Prompt caching offers several advantages:

- **Faster responses:** Requests using cached content execute more quickly
- **Lower costs:** You pay less for processing that reuses cached work
- **Automatic optimization:** The initial request writes to cache, follow-up requests read from it

However, there are important limitations to keep in mind:

- **Short lifespan:** Cache only lives for 5 minutes
- **Exact matches required:** Only useful when you're repeatedly sending the same content
- **Common use case:** This happens extremely frequently in conversational applications and document analysis workflows

Prompt caching is particularly valuable for applications where users frequently reference the same documents, continue conversations, or iterate on similar prompts within a short timeframe.
