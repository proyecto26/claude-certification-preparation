# Rules of prompt caching

> Source: https://academy.claude.com/courses/building-with-the-claude-api/rules-of-prompt-caching · 3 min

### Video: Rules of prompt caching

Now that we understand the theory, we are going to explore how prompt caching Claude actually works. The core idea of prompt caching is identical to what we discussed in the last video.

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: slide "Prompt Caching", bullets on the left with the words set in bold or italics on the slide marked the same way here; on the right the diagram below, at its starting state)*

- **Requests that use cached content are cheaper and faster to execute**
- Initial request will *write* to the cache
- Follow up requests can *read* from the cache
- Cache lives for one hour
- **Only useful if you’re repeatedly sending the same content** (but this happens *extremely* frequently)

<!-- diagram from video at 00:05 -->
```mermaid
flowchart LR
    subgraph IR["Initial Request"]
        P1["Please<br/>summarize this..."]
    end
    P1 --> W1
    subgraph C1["Claude"]
        W1["Work done to<br/>process message"]
    end
    subgraph K1["Cache"]
        H1["Write processing<br/>work here"]
    end
    subgraph FR["Follow up Request"]
        P2["Please<br/>summarize this..."]
    end
    P2 --> H2
    subgraph C2["Claude"]
        H2["Read previously<br/>processed work here"]
    end
    subgraph K2["Cache"]
        W2["Work done to<br/>process message"]
    end
```

We will make an initial request off to Claude. Claude is going to do some processing on that initial message, and then Claude is going to save all that work into a temporary cache. Then, if we make a follow-up request at some future point in time and include the identical exact same message, rather than processing that message all over again, Claude is going to instead look into the cache, find the work that it had already saved, and load it up.

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: the same slide after the two black cards were dragged: in the top half the card sits in "Cache" and "Claude" is empty, in the bottom half the card sits in "Claude" and "Cache" is empty)*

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

Just to be clear, the work that we saved to the cache does not persist forever. It is only stored there for one hour. You're going to find prompt caching is most useful any time that you are repeatedly sending the same content over to Claude again and again and again, because it really is this kind of two-phase process.

We have to make that initial request to write some data into the cache, and then only the follow-up requests are going to be able to take advantage of that work that was done ahead of time. This caching system is not enabled by default with Claude. Instead, to turn on caching, we have to manually add a cache breakpoint to a block inside of one of our different messages.

And I've showed an example of that on the right-hand side in this example user message.

<!-- diagram from video at 01:13 -->
*(on screen at 01:13: slide "Cache Breakpoints"; bullets on the left; on the right a code card in which the three `cache_control` lines are framed, with an arrow from the label "Cache Breakpoint" to the frame)*

- Work done on messages is **not cached automatically**
- We have to manually add a ‘cache breakpoint’ to a block
- Work done for everything **before** the breakpoint will be cached
- Cache will only be used on follow up requests if the content up to and including the breakpoint is identical

```python
user_message = {
 "role": "user",
 "content": [
    {
      "type": "text",
      "text": "<Long prompt>",
      "cache_control": {
        "type": "ephemeral"
      }
    },
  ]
}
```

So all we have to do to turn on caching is put in that little cache control field. And there's a lot of rules around what that cache control thing actually does. But before we go into those rules and really explain what's going on, I want to give you a little tip here, something that's going to make your life a little bit easier.

Throughout this course, we've been making use of a little shorthand for writing out text blocks very frequently. And I'm showing that on the left-hand side. So this is a user message that is using the shorthand for defining a text block.

<!-- diagram from video at 01:43 -->
*(on screen at 01:43: slide with two code cards side by side; left card titled "Shorthand for writing a Text Block", shown below; right card titled "Longhand for writing a Text Block", the same `user_message` with `cache_control` as on the previous slide, with the caption "Use longhand form when adding a cache breakpoint")*

```python
user_message = {
 "role": "user",
 "content": "Hi there!"
}
```

If we have a user message that only has a little bit of text assigned to it, we can assign a string directly to that content field.

There is another way in which we can write out a text block, and I'm showing this alternative way of writing out a text block on the right-hand side. So the alternative method is to write out a content field, assign a list to it, and inside there put a dictionary that has a type of text and then a text field that contains your actual text.

Now, we have not really been making use of that long-hand form, but if you want to use cache control, you want to turn on this prompt caching feature, you have to write out these text fields in long form so you can actually add on that cache control field.

In other words, we have to write out cache control somewhere, and over here on the right-hand side, we have some place to put it. If we use the short form, there's no place for us to put it. When we add a breakpoint into a block, all the content in our entire request is going to be cached up to and including that breakpoint.

So in this scenario, if we send in a request like this, where the first block has a breakpoint, Claude is going to do some amount of work processing this text right here, and it's going to result in some amount of work done.

<!-- diagram from video at 02:35 -->
*(on screen at 02:35: a dotted horizontal line runs under the first block and through "Claude", with the labels "Cached" above it and "Not Cached" below it)*

```mermaid
flowchart LR
    subgraph IR["Initial Request"]
        subgraph UM["User Message"]
            B1["Text Block<br/>with<br/>Breakpoint<br/>Summarize this<br/>long text: #lt;text#gt;"]
            B2["Text Block<br/>Focus on..."]
        end
    end
    subgraph C["Claude"]
        W1["Work done to process<br/>“Summarize this...”"]
        W2["Work done to process<br/>“Focus on...”"]
    end
    subgraph K["Cache"]
        H["Write processing work here"]
    end
    B1 --> W1
    B2 --> W2
```

Because this text block has a breakpoint, this work is going to be stored inside the cache.

<!-- diagram from video at 02:52 -->
*(on screen at 02:52: the first work card has been dragged out of "Claude" into the placeholder in "Cache"; the arrow from the first block now ends in an empty area of "Claude")*

```mermaid
flowchart LR
    subgraph IR["Initial Request"]
        subgraph UM["User Message"]
            B1["Text Block<br/>with<br/>Breakpoint<br/>Summarize this<br/>long text: #lt;text#gt;"]
            B2["Text Block<br/>Focus on..."]
        end
    end
    subgraph C["Claude"]
        W2["Work done to process<br/>“Focus on...”"]
    end
    subgraph K["Cache"]
        W1["Work done to process<br/>“Summarize this...”"]
    end
    B1 --> C
    B2 --> W2
```

But this later work is after the breakpoint, so it's not going to be cached.

If we then send a follow-up request later on, Claude is going to take a look into the cache and find that some work was already done for processing this very first block.

So it's going to retrieve that work and use it to save itself a little bit of effort.

<!-- diagram from video at 03:05 -->
*(on screen at 03:05: slide "Follow Up Request"; at first the top slot in "Claude" is a dotted placeholder "Read previously processed work here" and the card "Work done to process “Summarize this...”" sits in "Cache"; then the card is dragged into that slot, which is the state drawn here, with "Cache" empty. A dotted line runs under the first block)*

```mermaid
flowchart LR
    subgraph FU["Follow Up Request"]
        subgraph U1["User Message"]
            B1["Text Block<br/>with<br/>Breakpoint<br/>Summarize this<br/>long text: #lt;text#gt;"]
            B2["Text Block<br/>Focus on..."]
        end
        subgraph A1["Assistant Message"]
            B3["Text Block<br/>#lt;Summary#gt;"]
        end
        subgraph U2["User Message"]
            B4["Text Block<br/>How does this<br/>compare to..."]
        end
    end
    subgraph C["Claude"]
        W1["Work done to process<br/>“Summarize this...”"]
        W2["Work done to process<br/>“Focus on...”"]
        W3["Work done to process<br/>“Summary...”"]
        W4["Work done to process<br/>“How does...”"]
    end
    K["Cache"]
    B1 --> W1
    B2 --> W2
    B3 --> W3
    B4 --> W4
```

One thing to keep in mind is that our follow-up request must have identical content inside of it all the way up to that breakpoint.

So for example, if our initial text block right here that had the breakpoint, if we added in just the word please to it, no longer is this content identical.

And so this work would not have been used as out of the cache.

<!-- diagram from video at 03:25 -->
*(on screen at 03:25: the same slide with the title changed to "Remember, content must be identical to cache!"; the word "Please" was typed in front of the first block's text and the first user message is framed; the cached card stays in "Cache", next to the box edge, and the top slot of "Claude" is again the dotted placeholder)*

```mermaid
flowchart LR
    T["Remember, content must<br/>be identical to cache!"]
    subgraph U1["User Message"]
        B1["Text Block<br/>with<br/>Breakpoint<br/>Please summarize<br/>this long text:<br/>#lt;text#gt;"]
        B2["Text Block<br/>Focus on..."]
    end
    subgraph A1["Assistant Message"]
        B3["Text Block<br/>#lt;Summary#gt;"]
    end
    subgraph U2["User Message"]
        B4["Text Block<br/>How does this<br/>compare to..."]
    end
    subgraph C["Claude"]
        H1["Read previously processed work<br/>here"]
        W2["Work done to process<br/>“Focus on...”"]
        W3["Work done to process<br/>“Summary...”"]
        W4["Work done to process<br/>“How does...”"]
    end
    subgraph K["Cache"]
        W1["Work done to process<br/>“Summarize this...”"]
    end
    B1 --> H1
    B2 --> W2
    B3 --> W3
    B4 --> W4
```

Instead, Claude would reprocess this entire block and all the content before it. Cached breakpoints can span across multiple different messages and multiple different blocks.

<!-- diagram from video at 03:30 -->
*(on screen at 03:30: a dotted line runs under the last block, the one with the breakpoint)*

```mermaid
flowchart LR
    T["Cache Breakpoints span<br/>Messages and can cache<br/>Assistant Messages"]
    subgraph U1["User Message"]
        B1["Text Block<br/>Summarize this long<br/>text: #lt;text#gt;"]
    end
    subgraph A1["Assistant Message"]
        B2["Text Block<br/>#lt;Summary#gt;"]
    end
    subgraph U2["User Message"]
        B3["Text Block<br/>with<br/>Breakpoint<br/>Focus the summary<br/>on..."]
    end
    subgraph C["Claude"]
        W1["Work done to process<br/>“Summarize this...”"]
        W2["Work done to process<br/>“Summary”"]
        W3["Work done to process<br/>“Focus...”"]
    end
    subgraph K["Cache"]
        H1["Write processing work here"]
        H2["Write processing work here"]
        H3["Write processing work here"]
    end
    B1 --> W1
    B2 --> W2
    B3 --> W3
```

So for example, if we send in a user message and then an assistant and then another user, and the very last message here has a block with a breakpoint, everything is going to be cached up to and including this block right here.

So we'd imagine that the work that is done to process all three of those messages is going to be stored inside the cache.

<!-- diagram from video at 03:50 -->
*(on screen at 03:50: the three work cards have been dragged out of "Claude" into the three placeholders in "Cache"; the three arrows now end in the empty "Claude" box)*

```mermaid
flowchart LR
    T["Cache Breakpoints span<br/>Messages and can cache<br/>Assistant Messages"]
    subgraph U1["User Message"]
        B1["Text Block<br/>Summarize this long<br/>text: #lt;text#gt;"]
    end
    subgraph A1["Assistant Message"]
        B2["Text Block<br/>#lt;Summary#gt;"]
    end
    subgraph U2["User Message"]
        B3["Text Block<br/>with<br/>Breakpoint<br/>Focus the summary<br/>on..."]
    end
    C["Claude"]
    subgraph K["Cache"]
        W1["Work done to process<br/>“Summarize this...”"]
        W2["Work done to process<br/>“Summary”"]
        W3["Work done to process<br/>“Focus...”"]
    end
    B1 --> C
    B2 --> C
    B3 --> C
```

Then when we make our follow-up request later on, as long as everything up to and including that breakpoint is identical, the work is going to be retrieved out of the cache.

And again, we're going to save ourselves a little bit of effort.

<!-- diagram from video at 04:00 -->
*(on screen at 04:00: slide "Follow Up Request" with the same three messages; at first "Claude" holds three dotted placeholders "Read processing work here" and the three cards sit in "Cache"; then the cards are dragged into the placeholders, which is the state drawn here, with "Cache" empty)*

```mermaid
flowchart LR
    subgraph FU["Follow Up Request"]
        subgraph U1["User Message"]
            B1["Text Block<br/>Summarize this long<br/>text: #lt;text#gt;"]
        end
        subgraph A1["Assistant Message"]
            B2["Text Block<br/>#lt;Summary#gt;"]
        end
        subgraph U2["User Message"]
            B3["Text Block<br/>with<br/>Breakpoint<br/>Focus the summary<br/>on..."]
        end
    end
    subgraph C["Claude"]
        W1["Work done to process<br/>“Summarize this...”"]
        W2["Work done to process<br/>“Summary”"]
        W3["Work done to process<br/>“Focus...”"]
    end
    K["Cache"]
    B1 --> W1
    B2 --> W2
    B3 --> W3
```

We are not restricted to adding cache points onto text blocks. We can also add them onto almost any other type of block, like an image block or a tool use or a tool result.

We can also add these onto tool schemas and onto system prompts as well. And I've shown an example of both those on the right-hand side.

<!-- diagram from video at 04:10 -->
*(on screen at 04:10: slide "Breakpoint Location"; bullets on the left; on the right two code cards, the first labeled "Tool definitions will be cached", the second "System prompt will be cached"; in each card the `cache_control` line is framed)*

- Not restricted to text blocks!
- Can add cache breakpoints to system prompts and tool definitions
- Useful when you have a long system prompt or a long list of tools
- **These are the most common caching opportunities since they rarely change between requests!**

```python
tools = [
 add_duration_to_datetime_schema,
 get_current_datetime_schema,
 {
   "name": "set_reminder",
   "description": "Sets a reminder...",
   "input_schema": { ... },
   "cache_control": {"type": "ephemeral"}
 }
]
```

```python
system = [
 {
   "type": "text",
   "text": "You are a senior software...",
   "cache_control": {"type": "ephemeral"}
 }
]
```

You are very often going to enable caching for your tools and for your system prompt as well, because it turns out that for most applications, not all, but for many applications, your system prompt and your list of tools don't end up changing.

So these are excellent places to place a cache breakpoint. In total, we can apply a breakpoint to tool schemas, system prompts, and message blocks. Now, these are not three separate cache systems.

And let me show you exactly what I mean by that. Whenever you add in tools, a system prompt, and messages, behind the scenes, these all get joined together when they are fed into Claude, and they get joined together in that particular order.

It is first the tools, then the system prompt, and then your list of messages. So if you place a cache breakpoint on your very last tool, everything up to and including that last tool will be cached.

But the system prompt and your list of messages will not be cached. So if we then make a follow-up request and we change that assistant message right there, totally fine.

<!-- diagram from video at 05:00 -->
*(on screen at 05:00: slide "Cache Ordering": two columns of stacked cards, each with a downward arrow along its left side, and one arrow from the first column to the second; "Tool #3 Cache Breakpoint" and "Assistant Message Changed" are highlighted)*

```mermaid
flowchart LR
    subgraph R1["Request #1"]
        direction TB
        A1["Tool #1"] ~~~ A2["Tool #2"] ~~~ A3["Tool #3<br/>Cache Breakpoint"] ~~~ A4["System Prompt"] ~~~ A5["User Message"] ~~~ A6["Assistant Message"] ~~~ A7["User Message"]
    end
    subgraph R2["Request #2"]
        direction TB
        B1["Tool #1"] ~~~ B2["Tool #2"] ~~~ B3["Tool #3<br/>Cache Breakpoint"] ~~~ B4["System Prompt"] ~~~ B5["User Message"] ~~~ B6["Assistant Message<br/>Changed"] ~~~ B7["User Message"]
    end
    R1 --> R2
```

We're still going to save ourselves a little bit of work because the list of tools was cached ahead of time. The last thing I want to mention very quickly is that we can add in multiple different cache breakpoints, up to four in total.

So I might decide to add in a cache breakpoint at the last tool schema that I pass in, and then maybe I add in a cache breakpoint on this assistant message down here.

If I then make a follow-up request and I change the user message down here, no problem, we're going to save ourselves the work of having to reprocess the entire list of tools and the system prompt and user message as well.

<!-- diagram from video at 05:20 -->
*(on screen at 05:20: the same slide edited: both requests now have a second breakpoint on the assistant message, and the last user message of Request #2 is the highlighted one)*

```mermaid
flowchart LR
    subgraph R1["Request #1"]
        direction TB
        A1["Tool #1"] ~~~ A2["Tool #2"] ~~~ A3["Tool #3<br/>Cache Breakpoint"] ~~~ A4["System Prompt"] ~~~ A5["User Message"] ~~~ A6["Assistant Message<br/>Cache Breakpoint"] ~~~ A7["User Message"]
    end
    subgraph R2["Request #2"]
        direction TB
        B1["Tool #1"] ~~~ B2["Tool #2"] ~~~ B3["Tool #3<br/>Cache Breakpoint"] ~~~ B4["System Prompt"] ~~~ B5["User Message"] ~~~ B6["Assistant Message<br/>Cache Breakpoint"] ~~~ B7["User Message<br/>Changed"]
    end
    R1 --> R2
```

Likewise, if we change the first user message, well, then we're going to invalidate the cache for everything down here, but we'll still have the cache work for our list of tools.

<!-- diagram from video at 05:45 -->
*(on screen at 05:45: Request #1 as before; in Request #2 the first user message is now the highlighted "User Message Changed" card, and the last card reads "Assistant Message")*

```mermaid
flowchart LR
    subgraph R1["Request #1"]
        direction TB
        A1["Tool #1"] ~~~ A2["Tool #2"] ~~~ A3["Tool #3<br/>Cache Breakpoint"] ~~~ A4["System Prompt"] ~~~ A5["User Message"] ~~~ A6["Assistant Message<br/>Cache Breakpoint"] ~~~ A7["User Message"]
    end
    subgraph R2["Request #2"]
        direction TB
        B1["Tool #1"] ~~~ B2["Tool #2"] ~~~ B3["Tool #3<br/>Cache Breakpoint"] ~~~ B4["System Prompt"] ~~~ B5["User Message<br/>Changed"] ~~~ B6["Assistant Message<br/>Cache Breakpoint"] ~~~ B7["Assistant Message"]
    end
    R1 --> R2
```

<!-- diagram from video at 05:58 -->
*(on screen at 05:58: the cards below the first breakpoint are removed from Request #2, leaving only the part that is still read from the cache)*

```mermaid
flowchart LR
    subgraph R1["Request #1"]
        direction TB
        A1["Tool #1"] ~~~ A2["Tool #2"] ~~~ A3["Tool #3<br/>Cache Breakpoint"] ~~~ A4["System Prompt"] ~~~ A5["User Message"] ~~~ A6["Assistant Message<br/>Cache Breakpoint"] ~~~ A7["User Message"]
    end
    subgraph R2["Request #2"]
        direction TB
        B1["Tool #1"] ~~~ B2["Tool #2"] ~~~ B3["Tool #3<br/>Cache Breakpoint"]
    end
    R1 --> R2
```

So we are very often going to add in multiple different cache breakpoints, if appropriate. We might decide to cache our entire list of tools and the system prompt, and maybe some number of messages as well.

Exactly where you place these different breakpoints really just comes down to your particular application. The very last thing I want to share with you is that there is a minimum content length for caching.

So in order to cache some amount of content, we must cache at least 1024 tokens.

<!-- diagram from video at 06:15 -->
*(on screen at 06:15: slide "Minimum Content Length" with one bullet, "Content must be at least 1024 tokens long to be cached (sum of all messages/blocks you’re trying to cache)", and two code cards on the right; the first card is labeled "“Hi there!” isn’t 1024 tokens long - not written to cache", the second "“Hi there!” duplicated 500 times is >1024 tokens. Cached!")*

```python
conversation = [{
 "role": "user",
 "content": [
   {
     "type": "text",
     "text": "Hi there!",
     "cache_control": {
       "type": "ephemeral"
     }
   },
 ]
}]
```

```python
conversation = [{
 "role": "user",
 "content": [
   {"type": "text", "text": "Hi there!"},
   {"type": "text", "text": "Hi there!"},
   {"type": "text", "text": "Hi there!"},
   # repeat 500 times...
   {
     "type": "text",
     "text": "Hi there!",
     "cache_control": {
       "type": "ephemeral"
     }
   },
 ]
}]
```

So on the top right-hand example, I've got a cache breakpoint on a message that has only the text, hi there.

This is definitely not 1024 tokens long, so this content would not be written to the cache. But if I took that text block and duplicate it 500 times, now I've probably got greater than 1024 tokens, so this entire list of different blocks would be cache.

### Lesson notes

Prompt caching in Claude works by storing the computational work done on your messages so it can be reused in follow-up requests. This makes subsequent requests both faster and cheaper to execute, but only when you're repeatedly sending identical content.

The process is straightforward: your initial request writes processing work to the cache, and follow-up requests can read from that cache instead of reprocessing the same content. By default, the cache lives for 5 minutes, so this feature is only useful if you're repeatedly sending the same content within that timeframe. Many applications do this. If you need longer, a 1-hour cache duration is also available at a higher cache-write price.

### Cache Breakpoints

Caching isn't enabled automatically - you need to manually add cache breakpoints to specific blocks in your messages. Here's how it works:

- Work done on messages is **not cached automatically**
- You must manually add a 'cache breakpoint' to a block
- Work done for everything **before** the breakpoint will be cached
- Cache will only be used on follow-up requests if the content up to and including the breakpoint is identical

![A user message with a long prompt text block and a cache_control field set to type "ephemeral", the cache breakpoint.](images/2779a78a7771.jpg)

To add a cache breakpoint, you need to use the longhand form for writing text blocks instead of the shorthand:

![Shorthand user_message with content "Hi there!" next to longhand with a text block plus cache_control type "ephemeral".](images/97c071649fbc.jpg)

The shorthand form doesn't provide a place to add the cache control field, so you must use the expanded format with the `cache_control` field set to `{"type": "ephemeral"}`.

### How Cache Breakpoints Work

When you place a cache breakpoint in a message, Claude caches all the processing work up to and including that breakpoint. Content after the breakpoint is processed normally without caching.

![Work to process the "Summarize this" block with the breakpoint is cached, while the later "Focus on" block is not.](images/9d5e67fff198.jpg)

For the cache to be useful in follow-up requests, the content must be identical up to the breakpoint. Even small changes like adding the word "please" will invalidate the cache and force Claude to reprocess everything.

![The breakpoint sits in the last user message, so Claude's work on the earlier user and assistant messages is cached too.](images/bfeefd9e4074.jpg)

### Cross-Message Caching

Cache breakpoints can span across multiple messages and message types. If you place a breakpoint in a later message, all previous messages (user, assistant, etc.) will be included in the cached content.

![The breakpoint sits on the last user message, "Focus the summary on", so Claude reads cached work for all three messages.](images/a93fd8ec510e.jpg)

This is particularly useful for conversations where you want to cache the entire context up to a certain point.

### System Prompts and Tools

You're not limited to text blocks - cache breakpoints can be added to:

- System prompts
- Tool definitions
- Image blocks
- Tool use and tool result blocks

![A cache_control field set to type "ephemeral" in the last tool definition and in the system prompt block, caching both.](images/cd81704d36d8.jpg)

System prompts and tool definitions are excellent candidates for caching since they rarely change between requests. This is often where you'll get the most benefit from prompt caching.

### Cache Ordering

Behind the scenes, Claude processes your request components in a specific order: tools first, then system prompt, then messages. Understanding this order helps you place breakpoints effectively.

![Tool 3 is the cache breakpoint in Request 1, above the system prompt and messages; Request 2 shows only Tool 1 to Tool 3.](images/28440d7825fc.jpg)

You can add up to four cache breakpoints total. For example, you might cache your tools, then add another breakpoint partway through your conversation history. This gives you flexibility in what gets cached when different parts of your request change.

![Cache breakpoints in request 1 at tool 3 and an assistant message; request 2 repeats tools 1 to 3 and the tool 3 breakpoint.](images/800aa4c461a1.jpg)

### Minimum Content Length

There's a minimum length for caching, and it depends on the model. For Claude Haiku 4.5, the model this course uses, content must be at least 4,096 tokens long to be cached. This is the sum of all messages and blocks you're trying to cache, not individual blocks.

A message like "Hi there!" is far too short to be cached, but a genuinely long prompt reaches the minimum. Content under the minimum is simply processed without caching, and no error comes back. To tell, look at the response's usage: `cache_creation_input_tokens` and `cache_read_input_tokens` will both be 0.

The key to effective prompt caching is identifying which parts of your requests stay consistent across multiple calls and placing breakpoints strategically to maximize reuse while minimizing cache invalidation.
