# Rules of prompt caching

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/rules-of-prompt-caching · 10 min

### Video: Rules of prompt caching

Now that we understand the theory, we are going to explore how prompt caching Claude actually works. The core idea of prompt caching is identical to what we discussed in the last video. We will make an initial request off to Claude, Claude is going to do some processing on that initial message, and then Claude is going to save all that work into a temporary cache.

Then if we make a follow-up request at some future point in time and include the identical exact same message, rather than processing that message all over again, Claude is going to instead look into the cache, find the work that it had already saved, and load it up. Just to be clear, the work that we saved to the cache does not persist forever.

It is only stored there for 5 minutes. You're going to find prompt caching is most useful anytime that you are repeatedly sending the same content over to Claude again and again and again, because it really is this kind of two-phase process. We have to make that initial request to write some data into the cache, and then only the follow-up requests are going to be able to take advantage of that work that was done ahead of time.

To enable and control prompt caching, we are going to make use of a new type of message part called a cache point. So by default, there is no prompt caching enabled with Claude. We have to add in these additional new types of parts into our different messages. You might recall that we have other types of parts we've already discussed, like a text part and an image part and so on.

So this is just yet another type of message part that we're going to need to understand. When we include a cache point inside of a message, we are telling Claude that we want to cache all the work that is done for all the text up to that point inside of our message. Now, that's really confusing to hear in just plain words. So let me, as usual, show you a quick diagram here.

All right, so let's imagine that we have an initial request that we send off to Claude. We have a text part, then a cache point, and then another text part. As usual, because this is an initial request, Claude is going to go through some amount of work that is done to process the first text part and the second text part. And we're going to visualize that with this box right here and this box right here.

Because we put the cache point in between these two parts, everything before this cache point is going to be cached. So in other words, this work right here, it's going to be cached. But everything after the cache point, in other words, this right here, is not going to be stored in cache. If we then make a follow-up request where that initial text part is identical to the one we had sent previously.

So here's that same exact text part right here that is above the cache point. Rather than trying to process that chunk of text again, Claude is going to see if it already has something stored inside of the cache. In this case, it does. So it's going to reuse this bit right here.

Claude is not going to look into the cache to see if it has already processed these other text parts previously, because they are all listed after this cache point. Now, a key point to understand here is that the caching system is only going to work if everything before the cache point is identical.

So in this case, before the cache point, I have one text part that says exactly summarize this long text and then whatever text we want to summarize. If we instead made a follow-up request where the text part was slightly different, if it said something like, please summarize this long text, well, this text part is now different.

So Claude would not attempt to use this cached work that it had previously generated. Instead, Claude is going to ignore the cache and generate a new analysis or go through all the work once again on this brand new text part that it has not seen previously. The next thing to understand is that cache points are not limited to just one single message or one single text part.

They can be used to store work that is done on multiple different messages, multiple different parts, even assistant messages. For example, if we make an initial request like the one you see right here, where we have our cache point all the way down here at the bottom, Claude is going to process all the different text parts across all the messages before it.

We're going to get some intermediate work like what you see. And then Claude is going to cache all that over here. Then if we make another follow-up message with the exact same text parts across all the different user message, assistant message, user message, we're going to reuse this cache.

So here's our follow-up request. Again, we have everything identical before the cache point. We're going to reuse all that work that we had done ahead of time. Before we move on, there are two other very quick ideas I want to share with you around prompt caching.

First, there is a minimum amount of content required for Claude to cache its work. There must be at least 1024 tokens worth of content before a cache point in order for Claude to actually cache its work. So in the first example up here, the only content that we have before the cache point is a single text message of hi there. That is definitely not 1024 tokens long.

So in this case, we are not going to write anything to cache. But down here, if I've got hi there, hi there, hi there repeated 500 times or so, that is probably going to be greater than 1024 tokens worth of content. So all the different text parts right here, the result of processing all of them is going to be cached, and we can make use of that cache on follow-up requests.

The other big item that I want you to be aware of around prompt caching is that we are not limited to just caching message parts. We can also put in cache points on tool definition lists, so the actual list of schemas we pass in, and we can also provide cache points on system prompts as well. So, for example, when we pass in a list of tools, the actual tool specs, where we write out all that JSON, can end up being rather long, and they count towards our token budget for any given request.

So when we pass in our list of tools, we might put in all of our different JSON schema specs, and then a cache point right after it. The same thing can be done for a system message as well. We can pass in a text part that includes the actual system prompt that we want to cache, and then right after that, a cache point.

Now, even though I'm tossing this idea of caching the tool schemas and system prompts towards the end of this video, this actually ends up being one of the more common locations where you are going to implement prompt caching. Because in reality, it's rather rare that we are going to change our list of tools or even the system prompt between requests. So because we are going to very often make the same request with the same exact list of tools and system prompt, you're very often going to want to put in cache points.

All right, so now that we understand all this theory around prompt caching, it's time to actually get our hands dirty by writing out some code.

### Lesson notes

Prompt caching in Claude works by storing the computational work done on messages so it can be reused in follow-up requests. This makes subsequent requests both cheaper and faster to execute, but only when you're repeatedly sending the same content.

![Claude writes the work done on the prompt "Please summarize this" to the cache, then reads it on the follow-up request.](images/097732ecdd54.png)

The process follows a two-phase pattern: the initial request writes to the cache, and follow-up requests can read from it. The cache only lives for 5 minutes, so this feature is most useful when you're sending the same content repeatedly within a short timeframe.

### Cache Points

Prompt caching isn't enabled automatically - you need to manually add cache point message parts to control what gets cached. Cache points tell Claude to cache all the work done for everything before that point in your message.

![A user message like the code below, with an arrow labeling the highlighted cachePoint part after the "Long prompt" text.](images/a5cae96fc1ad.png)

Here's how you add a cache point to a user message:

```python
user_message = {
  "role": "user",
  "content": [
    {"text": "Summarize this long text: ..."},
    {"cachePoint": {"type": "default"}}
  ]
}
```

The key rule is that work done for everything before the cache point will be cached, but anything after the cache point won't be stored in the cache.

### How Cache Points Work

![Initial request: Claude's work on "Summarize this long text" before the cache point is cached but not its work on "Focus on".](images/c5fbe6101c59.png)

When you make an initial request with a cache point, Claude processes all the content and stores the work done up to that cache point. On follow-up requests, if the content before the cache point is identical, Claude reads the previously processed work from cache instead of reprocessing it.

![Claude reads cached work for "Summarize this long text" and processes only the three parts after the cache point.](images/6c453da9b6bf.png)

The cache will only be used if the content before the cache point is completely identical. Even small changes like adding "Please" to the beginning of your prompt will prevent cache usage, forcing Claude to process everything from scratch.

![The prompt now begins with "Please", so it no longer matches the cached work for "Summarize this".](images/9a7504d0101b.png)

### Caching Across Messages

Cache points can span multiple messages and even include assistant messages. This means you can cache entire conversation histories up to a certain point.

![A summarize request, an assistant summary, then a user message ending in a cache point, so work for all three is cached.](images/af18cf98e698.png)

For example, you might have a conversation with a user message, assistant response, and another user message, with a cache point at the end. All the processing work for that entire conversation thread gets cached and can be reused.

### Minimum Content Length

There's a minimum length for caching, and it depends on the model. For Claude Haiku 4.5, the model this course uses, content must be at least 4,096 tokens long to be cached. This is the sum of all messages and parts you're trying to cache before the cache point.

A message like "Hi there!" is far too short to be cached, but a long prompt reaches the minimum. Content under the minimum is processed without caching, and the request still succeeds.

### Cache Point Locations

Cache points aren't restricted to user messages. You can add them to system prompts and tool definitions, which are actually the most common caching opportunities.

!["Tool definitions will be cached" and "System prompt will be cached" label the tools and system code, each shown below.](images/b0cbe00c8457.png)

For tool definitions:

```python
tools = [
  {"toolSpec": add_duration_to_datetime_schema},
  {"toolSpec": get_current_datetime_schema},
  {"cachePoint": {"type": "default"}}
]
```

For system prompts:

```python
system = [
  {"text": "You are a senior software..."},
  {"cachePoint": {"type": "default"}}
]
```

These are the most valuable caching opportunities because system prompts and tool lists rarely change between requests, making them perfect candidates for caching.
