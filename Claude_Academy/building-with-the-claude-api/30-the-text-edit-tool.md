# The text edit tool

> Source: https://academy.claude.com/courses/building-with-the-claude-api/the-text-edit-tool · 5 min

**Important Note: Tool version strings can for all model versions can be found here: [https://platform.claude.com/docs/en/agents-and-tools/tool-use/text-editor-tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/text-editor-tool)**

### Video: The text edit tool

As we saw earlier on inside this module, usually you and I as developers author all the different tools that we want to pass off to Claude, but there is one tool that Claude has access to by default. This is called the Text Editor tool, and it is built directly into Claude.

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: slide "The Text Editor Tool"; three bullets on the left, and on the right a panel headed "Gives Claude the ability to..." with six boxes)*

- **Tool built directly into Claude**
- Allows Claude to create, read, and edit both directories and files
- Only the schema is build into Claude - you have to provide an implementation of the actual tool

Gives Claude the ability to...

- View file or directory contents
- View specific range of lines in a file
- Replace text in a file
- Create new files
- Insert text at specific lines in a file
- Undo recent edits to files

This tool gives Claude a wide variety of abilities related to just about everything you can do inside of a standard text editor. So for example, this tool gives Claude the ability to open up files or directories and read the contents, it can take a look at specific ranges of text inside of a file, it can add or replace text inside of a file, it can make new files, it can do undo, essentially everything you would do inside of a normal text editor. So this dramatically expands Claude's abilities, and almost right out of the gate, kind of gives Claude the ability to act as a software engineer.

Now, understanding the text editor tool is just a little bit confusing, so I want to walk you through a couple of different diagrams and clarify what this tool does for you, and what you and I have to do to actually make use of it inside of a project. So the first thing to understand here is that only the JSON schema part is actually built into Claude, and let me clarify what I mean by that. Remember that when we want to make use of tools, we really have to author two separate things. First, on the left-hand side, we have to write out that JSON schema spec.

<!-- diagram from video at 01:10 -->
```mermaid
flowchart LR
    S1["add_duration_to_datetime_schema<br/>JSON Schema"] <--> F1["def add_duration_to_datetime()<br/>Function"]
    S2["get_current_datetime_schema<br/>JSON Schema"] <--> F2["def get_current_datetime()<br/>Function"]
    S3["set_reminder_schema<br/>JSON Schema"] <--> F3["def set_reminder()<br/>Function"]
```

This gets provided off to Claude and tells Claude about some tool that it can make use of, and all the different arguments that the tool requires. And then on the right-hand side, you and I had to write out a tool function implementation to pair up with that JSON schema. These were actual functions implemented inside of our code base that would be called at some point in time when Claude wanted to use our tool. So we really had to write both sides here.

We had to do both the JSON schema and the tool function implementation. So when we make use of the text editor tool, the only thing that is actually kind of provided for us or built into Claude is the JSON schema.

<!-- diagram from video at 01:48 -->
*(on screen at 01:48: the "Function" box has a dashed outline and its dark label reads "???")*

```mermaid
flowchart LR
    S["text_editor_tool_schema<br/>JSON Schema"] <--> F["???<br/>Function"]
    N["We have to write a function to<br/>handle Claude’s requests to use<br/>the text editor tool"] --> F
```

That set of instructions that tells Claude how to make use of this tool. You and I have to provide an actual implementation to handle all of Claude's requests to use the text editor tool.

That does not exist. It is something that you and I have to write out inside of our code base. So in other words, whenever Claude decides to, say, maybe create a new file, and it sends back a tool use part to us that says, I want to create a new file, we have to provide an actual function that will actually make a new file somewhere on our hard drive.

<!-- visual at 02:15 skipped: slide illustration shown again, the three "JSON Schema" / "Function" pairs already given at 01:10 -->

So using the text editor tool is not free, so to speak.

<!-- visual at 02:30 skipped: slide illustration shown again, the title slide "The Text Editor Tool" already given at 00:00 -->

It requires a little bit of effort on our side because we have to write out a couple of different functions. Now, let's go over to a Jupyter notebook, and we're going to demo the use of this tool and take a look at how we would write out some of these different functions. Back over here, I'm inside of a new notebook called 005 text editor tool.

<!-- diagram from video at 02:58 -->
*(on screen at 02:58: notebook `005_text_editor_tool.ipynb`; five collapsed cells, of which only the first comment line shows, then the open cell with `run_conversation`, whose last line `return messages` is seen later)*

```python
# Load env variables and create client
# Helper functions
# Implementation of the TextEditorTool
# Process Tool Call Requests
# Make the text edit schema based on the model version being used

# Run the conversation in a loop until the model doesn't ask for a tool use
def run_conversation(messages):
    while True:
        response = chat(
            messages,
            tools=[get_text_edit_schema(model)],
        )

        add_assistant_message(messages, response)
        print(text_from_message(response))

        if response.stop_reason != "tool_use":
            break

        tool_results = run_tools(response)
        add_user_message(messages, tool_results)
```

As usual, you can find this notebook attached to this lecture.

Inside this notebook, there's a lot of the exact same helper code that we've been working with so far. But if you take a look at the third cell down, which has a comment at the top of implementation of the text editor tool, you're going to see that there is a tremendous amount of code inside of here. So this is a class that I put together ahead of time. It contains all the different functions that are required to use the text editor tool.

<!-- diagram from video at 03:06 -->
*(on screen at 03:06: the cell "# Implementation of the TextEditorTool" expanded; its beginning, shown here up to the method right before `view`, is on screen long enough to read; the rest of the class is scrolled through quickly and only the three parts given below stay on screen)*

```python
# Implementation of the TextEditorTool
import os
import shutil
from typing import Optional, List


class TextEditorTool:
    def __init__(self, base_dir: str = "", backup_dir: str = ""):
        self.base_dir = base_dir or os.getcwd()
        self.backup_dir = backup_dir or os.path.join(self.base_dir, ".backups")
        os.makedirs(self.backup_dir, exist_ok=True)

    def _validate_path(self, file_path: str) -> str:
        abs_path = os.path.normpath(os.path.join(self.base_dir, file_path))
        if not abs_path.startswith(self.base_dir):
            raise ValueError(
                f"Access denied: Path '{file_path}' is outside the allowed directory"
            )
        return abs_path

    def _backup_file(self, file_path: str) -> str:
        if not os.path.exists(file_path):
            return ""
        file_name = os.path.basename(file_path)
        backup_path = os.path.join(
            self.backup_dir, f"{file_name}.{os.path.getmtime(file_path):.0f}"
        )
        shutil.copy2(file_path, backup_path)
        return backup_path

    def _restore_backup(self, file_path: str) -> str:
        file_name = os.path.basename(file_path)
        backups = [
            f
            for f in os.listdir(self.backup_dir)
            if f.startswith(file_name + ".")
        ]
        if not backups:
            raise FileNotFoundError(f"No backups found for {file_path}")

        latest_backup = sorted(backups, reverse=True)[0]
        backup_path = os.path.join(self.backup_dir, latest_backup)

        shutil.copy2(backup_path, file_path)
        return f"Successfully restored {file_path} from backup"

    def _count_matches(self, content: str, old_str: str) -> int:
        return content.count(old_str)
```

So in other words, this class provides this piece of the puzzle over here.

<!-- visual at 03:12 skipped: slide illustration shown again beside the notebook, the "text_editor_tool_schema" / "???" diagram already given at 01:48 -->

Remember, I just told you a moment ago that we have to write out some code to handle all of Claude's requests to use the text editor tool. I wrote out that code for you inside of this particular class. Inside of this class, you'll notice that there are some methods, if you scroll down a little bit, like view, which can be used to view the contents of a file or a directory.

<!-- diagram from video at 03:27 -->
*(on screen at 03:27: the method `view`, its signature selected with the mouse; the method continues below the last line shown here)*

```python
    def view(
        self, file_path: str, view_range: Optional[List[int]] = None
    ) -> str:
        try:
            abs_path = self._validate_path(file_path)

            if os.path.isdir(abs_path):
                try:
                    return "\n".join(os.listdir(abs_path))
                except PermissionError:
                    return "Error: Permission denied. Cannot list directory contents."

            if not os.path.exists(abs_path):
                return "Error: File not found"

            with open(abs_path, "r", encoding="utf-8") as f:
                content = f.read()

            if view_range:
                start, end = view_range
                lines = content.split("\n")

                if end == -1:
                    end = len(lines)
```

There is also a string replace function, which will replace a string inside of a file.

<!-- diagram from video at 03:35 -->
*(on screen at 03:35: the method `str_replace`, right after the `except` branches of `view`; one long line is cut off by the right edge of the cell where "…" is written, and the method continues below the last line shown here)*

```python
    def str_replace(self, file_path: str, old_str: str, new_str: str) -> str:
        try:
            abs_path = self._validate_path(file_path)

            if not os.path.exists(abs_path):
                return "Error: File not found"

            with open(abs_path, "r", encoding="utf-8") as f:
                content = f.read()

            match_count = self._count_matches(content, old_str)

            if match_count == 0:
                return "Error: No match found for replacement. Please check your text and try a…
            elif match_count > 1:
```

There is a function to create a file and so on.

<!-- diagram from video at 03:42 -->
*(on screen at 03:42: the method `create`, right after the `except` branches of `str_replace`; the method continues below the last line shown here)*

```python
    def create(self, file_path: str, file_text: str) -> str:
        try:
            abs_path = self._validate_path(file_path)

            # Check if file already exists
            if os.path.exists(abs_path):
                return (
                    "Error: File already exists. Use str_replace to modify it."
                )

            # Create parent directories if they don't exist
            os.makedirs(os.path.dirname(abs_path), exist_ok=True)
```

So everything has already been provided for you inside of this class. I'm going to collapse the cell.

And the next thing I want to point out to you is the cell with the comment of make the text edit schema based upon the model version being used. Now, this is where things get just a little bit confusing. So let me very quickly show you a diagram to help you understand what's going on here.

<!-- visual at 03:57 skipped: slide illustration shown again, the "text_editor_tool_schema" / "???" diagram already given at 01:48 -->

Now, I've repeated several times that this text editor tool schema is already built into Claude and we do not have to include it.

That's kind of mostly true, but also just a little caveat here, just something to make it slightly confusing. When we make our request off to Claude and we want to make use of this text editor tool, we do need to include a very, very small schema. So we need to send along a schema that's going to look like this right here.

<!-- diagram from video at 04:09 -->
*(on screen at 04:09: the request arrow carries a table with two rows, "Tool Schema" with a small JSON object and "User Message" with "Hi Claude!")*

```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: Tool Schema: #123; #quot;type#quot;: #quot;text_editor_20250124#quot;, #quot;name#quot;: #quot;str_replace_editor#quot;, #125;<br/>User Message: Hi Claude!
```

The exact type string that we put in here, notice how it has a date, is going to change depending upon the exact version of Claude that we are making use of.

So inside this function, I am checking to see if you are making use of Claude 3.7.

<!-- diagram from video at 04:39 -->
*(on screen at 04:39: the cell with the schema function as it is in the video; "claude-3-7-sonnet", then "claude-3-5-sonnet" and "text_editor_20241022" are selected with the mouse; the f-string line is cut off by the right edge of the cell where "…" is written)*

```python
# Make the text edit schema based on the model version being used
def get_text_edit_schema(model):
    if model.startswith("claude-3-7-sonnet"):
        return {
            "type": "text_editor_20250124",
            "name": "str_replace_editor",
        }
    elif model.startswith("claude-3-5-sonnet"):
        return {
            "type": "text_editor_20241022",
            "name": "str_replace_editor",
        }
    else:
        raise ValueError(
            f"Editor schema version not known for model: {model}. Reference Anthropic docs for …
        )
```

And if you are, I'm going to return that schema that has a date of that right there. And if you're making use of Claude 3.5, it's going to have a slightly different date. So you are going to have a slightly different date depending upon the exact model version.

<!-- visual at 04:46 skipped: slide illustration shown again, the request diagram with "Tool Schema" and "User Message" already given at 04:09 -->

When we send this very small schema off to Claude, it is going to be automatically expanded into a much, much larger schema. That looks a little something like this.

<!-- diagram from video at 05:06 -->
*(on screen at 05:06: the same request diagram; a speech bubble at "Claude" says the text of the note, and the request arrow continues from the lifeline of "Claude" to a dark panel with the full schema below; on the slide the long "description" strings are broken over two or three lines, here each one is joined into one line)*

```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: Tool Schema: #123; #quot;type#quot;: #quot;text_editor_20250124#quot;, #quot;name#quot;: #quot;str_replace_editor#quot;, #125;<br/>User Message: Hi Claude!
    Note right of C: Ah, the ‘str_replace_editor’!<br/>I’ll replace this with a<br/>more detailed schema
```

```python
text_editor_schema = {
  "name": "str_replace_editor",
  "description": "Allows reading and modifying text files or directories on the user's system. This tool enables examining file contents, making precise text replacements, creating new files, inserting text at specific locations, and undoing recent changes.",
  "input_schema": {
    "type": "object",
    "properties": {
      "command": {
        "type": "string",
        "description": "The operation to perform. Must be one of: 'view' (examine file contents or list directory contents), 'str_replace' (replace text in a file), 'create' (create a new file), 'insert' (add text at a specific location), or 'undo_edit' (revert the last edit made to a file).",
        "enum": ["view", "str_replace", "create", "insert", "undo_edit"]
      },
      "path": {
        "type": "string",
        "description": "The path to the file or directory to operate on."
      },
      "view_range": {
        "type": "array",
        "description": "Optional. An array of two integers specifying the start and end line numbers to view. Line numbers are 1-indexed, and -1 for the end line means read to the end of the file. This parameter only applies when viewing files, not directories.",
      },
      "old_str": {
        "type": "string",
        "description": "Required for 'str_replace'. The text to replace (must match exactly, including whitespace and indentation)."
      },
      "new_str": {
        "type": "string",
        "description": "Required for 'str_replace' and 'insert'. The new text to insert in place of the old text (for 'str_replace') or at the specified location (for 'insert')."
      },
      "file_text": {
        "type": "string",
        "description": "Required for 'create'. The content to write to the new file."
      },
    }
  }
}
```

So Claude is going to see that we are including this very small stub schema that has a name of string replace editor. And it's also going to notice the exact type that we are putting right there.

Then behind the scenes, we can imagine that this very small schema gets replaced with this much larger one. That lists out a ton of information to Claude on exactly how to use the text editor tool. Now that we have a slightly better idea of what's going on here, I'd like to give you a quick demonstration of what the text editor tool can do. Inside of the same directory as my notebook, I'm going to make a new file called main.py.

And inside there, I'm going to make a very simple function called greeting that will print out hi there, like so.

<!-- diagram from video at 05:34 -->
*(on screen at 05:34: new file `main.py` in the editor, saved; the Explorer lists `notebooks`, `.env`, `005_text_editor_tool.i…` and `main.py`)*

```python
def greeting():
    print("Hi there")
```

I'll then make sure that I save that file. I'm then going to go back over to my notebook. And down at the very bottom, I've added in a cell that's going to add in a empty user message and then send the list of messages into run conversation.

I'm going to ask Claude to open up the main.py file and just tell me what is inside this file. So I'll ask Claude to open the .slash main.py file and summarize its contents.

<!-- diagram from video at 05:58 -->
*(on screen at 05:58: the last cell of the notebook with the prompt typed in, not run yet)*

```python
messages = []

add_user_message(
    messages,
    """
    Open the ./main.py file and summarize its contents
    """,
)

run_conversation(messages)
```

I'll then run that and then inside the response, we can see that Claude did in fact get the contents of that file and it's giving me a summary of what's going on inside there.

<!-- diagram from video at 06:06 -->
*(on screen at 06:06: output of the cell, run in 4.8s)*

```text
I'll help you view and summarize the main.py file. Let me access that file first.
### Summary of main.py

The main.py file is very simple and contains:
- A single function called `greeting()` that prints "Hi there" when called
- The file is only 3 lines long
- The function has no parameters and doesn't return any values
- There's no code to actually execute this function (no main block or function
call)

The file appears to be a minimal example or placeholder that could be imported
and used by other Python files.
```

If we take a look at the list of messages, we'll see that we get a tool use block right here where Claude is asking to view the contents of the main.py file.

<!-- diagram from video at 06:14 -->
*(on screen at 06:14: second output of the cell, the returned messages list; at 06:25 the tool result content from `1: def greeting():` to `\\n3:` is selected with the mouse; the list continues below the last line shown here)*

```text
[{'role': 'user',
  'content': '\n    Open the ./main.py file and summarize its contents\n    '},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text="I'll help you view and summarize
the main.py file. Let me access that file first.", type='text'),
   ToolUseBlock(id='toolu_0156FvRosB3Yzs9XCtqNiX4g', input={'command': 'view',
'path': './main.py'}, name='str_replace_editor', type='tool_use')]},
 {'role': 'user',
  'content': [{'type': 'tool_result',
    'tool_use_id': 'toolu_0156FvRosB3Yzs9XCtqNiX4g',
    'content': '"1: def greeting():\\n2:     print(\\"Hi there\\")\\n3: "',
    'is_error': False}]},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text='### Summary of main.py\n\nThe
main.py file is very simple and contains:\n- A single function called
`greeting()` that prints "Hi there" when called\n- The file is only 3 lines
long\n- The function has no parameters and doesn\'t return any values\n- There\'s
no code to actually execute this function (no main block or function call)\n\nThe
```

The code inside of that text editor tool class that I showed you a moment ago is going to receive that command. It's going to open up the file automatically and then send that contents back over to Claude. We can actually see the contents right here. Now, at this point, you might be kind of curious why the text edit tool exists at all.

In other words, what does it really do for us? What functionality does it really offer besides the obvious fact that it can somehow work with files on the file system? Well, chances are right now you are making use of a code editor that has a really fancy AI assistant built into it. And you can ask that assistant to refactor files or create files or do whatever else.

It turns out that we can largely replicate all the functionality of your fancy code editor by just making use of this text edit tool. So, for example, I'm going to update the prompt that I'm sending off to Claude. I'm going to ask Claude to open up that file and write out a function to calculate pi to the fifth digit. And then after doing so, I'm going to ask Claude to then create a dot slash test dot pi file to test your implementation.

<!-- diagram from video at 07:21 -->
*(on screen at 07:21: the same cell with the new prompt, already run (25.9s); the first prompt line runs past the right edge of the cell and is cut off where "…" is written, the messages output below shows that it ends with "to the 5th digit."; the Explorer now also lists `.backups` and `test.py`)*

```python
messages = []

add_user_message(
    messages,
    """
    Open the ./main.py file and write out a function to calculate pi to the 5th d…

    Then create a ./test.py file to test your implementation.
    """,
)

run_conversation(messages)
```

I'm then going to run this. After the request is complete, I'm going to scroll down to the list of messages that were exchanged.

<!-- diagram from video at 07:25 -->
*(on screen at 07:25: the end of Claude's printed answer, scrolled past on the way down to the messages list; it continues below the last line shown here)*

```text
Great! I've successfully:

1. Modified the main.py file to include a `calculate_pi` function that:
   - Uses the Nilakantha series algorithm to calculate pi
   - Accepts a precision parameter (defaulting to 5)
   - Returns pi rounded to the specified number of decimal places
   - Has an early stopping condition to avoid unnecessary iterations

2. Created a test.py file that includes:
   - Unit tests for checking the correctness of the calculation against Python's
built-in math.pi
   - Tests for different precision levels (3, 4, and 5 decimal places)
   - Tests for the default parameter
   - Tests for verifying the result format

To run the tests, you can execute the test.py file using the Python interpreter:
```

So down here, I've got my initial user message, then our assistant message in which Claude decides to use the text edit tool. And specifically, it wants to try to view a file.

<!-- diagram from video at 07:32 -->
*(on screen at 07:32: the start of the messages list of this run; lines break where the output wraps on screen)*

```text
[{'role': 'user',
  'content': '\n    Open the ./main.py file and write out a function to calculate
pi to the 5th digit.\n\n    Then create a ./test.py file to test your
implementation.\n    '},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text="I'll help you create a function to
calculate pi to the 5th digit in a main.py file, and then create a test.py file
to test the implementation.\n\nFirst, let's check if the main.py file already
exists and what it contains:", type='text'),
   ToolUseBlock(id='toolu_016s2zBLz1DpAd61HNETTJuC', input={'command': 'view',
'path': './main.py'}, name='str_replace_editor', type='tool_use')]},
 {'role': 'user',
  'content': [{'type': 'tool_result',
    'tool_use_id': 'toolu_016s2zBLz1DpAd61HNETTJuC',
    'content': '"1: def greeting():\\n2:     print(\\"Hi there\\")\\n3: "',
    'is_error': False}]},
```

We then send back the contents of that file. Claude then says, okay, great. I know it's inside this file. I'm now going to try to replace its contents by writing in some new content.

So we can see it right here is the actual implementation of calculating pi.

<!-- diagram from video at 07:42 -->
*(on screen at 07:42: the next message of the list, the `str_replace` call; the new function text is selected with the mouse; lines break where the output wraps on screen, so the spaces at those breaks cannot be told)*

```text
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text="Now, let's modify the main.py file
to add a function that calculates pi to the 5th digit. I'll implement this using
the Nilakantha series, which is an efficient way to calculate pi with good
convergence:", type='text'),
   ToolUseBlock(id='toolu_01MvF3UKVjgMiyj6hX4VbrzM', input={'command':
'str_replace', 'path': './main.py', 'old_str': 'def greeting():\n    print("Hi
there")', 'new_str': 'def greeting():\n    print("Hi there")\n\ndef
calculate_pi(precision=5):\n    """\n    Calculate pi to the specified number of
decimal digits.\n    Uses the Nilakantha series for computation.\n    \n
Args:\n        precision: Number of decimal digits to calculate (default: 5)\n
\n    Returns:\n        Float value of pi with the specified precision\n    """\n
# Starting with 3, the first term of the Nilakantha series\n    pi = 3.0\n    \n
# The sign alternates in the series\n    sign = 1\n    \n    # We need more
iterations for higher precision\n    iterations = 10000  # This should be
sufficient for 5 digits\n    \n    # Apply the Nilakantha series\n    for i in
range(1, iterations + 1):\n        denominator = 2 * i * (2 * i + 1) * (2 * i +
2)\n        pi += sign * (4 / denominator)\n        sign *= -1\n        \n
# Check if we\'ve reached desired precision\n        if round(pi, precision) ==
round(pi, precision + 1):\n            break\n    \n    # Return pi rounded to
the specified precision\n    return round(pi, precision)'},
name='str_replace_editor', type='tool_use')]},
```

Then if we go a little bit further down, we respond and say that we did the update to the file successfully. Claude is then going to attempt to create the test dot pi file and write some text into it, specifically some tests to test out the implementation it just put together.

<!-- diagram from video at 07:52 -->
*(on screen at 07:52: the following two messages, first the tool result (selected with the mouse), then the `create` call for `./test.py`; the list continues below the last line shown here)*

```text
 {'role': 'user',
  'content': [{'type': 'tool_result',
    'tool_use_id': 'toolu_01MvF3UKVjgMiyj6hX4VbrzM',
    'content': '"Successfully replaced text at exactly one location."',
    'is_error': False}]},
 {'role': 'assistant',
  'content': [TextBlock(citations=None, text="Now, let's create a test.py file to
test our implementation:", type='text'),
   ToolUseBlock(id='toolu_01FhyYUWSpZdLgsdnCMwj93S', input={'command': 'create',
'path': './test.py', 'file_text': 'import unittest\nimport math\nfrom main import
calculate_pi\n\nclass TestPiCalculation(unittest.TestCase):\n    \n    def
test_pi_calculation(self):\n        """Test that our pi calculation is accurate
to 5 decimal places"""\n        calculated_pi = calculate_pi(5)\n
actual_pi = round(math.pi, 5)\n        self.assertEqual(calculated_pi,
actual_pi)\n        \n    def test_precision_parameter(self):\n        """Test
that the precision parameter works correctly"""\n        # Test with 3 decimal
places\n        calculated_pi_3 = calculate_pi(3)\n        actual_pi_3 =
round(math.pi, 3)\n        self.assertEqual(calculated_pi_3, actual_pi_3)\n
\n        # Test with 4 decimal places\n        calculated_pi_4 =
calculate_pi(4)\n        actual_pi_4 = round(math.pi, 4)\n
self.assertEqual(calculated_pi_4, actual_pi_4)\n        \n        # Test with
default parameter (5 decimal places)\n        calculated_pi_default =
calculate_pi()\n        actual_pi_default = round(math.pi, 5)\n
```

We can verify that this all happened by taking a look at the newly updated main dot pi file.

<!-- diagram from video at 08:07 -->
*(on screen at 08:07: `main.py` in the editor after Claude's edit, lines 1 to 19; the file continues below)*

```python
def greeting():
    print("Hi there")

def calculate_pi(precision=5):
    """
    Calculate pi to the specified number of decimal digits.
    Uses the Nilakantha series for computation.

    Args:
        precision: Number of decimal digits to calculate (default: 5)

    Returns:
        Float value of pi with the specified precision
    """
    # Starting with 3, the first term of the Nilakantha series
    pi = 3.0

    # The sign alternates in the series
    sign = 1
```

So we will now see an implementation for calculating pi and then an accompanying test dot pi file as well, where we've got some tests.

<!-- diagram from video at 08:14 -->
*(on screen at 08:14: the new file `test.py` in the editor, lines 1 to 20; the file continues below)*

```python
import unittest
import math
from main import calculate_pi

class TestPiCalculation(unittest.TestCase):

    def test_pi_calculation(self):
        """Test that our pi calculation is accurate to 5 decimal places"""
        calculated_pi = calculate_pi(5)
        actual_pi = round(math.pi, 5)
        self.assertEqual(calculated_pi, actual_pi)

    def test_precision_parameter(self):
        """Test that the precision parameter works correctly"""
        # Test with 3 decimal places
        calculated_pi_3 = calculate_pi(3)
        actual_pi_3 = round(math.pi, 3)
        self.assertEqual(calculated_pi_3, actual_pi_3)

        # Test with 4 decimal places
```

So once again, using this tool, we can very easily approximate a rather fancy code editor. And you might be thinking, okay, why don't I just use my code editor? Well, there are probably going to be some scenarios on some different applications you might work on where you might want to edit some files inside of some file system or something similar where you don't really have access to a native full featured code editor.

And this would be a scenario where you would want to make use of the text edit tool.

### Lesson notes

The notebooks for this course aren't available here.

Claude comes with one built-in tool that you don't need to create from scratch: the text editor tool. This tool gives Claude the ability to work with files and directories just like you would in a standard text editor.

### What the Text Editor Tool Can Do

The text editor tool provides Claude with a comprehensive set of file manipulation capabilities:

- View file or directory contents
- View specific ranges of lines in a file
- Replace text in a file
- Create new files
- Insert text at specific lines in a file

![The text editor tool is built into Claude, but only its schema, so you provide the implementation of the actual tool.](images/e93b28d26689.png)

This dramatically expands Claude's abilities and essentially gives it the power to act as a software engineer right out of the gate.

### Understanding the Implementation Requirements

Here's where things get a bit confusing: while the tool schema is built into Claude, you still need to provide the actual implementation. Think of it this way - Claude knows how to ask for file operations, but you need to write the code that actually performs those operations.

![The text_editor_tool_schema JSON schema and a "Function" box showing three question marks, the function you must write.](images/6587d7fcc540.png)

When you use other tools, you write both the JSON schema and the function implementation. With the text editor tool, Claude provides the schema knowledge, but you must write functions to handle Claude's requests to create files, read directories, replace text, and so on.

### Schema Versions

While the main schema is built into Claude, you do need to include a small schema stub when making requests. The exact schema depends on which Claude model you're using:

```python
def get_text_edit_schema(model):
    if model.startswith("claude-3"):
        return {
            "type": "text_editor_20250124",
            "name": "str_replace_editor",
        }
    else:
        return {
            "type": "text_editor_20250728",
            "name": "str_replace_based_edit_tool",
        }
```

![Code editor with main.py open, its only contents the function header "def greeting" and an empty line 2.](images/9d50519a5375.png)

Claude sees this small schema and automatically expands it into the full text editor tool specification behind the scenes.

### Practical Example

Let's see the text editor tool in action. When you ask Claude to work with files, it will use the tool to read, modify, and create files as needed.

For example, if you ask Claude to "Open the ./main.py file and summarize its contents", Claude will:

1. Use the text editor tool to view the file
2. Read the contents
3. Provide you with a summary

You can take this further by asking Claude to modify files. For instance: "Open the ./main.py file and write out a function to calculate pi to the 5th digit. Then create a ./test.py file to test your implementation."

Claude will:

1. View the existing main.py file
2. Replace its contents with a new implementation including the pi calculation function
3. Create a new test.py file with appropriate unit tests

### Why Use the Text Editor Tool?

You might wonder why this tool exists when modern code editors already have AI assistants built in. The text editor tool becomes valuable in scenarios where:

- You're building applications that need to programmatically edit files
- You're working in environments without access to full-featured code editors
- You want to integrate file editing capabilities directly into your Claude-powered applications

Essentially, the text editor tool lets you replicate much of the functionality of a fancy AI-powered code editor within your own applications, giving you fine-grained control over how Claude interacts with your file system.
