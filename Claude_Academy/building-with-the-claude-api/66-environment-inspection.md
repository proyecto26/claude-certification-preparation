# Environment inspection

> Source: https://academy.claude.com/courses/building-with-the-claude-api/environment-inspection · 2 min

### Video: Environment inspection

The next idea around agents that we are going to discuss is environment inspection. When we were taking a look at computer use previously, you might recall something interesting. After every single action that we saw logged out on the left-hand side, like typing or moving the mouse, we always seem to see a screenshot immediately after, and that's what I'm showing you in this diagram right here.

<!-- diagram from video at 00:00 -->
```mermaid
flowchart LR
    T["Environment Inspection<br/>Claude operates blindly - it needs to be able to observe the environment"]
    N1["Claude uses a tool to<br/>type some text"] --> P1["(upper panel: Claude’s message and its tool call)"]
    N2["Tool call automatically<br/>returns a screenshot so<br/>Claude can understand<br/>the new state"] --> P2["(lower panel: the screenshot returned by the tool)"]
```

<!-- diagram from video at 00:00 -->
*(on screen at 00:00: text in the two panels of the same slide; in the lower panel, a small screenshot of a Firefox window, the window title, tab title and address are too small to read)*

```text
Upper panel:
Now I'll type "Did you read @":

Tool Use: computer
Input: {'action': 'type', 'text': 'Did you read @'}

Lower panel (screenshot of a web page):
What do you want to build?
[text box containing: Did you re]
```

Claude attempted to type out some text, and we see that logged in the first panel up here, and then right after it we saw a screenshot appear immediately.

I'd like you to look at computer use from Claude's perspective. Claude attempts to type or click somewhere, and presumably the page is going to change, but Claude doesn't really understand how. Clicking on a button might navigate to a new page, or it might open up a menu. In order to understand the result of any action it took, Claude needed a screenshot to understand the new state or the environment that it was in.

This same idea holds for any agent that we assemble. After taking an action, and sometimes before taking an action, Claude really needs a way of evaluating the result of the action, often beyond whatever just a tool returns. By helping Claude understand its environment, it can better gauge its progress towards completing a task, and also better deal with unexpected results or errors. We can see a very similar idea when we make use of Claude code.

<!-- diagram from video at 01:13 -->
```mermaid
flowchart LR
    N1["User Request"] --> P1["(first outlined part: the prompt)"]
    N2["Claude first reads the contents<br/>of the file to understand the<br/>current state"] --> P2["(second outlined part: Claude reads main.py)"]
    N3["Now Claude knows it can<br/>safely update the file"] --> P3["(third outlined part: Claude updates main.py)"]
```

<!-- diagram from video at 01:13 -->
*(on screen at 01:13: text of the Claude Code session in the screenshot on the same slide; a blank line separates the three outlined parts; lines 15 to 19 are highlighted in green as added lines; the last message is outside the outlines)*

```text
> Update the main.py file. Add an '/items' route
  that returns a list of items

● I'll update the main.py file to add an '/items'
  route. Let me first check the current content of
  the file.

● Read(main.py)…
  ⎿ Read 31 lines (ctrl+r to expand)

● Now I'll add the '/items' route to return a list
  of items:

● Update(main.py)…
  ⎿ Updated main.py with 5 additions
     12      return {"message": "Welcome to FastAPI
         server"}
     13
     14
     15  @app.get("/items")
     16  async def get_items():
     17      return items
     18
     19
     20  @app.get("/items/{item_id}")
     21  async def read_item(item_id: int):
     22      return {"item_id": item_id}

● Added the '/items' route that returns the list of
  items.
```

So in this screenshot at the very top, I've asked Claude to update the main.py file. Now, the task I've given Claude here of adding in an additional route is really simple. But before we can ever modify that file in any way, this is going to seem really obvious. Well, Claude needs to understand what the current code is inside the file first.

So Claude needs some way of reading the contents of a file. Now, again, I know it seems really obvious, but I would encourage you to think about this idea around reading a file before writing to it anytime you are building an agent of your own. This idea is even applicable to our social media video agent.

<!-- diagram from video at 01:47 -->
```mermaid
flowchart LR
    subgraph REQ[" "]
        TK["Task<br/>Create a video on Python and post it to my social media account"]
        subgraph TL["Tools"]
            T1["post_media"]
            T2["web_search"]
            T3["image_generator"]
            T4["bash"]
        end
        SP["System Prompt<br/>After generating videos, do the following:<br/>Use the bash tool to run whisper.cpp and generate a caption file with timestamps. Verify that the dialog was placed correctly.<br/>Use the bash tool to run FFMPEG and extract a screenshot from every one second of the video. Verify that the video looks as you expected"]
    end
    REQ --> C["Claude"]
```

So whenever we make a request off to Claude, we might give it a task like create a video on Python and post it to my social media account, all in with our list of tools.

Then we might provide some special instructions inside of a system prompt, helping Claude understand how it can inspect its environment after generating a video. Personally, if I was relying upon Claude to use FFmpeg to generate a video, I would kind of expect it to maybe sometimes make mistakes around the placement of dialogue. So specifically when audio clips would play that it generated using some text-to-speech functionality. To help Claude better understand its progress around completing a task when making one of these videos, I might give it some instructions to make use of the Bash tool specifically to run a program called specifically Whisper CPP.

This is a program we can use to generate caption files automatically out of a video. And those caption files have timestamps inside them. So Claude could use this program to make sure the dialogue was placed correctly. We might also advise Claude to use the Bash tool to run FFmpeg, which has the ability to extract screenshots out of a video.

We might tell Claude to extract a screenshot from every second or every 10 seconds, and take a look at the screenshots just to make sure that the video looks as it kind of expects it to look. This allows Claude to inspect the results of its actions, the actual video it created, and make sure that it's completing the task as it should.

### Lesson notes

When building AI agents, one crucial concept often gets overlooked: environment inspection. Claude operates blindly - it needs to be able to observe and understand the results of its actions to work effectively.

### Why Environment Inspection Matters

Think about how Claude works with computer use. Every time Claude performs an action like typing text or clicking a button, it immediately receives a screenshot to understand what happened. This isn't just a nice-to-have feature - it's essential.

![Claude uses the computer tool to type "Did you read @", and the returned screenshot shows "Did you re" in the page text box.](images/8fb6489f9d8b.jpg)

From Claude's perspective, clicking a button could navigate to a new page, open a menu, or trigger any number of changes. Without being able to see the results, Claude has no way to understand whether its action succeeded or what the new state of the environment looks like.

### Reading Before Writing

This same principle applies to file operations. Before Claude can modify any file, it needs to understand the current contents. This might seem obvious, but it's a pattern you should always follow when building agents.

![Asked to add an "/items" route, Claude reads 31 lines of main.py, then updates it with 5 additions defining get_items.](images/825e7df94d6e.jpg)

In the example above, when asked to add a new route to a Python file, Claude first reads the existing code to understand the current structure. Only then can it safely make the requested changes without breaking existing functionality.

### System Prompts for Environment Inspection

You can guide Claude to inspect its environment through system prompts. For complex tasks like video generation, this becomes especially important.

![The task to create a video on Python and post it to social media, tools such as bash, and a system prompt, sent to Claude.](images/e2c437773ebb.jpg)

Consider a video creation agent that needs to:

- Generate video content using tools like FFmpeg
- Verify that audio dialogue is placed correctly
- Check that visual elements appear as expected

You might include system prompt instructions like:

- Use the bash tool to run whisper.cpp and generate caption files with timestamps to verify dialogue placement
- Use FFmpeg to extract screenshots from the video at regular intervals to visually inspect the output
- Compare the generated content against the original requirements

### Benefits of Environment Inspection

When Claude can inspect its environment, several things improve:

- **Better progress tracking** - Claude can gauge how close it is to completing a task
- **Error handling** - Unexpected results can be detected and corrected
- **Quality assurance** - Output can be verified before considering a task complete
- **Adaptive behavior** - Claude can adjust its approach based on what it observes

### Practical Implementation

When designing your own agents, always ask: "How will Claude know if this action worked?" Whether you're working with files, APIs, or user interfaces, provide tools and instructions that let Claude observe the results of its actions.

This might mean:

- Reading file contents before modifications
- Taking screenshots after UI interactions
- Checking API responses for expected data
- Validating generated content against requirements

Environment inspection transforms Claude from a blind executor of commands into an agent that can truly understand and adapt to its working environment.
