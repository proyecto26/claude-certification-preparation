# Controlling model output

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/controlling-model-output · 10 min

This lesson works with Claude Haiku 4.5, the model this course uses. Claude 4.6 and later models return an error when a request ends with a prefilled assistant message. On those models, steer Claude with your prompt or a system prompt, and use [structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) to get JSON.

### Video: Controlling model output

Besides just changing our prompts that we send into Claude, there are two other ways that we could strongly influence the output that we get out of it. So in this video, we're going to discuss two techniques. One is pre-filling assistant messages, and second is stop sequences. Let's first take a look at pre-filling assistant messages. Okay, let's imagine that we send Claude some kind of really tough-to-answer question, something like, is tea or coffee better at breakfast?

I have absolutely no idea what kind of response Claude would give me. As a matter of fact, let's go over to our Jupyter notebook really quickly and see what kind of response we get in the first place. So back over here, I have created a new notebook. Still has all the same code we had previously, though, so I'm still making a client, assigning my model ID, and then I define those three helper functions.

In the next cell down, I'm going to make a list of messages. I'm going to add in a user message of, is coffee or tea better for breakfast? And then let's see what we get with that. So after a brief pause, we're going to get back probably a rather long message because I think Claude has a lot of input on this topic, but you can see right away that it's just not really taking a position per se.

So there might be some scenarios where we want to strongly influence Claude one way or another, where we want to kind of direct its output or direct its response in some particular fashion. So one way we could do this is by prefilling an assistant response. With message prefilling, we're still going to assemble a list of messages. We're going to put our user prompt inside there, but there's going to be one extra little difference.

You and I are going to manually put on an assistant message at the very end, and you and I are going to author the content inside of that assistant message. We're then going to take this list and send it into Bedrock. And then in Claude, we can kind of imagine this is what goes on behind the scenes. We can imagine that Claude is going to see that first message and say to itself, okay, the user wants to know what I think about coffee versus tea.

It's then going to take a look at the second message, which is an assistant message. And because it is an assistant message, Claude is going to say to itself, oh, it looks like I already have some thoughts on the situation. So I better continue my final response that I'm going to send back using this as a starter. So Claude is going to essentially use this as the start of its response.

Because Claude sees the sentence coffee is better because that's going to very strongly steer it in the direction of supporting coffee as being better at breakfast. So chances are Claude is going to give us back a final assistant message that says something like it has higher caffeine, which implies talking about coffee. Now, the one very important thing here to distinguish is that whenever we put in this final assistant message right here, Claude is going to assume that that is kind of content that has already been authored. And it's going to continue its response from the very end of the sentence.

So you would kind of expect Claude to give you back a full response like this, where it says coffee is better because it has a higher caffeine. That is not the case. It's going to continue the response from the very end of whatever you pre-filled with. So in other words, this is not really a complete sentence.

And if you want to use this, you're probably gonna have to go back and kind of stitch together that text right there and that text right there. Okay. This is when you explain it, something that's kind of hard to understand, but in practice, it ends up being really easy once you see a demo or two. So let's just go write out some more code and see how this actually works.

So back over here, message pre-filling, super simple. All we have to do is say, add assistant message, and we'll say coffee is better because, and now when we send this off, Claude is hopefully going to give us something that supports coffee much more strongly than it did previously. So before it was kind of even on the fence. It said, oh yeah, either tea or coffee is fine.

But now it's message pre-filling, we have very strongly steered it towards preferring coffee. And of course we could say, tea is better because, okay, that works. And then of course we could just give it a neutral position and we could say, they are the same because, and then we get back the more neutral response that doesn't favor either of them. Now, once again, I want you to notice that when we use this message pre-filling, we get back kind of a partial response right here.

So it just says both drinks don't have any nutrients. So like I mentioned, when we were looking at the diagram, it's kind of up to you to take whatever your pre-filled response right here was and join it onto the end of the actual response when you're using this technique. So now that we have seen message pre-filling, let's take a look at our other topic for this video, which is stop sequences. Stop sequences are going to force Claude to stop generating a response as soon as it generates some particular string that you provide.

So let's imagine that we provide a prompt of count from one to 10, and naturally our expectation would be that we get back one, two, three, four, five, all the way up to 10. We could stop the generation early by providing a stop sequence of the string five. Then internally, whenever Claude generates the string five, it's going to immediately stop the response and send whatever it has generated already back to us. Again, let's take a look at a quick example of this stop sequences are provided as an additional parameter to our converse function.

So I'm going to scroll up a little bit, find where we define chat right here, because that's where we actually call it converse. I'm going to add in an additional optional keyword argument to the chat function itself. I'll call it stop sequences, and I'll default it to be an empty list. Then inside of the inference config dictionary, I will pass in stop sequences, like so.

I'm then going to make sure that I rerun that cell. Now let's test this out. I'm going to go down to the very bottom of my notebook and make a new cell. I'm going to copy everything out of the previous one, just to save a little bit of typing.

I'll remove the prefilled message and then update the user message to say count from one to 10. And if I run this as is, I'll expect to get back the full list of, well, one to 10. So if we wanted to truncate the response or stop it at a certain point, we could now add in to our chat function, a stop sequences keyword argument. That's going to be a list.

And inside there, we're going to put in all the different characters that we might want to stop at. These don't have to be individual characters. They could be full words. So I might say stop whenever you print out the character five.

And if I now run this, we'll see only one, two, three, four, and you'll notice that it does not include the character five. So five is removed entirely. We can put in as many stop sequences as we want. So I could also put in say three, four, like so.

And the response will just be stopped as soon as it sees any of these different sequences. Okay.

### Lesson notes

Beyond crafting better prompts, there are two powerful techniques for controlling Claude's output: prefilled assistant messages and stop sequences. These methods give you precise control over how Claude responds and when it stops generating text.

### Prefilled Assistant Messages

Message prefilling lets you provide the beginning of Claude's response, which strongly influences the direction of its answer. Instead of letting Claude decide how to start its response, you give it a specific opening that steers the conversation.

![User message "Is tea or coffee better at breakfast?" goes to Claude, which returns an assistant message of "???".](images/d4b65a9763ef.png)

Here's how it works: you build your normal list of messages with the user's question, but then add an assistant message at the end containing the start of the response you want. When Claude processes this, it sees the assistant message and thinks "I've already started responding to this question, so I should continue from where I left off."

![Claude continues the prefilled text with "it has higher caffeine content which helps with alertness in the morning".](images/795076b1349f.png)

For example, if you ask "Is tea or coffee better at breakfast?" and prefill with "Coffee is better because", Claude will continue from that point and build a response supporting coffee. The key insight is that Claude will pick up exactly where your prefilled text ends - it won't repeat what you've written.

Let's see this in practice:

```python
messages = []
add_user_message(messages, "Is coffee or tea better for breakfast?")
add_assistant_message(messages, "Coffee is better because")

chat(messages)
```

This returns something like "it has more caffeine." Notice that Claude continues directly from your prefilled text, so you'll need to combine both parts to get the complete response: "Coffee is better because it has more caffeine."

You can steer Claude in any direction by changing your prefilled text:

- `"Tea is better because"` - pushes toward tea
- `"They are the same because"` - creates a neutral response

### Stop Sequences

Stop sequences force Claude to end its response immediately when it generates specific text. This is useful when you want to truncate output at a particular point or prevent Claude from continuing past a certain marker.

![Diagram of the user message "Count from 1 to 10" sent to Claude with stop sequences set to "5", and the reply "1, 2, 3, 4,".](images/c0e455bf7313.png)

The concept is straightforward: you provide a list of strings, and as soon as Claude generates any of those strings, it stops and returns whatever it has generated so far. The stop sequence itself is not included in the response.

To use stop sequences, you need to modify your chat function to accept them as a parameter:

```python
def chat(messages, system=None, temperature=1.0, stop_sequences=[]):
    params = {
        "modelId": model_id,
        "messages": messages,
        "inferenceConfig": {
            "temperature": temperature,
            "stopSequences": stop_sequences
        },
    }

    if system:
        params["system"] = [{"text": system}]

    response = client.converse(**params)
    return response["output"]["message"]["content"][0]["text"]
```

Here's a practical example:

```python
messages = []
add_user_message(messages, "Count from 1 to 10")

chat(messages, stop_sequences=["5"])
```

This returns "1, 2, 3, 4," and stops before including the "5". You can specify multiple stop sequences, and Claude will stop at whichever one it encounters first:

```python
chat(messages, stop_sequences=["5", "3, 4"])
```

Stop sequences are particularly useful for:

- Controlling the length of responses
- Stopping at natural breakpoints in structured output
- Preventing Claude from continuing past specific markers or delimiters

Both techniques give you fine-grained control over Claude's behavior, allowing you to shape responses in ways that simple prompting alone cannot achieve.
