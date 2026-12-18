# Prompt caching in action

> Source: https://academy.claude.com/courses/claude-with-google-cloud-s-vertex-ai/prompt-caching-in-action · 8 min

### Video: Prompt caching in action

Time to get our hands dirty with prompt caching. I've created a new notebook called 003 caching. You will of course find it attached to this lecture. Inside of here you'll find a section called prompt with 6k tokens. So this is meant to serve as a system prompt. We're going to use it in a little bit. In addition, there is a tool schema section. It has several different tool schemas to find inside of it. All these different tool schemas put together total up to about 1.7k tokens. We're going to work on updating our chat function, which is inside the cell up here called helper functions.

We're going to make sure that our chat function always enables prompt caching for our tool schemas and our system prompt by default. So let me show you how you would do that. Inside the helper function cell, I'm going to scroll down to our chat function. Here it is right here. I'm going to scroll down a little bit further and you'll notice I added in two to-do items. First, if a tools list is provided, I want to always cache the list of tools.

Secondly, if we provide a system prompt, I want to cache that as well. Remember that we can have multiple different cache breakpoints inside of a single request. So if we end up passing both a system prompt and a list of tools, we're going to set two different cache breakpoints. Let's first take care of caching our list of tools.

Now to do so, remember we need to modify the very last tool schema that we pass into Claude. We need to, in particular, add on that cache control field. So we could do something like this. We could just say tools, negative one, and then set a cache control field on it of type ephemeral, like so.

This would definitely work, but it's not the best coding technique. You see, this will actually modify our tool schema by adding in the cache control field to it. There might be some scenario in our application where we later on decide to change the order of our tool schemas that we're passing in. And if we did so, we would then end up with multiple different cache breakpoints being set up inside of our tool schema, which might not be exactly what we desire.

So a little bit better way of doing this would be to first create a copy of our tools list. Then we will clone the last tool schema inside there and add the cache control field to it. So let me show you how to do that. I'm going to make a new variable called tools clone, which will come from calling tools.copy.

So that's going to make a total copy of the list. Next, I'm going to copy the very last tool inside there. I'm then going to add on the cache control field to the last tool schema. So that will be type ephemeral.

Then I'm going to overwrite the last element inside tools clone with the tool schema copy that I just made. Tools clone at negative one will be the last tool. And I'm going to assign my tools clone to the tools param. Now, just to repeat here really quickly, all this copy logic I have inside of here, it's not strictly necessary.

It's just good practice. Again, in case we ever decide to change our list of tools at some point in time. Next up, we'll take care of the second to do. So if we pass in a system prompt, I want to make sure that we always set a cache breakpoint on it.

To do so, I'm going to remove the comment. I will replace system with a list. We're going to put inside of here a text block. So it will be a dictionary with a type of text, text of system, and then finally a cache control type ephemeral.

And that's it. All right, so let's now run the cell. We're going to go down to the very bottom and test out this caching that we have set up. So down here at the very bottom, I've already defined a list of tools.

These are tool schemas that are defined inside the cell right above. We've also got that very large system prompt right here of code prompt. So let's first try just passing in nothing at all. So no list of tools, no prompt whatsoever.

And we're just going to see the number of tokens that are used to process the message of what's 1 plus 1 and generate a response. So if I run this, I'll get back an output and we can notice that there is a usage field inside of here. So it looks like we sent in 14 tokens and we got 11 out. Let's now try adding in our list of tools.

So when I add that in and run this, we're now going to see a very different usage field. Now our usage has a cache creation input tokens of 1,700. That means that Claude has seen that we want to do cache our schemas. So it has written into the cache a total of about 1,700 tokens.

So now if we make a follow-up request immediately without changing anything about it, we'll see that we are now going to read a certain number of tokens out of our cache. So now we've got a cache read of 1,700. That means that we have successfully stored our schemas inside the cache and then retrieve them at some point in time in the future.

Now, if we change our user message here in any way, maybe by deleting that question mark at the end and then rerun this, we are still going to read out of the cache because remember the caching order is the list of tools, then our system prompt, and then our different messages. So we'll still read out of the cache like so. However, if we change any of our tools in any way whatsoever, we're going to invalidate the cache.

So if I go up to my list of tools, I'm going to change the description on the very first tool. I'm going to remove the S on the word adds. So now let's just add a specified duration. Now, if I rerun the cell, I've changed my tool schema.

And that means that the cache breakpoint that we have applied to all of our different tools is no longer going to apply. If I run the very bottom cell again, we'll see an updated value of usage. So now we're going to have a cache write once again. So we're no longer reading.

We're now back to writing because we have sent in a list of tools that as far as Claude is concerned is completely different. All right. So now let's try adding in our system prompt. I'm going to go to our chat function and I'll add in system code prompt.

So now when we make this request, remember the order of caching. It is tools, then the system prompt, and then our list of messages. Because we are leaving our list of tools completely identical, but we are changing the system prompt, I would expect to see a partial cache read and then a cache write at the same time.

The cache read that we're going to see is because we are making use of the same list of tools. And the cache write is going to because we are setting up a new cache breakpoint by sending in this new prompt. So I'm going to run this. And now we should see a, there we go, a cache read of 1700 and a cache write of 6.3.

Now, just like our list of tools, if we go up to our system prompt and we change this prompt in any way, maybe by just removing the word builder at the very end here and then rerunning that cell. Now, once again, as far as Claude is concerned, if we send in another request, this will be a completely different system prompt. So we are going to lose out on all the cache data we had previously around the system prompt.

So now I'll send this again and we will once again see a cache read of about 1.7. There we go. And then we are once again writing this brand new system prompt. So that's another 6.3.

All right, my friends, that is prompt caching. Again, you're going to very often use prompt caching anytime you are sending in identical content, either in the form of the same list of messages, the same tool schemas, or the same system prompt.

### Lesson notes

The notebooks for this course aren't available here.

Prompt caching is a powerful optimization feature that makes requests cheaper and faster when you're repeatedly sending the same content to Claude. The initial request writes to the cache, and follow-up requests can read from it. The cache lives for 5 minutes and is extremely useful since many applications send identical tool schemas, system prompts, or message histories repeatedly.

![Claude writes the work done on the prompt "Please summarize this" to the cache, then reads it on the follow-up request.](images/8268dec9cc1f.png)

### How Prompt Caching Works

When you mark content for caching, Claude processes it once and stores the result. Subsequent requests that include the exact same content can skip the processing step and read directly from the cache. This only works if the cached content is identical - even a single character change invalidates the cache.

You can set multiple cache breakpoints in a single request. The caching order follows this sequence:

- Tool schemas
- System prompt
- Message history

### Setting Up Tool Schema Caching

To cache tool schemas, you need to add a `cache_control` field to the last tool in your list. Here's the proper way to do it without modifying your original tool schemas:

```python
if tools:
    tools_clone = tools.copy()
    last_tool = tools_clone[-1].copy()
    last_tool["cache_control"] = {"type": "ephemeral"}
    tools_clone[-1] = last_tool
    params["tools"] = tools_clone
```

This approach creates copies of both the tools list and the last tool schema before adding the cache control field. This prevents accidentally modifying your original tool definitions, which could cause issues if you reorder tools later.

### System Prompt Caching

For system prompts, you need to structure the system parameter as a list with a text block that includes the cache control field:

```python
if system:
    params["system"] = [
        {
            "type": "text",
            "text": system,
            "cache_control": {"type": "ephemeral"}
        }
    ]
```

### Understanding Cache Behavior

When you make your first request with cacheable content, you'll see `cache_creation_input_tokens` in the usage field. This shows how many tokens Claude wrote to the cache. On subsequent requests with identical content, you'll see `cache_read_input_tokens` instead.

If you have both cached and new content in the same request, you might see both cache reads and cache writes. For example, if you keep the same tool schemas but change the system prompt, you'll read the tools from cache while writing the new system prompt to cache. You only get that partial read when the tools alone reach the minimum length, because a cache breakpoint whose content up to that point is under the minimum doesn't write anything.

### Cache Invalidation

The cache is extremely sensitive to changes. Modifying even a single character in your tool schema description, system prompt, or any cached content will invalidate that cache entry. When this happens, Claude treats it as completely new content and creates a fresh cache entry.

This sensitivity means you should be thoughtful about what you cache. Tool schemas and system prompts that remain stable across many requests are ideal candidates. Dynamic content that changes frequently won't benefit from caching.

### Practical Implementation

In practice, you'll want to build caching into your chat functions by default. Most applications use the same tool schemas and system prompts across multiple requests, making them perfect for caching. The performance and cost benefits are significant when you're making many requests with similar content.

Remember that caching is most valuable when you're repeatedly sending the same content. Since this happens extremely frequently in real applications - especially with tool schemas and system prompts - implementing caching early in your development process will pay dividends as your application scales.
