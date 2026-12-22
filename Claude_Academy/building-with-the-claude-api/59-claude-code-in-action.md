# Claude Code in action

> Source: https://academy.claude.com/courses/building-with-the-claude-api/claude-code-in-action · 6 min

### Video: Claude Code in action

To get you some hands-on experience with Claude Code, I created a small project for us to work on.

<!-- visual at 00:00 skipped: file icon "app_starter.zip" in a Finder window "Downloads" -->

You should find the source for this project in a zip file attached to this lecture. I would encourage you to download this zip, extract its contents, and then start up your code editor inside of this new project directory. I have already opened up the project inside of my editor.

<!-- diagram from video at 00:15 -->
*(on screen at 00:15: the project "app" open in VS Code, explorer sidebar; `tests` and `tools` are folders)*

```text
tests
tools
.gitignore
main.py
pyproject.toml
README.md
uv.lock
```

Now once you have the project open, you might be tempted to look through the project contents and maybe go through a little bit of setup which is described inside the readme file. But before you do, there's something important I would like you to understand about Claude Code. Claude Code is not a tool that is just going to write code for you. Naturally, it absolutely can, but that's not the only thing that Claude Code is about.

Instead, you really want to view Claude Code as another engineer who is working on this project alongside you. Every task that you would normally go through on a normal project can really be fully delegated off to Claude.

<!-- diagram from video at 00:45 -->
*(on screen at 00:45: slide "Claude Code is not just for writing code", subtitle "It can help you with every step of a project", five columns with three boxes each)*

| 1. Discover | 2. Design | 3. Build | 4. Deploy | 5. Support & Scale |
| --- | --- | --- | --- | --- |
| Explore codebase and history | Plan project | Implement code | Automate CI/CD | Debug errors |
| Search documentation | Develop tech specs | Write and execute tests | Configure environments | Large-scale refactor |
| Onboard & Setup | Define architecture | Create commits and PRs | Manage deployments | Monitor usage & performance |

So this includes everything from initially setting up a project, to designing new features, to deployment, and to support. As we go through this project, we're going to leverage Claude heavily to aid us in various steps.

<!-- diagram from video at 01:00 -->
```mermaid
flowchart LR
    subgraph D1["1. Discover"]
        A3["Onboard & Setup"]
    end
    subgraph D2["2. Design"]
        B2["Develop tech specs"]
    end
    subgraph D3["3. Build"]
        C1["Implement code"]
        C2["Write and execute tests"]
    end
    subgraph D5["5. Support & Scale"]
        E1["Debug errors"]
        E3["Monitor usage & performance"]
    end
    A3 --> B2
    B2 --> C2
    C2 --> C1
    C1 --> E3
    E3 --> E1
```

We will use Claude to set up the project for us, to plan out a new feature, to write tests and code, and then later on, on a slightly different project, I'll show you how we can use Claude Code to automatically discover and fix errors in a production environment. So, let's get to it. Back inside my editor, I'm going to open up my terminal and then launch Claude Code inside there by executing Claude. Then, once I have this open, I'm going to put in my first directive to Claude.

<!-- diagram from video at 01:34 -->
*(on screen at 01:34: the terminal panel after running `claude`; home path redacted. Next to it `README.md` is open for a moment: heading "# Document Tools", the paragraph "A Python package implementing a variety of document-related tools for converting and processing document formats. These tools are exposed through an MCP server interface for seamless integration with AI assistants.", heading "## Setup" and the start of a bash block, "# Create a virtual env and activate it" / "uv venv"; the rest of the file is not shown)*

```text
➜  app git:(main) claude
✻ Welcome to Claude Code research preview!

  /help for help

  cwd: /Users/[user]/code/workspace/app

> Try "refactor <filepath>"
  ? for shortcuts
```

I'm going to ask it to read the contents of the readme file and go through any setup directions that are listed inside of here. I will ask Claude to read the contents of the readme file and execute the setup directions listed in it. Claude will then use a variety of different tools to read that file and then execute a series of different commands. It will create a new virtual environment, activate the environment, and then install some dependencies.

<!-- diagram from video at 01:49 -->
*(on screen at 01:49: the prompt and Claude Code's work, final state; the second Bash line is cut off with "…" on screen. A new folder `app.egg-info` appears in the explorer)*

```text
> Read the @README.md file and execute the setup directions listed in it.
  ⎿ Read README.md (59 lines)

● Call(Creating virtual environment and installing package)…
  ⎿ Bash(uv venv)…
  ⎿ Bash(source .venv/bin/activate && echo 'Virtual …
  ⎿ Bash(uv pip install -e .)…
  ⎿ Done (3 tool uses · 17.4s)

● Setup completed successfully. Virtual environment created and activated, and package installed in development mode.
```

Once that is complete, we are going to run a command that will help Claude get a better understanding of our project. We're going to do so by running the init command. This is a command that we're going to execute inside of Claude Code itself. When you execute this command, Claude will automatically scan your code base to understand your project's general architecture, coding style, and so on.

<!-- diagram from video at 02:04 -->
*(on screen at 02:04: slide "The “/Init” Command", bullets on the left, a dark panel with a sample `CLAUDE.md` on the right)*

- Claude Code will scan your codebase, noting project structure, dependencies, commands, etc.
- Findings will be summarized in a **CLAUDE.md** file
- When working on your project, Claude Code will automatically read the contents of this file
- You can have multiple CLAUDE.md files:
  - “*Project*” (check into git, shared between engineers)
  - “*Local*” (not checked into git, your particular notes to Claude)
  - “*User*” (used across all projects)
- **TIP:** when running “/init” you can add in special directions

```markdown
# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Run Commands
- Run the project: `uv run main.py`

## Code Style Guidelines
- Python version: 3.10+
- Use type hints for function parameters and return values
- Imports should be grouped: standard library, third-party, and local
- Keep functions small and focused on a single task
- Handle exceptions with appropriate try/except blocks
- Use f-strings for string formatting
- Keep code simple and readable - prefer clarity over cleverness
```

Once complete, Claude will write all of its findings into a special file named Claude.md. Whenever we run Claude again in the future, this file will be automatically included as context. Just so you know, there are three different Claude files, project, local, and user. We're going to see some references to these in a minute, so we'll discuss what they're all about then.

Whenever you run this init command, you can also optionally add in some special directions for some areas for Claude to focus on. So, let's try this out right now and see what is generated for our project. I'm going to run the init command, and when I do, I'm going to pass in some special instructions.

<!-- diagram from video at 02:43 -->
*(on screen at 02:43: `/init` typed in the Claude Code input box, with the list of matching commands below it)*

```text
> /init

  /init
      Initialize a new CLAUDE.md file with codebase documentation
  /migrate-installer
      Migrate from global npm installation to local installation
```

I'm going to ask Claude to include some detailed notes on defining MCP tools.

<!-- diagram from video at 02:51 -->
*(on screen at 02:51: the command typed was `/init Include detailed notes on defining MCP tools from the README file`; the terminal shows it like this while Claude Code works)*

```text
> /init is analyzing your codebase… Include detailed notes on defining MCP tools from the README file

● I'll analyze the codebase and create a CLAUDE.md file with build/lint/test commands and code style guidelines.

● Call(Analyzing codebase structure)…
  ⎿ Read(main.py)…
  ⎿ Read(pyproject.toml)…
  ⎿ Read(tools/document.py)…
  ⎿ Done (3 tool uses · 0s)
```

Once it is all done, I'm going to take a look at the newly generated Claude.md file.

<!-- diagram from video at 02:56 -->
*(on screen at 02:56: the generated `CLAUDE.md`, all 24 lines; the narrator scrolls down to "## MCP Tool Definition")*

```markdown
# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Build/Test Commands
- Create virtual env: `uv venv`
- Activate env: `source .venv/bin/activate`
- Install package: `uv pip install -e .`
- Run MCP server: `uv run main.py`
- Run all tests: `uv run pytest`
- Run single test: `uv run pytest tests/test_document.py::TestBinaryDocumentToMarkdown::test_binary_document_to_markdown_with_docx -v`

## Code Style
- Use Pydantic's Field for parameter descriptions
- Add detailed docstrings with one-line summary, functionality explanation, when to use/not use, and examples
- Use type annotations for all functions and parameters
- Import organization: standard library first, then third-party, then local modules
- Error handling: use appropriate exceptions with descriptive messages

## MCP Tool Definition
When defining a tool, register it with the MCP server using the `mcp.tool()` decorator. Each tool should:
- Have comprehensive docstrings
- Use Pydantic Field for parameter descriptions
- Return appropriate types
```

So, this is a summary of what Claude thinks of our code base. At the top, it will list out some important commands that it might need to run in the future. We'll get some listing around our coding style that we've used inside this project.

And then, as I specially requested, it also included some information around defining MCP tools. As I mentioned a moment ago, this file is going to be included as context for Claude in any follow-up request we make in the future. Now, projects change over time. We might change our coding style or add in some additional commands.

So, if that ever happens, we can very easily manually edit this file, or we can choose to rerun the init command. If you rerun this command, Claude will update the contents of the Claude.md file. Finally, as a very small shortcut, we can put in a pound and then type in some specific note that we want to be appended into the contents of that file.

<!-- diagram from video at 03:41 -->
*(on screen at 03:41: Claude Code's closing message for `/init`, then `#` typed in the input box, which now shows a placeholder and the hint "# to memorize")*

```text
● CLAUDE.md file created with build/test commands and code style guidelines, including detailed notes on defining MCP tools from the README.

# Add to memory. Try "Always use descriptive variable names"
  # to memorize
```

So, we can use this as a tool to give very specific small directions to Claude that will be included in all follow-up requests.

So, for me, I might add in a direction here that says something like, always apply appropriate types to function arcs. And if I run that, I'll then be asked where I want to add this little note.

<!-- diagram from video at 04:05 -->
*(on screen at 04:05: the note typed after `#` and the dialog that follows; "Project memory" is selected)*

```text
# Always apply appropriate types to function args

Where should this memory be saved?

❯ Project memory            Checked in at ./CLAUDE.md
  Project memory (local)    Gitignored in ./CLAUDE.local.md
  User memory               Saved in ~/.claude/CLAUDE.md

Example project memory: “Run lint with the following command after major edits: npm run lint”
```

This is where we see that project memory, local memory, and user memory appear. In my case, this is a note that I want to be shared with everyone who is working on this project, so I will add it to project memory.

Once I add that in, I can then check the contents of my Claude.md file, and either somewhere under a code style or perhaps at the very bottom, I'll probably see whatever note I just added in.

<!-- diagram from video at 04:26 -->
*(on screen at 04:26: `CLAUDE.md` after the note was saved; the section "## Code Style" has a new last line, line 19 of the file, the rest is unchanged)*

```markdown
- Error handling: use appropriate exceptions with descriptive messages
- Always apply appropriate types to function args
```

At this point, we have added a new file to our project, and this project is being managed by Git. So, normally, we would open up our terminal, stage this new file that we just created into Git, and then commit those changes. We could do all that manually, but it'd be a lot faster if we just asked Claude to do it for us.

So, I will ask Claude to stage and commit all changes. Claude will then take a look at all the different changes we have made to the code base, write a descriptive commit message, and commit those files.

<!-- diagram from video at 04:56 -->
*(on screen at 04:56: the prompt and Claude Code's git commands, final state; the first line of the commit command is cut off with "…" on screen; e-mail address redacted)*

```text
> Stage and commit all changes

● I'll stage and commit the new CLAUDE.md file.

● Call(Stage and commit changes)…
  ⎿ Bash(git status)…
  ⎿ Bash(git add CLAUDE.md)…
  ⎿ Bash(git diff --staged)…
  ⎿ Bash(git log -n 3 --oneline)…
  ⎿ Done (4 tool uses · 3.8s)

● Bash(git commit -m "Add CLAUDE.md with build commands and …
      coding guidelines

      🤖 Generated with [Claude Code](https://claude.ai/code)

      Co-Authored-By: Claude <[redacted]>")
  ⎿ [main 6a8fe61] Add CLAUDE.md with build commands and coding guidelines
     1 file changed, 25 insertions(+)
     create mode 100644 CLAUDE.md

● Changes committed successfully with a descriptive message.
```

Next up, I would like to show you some techniques for increasing Claude's effectiveness when writing code. We are going to add a new feature into this project.

As a reminder, this project is a very small, very simple MCP server. We are going to ask Claude to add in a new tool to the server that will read a Word document or a PDF file, and convert the contents to Markdown. Now, we absolutely could just type in directions for that to Claude, something like make a Word doc plus PDF file to Markdown conversion tool.

<!-- diagram from video at 05:20 -->
*(on screen at 05:20: typed in the input box as an example of a simple direction, not submitted)*

```text
> Make a word doc + pdf file to markdown conversion tool
```

But, before doing that, I want you to know that we can dramatically increase the effectiveness of Claude by putting in a little bit more effort.

So, let me show you how. Think of Claude code as being an effort multiplier.

<!-- diagram from video at 05:31 -->
```mermaid
flowchart LR
    T["Common Workflows<br/>Claude is an effort multiplier."]
    A["Feed context into Claude<br/>Find files that are relevant to a feature that you want to build"] ~~~ B["Tell Claude to plan a solution<br/>Consider telling Claude specifically to not write any code."]
    B ~~~ C["Ask Claude to implement the solution<br/>Claude will write code based upon the context and thinking that it already completed"]
```

*(on screen: the steps are chevrons in this order; there are no arrows between them)*

If you put a little effort into how you direct Claude, you will get back significantly better results. I'm going to show you two different workflows.

Two different ways of instructing Claude on how to approach a task. Both of these workflows require a little bit of effort on your side, but they allow Claude to tackle much more complex problems. In this first workflow, we're going to go through three distinct steps. First, we're going to identify some areas of our code base that we know are relevant to a feature that we are trying to work on.

We're then going to ask Claude to specifically read and analyze those files. Second, we're going to tell Claude about the feature we want to build and ask it to plan out a solution. So, the steps will actually go through to implement whatever feature or problem you're trying to solve. And then finally, after Claude has gone through that planning step, we will ask Claude to actually implement the solution.

Let me show you how we would do this for our particular feature of adding in some new document conversion tool. So, first, I'm going to go through my code base and identify some different relevant files. You'll notice there is a tools directory, and inside there is a math.py file. This is an example of a tool that has already been put together.

<!-- diagram from video at 06:39 -->
*(on screen at 06:39: editor `tools/math.py`, lines 1 to 20; the file has 24 lines, the end of the docstring and the function body are below the visible area. The explorer shows the folder `tools` with `__init__.py`, `document.py` and `math.py`)*

```python
from pydantic import Field


def add(
    a: float = Field(description="First number to add"),
    b: float = Field(description="Second number to add"),
) -> float:
    """Add two numbers together.

    Takes two numerical inputs and returns their sum. This tool handles
    integers and floating point numbers.

    When to use:
    - When you need to perform simple addition
    - When you need precise numerical calculation

    Examples:
    >>> add(2, 3)
    5.0
    >>> add(2.5, 3.5)
```

So, this might be some file that is relevant for the feature that we are trying to build, just because it gives Claude a better idea of how to author a tool. Second, we might ask Claude to take a look at the document.py file, which includes a very helpful function, binary document2markdown.

<!-- diagram from video at 06:54 -->
*(on screen at 06:54: editor `tools/document.py`, the whole file)*

```python
from markitdown import MarkItDown, StreamInfo
from io import BytesIO


def binary_document_to_markdown(binary_data: bytes, file_type: str) -> str:
    """Converts binary document data to markdown-formatted text."""
    md = MarkItDown()
    file_obj = BytesIO(binary_data)
    stream_info = StreamInfo(extension=file_type)
    result = md.convert(file_obj, stream_info=stream_info)
    return result.text_content
```

So, this will take in some amount of binary data and convert it to markdown. So, we can tell Claude to take a look at these files, and Claude will get a better idea of how to write a tool in the first place, and then how to actually do the conversion.

So, I'm going to add in some instructions to Claude and ask it to just read the contents of those files.

<!-- diagram from video at 07:16 -->
*(on screen at 07:16: step 1 in the Claude Code terminal)*

```text
> Read the @tools/document.py and @tools/math.py files
  ⎿ Read tools/document.py (12 lines)
  ⎿ Read tools/math.py (24 lines)
```

Next, I'm going to ask Claude to plan out the implementation of a new tool called Document Path to Markdown, which will take in a path to a PDF or Word document, read the file, convert the contents to markdown, and return the result. I'm also going to tell Claude specifically to just plan the feature out and not to write any code just yet.

<!-- diagram from video at 07:30 -->
*(on screen at 07:30: step 2, the prompt typed in the input box)*

```text
> Build a new tool called 'document_path_to_markdown'. It should take in the path to a PDF or DOCX file, read the file, then convert its contents to markdown and return the result. Write out a plan to implement this feature. Don't write any code yet.
```

In response, Claude is going to give us a pretty well-detailed plan that's going to go through a couple of different steps that will be required to implement this entire thing.

<!-- diagram from video at 07:39 -->
*(on screen at 07:39: Claude Code's answer; a shorter version of this plan is in the page block under "Practical Example" below)*

```text
● Plan to implement document_path_to_markdown tool:

  1. Create a function that:
    - Takes a file path parameter (with appropriate type)
    - Validates the file exists
    - Determines file type from extension
    - Reads binary data from file
    - Leverages existing binary_document_to_markdown function
    - Returns markdown string
  2. Add appropriate documentation:
    - One-line summary
    - Detailed functionality explanation
    - When to use/not use guidance
    - Usage examples
    - Parameter descriptions using Pydantic Field
  3. Register the tool with MCP server in main.py
  4. Add tests in the test_document.py file using existing test fixtures
```

Finally, I will ask Claude to implement this plan. It's first going to update the document.py file, which is definitely correct.

<!-- diagram from video at 07:46 -->
*(on screen at 07:46: after the prompt `> implement the plan`, Claude Code asks for permission to edit `document.py`. The dialog shows the end of the new function, lines 36 to 53, all added; the first part of the edit is scrolled out of view. Below the code the dialog asks "Do you want to make this edit to document.py?" with the choices "1. Yes", "2. Yes, and don't ask again this session (shift+tab)", "3. No, and tell Claude what to do differently (esc)")*

```python
    # Validate file exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Document file not found: {file_path}")

    # Determine file type from extension
    _, extension = os.path.splitext(file_path)
    file_type = extension.lower().lstrip('.')

    # Validate file type
    if file_type not in ["pdf", "docx"]:
        raise ValueError(f"Unsupported file type: {file_type}. Only PDF and DOCX are supported.")

    # Read binary data from file
    with open(file_path, "rb") as f:
        binary_data = f.read()

    # Convert to markdown using existing function
    return binary_document_to_markdown(binary_data, file_type)
```

It's then going to update the main.py file, which is also good.

<!-- diagram from video at 07:50 -->
*(on screen at 07:50: "Updated main.py with 2 additions", lines 1 to 11 of `main.py`; the two added lines are the import of `document_path_to_markdown` and the second `mcp.tool()` call. The body of the last `if` is not shown)*

```python
from mcp.server.fastmcp import FastMCP
from tools.math import add
from tools.document import document_path_to_markdown

mcp = FastMCP("docs")

mcp.tool()(add)
mcp.tool()(document_path_to_markdown)


if __name__ == "__main__":
```

And then finally, it will author a test around this new tool.

<!-- diagram from video at 07:55 -->
*(on screen at 07:55: Claude Code asks "Do you want to make this edit to test_document.py?"; the dialog shows the end of the added tests, lines 76 to 93, the lines before are scrolled out of view)*

```python
        with pytest.raises(FileNotFoundError):
            document_path_to_markdown("/path/to/nonexistent/file.pdf")

    def test_document_path_to_markdown_with_unsupported_extension(self):
        """Test error handling for unsupported file type."""
        # Create a temporary text file
        temp_file = os.path.join(self.FIXTURES_DIR, "temp.txt")
        with open(temp_file, "w") as f:
            f.write("This is a text file")

        try:
            # Attempt to convert a text file
            with pytest.raises(ValueError):
                document_path_to_markdown(temp_file)
        finally:
            # Clean up temporary file
            if os.path.exists(temp_file):
                os.remove(temp_file)
```

It's then going to run the test suite and make sure that the test actually pass.

<!-- diagram from video at 07:58 -->
*(on screen at 07:58: Claude Code runs the tests; home path redacted)*

```text
● Bash(uv run pytest)…
  ⎿ ============================= test session starts ==============================
     platform darwin -- Python 3.12.9, pytest-8.3.5, pluggy-1.5.0
     rootdir: /Users/[user]/code/workspace/app
     configfile: pyproject.toml
     plugins: anyio-4.9.0
     collected 7 items

     tests/test_document.py .......                                           [100%]

     ============================== 7 passed in 1.89s ===============================
```

You'll notice that in the summary message, Claude also tells me that it added in some error handling for non-existent or unsupported file types, which was definitely appropriate, even though it wasn't something that I actually asked for explicitly inside of my description of this feature.

<!-- diagram from video at 08:02 -->
*(on screen at 08:02: Claude Code's summary message)*

```text
● I've successfully implemented the document_path_to_markdown tool:

  1. Added the new function to tools/document.py with:
    - Comprehensive docstring including usage guidance
    - Proper parameter typing with Pydantic Field
    - File validation and error handling
    - Reuse of existing functionality
  2. Updated main.py to register the tool with the MCP server
  3. Added comprehensive tests in tests/test_document.py including:
    - Testing with both PDF and DOCX files
    - Error handling for nonexistent files
    - Error handling for unsupported file types

  All tests are passing, confirming the implementation works as expected.
```

I'd like to show you another way that we could have asked Claude to implement this feature. Before I show you this alternative, I'm going to get Claude to remove all the code that it just wrote by stashing these changes.

<!-- diagram from video at 08:24 -->
*(on screen at 08:24: the prompt and Claude Code's git commands, final state; Claude Code's first message says "commit", the commands stage and stash. In the editor `document.py` is back to its original 12 lines)*

```text
> stage and stash all changes

● I'll stage and commit all the changes made to implement the document_path_to_markdown tool.

● Call(Stage all changes)…
  ⎿ Bash(git status)…
  ⎿ Bash(git add .)…
  ⎿ Bash(git status)…
  ⎿ Done (3 tool uses · 3.6s)

● Bash(git stash)…
  ⎿ Saved working directory and index state WIP on main: 6a8fe61 Add CLAUDE.md with build commands and coding guidelines

● The changes have been staged and stashed successfully. All modifications to main.py, tools/document.py, and tests/test_document.py are now saved in the stash.
```

Now I am back to a clean slate where I don't have anything related to that new feature that was just implemented. The second technique that we are going to explore is a test-driven development workflow.

<!-- diagram from video at 08:39 -->
```mermaid
flowchart LR
    T["Test Driven Development Workflow"]
    A["Feed context into Claude<br/>Find files that are relevant to a feature that you want to build"] ~~~ B["Ask Claude to think of some test cases for your new feature<br/>Tell Claude to not write any code yet"]
    B ~~~ C["Ask Claude to implement those tests<br/>Only select tests that look relevant to your feature"]
    C ~~~ D["Ask Claude to write code that passes the tests<br/>Claude will iterate on a solution until the tests pass"]
```

*(on screen: the steps are chevrons in this order; there are no arrows between them)*

Again, this requires some more effort from you up front, but it dramatically increases Claude's effectiveness. With this workflow, we will again ask Claude to take a look at some relevant context.

Then, before writing any code, we're going to ask Claude to think of some different tests it could write related to our feature. Next, we will select the most relevant tests and ask Claude to implement them. Finally, after we have got some working tests put together, we will ask Claude to write out a solution and write code until the tests actually pass. So, let me show you how this approach would actually look for the same exact feature, one where we are building a tool that's going to read a document off of our hard drive and convert its contents into Markdown.

First, I'm going to run the slash clear command. This is going to clear up my conversation history with Claude, essentially reset its context.

<!-- diagram from video at 09:22 -->
*(on screen at 09:22: `/clear` typed in the input box with its description, then the terminal after it ran. After that the narrator sends `Read the @tools/document.py and @tools/math.py files` again, with the same two Read results as before)*

```text
> /clear

  /clear
      Clear conversation history and free up context

> /clear
  ⎿ (no content)
```

In this case, I'm doing this just so it doesn't cheat off of its previous solution. Then, I will ask Claude to read those two relevant files once again.

Then, I'm going to add in some very clear instructions to think of some tests that it might write to evaluate this new feature that we want to build. Again, I'm going to ask it specifically to not write any code just yet.

<!-- diagram from video at 09:42 -->
*(on screen at 09:42: the prompt that asks for test ideas)*

```text
> Think of some tests to write to evaluate a new tool called 'document_path_to_markdown'. It should take in the path to a PDF or DOCX file, read the file, then convert its contents to markdown and return the result. Don't write any code yet.
```

The suggestions I get back are really solid.

<!-- diagram from video at 09:46 -->
*(on screen at 09:46: the end of Claude Code's notes, in italics on screen, and its list of eight tests)*

```text
Looking at the test directory, I can see there are fixtures available:
- tests/fixtures/mcp_docs.docx
- tests/fixtures/mcp_docs.pdf

These would be perfect to use in the tests.

I also looked at test_document.py, which likely has existing tests for the document module, and I would want to follow similar patterns for consistency.

● Tests for document_path_to_markdown:

  1. Test basic PDF conversion
  2. Test basic DOCX conversion
  3. Test with non-existent file
  4. Test with invalid file type
  5. Test with empty document
  6. Test with file containing complex elements (tables, images)
  7. Test with permission-denied file
  8. Test output format validation
```

Now, I don't really want to have to worry about tests six, seven, and eight because those are a little bit more specialized beyond what we're doing right now.

So, I'm going to ask Claude to just implement tests one through five.

<!-- diagram from video at 10:00 -->
*(on screen at 10:00: the next prompt and Claude Code's first tool call)*

```text
> Implement tests 1-5

● Read(tests/test_document.py)…
  ⎿ Read 50 lines (ctrl+r to expand)
```

Now, we will move on to the last step where we will ask Claude to write out some code to make these tests pass.

<!-- diagram from video at 10:07 -->
*(on screen at 10:07: the last prompt, typed in the input box)*

```text
> Write code to make the tests pass. Remember to connect the document tool to the mcp server in main.py. Also remember to run tests with 'uv'
```

<!-- diagram from video at 10:12 -->
*(on screen at 10:12: one of the edits Claude Code makes, "Updated tools/document.py with 10 additions and 2 removals", lines 32 to 45 with their line numbers. On screen added lines are green and removed lines red; here they are marked with + and -. Wrapped lines are joined)*

```text
32      # Read file
33      with open(file_path, "rb") as f:
34          binary_data = f.read()
35 +
36 +    # Handle empty files
37 +    if not binary_data:
38 +        return ""
39
40 -    # Convert to markdown
41 -    return binary_document_to_markdown(binary_data, ext)
40 +    try:
41 +        # Convert to markdown
42 +        return binary_document_to_markdown(binary_data, ext)
43 +    except Exception:
44 +        # Return empty string for files that can't be converted
45 +        return ""
```

Very good, all the tests pass.

<!-- diagram from video at 10:15 -->
*(on screen at 10:15: the end of the test run and Claude Code's summary; the first lines of the test output are collapsed)*

```text
… +8 lines (ctrl+r to expand)

tests/test_document.py::TestDocumentPathToMarkdown::test_document_path_to_markdown_with_nonexistent_file PASSED [ 75%]
tests/test_document.py::TestDocumentPathToMarkdown::test_document_path_to_markdown_with_invalid_extension PASSED [ 87%]
tests/test_document.py::TestDocumentPathToMarkdown::test_document_path_to_markdown_with_empty_file PASSED [100%]

============================== 8 passed in 0.27s ===============================

● All tests are now passing! I implemented document_path_to_markdown function that:

  1. Checks if file exists and has a supported extension
  2. Handles empty files by returning an empty string
  3. Properly handles conversion errors
  4. Added the tool to the MCP server in main.py
```

Now, before we move on, I just want to remind you one more time that Claude code really is an effort multiplier.

You can put in very simple directions, and Claude will do its best, but you can dramatically increase Claude's effectiveness by putting in a little bit of effort on your side as well.

<!-- visual at 10:29 skipped: the slide "Common Workflows" again, same illustration as at 05:31 -->

### Lesson notes

The files mentioned in this video aren't available here.

Claude Code isn't just a tool for writing code - it's designed to work alongside you throughout every phase of a software project. Think of it as another engineer on your team who can handle everything from initial setup to deployment and support.

![Five project phases, Discover, Design, Build, Deploy and "Support and Scale", each with three Claude Code tasks.](images/75870c12a77b.jpg)

### The /init Command

When you start working with Claude Code on a project, the first thing you'll want to do is run the `/init` command. This tells Claude to scan your entire codebase and understand your project's structure, dependencies, coding style, and architecture.

Claude summarizes everything it learns in a special file called `CLAUDE.md`. This file automatically gets included as context in all future conversations, so Claude remembers important details about your project.

You can have multiple CLAUDE.md files for different scopes:

- **Project** - Shared between all engineers working on the project
- **Local** - Your personal notes that aren't checked into git
- **User** - Used across all your projects

When running `/init`, you can add special directions for areas you want Claude to focus on. The generated file will include build commands, coding guidelines, and project-specific patterns that Claude should follow.

![Claude Code terminal with "/init" typed and the suggestion "Initialize a new CLAUDE.md file with codebase documentation".](images/8c58fa208419.jpg)

To add a note later, ask Claude to put it in your CLAUDE.md file. For example: `Add "Always use descriptive variable names" to CLAUDE.md`. You can also run `/memory` to open the file yourself.

### Common Workflows

Claude works best when you approach it as an effort multiplier. The more context and structure you provide, the better results you'll get. Here's the most effective workflow:

![Three-step workflow: feed context into Claude, tell it to plan a solution, then ask it to implement, described below.](images/36bb6cefda97.jpg)

#### Step 1: Feed Context into Claude

Before asking Claude to build something, identify files in your codebase that are relevant to the feature you want to create. Ask Claude to read and analyze these files first. This gives Claude examples of your coding patterns and existing functionality it can build upon.

#### Step 2: Tell Claude to Plan a Solution

Instead of jumping straight to implementation, ask Claude to think through the problem and create a plan. Tell Claude specifically not to write any code yet - just focus on the approach and steps needed.

#### Step 3: Ask Claude to Implement the Solution

Once you have a solid plan, ask Claude to implement it. Claude will write code based on the context and planning work you've already done together.

### Test-Driven Development Workflow

For even better results, you can use a test-driven approach:

![Claude Code terminal in VS Code with /clear typed, its help reading "Clear conversation history and free up context".](images/782fe3ea4ddc.jpg)

1. **Feed context into Claude** - Same as before, show Claude relevant files
2. **Ask Claude to think of test cases** - Have Claude brainstorm what tests would validate your new feature
3. **Ask Claude to implement those tests** - Select the most relevant tests and have Claude write them
4. **Ask Claude to write code that passes the tests** - Claude will iterate on the implementation until all tests pass

This approach often produces more robust code because Claude has clear success criteria to work toward.

### Practical Example

Here's how these workflows look in practice. Let's say you want to add a document conversion tool to an existing project:

```
// First, ask Claude to read relevant files
> Read the math.py and document.py files

// Then ask for planning (not implementation)
> Plan to implement document_path_to_markdown tool:
1. Create a function that:
   - Takes a file path parameter
   - Validates the file exists  
   - Determines file type from extension
   - Reads binary data from file
   - Leverages existing binary_document_to_markdown function
   - Returns markdown string
2. Add appropriate documentation
3. Register the tool with MCP server
4. Add tests

// Finally, ask for implementation
> Implement the plan
```



Claude will then create the function, update the necessary files, write tests, and even run the test suite to verify everything works correctly.

### Additional Commands

Claude Code includes several helpful commands:

- `/clear` - Clears conversation history and resets context
- `/init` - Scans codebase and creates CLAUDE.md documentation
- `/memory` - Opens your CLAUDE.md files for editing

Claude can also handle routine development tasks like staging and committing changes to git, running tests, and managing dependencies. Instead of switching between your editor and terminal, you can ask Claude to handle these tasks while you focus on the bigger picture.

The key to success with Claude Code is remembering that it's designed to be a collaborative partner, not just a code generator. The more context and structure you provide, the more effectively Claude can help you build and maintain your projects.
