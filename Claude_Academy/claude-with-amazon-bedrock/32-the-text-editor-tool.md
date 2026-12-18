# The text editor tool

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/the-text-editor-tool · 7 min

The [AWS documentation](https://docs.aws.amazon.com/bedrock/latest/userguide/model-parameters-anthropic-claude-messages-tool-use.html#model-parameters-anthropic-anthropic-defined-tools) lists the current tool IDs for the text editor tool.

### Video: The text editor tool

As we saw earlier on inside this module, usually you and I as developers author all the different tools that we want to pass off to Claude, but there is one tool that Claude has access to by default. This is called the Text Editor tool, and it is built directly into Claude. This tool gives Claude a wide variety of abilities related to just about everything you can do inside of a standard text editor. So, for example, this tool gives Claude the ability to open up files or directories and read the contents. It can take a look at specific ranges of text inside of a file. It can add or replace text inside of a file. It can make new files. It can do undo. Essentially, everything you would do inside of a normal text editor.

So, this dramatically expands Claude's abilities, and almost right out of the gate, kind of gives Claude the ability to act as a software engineer. Now, understanding the text editor tool is just a little bit confusing, so I want to walk you through a couple of different diagrams and clarify what this tool does for you and what you and I have to do to actually make use of it inside of a project. So, the first thing to understand here is that only the JSON schema part is actually built into Claude, and let me clarify what I mean by that. Remember that when we want to make use of tools, we really have to author two separate things.

First, on the left-hand side, we have to write out that JSON schema spec. This gets provided off to Claude and tells Claude about some tool that it can make use of, and all the different arguments that the tool requires. And then, on the right-hand side, you and I had to write out a tool function implementation to pair up with that JSON schema. These were actual functions implemented inside of our code base that would be called at some point in time when Claude wanted to use our tool.

So, we really had to write both sides here. We had to do both the JSON schema and the tool function implementation. So, when we make use of the text editor tool, the only thing that is actually kind of provided for us or built into Claude is the JSON schema. That set of instructions that tells Claude how to make use of this tool.

You and I have to provide an actual implementation to handle all of Claude's requests to use the text editor tool. That does not exist. It is something that you and I have to write out inside of our code base. So, in other words, whenever Claude decides to, say, maybe create a new file, and it sends back a tool use part to us that says, I want to create a new file, we have to provide an actual function that will actually make a new file somewhere on our hard drive.

So, using the text editor tool is not free, so to speak. It requires a little bit of effort on our side because we have to write out a couple of different functions. Now, let's go over to a Jupyter notebook, and we're going to demo the use of this tool and take a look at how we would write out some of these different functions. All right, so back inside my editor, I have opened up a new notebook.

This one is called 005 text editor tool. Inside of the first cell, I have some of our usual setup code. Now, to use the text editor tool, there is just a little bit of tricky setup here. Remember, we need to eventually provide the name of some different tools that we want to allow Claude to use.

In order to use the text editor tool, we must provide very specific string IDs when we make our request off to AWS Bedrock. So, there are different tool names for this text editor depending upon the exact model version you are using. So, if you are using Claude 3.7, you want the text editor variable to be set to exactly that string right there. If you are using Claude 3.5, then you're going to comment that line out and uncomment the other one.

If you are using a newer version of Claude than the two that I am showing right here, that's totally fine. Hopefully, I will be able to update this notebook for you. Otherwise, you can do a quick search in the AWS Bedrock documentation to find this new string that you should be using here. Now, for me, I'm using Claude 3.7.

So, I'm going to comment out that one and uncomment that one like so. And then I will run the cell. In the next cell down are some of the same helper functions that we've been working with throughout this entire course. So, stuff like add user message, add assistant message.

I have modified the chat function just a little bit to accept in a new text editor keyword. So, that's going to be the name or that ID of the text editor that we were just looking at a moment ago. So, if one is provided, then some extra configuration is included inside of a additional model request fields inside of the params that we're sending off to the converse method. In the next cell down, there is a class called text editor tool.

This class includes all the different methods that are required to use the text editor tool. So, in other words, this class provides this piece of the puzzle over here. So, remember, I just told you usually we have to write out some code to handle all of Claude's requests to actually use the text editor tool. I wrote out that code for you inside of this notebook.

So, there are methods inside this class to do things like, if I scroll down a little bit, view the contents of a file or a directory. There are methods inside of here to replace a string inside of a file, to create a file, and so on. So, everything has already been put together for you inside of this cell. Now, without further ado, I would like to give you a demonstration of how this tool works.

So, I'm going to open up my folder explorer on the left-hand side. I'm going to find the directory that my current notebook is in. And then inside of that same directory, I'm going to make a new file called main.py. And inside there, I'm going to write out a very simple function.

I'll say def, hello, and inside there, printout, hi there. I'm then going to save that file. I'll go back over to my notebook. And in the final cell down here, I'm going to add in a starting user message.

Inside of that, I'm going to add a prompt of, write a one-sentence description of the code in the .slash main.py file. I'm then going to run the cell. And let's see what kind of response we now get out of Claude. In this response, it is very clear that it successfully opened up the contents of that file and read the code that was inside of there.

Because it says very plainly, I opened up that file, and it looks like there is a function called hello that prints the greeting, hi there. Now, to really understand what's going on behind the scenes, I would encourage you to read the message log down here. So, the back and forth between Claude and our notebook. Let's take a look at a diagram to better understand what is really being exchanged here.

So, we send off that initial prompt to Claude, asking it to write a one-sentence description of the code inside that file. Claude is then going to immediately realize that it needs to read the contents of the file. Claude is then going to respond with an assistant message that has a tool use part with this kind of structure inside of it. So, it will be a dictionary that has a command of view and a path of .slash main.py.

The code running inside of our notebook is going to automatically take that little structure right there and realize that Claude wants to view the contents of the main.py file. So, the code inside of our notebook is going to use that class that I just showed you, the text editor tool class, and a specific method in there called the view method to open up that file and read its contents. Once it reads the contents, we're then going to send back a user message that includes a tool result part that looks like this. So, it'll have some text that includes the exact text out of that file.

That gets sent off to Claude, and now Claude has everything it needs in order to answer our original prompt, which was write a one-sentence description of the code inside that file. So, Claude will then send back some follow-up assistant message like this with a single text part inside of it. Now, we can very easily verify this is what happens by taking a look at the message log. So, right here, there's the immediate follow-up assistant message with the tool use asking for a command of view and a path of .slash main.py.

We then respond with the tool result part that contains the contents of that file. And then here's the final assistant message that says, based upon this file, here's what the contents does. Now, the thing that I really want to focus on here is this command structure. So, what exactly is command?

Well, as a part of implementing this function right here to implement everything that is required by the text editor tool, there are a series of different commands that we need to be able to respond to. So, in total, there are five different commands that the text editor tool might send back to our application. So, again, we need to write out code to handle each of these different cases. And you can very easily find the code that I wrote for that in an earlier cell here inside of process tool call requests.

This contains a lot of the same code that we wrote out previously around tool use. So, here's the run tools function. We wrote that previously. And then above it is the run tool function, which we also wrote out previously.

So, inside of here, if the tool that we want to run is the string editor or string replace editor, that's the name of the. Editor tool, in this case. Then we're going to take a look at the command that is specifically being asked for and then run the appropriate method on that class instance. So, the view method or string replace or create insert and so on.

So, once again, in total, there are five different commands that we need to be able to respond to. View, to view the contents of a file or a directory. String replace, to replace a specific string inside of a file. Create, in order to make a file and also possibly a directory.

Insert, to insert text at a specific line. And undo edit, to undo an edit that is made to a file. So, now, the last thing I want to do is give you an example of why the text editor tool can be really, really helpful. I'm sure by this point, you might have used a really nice code editor that might have some integrated AI functionality inside of it.

Where you can just ask it to maybe refactor a particular file or create a new feature inside your code base or whatever else. It turns out that we can largely replicate that feature by just making use of this text editor tool. So, let me show you how. I'm going to update this prompt right here.

I'm going to say, in the main.py file, write out a function to calculate pi to the fifth digit. Then, make a test.py file to test out that function. And I'm going to run this, and we'll see how Claude does. After a little bit of time, we can see a whole bunch of output right here.

So, this is going to walk through the entire process, everything that Claude did, in order to actually implement what we just asked for. So, it's going to check and see if the main.py file exists. It's then going to implement the function we asked for inside there. It's going to see if the test.py file exists.

And because it did not, it's going to create that file for us and write out some code inside there to test out the pi calculation function. And then, finally, it will write out a full summary of what it did. Now, we can open up the newly created main.py file right here, or I should say, freshly edited in this case. So, here's our original hello function that we put together.

Here's the function I just asked for. And then, there is also the test.py function right here that was created in order to test out the function. So, we got some different test cases to make sure that everything was done correctly. So, once again, as you can kind of imagine, we could expand this quite a bit to really make everything that a modern code editor has.

And interface directly with Claude and ask it to make modifications to our code base.

### Lesson notes

The notebooks for this course aren't available here.

The Text Editor Tool is Claude's built-in capability that gives it file system access and text editing abilities. Unlike other tools where you write both the schema and implementation, Claude already knows how to request text editor operations - you just need to handle those requests.

### What the Text Editor Tool Does

This tool gives Claude the ability to work with files and directories like a software engineer would:

- View file or directory contents
- View specific ranges of lines in a file
- Replace text in files
- Create new files
- Insert text at specific line numbers

### How It Works

The Text Editor Tool is different from custom tools because only the JSON schema is built into Claude. You still need to provide the actual implementation.

![Each custom tool pairs a JSON schema with a function: add_duration_to_datetime, get_current_datetime, set_reminder.](images/bdd9c2ad3349.png)

When you create custom tools, you write both sides - the schema that tells Claude about the tool, and the function that actually does the work. With the Text Editor Tool, Claude already has the schema, but you must write functions to handle Claude's requests to view, edit, or create files.

### Setting Up the Tool

To use the Text Editor Tool, you need to provide the tool version that matches your model:

```python
# For Claude 4 and later models
text_editor = "text_editor_20250728"

# For earlier Claude models
text_editor = "text_editor_20250124"
```

The rest of this lesson uses the Claude 4 and later version; with `text_editor_20250124` the tool name is `str_replace_editor` instead, and an `undo_edit` command also exists.

You'll also need to modify your chat function to accept the text editor parameter and include it in the model configuration.

### Tool Commands

When Claude wants to use the text editor, it sends back tool use requests with specific commands:

![Notebook cell where run_tool handles str_replace_editor commands "view", "str_replace", "create", "insert" and "undo_edit".](images/613a033d723b.png)

Your implementation needs to handle all four commands: view, str_replace, create, and insert. Here's the basic structure for processing these requests:

```python
def run_tool(tool_name, tool_input):
    if tool_name == "str_replace_based_edit_tool":
        command = tool_input.get("command", "")
        if command == "view":
            path = tool_input.get("path", "")
            return text_editor_tool.view(path)
        elif command == "str_replace":
            path = tool_input.get("path", "")
            old_str = tool_input.get("old_str", "")
            new_str = tool_input.get("new_str", "")
            return text_editor_tool.str_replace(path, old_str, new_str)
        # ... handle other commands
```

### Example: File Analysis

Here's how the tool works in practice. When you ask Claude to "Write a one sentence description of the code in the ./main.py file", this happens:

![ToolUse, ToolResult and Text parts: Claude gets a hello function printing "hi there" and replies it prints a greeting.](images/a78ad2fdb433.png)

Claude sends a tool use request with `{"command": "view", "path": "./main.py"}`. Your server uses the TextEditorTool class to read the file and returns the contents. Claude then provides its analysis based on the code it read.

### Practical Applications

The Text Editor Tool essentially turns Claude into a code assistant that can:

- Read existing code and provide analysis
- Create new files and functions
- Modify existing code
- Set up test files
- Refactor code across multiple files

For example, you could ask Claude to "write a function to calculate pi to the 5th digit in main.py, then create a test.py file to test it." Claude will read the existing file, add the new function, create the test file, and write comprehensive tests - all automatically using the text editor commands.

This makes it possible to build AI-powered development tools similar to modern code editors with integrated AI features, where you can ask for code changes and have them implemented directly in your file system.
