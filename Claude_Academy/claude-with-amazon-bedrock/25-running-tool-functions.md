# Running tool functions

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/running-tool-functions · 10 min

### Video: Running tool functions

On to the next step, where we are going to actually run a tool using a tool use part that was sent back to us. So in other words, when we get that initial response back that contains a list of parts, we're going to find all the different tool use parts. And based upon this criteria right here, we're going to run one of our different tool functions. Now there is just one little gotcha here that I want you to be aware of.

You see, whenever Claude decides to respond back to us and send back a tool use part, there is a potential that Claude might decide to use multiple tools in parallel. So we need to write our code to be a little bit defensive here and assume that when Claude sends us back this tool use part, there might be more than one. So when we get that assistant message back, we might have a leading text part, and then there might be maybe one or two or potentially even more tool use parts in there as well. So again, we just want to make sure that we write code to handle this case as well.

All right, let's go back over to our Jupyter notebook. We're going to write out some code that's going to extract all these different tool use parts and then run the appropriate tool for each one. Okay, so back over here, I'm going to make a new cell. And I'll write out a new function called run tools.

And that's going to receive all the different parts that we get back from a chat request. So remember, whenever we call chat now, we're going to get back text and parts. All we have to do is take parts right there and feed it into this function. Then inside this function, we're going to iterate over that parts list and find all the different tool use requests inside there.

So in other words, we want to extract this part and this part and not extract the text part. To do so, I will say tool requests is going to be a comprehension with part for part in parts if tool use in part. So in other words, if the part object or that dictionary has the key tool use inside of it, that is a part that we care about. So we are grabbing all the objects that have that key right there specifically.

Then after that, I'm going to make a list that we're going to build up over time of all the different results. We'll use that in a little bit. And then I will start to iterate over all these different tool requests. For tool request in tool requests, I'm going to extract out the tool use ID, the name, and the input to send into the tool.

So I will get tool use ID from tool request, tool use ID, and to save a little time, I'm going to paste that down twice. The next one, I'm going to extract out the tool name, then update the key on the right-hand side. It's not tool name. That's not the key that we need to extract.

So it's actually name. That's what the key is right there that we need to get out. So I will make sure I get name. And then finally, the last one we care about is the input.

So the tool input and the key is simply input. Now, just to make sure that we are going down the right path, I'm going to add in a little print statement here really quickly. So I'm going to print out, I need to run this given tool name with these given arguments. Then I'm going to test this by calling down here, run tools with parts.

I'll make sure I rerun the cell above to get a list of parts. And then test this out. And I get, all right, I need to run the tool, get current date time, and here are the arguments I want to pass into it. Well, that definitely looks good.

Next up, I'm going to make a helper function, which is going to be responsible for actually running the tool. So right above run tools, I'm going to make a separate function called run tool. This will take in the name of the tool to run and the arguments to it as well. And then inside of here, I'll put in a very simple series of if statements, many different ways we can do this, but we'll keep it simple.

I'll say if tool name is equal to our get current date time function. So if that is the function that Claude wants to run, then I will return get current date time. And I will pass in tool input with star star tool input. So little gotcha here, just something to be aware of.

You're always going to get back an object containing all the different arguments that Claude wants to shove into your function. So you're going to take that dictionary and you're going to splat it in with star star into your tool function, as I'm showing right here. I'm going to also handle the case where Claude might mistakenly try to ask for a tool that doesn't exist. Now, Claude is probably not going to make a mistake here.

It's actually much more likely that you are going to make a typo somewhere. For example, I might leave off the word time on here and put in just get current date. And this name needs to match up with our actual tool schema. So entirely possible that we are going to make a typo ourselves.

And to handle that case, I'm just going to put in an else here. So if I fall into the else case and I don't find the tool to run, I will raise an exception with unknown tool name and then print out the tool name and make sure that I make that a F string. Okay. So now down here inside of our run tools function, I will replace the print statement and I'll say tool output is run tool with tool name and the input to it.

And now once again, let's try to run the cell. Oh, we need to do a print first. Let's make sure we actually see the output. There we go.

So now run that and all right, that looks good. So we got the current time right now in real life for me, it is 1224 roughly in fact. So at this point we have achieved this step right here. We have written out some code to call a tool function.

So now we need to take the result of that function, whatever the output was in our case, the current time, and we need to send it back to Claude inside of something called a tool result part. So let me show you how we create these tool result parts. Okay. The tool result part looks a little bit like the tool use parts we looked at previously.

So these are dictionaries that are going to have a tool result key and inside a couple of different properties. The first is the tool use ID. And I'm going to tell you about that in just a moment. The second is content.

That's going to be simply the output that we got from running our tool. And we're going to serialize it as a string, just in case our tool function ended up returning something like a list or a dictionary. So we're going to make sure we turn that into a string and put it right there. Then we're going to also provide a status flag of either success or error.

Now, it really is important to do error handling here because Claude is rather intelligent when it comes to calling tools. If Claude tries to call a tool and we end up returning an error to it, Claude might try to figure out what's going wrong and maybe it'll adjust the argument that it is providing and eventually figure out how to correctly use your tool. So we do want to make sure that we put in some reasonable error handling here and add in that status of either success or error. So now let me very briefly describe what this tool use ID is all about, because we saw this previously when we are looking at the tool use parts.

So remember, these are kind of like our inputs. They had a tool use ID and now the outputs, the tool results have an ID as well. So here's what they are all about. Remember what I told you at the start of this video, Claude can potentially give us multiple tool use requests inside of a single message.

So let's imagine a scenario in which we define a tool called calculator. Claude might decide that it needs to run that calculator twice in parallel to execute two different operations. Maybe one is evaluating 10 plus 10 and the second is 30 plus 30. So when we receive these two tool use requests, we're going to eventually have to send back two tool results.

And in this scenario, it would be kind of hard for Claude to figure out which of these two results match up with the two original requests. And that's where the ID comes in. So we need to make sure that the result of this operation of 10 plus 10, which might have an ID of AB3, has that same ID in the output as well with the appropriate output of, in this case, 20. And then the result of 30 plus 30 with an ID of PO9 might be right here, PO9 with an output of 60.

So in short, the entire goal of this tool use ID key inside of here is just to help Claude identify which result is which. All right, let's go back over to our notebook. And for every tool use part we got, we are going to generate one of these different tool request parts that will eventually then be sent back over to Claude. Back inside of my notebook, I'm going to remove the print statement and make a tool result part.

That will be a dictionary that has a tool result key. And inside of here, we will add in tool use ID. Content. That will be a list with a dictionary in there with a text of JSON dump string with a tool output.

And I need to make sure I import JSON really quickly, which I will do at the top of this cell. And then finally, we need our status flag of success. Now, this is assuming that everything always goes perfectly, but it's entirely possible that one of our tool functions might fail in some way. So to really handle things correctly, we should wrap this block right here inside of a try except statement.

So I'll put in a try except with an exception as E. And then if something does go wrong, if we end up down here, we're not just going to give up. We're going to send back a tool result to Claude that tells it that something went wrong when we tried to run the request. So I'm going to copy this right here, paste it right here.

I'm going to change the status to error. And for text right here, I will remove the JSON dump string and replace it with a F string with error. And then I will print out whatever the error message was to kind of help Claude understand that, yes, something went wrong. And here was the error message.

Now that we have made our tool result parts, either the success or error case, we're going to take those parts and add them into our big list of tool result parts. So down here, underneath the except statement, I will add a tool result parts, append tool result part. And then finally, outside of the for loop, I lost my parenthesis. There we go.

Outside of the for loop, I'm going to return tool result parts. Okay, so now let's run this out, do a quick test and see if we are generating a correct list of tool results. So I'm going to run it. And there we go.

I've got my tool results with a tool use ID that maps back to the original tool use block, the content. So that's the output from running the tool. And the status in this case was success. So that looks good.

Now, on to the last step. All we really have to do from here is take all these different tool result parts and send them off to Claude again. which is by far the easiest part, so we're almost at the end.

### Lesson notes

When Claude responds with a tool use request, your server needs to actually run the requested tool and send the results back. This step involves extracting tool use parts from Claude's response, executing the appropriate functions, and formatting the results properly.

### Handling Multiple Tool Requests

Claude can send multiple tool use parts in a single response. Your code needs to handle this possibility defensively. An assistant message might contain a text part followed by one, two, or even more tool use parts.

![Assistant message parts: a "Text" part offering to find the current time and a "toolUse" part for get_current_datetime.](images/e9f8f672e550.png)

The flow works like this: Claude sends a request with JSON schema, receives a tool use part, then your server runs the tool and sends back a tool result part for Claude to provide a final response.

![Our server sends Claude the user message "What time is it?", the assistant text and tool use part, then a tool result part.](images/b14d578714a8.png)

### Extracting Tool Use Parts

First, create a function to process all the parts returned from a chat request:

```python
def run_tools(parts):
    tool_requests = [part for part in parts if "toolUse" in part]
    tool_result_parts = []
    
    for tool_request in tool_requests:
        tool_use_id = tool_request["toolUse"]["toolUseId"]
        tool_name = tool_request["toolUse"]["name"]
        tool_input = tool_request["toolUse"]["input"]
```

This comprehension filters the parts list to only include dictionaries that contain a "toolUse" key, ignoring text parts.

### Running the Actual Tools

Create a helper function to execute the requested tool:

```python
def run_tool(tool_name, tool_input):
    if tool_name == "get_current_datetime":
        return get_current_datetime(**tool_input)
    else:
        raise Exception(f"Unknown tool name: {tool_name}")
```

The key detail here is using `**tool_input` to splat the dictionary of arguments into your tool function. Claude always returns arguments as a dictionary object, so you need to unpack it properly.

### Creating Tool Result Parts

After running a tool, you need to format the response as a tool result part:

![An assistant message content list with a text part and two "toolUse" parts, for get_current_datetime and other_tool.](images/9786d7c8d5df.png)

Tool result parts require three key properties:

- **toolUseId** - Must match the original tool use part's ID
- **content** - The output from your tool, serialized as a string
- **status** - Either "success" or "error"

### Understanding Tool Use IDs

The tool use ID system becomes important when Claude requests multiple tools in parallel. For example, if Claude wants to run a calculator tool twice:

![Claude sends calculator tool uses ab3 for 10 + 10 and po9 for 30 + 30; our server returns po9 output 60 and ab3 output 20.](images/eabb90a73e77.png)

![Claude sends calculator tool uses ab3 for 10 + 10 and po9 for 30 + 30; our server returns po9 output 60 and ab3 output 20.](images/7bf844674b47.png)

Each tool use gets a unique ID (like "ab3" and "po9"), and your tool results must include the matching IDs so Claude knows which result corresponds to which request.

### Error Handling

Wrap your tool execution in try-catch blocks. Claude is intelligent about tool errors and might adjust its approach if you return proper error information:

```python
try:
    tool_output = run_tool(tool_name, tool_input)
    tool_result_part = {
        "toolResult": {
            "toolUseId": tool_use_id,
            "content": [{"text": json.dumps(tool_output)}],
            "status": "success"
        }
    }
except Exception as e:
    tool_result_part = {
        "toolResult": {
            "toolUseId": tool_use_id,
            "content": [{"text": f"Error: {e}"}],
            "status": "error"
        }
    }
```

### Complete Implementation

Here's the full function that processes tool requests and returns formatted results:

```python
import json

def run_tools(parts):
    tool_requests = [part for part in parts if "toolUse" in part]
    tool_result_parts = []
    
    for tool_request in tool_requests:
        tool_use_id = tool_request["toolUse"]["toolUseId"]
        tool_name = tool_request["toolUse"]["name"]
        tool_input = tool_request["toolUse"]["input"]
        
        try:
            tool_output = run_tool(tool_name, tool_input)
            tool_result_part = {
                "toolResult": {
                    "toolUseId": tool_use_id,
                    "content": [{"text": json.dumps(tool_output)}],
                    "status": "success"
                }
            }
        except Exception as e:
            tool_result_part = {
                "toolResult": {
                    "toolUseId": tool_use_id,
                    "content": [{"text": f"Error: {e}"}],
                    "status": "error"
                }
            }
        
        tool_result_parts.append(tool_result_part)
    
    return tool_result_parts
```

Once you have the tool result parts, you can send them back to Claude in your next chat request, completing the tool use cycle.
