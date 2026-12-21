# Roots

> Source: https://academy.claude.com/courses/model-context-protocol-advanced-topics/roots · 2 min

The [2026-07-28 revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) of the MCP specification deprecates roots. They still work on version 1 of the MCP Python SDK, which this course uses.

### Video: Roots

Our next topic is the root system. Roots allow users to grant a server access to some particular set of files and folders. You can really think of roots as being like a codified way of saying, hey, MCP server, you can access these files.

<!-- visual at 00:00 skipped: title card "Roots" on a dark background, on screen for the first 21 seconds -->

But roots do more than just grant permission.

Let me walk you through a quick example to help you understand how they work. In this example, I'm going to first show you a common problem that we would run into if roots did not exist.

<!-- diagram from video at 00:22 -->
```mermaid
flowchart LR
    H["If roots didn’t exist..."]
    subgraph S["MCP Server"]
        subgraph T["Tools"]
            CV["convert_video"]
        end
    end
    N["Tool that will convert a .mp4<br/>video file to .mov<br/>Requires a path to a video file<br/>on the local machine"] --> CV
```

Once we understand the issue, we'll then see how roots solve that problem. So in this example, we're going to have a very simple MCP server with one single tool called Convert Video.

This tool is going to take in a path to a video file on the user's local machine, and it's going to convert that video file into some other file type. So maybe a MP4 to a MOV. Now, let's imagine how a user would actually make use of this. A user might type into some CLI application or something like that, asking Claude to convert a biking.mp4 video file into MOV format.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: a chat window mock-up on the left, with an empty input field and a "Send" button, next to the "MCP Server" box with its "Tools" list; no arrows yet)*

| Chat window | MCP Server, Tools |
| --- | --- |
| **You**: Convert biking.mp4 to mov format | convert_video |
| **AI**: ... | |

Claude would then take a look at the list of tools that are provided by this MCP server and see that the Convert Video tool is available. So Claude would probably decide, fantastic, I'm going to call that tool, and I'm going to pass in a path of biking.mp4, because that's exactly what the user asked for.

<!-- diagram from video at 01:10 -->
```mermaid
flowchart LR
    subgraph CH[" "]
        U["You<br/>Convert biking.mp4 to<br/>mov format"]
        A["AI<br/>I’ll call convert_video"]
        SE["Send"]
    end
    subgraph S["MCP Server"]
        subgraph T["Tools"]
            CV["convert_video"]
        end
    end
    A --> P["{<br/>#quot;path#quot;: #quot;biking.mp4#quot;<br/>}"]
    P --> CV
```

The user asked for a conversion of a video file named biking.mp4. And here's what I would probably expect to see in response from that tool.

I would probably expect to see an error come back, saying something like, there's no such biking.mp4 file available.

<!-- diagram from video at 01:30 -->
```mermaid
flowchart LR
    subgraph CH[" "]
        U["You<br/>Convert biking.mp4 to<br/>mov format"]
        A["AI<br/>I’ll call convert_video"]
        SE["Send"]
    end
    subgraph S["MCP Server"]
        subgraph T["Tools"]
            CV["convert_video"]
        end
    end
    CV --> E["Error<br/>No such file<br/>biking.mp4"]
    E --> A
```

So why would I expect to see that error exactly? Well, remember, the user's file system might be really complex. They might have a wide variety of different files and folders, tons of different documents all over the place.

<!-- diagram from video at 01:38 -->
*(on screen at 01:38: the same chat window ("You: Convert biking.mp4 to mov format", "AI: I’ll call convert_video") next to a dark panel titled "Your Local Filesystem"; "biking.mp4" is boxed in the user message and in the tree, and a double-headed arrow connects the two boxes)*

```text
├── Movies/
│   ├── Sports/
│   │   └── skateboarding_tricks.mp4
│   ├── biking.mp4
│   └── hiking_adventures.mov
├── Documents/
│   ├── Invoices/
│   │   └── invoice_2024_Q4.pdf
│   ├── project_proposal.docx
│   └── meeting_notes.txt
└── Photos/
    ├── Vacation/
    │   └── beach_sunset.jpg
    ├── family_portrait.png
    └── birthday_party.heic
```

So a user might know that the biking.mp4 file is inside this movies directory, but there's no real way that Claude would understand that. So if a user just asked for biking.mp4, Claude doesn't really have the ability to search over the user's file system and figure out exactly where that particular document is. Now, one way that we could solve this would be to just require a user to always pass in a full path to some video file.

<!-- diagram from video at 02:07 -->
```mermaid
flowchart LR
    subgraph CH[" "]
        U["You<br/>Convert ~/Movies/biking.mp4<br/>to mov format"]
        A["AI<br/>I’ll call convert_video"]
        SE["Send"]
    end
    subgraph S["MCP Server"]
        subgraph T["Tools"]
            CV["convert_video"]
        end
    end
    A --> P["{<br/>#quot;path#quot;: #quot;~/Movies/biking.mp4#quot;<br/>}"]
    P --> CV
```

So we might say, you know what, if you want to use this tool, you must pass in a fully qualified path like movies slash biking.mp4.

And now, probably this would work, but it's not super convenient. Users don't really want to sit there and have to type out full paths to every file they ever try to access. They really probably just want to put in something like convert this video and then just put in the name to it to some other format. So now that we understand the issue, let me show you how we could solve it by using the idea of roots.

So we're going to solve this problem by adding in some additional tools to our MCP server.

<!-- diagram from video at 02:40 -->
*(on screen at 02:40: a box titled "MCP Server" that contains a table of its three tools; "roots" is in italics)*

| Tool Name | Purpose |
| --- | --- |
| **convert_video** | Unchanged |
| **read_dir** | Return a list of files/folders in a specified directory. |
| **list_roots** | Return a list of *roots*: files/folders that the user has granted permission to be read.<br/><br/>The read_dir and convert_video tools are only allowed to work on files/folders contained in one of these roots |

We're still going to have the same convert video tool, but we're also going to add in a tool of read directory. And I bet you could guess what that does. It's just going to list out all the files and folders in some specific directory.

And then the third tool that we're going to have is going to be called list roots. This is going to return back a list of roots. A root is a file or a folder that the user has granted permission to be read ahead of time. So in other words, when they first start up this MCP server, they might pass in as command line arguments, a list of files and folders that the server is allowed to read.

On top of that, we're also going to put in a little requirement in our other tools. We're going to add in some code to our read directory tool and the convert video tool. And we're going to make sure that whenever they try to access some directory or some video file, they only get to access files and folders that are contained inside of one of these different routes. To help you understand how these three different tools come together, I put together a very small sample application.

So let me give you a quick demo right away. To run this program, I execute uvrunmain.py. And then the program is set up to accept a list of additional command line arguments. So if I want to, I could put in desktop like so, and that's going to be set up as a root inside of the MCP server.

<!-- diagram from video at 03:56 -->
*(on screen at 03:56: a terminal in the project folder "roots" with the finished command; to its right a Finder window "Desktop" that contains one file, biking.mp4)*

```bash
uv run main.py ~/Desktop
```

So I'm essentially saying that I want the server to be able to access the desktop folder and all the files inside of it. Then on the right-hand side over here, you can see my desktop directory. Inside there is a file called viking.mp4. So now I'm going to run this.

And I'm going to ask Claude to turn the viking.mp4 file into a MOV file. Now I'm going to run that, and we'll see a couple of tool calls printed out. First, Claude is going to take a look at all the different files and folders it can access by calling the list roots tool. It's then going to see that there's only one directory it can access, the desktop folder, because that's the only one that I granted access to in this program.

It's then going to try to read that directory. And it's going to discover the viking.mp4 file inside there. And so at that point in time, it now has everything it needs to actually successfully run the convert video tool.

<!-- diagram from video at 04:46 -->
*(on screen at 04:46: the terminal after the first prompt; long lines are joined here, each tool call is printed in a box titled "Tool Call" with a wrench icon before the tool name, and the Finder window "Desktop" now shows biking.mov next to biking.mp4)*

```text
> turn the biking.mp4 file into a mov file

I'll help you convert the biking.mp4 file to MOV format. Let me first check what directories are available to locate the file.
Tool Call
  list_roots

  Arguments:

Now let me check the contents of the Desktop directory to see if the biking.mp4 file is there:
Tool Call
  read_dir

  Arguments:
  {
    "path": "/Users/[user]/Desktop"
  }

Great! I found the biking.mp4 file on the Desktop. Now I'll convert it to MOV format:
Tool Call
  convert_video

  Arguments:
  {
    "input_path": "/Users/[user]/Desktop/biking.mp4",
    "format": "mov"
  }

Perfect! I've successfully converted your biking.mp4 file to MOV format. The converted file has been saved as biking.mov in the same location (/Users/[user]/Desktop/). The conversion is now complete and ready for use.
>
```

So it can run that tool with a path of the fully qualified path to my desktop folder, viking.mp4.

Now remember, roots are intended to limit what files and folders the MCP server can access. So in addition to that desktop folder, I also have a documents folder inside of here. Inside of that directory is a swimming.mp4 file. So now I'm going to ask Claude to convert the swimming.mp4 file into a MOV as well.

And this time around, I'm going to provide the full path to the mp4 file.

<!-- diagram from video at 05:18 -->
*(on screen at 05:18: the cleared terminal with the second prompt; on the right a second Finder window "Documents" with one file, swimming.mp4, below the "Desktop" window)*

```text
> Convert the ~/Documents/swimming.mp4 file to mov
```

So now in theory, Claude doesn't need to take a look at the list of roots. It can just directly call the convert video tool because it's already got a fully qualified path to the particular file it wants to convert. So I'm going to run this and we'll see what happens.

So it's going to immediately try to call convert video, but it's going to return early because Claude is going to say, sorry, but I got an error around running that tool. It was not able to find the particular file. Claude is then going to try to take a look at the roots that are available, read the only root that is available, in this case, the desktop. And then Claude is going to realize, hey, it looks like I actually can't access that file at all.

The only directory I can access is desktop. And if you want me to convert the swimming file, well, I just can't access it. So try to give me access or move the file or whatever else.

<!-- diagram from video at 05:52 -->
*(on screen at 05:52: the terminal output for the second prompt, complete; long lines are joined here, tool calls are printed in "Tool Call" boxes as before)*

```text
> Convert the ~/Documents/swimming.mp4 file to mov

I'll help you convert the swimming.mp4 file from your Documents folder to MOV format. Let me do that for you.
Tool Call
  convert_video

  Arguments:
  {
    "input_path": "~/Documents/swimming.mp4",
    "format": "mov"
  }

It looks like the file wasn't found at that path. Let me check what directories are available and help you locate the correct path for your swimming.mp4 file.
Tool Call
  list_roots

  Arguments:

Tool Call
  read_dir

  Arguments:
  {
    "path": "/Users/[user]/Desktop"
  }

I can see that the accessible directory is `/Users/[user]/Desktop`, and I found a `biking.mp4` file there, but not the `swimming.mp4` file you mentioned.

The file `~/Documents/swimming.mp4` doesn't appear to be accessible from this server. Could you please:

1. Check if the swimming.mp4 file is actually located in a different directory
2. Move the file to `/Users/[user]/Desktop` if needed
3. Or provide the correct path where the swimming.mp4 file is located

Once the file is in an accessible location, I'll be happy to convert it to MOV format for you.
>
```

<!-- diagram from video at 06:04 -->
*(on screen at 06:04: slide "Roots", four bullets on the left (the last one in bold) and a code panel on the right; on screen until the end of the video)*

- Allows users to specify specific files/folders that should be accessible
- Helps point Claude to specific files folders; avoids forcing Claude to search the whole filesystem
- You can provide roots to Claude through a tool, or just inject them into a prompt
- ***Your server*** **has to ensure that files/folders that other tools try to access are contained within a root**

<!-- diagram from video at 06:04 -->
*(on screen at 06:04: the code panel of the slide "Roots")*

```python
# Helper function to see if a given path is contained within a root
async def is_path_allowed(requested_path: Path, ctx: Context) -> bool:
    roots_result = await ctx.session.list_roots()
    client_roots = roots_result.roots

    if not requested_path.exists():
        return False

    if requested_path.is_file():
        requested_path = requested_path.parent

    for root in client_roots:
        root_path = file_url_to_path(root.uri)
        try:
            requested_path.relative_to(root_path)
            return True
        except ValueError:
            continue

    return False

@mcp.tool()
async def convert_video(
    input_path: str = Field(description="Path to the input MP4 file"),
    *,
    ctx: Context
):
    """Convert an MP4 video file to another format using ffmpeg"""

    # Ensure the input file is contained in a root
    if not await is_path_allowed(input_path, ctx):
        raise ValueError(f"Access to path is not allowed: {input_path}")

    return await VideoConverter.convert(input_path, format)
```

Now, based upon that demonstration, you might notice that roots really have two distinct purposes.

On the one hand, they allow users to grant access to particular files and folders. But on the other hand, the other really nice benefit to them is that they allow Claude to focus on just particular areas of your file system. So as we saw, we don't have to put in fully qualified paths to some particular directory or file that we might want Claude to access. Instead, Claude can autonomously decide to take a look at the available roots and then search through those roots to find some particular file.

And the one thing that I haven't quite mentioned here, but is very critical for you to understand, the idea of roots is kind of loose. And there's not a tremendous amount of implementation around them. So in other words, there's nothing inside of any MCP SDK that will actually automatically limit access to particular files and folders. Instead, it is up to you in your MCP server to make sure that whenever a tool tries to access a file or a folder, it is listed or contained inside of one of these different routes.

And you might do that by implementing a function like you see on the top right hand side here, something like is path allowed. Inside that function, it takes in some requested path. It's then going to get a list of routes from the client and then see if the path that the tool wants to use is contained within one of those routes. And if it is fantastic, we'll allow access.

Otherwise, nope, we're not going to allow access at all. Now, the last thing I want to mention is that I showed implementing a tool of something like list roots and allowing Claude to call that tool at any point in time. That is not strictly required. You can also just take the list of roots and toss them all into a prompt manually.

So you don't have to make that tool. It's just a pattern that I found was kind of helpful for allowing Claude to look up the list of roots whenever it decides that it needs to figure out what files and folders it can access.

### Lesson notes

Roots are a way to grant MCP servers access to specific files and folders on your local machine. Think of them as a permission system that says "Hey, MCP server, you can access these files" - but they do much more than just grant permission.

### The Problem Roots Solve

Without roots, you'd run into a common issue. Imagine you have an MCP server with a video conversion tool that takes a file path and converts an MP4 to MOV format.

![Diagram titled "If roots didn't exist...": an MCP server exposes a convert_video tool that converts a .mp4 video file to .mov and requires a path to a video file on the local machine](images/66d3ffe272f2.png)

When a user asks Claude to "convert biking.mp4 to mov format", Claude would call the tool with just the filename. But here's the problem - Claude has no way to search through your entire file system to find where that file actually lives.

![A chat where the user says "Convert biking.mp4 to mov format" next to a local filesystem tree with Movies, Documents, and Photos folders; biking.mp4 is highlighted deep inside Movies/Sports, a location Claude can't see](images/4afa0dcda9ac.png)

Your file system might be complex with files scattered across different directories. The user knows the biking.mp4 file is in their Movies folder, but Claude doesn't have that context.

You could solve this by requiring users to always provide full paths, but that's not very user-friendly. Nobody wants to type out complete file paths every time.

### Roots in Action

Here's how the workflow changes with roots:

1. User asks to convert a video file
2. Claude calls `list_roots` to see what directories it can access
3. Claude calls `read_dir` on accessible directories to find the file
4. Once found, Claude calls the conversion tool with the full path

This happens automatically - users can still just say "convert biking.mp4" without providing full paths.

### Security and Boundaries

Roots tell a server which folders to stay in, and the server has to enforce that itself. If you only grant access to your Desktop folder, a server that checks its roots refuses files in other locations like Documents or Downloads.

When Claude tries to access a file outside the approved roots, it gets an error and can inform the user that the file isn't accessible from the current server configuration.

### Implementation Details

The MCP SDK doesn't automatically enforce root restrictions - you need to implement this yourself. A typical pattern is to create a helper function like `is_path_allowed()` that:

- Takes a requested file path
- Gets the list of approved roots
- Checks if the requested path falls within one of those roots
- Returns true/false for access permission

You then call this function in any tool that accesses files or directories before performing the actual file operation.

### Key Benefits

- **User-friendly** - Users don't need to provide full file paths
- **Focused search** - Claude only looks in approved directories, making file discovery faster
- **Security** - Prevents accidental access to sensitive files outside approved areas
- **Flexibility** - You can provide roots through tools or inject them directly into prompts

Roots make MCP servers both more powerful and more secure by giving Claude the context it needs to find files while maintaining clear boundaries around what it can access.
