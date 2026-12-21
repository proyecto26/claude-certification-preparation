# Handling tool use responses

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/handling-tool-use-responses · 7 min

### Video: Handling tool use responses

Now that we have authored our JSON schema that describes how to call our tool, we're going to make a request off to Claude and include that JSON schema spec with the request. Let me show you how we do that. Back inside my notebook, I'm going to open up the cell that has our helper function of chat. Here it is right here. I'm going to add in another keyword argument to this function of tools, and I'll default it to be a value of none. I'm then going to add in another if statement, very similar to the existing one for system.

So I'll say if tools, then I want to add in an additional parameter of tool config, and that's going to be a dictionary with a key of tools. I'm going to assign the list of tools that we're going to provide to it, and I'm going to put in another key inside of here of tool choice. And that's going to be a nested dictionary with auto set to an empty dictionary, like so. All right, so let me tell you first what this little option is all about, because it's just a little side topic that's going to eventually become really, really useful when you start developing your own tools and specifically want to test them.

So a quick diagram over here, right here. All right, so that extra little dictionary is going to control how the model makes use of these tools. The option that we put in of auto is the default setting, and it just means, hey, Claude, if you want to use a tool, feel free to do so. So we are delegating the choice of whether or not to use a tool to Claude itself.

The other two options we could put in here is a string of any, so that key right there goes from auto to any. This will force Claude to use a tool, and Claude can decide which one it wants to use. The other option we could put in is a nested dictionary inside there with tool of name, and then the name of a tool that you want to force Claude to actually call. Option number three is really useful any time you are doing testing.

So if you want to specifically force Claude to call some specific tool, you'll probably want to use this configuration option. All right, so now we're going to leave the default setting here of auto. Technically, because it is a default, we don't have to provide it at all, but I'm going to leave it in there just as a reminder to us that this is an option we can change if we want to. Now that we have updated the chat function, I'm going to rerun the cell, and let's test this thing out at the very bottom of our notebook.

At the bottom, I'm going to add a new code cell. I'm going to create a list of messages. I will add a user message to it of what time is it. I'll then call chat with messages, and for right now, I'm just going to run this as is without including any tools whatsoever.

And so if I run this, I'm going to get back a message from Claude that says something like, I'm sorry, but I don't know the current time. So now let's try adding in a extra tool here and tell Claude that there's some tool it can call in order to figure out what the current time is. To do so, we'll add on the tools keyword argument. That's going to be a list.

And inside there, we'll provide the name of our get current date time schema. So I will add in here, get current date time schema. I'm going to rerun this. And now let's take a look at what response we get back.

Now it says I can check the current date time for you. Let me retrieve that information. Well, what's really going on here? Let's go back up to the chat function.

We're going to add in one additional line of code temporarily, and this is going to give us a better idea of what's going on behind the scenes. So I will expand up here again. I will find the chat function. And then after we get the response back, I'm going to print the response out.

I'll make sure I rerun that cell and then go back down and try running this again. I would encourage you to take a look at this response, but I'll show you a diagram to help you understand what is different about it compared to other responses we have gotten in the past. Inside that response, you might notice that there is a key of stop reason. That key has always been there in all the responses that we've gotten previously, but now it has a lot more special meaning to us.

Stop reason can be any of a number of different strings. These strings, which I've shown on the left-hand side of the table, tells us exactly why the model has stopped producing output. Whenever we are making use of tools, if the model decides to use a tool, it will have a stop reason of tool underscore use. That is an immediate and very clear sign to you and I as developers that the model has decided that it needs to call a tool.

The next thing you might notice is the structure of the assistant message itself. So in the past, we would always get back an assistant message and that assistant message, remember, has a content list inside of it. In the past, we've always had one single object inside of that list and it was a text part. I mean, we can kind of see that right here.

Here's the text part. But now that we are making use of tools, we're going to get back a content list that has multiple parts inside of it. The first is a text part. And this is some helpful text provided by the model to kind of tell our user, yeah, I can help you with this.

And I'm going to use some kind of tool to figure out what the current time actually is. We then get a second part, which we have not gotten previously. So now we have multiple parts here. The second part is a tool use part.

So it's an actual dictionary where the key is tool use. This object right here is a message to you and I as developers saying that Claude wants to run one of the tools that we listed out inside of that tools list. In this particular case, it wants to run the get current date time tool. Now you will notice that there are three different keys inside of this inner object.

I want to very quickly clarify what each of them is doing. So the first one is the tool use ID. What this ID is used for in just a moment. So let's ignore that for just a little bit.

The second key is the name. This is going to be the name of the tool that Claude wants to actually run. The exact name or that string that is provided right there is coming from the name inside of your JSON schema spec. So if we go back over and find where that JSON schema spec was defined right here, I provided a name of get current date time.

So it's specifically whatever you write right there that's going to show up as the name right there. Finally, the input key is going to be a dictionary containing the arguments that Claude wants you to pass into your tool function. Before we move on and actually run our tool, there's a little bit of housekeeping we need to take care of. And right now is really the best time to deal with it.

So remember, we currently just received a tool use part. And now normally the next thing we would do is call a tool function. That would generate a tool result part and we would send that off to Claude. In this request right here, the expectation is very similar to all the other conversations that we've had with Claude in the past.

So what I mean by that is that when we make this follow-up request right here to Claude, we are required to include the entire conversation that we've had with Claude up to this point. So that means that when we make that follow-up request, we need to send the original user message. We also need to send the assistant message that we just got. So the response that we just got, we need to include that in the follow-up request to Claude that we're going to make in a little bit when we eventually send the tool result part.

We haven't discussed that last part just yet, so don't worry about that so much. My focus right now is just to say we need to make sure that we store this assistant message. Now, in the past, we have done this by just writing out something like text and then add assistant message and pass in the text like so. But now we cannot do that because remember, we have multiple parts to this message.

And this text argument right here is going to be just that text and not anything about the entire tool use part. So we have to go through a little bit of a refactor here. We need to make sure that whenever we call chat, we get a list of all these message parts. And then when we add in the assistant message, we need to make sure that we can pass in not just a piece of text as we've done previously, but also support passing in a list of parts.

So again, just a little bit of a refactor. Now, let me show you how we're going to do this. To get started, I'm going to first go back up to our chat function. I will delete the response print statement right there.

I'm then going to get the text out of the very first part, which we had done previously. And then I'm also going to extract all the different parts of the message, which is going to be everything up to content. And then I'm going to use multiple return to return both the text and the list of parts. So now we get back whenever we call chat, a bit of text and a list of parts.

So now we need to update our add user and add assistant messages because we need to support passing in either text or a list of parts. So let's refactor both these functions to be a little bit more flexible and allow them to receive either type. I'm going to first begin by renaming text to content, which is a little bit better descriptor. I'll then add in an if statement here.

I'll say if is instance content string. So we're going to say if we just passed in a string, then I want to do the same thing that I did previously, where I make a new message. So the overall message is this entire thing right here. I add in a single content part that is just a text part.

And I will update text right there to be content. And I'll add in an else case. And in this scenario, if content is not a string, I'm going to assume that it is a list of parts that I just want to throw in right here directly. So I'll put in content without any square brackets around it.

And now we're going to repeat this process for the add assistant message function as well. So we'll change text to content. Say if is instance content string. So in that scenario, we want to add in just the single text part.

Otherwise, I'm going to put in content. And that's it. Now I'm going to, as usual, rerun the cell. And now let's test out these changes that we have made.

So we will know that everything is working if we can do something kind of like what we have right here, just with a quick code update or two. And then if we print out our messages list, we should end up seeing pretty much exactly that part right there. We should see our original user message and the assistant message that has a text part and a tool use part. So let's test this out.

Here's the updates we need to make. First, I'm going to get back text and parts when we call chat now. Then I'm going to rerun that cell. And on the next cell down, I will call add assistant message with messages and parts.

And then I will print out messages. And now we can see, yes, it did in fact work. So now we have firstly our user message. So that was the original one we added right there.

And then our second one that we added right there is the assistant message. It has a list of message parts with a text part right there and our tool use part right there. So now we have successfully updated these functions to manage our conversation history, even when our messages have multiple parts. So definitely a very solid change and one that you definitely would need to implement on your own.

If you're ever implementing tool use on your own applications. All right. So now that we have this great refactor done and we have our tool use part, which tells us which tool we are going to need to run. We'll move on to our next step, which is to actually run a tool.

### Lesson notes

When Claude decides to use a tool, it returns a special response structure that requires careful handling. Understanding this response format and implementing proper conversation management is crucial for building robust tool-enabled applications.

### Tool Choice Configuration

Before diving into responses, it's worth understanding how to control when Claude uses tools. The `toolChoice` parameter gives you three options:

![Three toolChoice settings written as JSON, "auto", "any" and "tool" with a name, paired with the behaviors listed below.](images/d5cc2db705eb.png)

- **auto** - Claude decides whether to use a tool (default behavior)
- **any** - Claude must use a tool but can choose which one
- **specific tool** - Force Claude to use a particular tool by name

The third option is especially useful for testing when you want to ensure Claude calls a specific function.

### Multi-Part Message Structure

When Claude wants to use a tool, it returns an assistant message with multiple content parts instead of just text:

![Assistant message content list: a "Text" part and a "toolUse" part calling get_current_datetime with date_format %H:%M:%S.](images/c8f7e8762402.png)

The response contains two parts:

- **Text Part** - Human-readable explanation like "I can help you find out the current time. Let me find that information for you"
- **ToolUse Part** - Structured data telling you which tool to run and with what arguments

### Understanding the ToolUse Part

The ToolUse part contains three key pieces of information:

![Example ToolUse part naming the tool "get_current_datetime" with input date_format "%H:%M:%S", plus a toolUseId.](images/0f51c3d73779.png)

- **toolUseId** - A unique identifier you'll need when sending back the tool result
- **name** - The exact tool name from your JSON schema that Claude wants to call
- **input** - A dictionary of arguments Claude wants to pass to your tool function

### Conversation Flow with Tools

Tool usage follows a specific conversation pattern that requires maintaining complete message history:

![Our server sends Claude the whole history: user "What time is it?", assistant text and ToolUse part, user ToolResult part.](images/9eccbcb4136e.png)

When you receive a tool use request, you need to:

1. Extract the tool information from the ToolUse part
2. Run your actual tool function
3. Send back a ToolResult message along with the complete conversation history
4. Include the original user message and the assistant's tool use message in your next request

### Updating Helper Functions

To handle multi-part messages properly, you'll need to update your message handling functions. Here's how to make your functions flexible enough to handle both simple text and complex multi-part content:

```python
def add_user_message(messages, content):
    if isinstance(content, str):
        user_message = {"role": "user", "content": [{"text": content}]}
    else:
        user_message = {"role": "user", "content": content}
    messages.append(user_message)

def add_assistant_message(messages, content):
    if isinstance(content, str):
        assistant_message = {"role": "assistant", "content": [{"text": content}]}
    else:
        assistant_message = {"role": "assistant", "content": content}
    messages.append(assistant_message)
```

You'll also want to update your chat function to return both the text and the full parts list:

```python
def chat(messages, system=None, temperature=1.0, stop_sequences=[], tools=None):
    # ... existing setup code ...
    
    response = client.converse(**params)
    
    text = response["output"]["message"]["content"][0]["text"]
    parts = response["output"]["message"]["content"]
    
    return text, parts
```

### Checking the Stop Reason

Claude's response also includes a top-level `stopReason` field. When it equals `"tool_use"`, Claude wants to call a tool rather than just providing a text response — that's your signal to extract the tool information and execute the requested function. The `chat()` helper above doesn't surface this field yet, so for now you can detect tool use by checking the returned parts list for an entry with a `toolUse` key. You'll extend `chat()` to return `stopReason` directly in a later lesson.

With these patterns in place, you're ready to handle Claude's tool use requests and maintain proper conversation flow throughout multi-turn tool interactions.
