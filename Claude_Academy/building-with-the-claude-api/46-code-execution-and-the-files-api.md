# Code execution and the Files API

> Source: https://academy.claude.com/courses/building-with-the-claude-api/code-execution-and-the-files-api · 10 min

### Video: Code execution and the Files API

And these two features are going to seem a little bit different, just a little bit separate, but it turns out they can be combined together in really interesting ways. So let's get to it.

<!-- visual at 00:00 skipped: title card "Code Execution and Files API" on a dark background with the Anthropic wordmark, on screen until the first diagram -->

We're going to first begin by understanding what the Files API is all about. Earlier on inside this course, we discussed how you can pass images into Claude and ask Claude to interpret the image itself.

And I showed you how we can include an image block, which can include the actual raw image data encoded in Base64. We also saw a very similar process being used for uploading of PDF documents as well.

<!-- diagram from video at 00:30 -->
```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: User Message<br/>Image Block: #lt;Raw Image Data#gt;<br/>Text Block: What do you see in this image?
    C->>S: Assistant Message<br/>Text Block: I see a tall tree...
```

The Files API allows for a little bit of a twist on this whole system. With the File API, we can make an individual request ahead of time to upload a particular document, be it a PDF or an image or a text file or whatever else.

So we might make an initial request off to Claude to upload that file. We'll then get back something called a File Metadata Object. This File Metadata Object contains some different information, but the most interesting or important property to us is the File ID. This idea allows us to refer back to that uploaded file at some point in time in the future.

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: the same two lanes with an upload step added on top; the reply to the upload and the Image Block are shown as dark code cards. Later the part `"type": "file", "file_id": "file_011C…"` of the Image Block is selected)*

```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: File Upload Request
    C->>S: FileMetadata(id=#quot;file_011CPYfeeBS1CUbF#quot;)
    S->>C: User Message<br/>Image Block: { #quot;type#quot;: #quot;image#quot;, #quot;source#quot;: { #quot;type#quot;: #quot;file#quot;, #quot;file_id#quot;: #quot;file_011C…#quot; } }<br/>Text Block: What do you see in this image?
    C->>S: Assistant Message<br/>Text Block: I see a tall tree...
```

So then later on, at some point in the future, a user can submit a message like, what do you see inside this image? And inside of our image block right here, rather than including the raw file data from the image itself, we can include just the file ID. So we can put in the file ID right there, and that's going to get Claude to go and find that image that we had uploaded ahead of time. Claude is then going to try to interpret the image as best as it can.

So the File API allows us to upload a file ahead of time, and then make a request later on, and include some data about the original file inside the request to Claude. So you can really just think of this as being another way that we can provide an image or a PDF to Claude. Now that we understand the basics behind this File API, just the idea that allows us to submit a file and then refer back to it at a future point in time, we are going to switch gears and discuss the other focus of this video, which is code execution. Code execution is a server-based tool, so we do not have to provide an actual implementation for this tool.

All we have to do is provide a predefined tool schema. Inside of an initial request we make off to Claude, we will include this specially defined tool schema, along with whatever user-submitted message we want to include. Then, behind the scenes, Claude can optionally decide to execute some amount of Python code inside of an isolated Docker container. Claude can run code inside this container multiple different times.

Whatever Claude prints up from these code executions will be sent back to Claude, and then Claude can interpret the results and write a final response to us.

<!-- diagram from video at 02:15 -->
*(on screen at 02:15: the request carries a bar "Code Execution Tool Schema" above the user message; on Claude's side a line runs from the incoming request down to the reply, labeled "Claude executes code in a Docker container")*

```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: Code Execution Tool Schema<br/>User Message: Calculate PI to the 50th decimal place. Use your code execution tool
    C->>C: Claude executes code in a Docker container
    C->>S: Assistant Message<br/>Server Tool Use Block: #lt;Code to calculate PI#gt;<br/>Code Execution Tool Result Block: 3.1415926535...<br/>Text Block: PI to the 50th decimal place is 3.1415926535...
```

These Docker containers do not have any network access. That means that Claude cannot write out any code that will make a network request or attempt to access any kind of outside API. Instead, to get information into the Docker container and to get information out of it, we rely upon mixing together that file API that we just discussed along with this code execution tool.

So let me show you how this works in total. Let's imagine that we have a CSV file called maybe my data dot CSV, and it contains a lot of tabular information that we want to get analyzed by Claude. Rather than going through some really complicated code setup where we ask Claude to write out some code, and then we manually execute that ourself. We can instead make use of this file API and the code execution tool together to get Claude to automatically analyze the file and produce some results for us.

So to do so, we will first use the file API to upload our CSV file. So we'll initially up here, upload our CSV file with some amount of data inside of it, and that's going to give us back a file ID. We will then include that file ID inside of a follow-up request to Claude. So we will add in something called a container upload block.

A container upload block just means that we want to take a file that we previously uploaded to Claude and somehow inject it or place it inside of the container. So we're going to add in this very specially crafted block with a type of container upload and a file ID property of whatever ID we got back from when we had uploaded our original file. Then inside of a separate text block, we'll ask Claude to do some analysis, maybe something as simple as analyze the data inside this file.

<!-- diagram from video at 03:15 -->
*(on screen at 03:15: the Container Upload Block is shown as a dark code card; later the whole assistant message is framed)*

```mermaid
sequenceDiagram
    participant S as Our Server
    participant C as Claude
    S->>C: Upload my_data.csv, get back a file id
    S->>C: User Message<br/>Container Upload Block: { #quot;type#quot;: #quot;container_upload#quot;, #quot;file_id#quot;: file_metadata.id }<br/>Text Block: Analyze the data in the file
    C->>C: Claude executes code in a Docker container
    C->>S: Assistant Message<br/>Server Tool Use Block: #lt;Code to analyze the file#gt;<br/>Code Execution Tool Result Block: Results of data analysis...<br/>Text Block: Here is the result of my analysis:
```

Then behind the scenes, Claude is going to make use of the code execution tool.

Claude is going to have access to that uploaded file inside the Docker container. So Claude can write out some code to analyze the file, process the results, and then give us a full report of all the data inside that file. Let's now take a look at an example of this entire flow. So I've put together a notebook ahead of time called zero zero five code execution.

I've also created a separate CSV file called streaming dot CSV. Inside of here is a bunch of fake data from a video streaming service.

<!-- diagram from video at 04:45 -->
*(on screen at 04:45: `streaming.csv` open in an editor tab next to `005_code_execution.ipynb`; the first 20 lines are visible and the header line runs past the right edge of the window, marked with … here)*

```text
UserID,SubscriptionTier,TotalViewingHoursLastMonth,TopGenre,BingeWatchingSessionsLastMonth,Numbe…
USER_00001,Basic,47.9,Comedy,5,15,32.6,3,7.99,0
USER_00002,Premium,41.4,Drama,5,9,45.7,3,17.99,0
USER_00003,Standard,33.6,Action,1,7,32.3,4,12.99,1
USER_00004,Standard,115.6,Action,12,33,57.3,1,12.99,0
USER_00005,Basic,93.8,Documentary,9,27,90.0,2,7.99,1
USER_00006,Basic,105.6,Romance,10,27,80.0,2,7.99,0
USER_00007,Basic,106.6,Thriller,8,23,53.1,3,7.99,0
USER_00008,Premium,93.6,Documentary,11,27,55.1,2,17.99,0
USER_00009,Standard,138.9,Comedy,12,36,86.4,1,12.99,0
USER_00010,Standard,56.9,Action,6,17,56.2,2,12.99,0
USER_00011,Basic,24.5,Horror,5,9,38.9,4,7.99,1
USER_00012,Premium,117.5,Documentary,11,25,75.5,1,17.99,0
USER_00013,Standard,109.2,Documentary,11,30,66.1,2,12.99,0
USER_00014,Basic,31.5,Horror,2,1,43.1,5,7.99,1
USER_00015,Basic,51.1,SciFi,5,22,50.1,3,7.99,1
USER_00016,Basic,66.3,Romance,6,26,39.5,3,7.99,1
USER_00017,Basic,104.7,Action,12,33,94.1,2,7.99,1
USER_00018,Standard,74.5,SciFi,6,6,66.0,4,12.99,1
USER_00019,Standard,63.7,Romance,6,13,73.1,3,12.99,1
```

This file contains information about particular users, what subscription tier they are included in. So what kind of level of access they have, and then a lot of statistics about this particular user.

So the total number of hours they have viewed top genre, et cetera, et cetera. And then at the very end, the very last column is called churned. Churned is an indication of whether or not the user has canceled their subscription. So zero means they have not canceled their subscription.

And a one means they have canceled their subscription. Now I could write out a lot of code to analyze the data inside this file and figure out whether or not there's some correlation between these different features and whether or not a user has canceled their subscription. But instead of doing all this myself, I might decide to just hand the entire task off to Claude. I could first upload this stringing dot CSV file and then ask Claude to make use of its code execution tool to do an analysis of all the data inside of here.

So let me show you how we would do that. First, back inside the notebook, I want you to take a look at the helper function cell.

<!-- diagram from video at 05:42 -->
*(on screen at 05:42: notebook `005_code_execution.ipynb`, the "# Helper functions" cell opened at its top; the cell continues below the visible area)*

```python
# Helper functions
from anthropic.types import Message


def add_user_message(messages, message):
    user_message = {
        "role": "user",
        "content": message.content if isinstance(message, Message) else message,
    }
    messages.append(user_message)


def add_assistant_message(messages, message):
    assistant_message = {
        "role": "assistant",
        "content": message.content if isinstance(message, Message) else message,
```

If you scroll down a little bit, you'll notice that I added in a couple of different functions. I added in a upload function, which will automatically upload a particular file, given a file path.

<!-- diagram from video at 05:47 -->
*(on screen at 05:47: the same cell scrolled to the file helpers at its end; the narrator scrolls through them for about twenty seconds, selecting each function in turn)*

```python
def upload(file_path):
    path = Path(file_path)
    extension = path.suffix.lower()

    mime_type_map = {
        ".pdf": "application/pdf",
        ".txt": "text/plain",
        ".md": "text/plain",
        ".py": "text/plain",
        ".js": "text/plain",
        ".html": "text/plain",
        ".css": "text/plain",
        ".csv": "text/csv",
        ".json": "application/json",
        ".xml": "application/xml",
        ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        ".xls": "application/vnd.ms-excel",
        ".jpeg": "image/jpeg",
        ".jpg": "image/jpeg",
        ".png": "image/png",
        ".gif": "image/gif",
        ".webp": "image/webp",
    }

    mime_type = mime_type_map.get(extension)

    if not mime_type:
        raise ValueError(f"Unknown mimetype for extension: {extension}")
    filename = path.name

    with open(file_path, "rb") as file:
        return client.beta.files.upload(file=(filename, file, mime_type))


def list_files():
    return client.beta.files.list()


def delete_file(id):
    return client.beta.files.delete(id)


def download_file(id, filename=None):
    file_content = client.beta.files.download(id)

    if not filename:
        file_metadata = get_metadata(id)
        file_content.write_to_file(file_metadata.filename)
    else:
        file_content.write_to_file(filename)


def get_metadata(id):
    return client.beta.files.retrieve_metadata(id)
```

I have added in a list files function, which will list out all the different files we have uploaded to Claude. We can delete a file, we can download a file, and we get information about a particular file as well. We're going to make use of these functions very shortly. So I'm going to collapse that cell and, of course, make sure that I run it as well.

Then, in the next cell down, I'm going to attempt to upload the streaming dot CSV file. So I'm going to run that cell right away, and we'll get back our file metadata object. And inside of here, there's our ID. So that is the unique ID that identifies this file to Claude.

<!-- diagram from video at 06:24 -->
*(on screen at 06:24: the cell under the collapsed "# Helper functions" cell and its output; run number `[4]`, 0.6s; the id value is selected with the mouse)*

```python
file_metadata = upload("streaming.csv")
file_metadata
```

```text
FileMetadata(id='file_011CPYeCv7SCEHF1VGPUa65q', created_at=datetime.datetime(2025, 5, 27, 20,
10, 22, 301000, tzinfo=datetime.timezone.utc), filename='streaming.csv', mime_type='text/csv',
size_bytes=25733, type='file', downloadable=False)
```

And if we ever want to include it inside of a conversation in the future, we'll refer to that particular ID. Then, inside the next cell down, I've got a short prompt that is asking Claude to run a detailed analysis and figure out why customers are canceling their subscription. I'm also asking Claude to print out a plot that summarizes all of its findings. Then, after that, I've got the container upload block, which is going to actually include that uploaded file inside of our request.

<!-- diagram from video at 06:40 -->
*(on screen at 06:40: the next cell; it has the same structure as the page block under "Practical Example" below, but the prompt string starts on its own line and has a second paragraph, shown here; its last line runs past the right edge of the window, marked with …. The `chat(` call at the bottom of the cell is cut off after `messages,`)*

```python
            "text": """
Run a detailed analysis to determine major drivers of churn.
Your final output should include at least one detailed plot summarizing your findings.

Critical note: Every time you execute code, you're starting with a completely clean slate.
No variables or library imports from previous executions exist. You need to redeclare/reimport…
            """,
```

So now I'm going to run the cell, and just be aware that whenever you make use of code execution, it sometimes actually takes a little bit of time to complete. The response that we get back is going to contain a tremendous amount of text. Inside this message is going to be all the code that Claude decided to write, along with all the print statements and output that it got, along with some final analysis as well. Claude can decide to run code multiple times inside the container, so we might actually see multiple code blocks and multiple execution results inside this message.

<!-- diagram from video at 07:09 -->
*(on screen at 07:09: the raw output of the cell, scrolled to its start; it continues far below the visible area)*

```text
Message(id='msg_0171kKQtGd9oNSoMacz3yyUY', content=[TextBlock(citations=None, text="I'll
perform a detailed churn analysis on your streaming data. Let me start by examining the
dataset structure and then conduct a comprehensive analysis to identify the major drivers of
churn.", type='text'), ServerToolUseBlock(id='srvtoolu_01WKMPmT3yWLoM83FQgHaneF', input=
{'code': 'import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as plt\nimport
seaborn as sns\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble
import RandomForestClassifier\nfrom sklearn.preprocessing import LabelEncoder\nfrom
sklearn.metrics import classification_report, confusion_matrix\nimport
warnings\nwarnings.filterwarnings(\'ignore\')\n\n# Load and examine the data\ndf =
pd.read_csv(\'/tmp/input/streaming.csv\')\n\nprint("Dataset shape:",
df.shape)\nprint("\\nColumn names:")\nprint(df.columns.tolist())\nprint("\\nFirst few
rows:")\nprint(df.head())\nprint("\\nData types:")\nprint(df.dtypes)\nprint("\\nMissing
values:")\nprint(df.isnull().sum())'}, name='code_execution', type='server_tool_use'),
TextBlock(citations=None, text=None, type='code_execution_tool_result',
tool_use_id='srvtoolu_01WKMPmT3yWLoM83FQgHaneF', content={'type': 'code_execution_result',
'stdout': '', 'stderr': 'Traceback (most recent call last):\n  File
"/code/93a23edde150442b89232385207c9839.py", line 4, in <module>\n    import seaborn as
sns\nModuleNotFoundError: No module named \'seaborn\'\n', 'return_code': 1, 'content': []}),
```

Now, to help you understand what's going on inside the message, I took all that content and I formatted it just a little bit more nicely so we can understand what's happening. So here's that message. I got my content list with a variety of different blocks inside of it. The first block is a text block, which is going to contain some amount of text that just has Claude framing the initial problem.

Claude is then going to provide a server tool use block. This is going to contain some amount of code that Claude wants to run inside the container. And then here is our code execution tool result. It's going to contain some information about the actual execution of that code.

So data from standard out, standard error, return code in case there's any error handling required, and so on.

<!-- diagram from video at 07:26 -->
*(on screen at 07:26: a message from another run of the same cell, formatted over many lines in an untitled editor tab "Message("; lines 1 to 34 as the narrator scrolls and selects each block in turn; long lines run past the right edge of the window, marked with … here)*

```python
Message(
    id="msg_014pQ7ANu17rxaxcpLijEqvk",
    content=[
        TextBlock(
            citations=None,
            text="I'll help you analyze the major drivers of churn in your streaming dataset. Le…
            type="text",
        ),
        ServerToolUseBlock(
            id="srvtoolu_019YgS5sqrHHpJZnjwHQX1fN",
            input={
                "code": 'import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as pl…
            },
            name="code_execution",
            type="server_tool_use",
        ),
        TextBlock(
            citations=None,
            text=None,
            type="code_execution_tool_result",
            tool_use_id="srvtoolu_019YgS5sqrHHpJZnjwHQX1fN",
            content={
                "type": "code_execution_result",
                "stdout": "Dataset Shape: (500, 10)\n\nColumn Names:\n['UserID', 'SubscriptionTi…
                "stderr": "",
                "return_code": 0,
                "content": [],
            },
        ),
        TextBlock(
            citations=None,
            text="Now let me examine the churn distribution and perform a detailed analysis of t…
            type="text",
        ),
```

And then it looks like in this case, Claude decided to run some more code after that. So it did some further analysis right here, got back some more results, and it did some more analysis and so on.

<!-- diagram from video at 08:09 -->
*(on screen at 08:09: the same file further down, lines 38 to 55: the end of the second ServerToolUseBlock, which is selected, and its result block)*

```python
                "code": "import pandas as pd\nimport numpy as np\nimport matplotlib.pyplot as pl…
            },
            name="code_execution",
            type="server_tool_use",
        ),
        TextBlock(
            citations=None,
            text=None,
            type="code_execution_tool_result",
            tool_use_id="srvtoolu_01NgH1JbFzMbFzQw6McsViid",
            content={
                "type": "code_execution_result",
                "stdout": "Churn Distribution:\nNot Churned (0): 307 (61.4%)\nChurned (1): 193 (…
                "stderr": "",
                "return_code": 0,
                "content": [],
            },
        ),
```

So in this case, Claude ran some code several times in a row to do some thorough analysis. Now, whether or not you decide to show all this content to your users is totally up to you and the particular application that you are working on. If you want to, you could build up a really nice looking report, maybe something like this. So I took all that information that we were just looking at, and I used Claude to just format it very nicely.

So now I can see the initial response right there. So that's the exact information from the initial text block that we got back. Then here's my code execution tool. There's the code that Claude decided to run, along with the output from executing it.

<!-- diagram from video at 08:39 -->
*(on screen at 08:39: a browser tab "Claude" with an artifact page titled "⚡ Streaming Service Churn Analysis - Conversation Terminal", dark theme. Under "ASSISTANT RESPONSE" a panel "INITIAL RESPONSE" with the first text block, then a panel "CODE EXECUTION TOOL" tagged SRVTOOLU_019YGS5SQRHHPJZNJWHQX1FN with a scrollable "INPUT CODE" box and a green bar "✓ EXECUTION OUTPUT". The text and the visible part of the code, as the narrator scrolls)*

```text
INITIAL RESPONSE
I'll help you analyze the major drivers of churn in your streaming dataset. Let me start by exploring the data
structure and then perform a comprehensive churn analysis.

CODE EXECUTION TOOL
INPUT CODE
import warnings
warnings.filterwarnings('ignore')

# Load the data
import os
input_dir = os.environ.get('INPUT_DIR', '.')
df = pd.read_csv(os.path.join(input_dir, 'streaming.csv'))

# Initial data exploration
print("Dataset Shape:", df.shape)
print("\nColumn Names:")
print(df.columns.tolist())
print("\nFirst 5 rows:")
print(df.head())
print("\nData Types:")
print(df.dtypes)
print("\nMissing Values:")
print(df.isnull().sum())
print("\nBasic Statistics:")
print(df.describe())

EXECUTION OUTPUT
Dataset Shape: (500, 10)
```

And we can see this is repeated several times in a row. So now I've got some more text right here, another code execution, and so on.

<!-- diagram from video at 08:54 -->
*(on screen at 08:54: the same page further down, the second "CODE EXECUTION TOOL" panel, tagged SRVTOOLU_01NGH1JBFZMBFZQW6MCSVIID; the code box and the output continue below the visible area)*

```text
INPUT CODE
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.preprocessing import LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import warnings
warnings.filterwarnings('ignore')

# Load the data
import os
input_dir = os.environ.get('INPUT_DIR', '.')
df = pd.read_csv(os.path.join(input_dir, 'streaming.csv'))

# Examine churn distribution
print("Churn Distribution:")
churn_counts = df['Churned'].value_counts()
churn_rate = df['Churned'].mean()

EXECUTION OUTPUT
Churn Distribution:
Not Churned (0): 307 (61.4%)
Churned (1): 193 (38.6%)

Subscription Tier Distribution:
SubscriptionTier
Standard    210
```

Finally, I want to show you one of the most interesting aspects of code execution. So you may recall that back inside this prompt that I sent off, I asked Claude to include one detailed plot summarizing its findings.

Claude behind the scenes did generate a plot inside of a image file, and that is stored inside of our Docker container. We can use the file API to download that generated plot inside of the Docker container. Let me show you how. First, I'm going to go and take a close look at the message that I formatted over here.

So if I scroll through, I might eventually see a text block that has an extra nested content property. And inside that, I might see a type of code execution output. So here's mine right here. If you don't see it inside of your response, try searching for code execution output.

Right underneath that is a file ID.

<!-- diagram from video at 09:39 -->
*(on screen at 09:39: the formatted message again, lines 121 to 138; "code_execution_output" is highlighted by the search)*

```python
        TextBlock(
            citations=None,
            text=None,
            type="code_execution_tool_result",
            tool_use_id="srvtoolu_01Mvsgg9rb7MmNREvBNy4394",
            content={
                "type": "code_execution_result",
                "stdout": "Comprehensive churn analysis visualization saved!\n",
                "stderr": "",
                "return_code": 0,
                "content": [
                    {
                        "type": "code_execution_output",
                        "file_id": "file_011CPYZqxoMSsfbrSzFw8j9X",
                    }
                ],
            },
        ),
```

So I can use this file ID to download the file. I'm going to copy it, go back over to my notebook. I'm going to go down to the very bottom and add in a new cell.

Here we go. I'm going to call download file, which was one of those predefined functions that we took a look at at the start of this video. And I'm going to paste in the file ID that I just found inside the response. I'm then going to run this.

It's going to run successfully.

<!-- diagram from video at 10:10 -->
*(on screen at 10:10: the end of the long cell output and, under it, the new cell after it ran; run number `[6]`, 0.6s)*

```text
being the most actionable predictors of churn risk.", type='text')], model='claude-sonnet-4-
20250514', role='assistant', stop_reason='end_turn', stop_sequence=None, type='message',
usage=Usage(cache_creation_input_tokens=0, cache_read_input_tokens=0, input_tokens=39812,
output_tokens=8883, server_tool_use=ServerToolUsage(web_search_requests=0),
service_tier='standard'), container={'id': 'container_011CPYeGbizqC5Jf39FpWyU9', 'expires_at':
'2025-05-27T21:14:00.571197+00:00'})
```

```python
download_file("file_011CPYZqxoMSsfbrSzFw8j9X")
```

And now if I take a look at the same directory that my notebook is in, I'm going to find maybe a PNG or a JPEG file inside there. Their name is going to be random. It's not truly random per se.

It's going to be whatever Claude decided to name it.

<!-- diagram from video at 10:24 -->
*(on screen at 10:24: the VS Code Explorer panel opened on the notebook folder; `churn_analysis_comprehensive.png` is the new file and is selected)*

```text
images
.env
001_thinking_complete.ipynb
001_thinking.ipynb
002_citations_complete.ipynb
002_images.ipynb
003_caching.ipynb
005_code_execution.ipynb
churn_analysis_comprehensive.png
earth.pdf
streaming.csv
```

If I then open up that file, if I then open up that file, I'll see a bunch of information that Claude extracted from that CSV file. So this is a great visualization that tells me everything I need to know.

<!-- diagram from video at 10:39 -->
*(on screen at 10:39: `churn_analysis_comprehensive.png` opened in the editor, the same plot as the page image under "Downloading Generated Files" below: a figure titled "Comprehensive Churn Analysis - Key Drivers and Patterns" with eleven charts and a text panel. Chart titles in reading order, then the text panel)*

```text
Churn Rate by Subscription Tier | Churn Rate by Top Genre | Random Forest Feature Importance | Logistic Regression Coefficients
TotalViewingHours (LM) | CustomerServiceInteractions (LY) | AverageSessionDurationMinutes | NumberOfUniqueTitlesWatched (LM)
Churn Rate vs Customer Service Interactions | Churn Rate by Monthly Cost Ranges | Churn Rate by Viewing Hours

Total Users: 500
Overall Churn Rate: 38.6%
Highest Risk Tier: Basic (43.5%)
Highest Risk Genre: Horror (52.3%)
Top Churn Driver: Customer Service Interactions
Avg CS Interactions (Churned): 3.2
Avg CS Interactions (Retained): 2.5
Model Accuracy: 62.0%
```

So churn rate by viewing hours, by monthly cost ranges, and so on Claude did a very thorough analysis here to help me understand the contents of this file.

So as you can see, based upon this demo, combining together the file API and the code execution tool allows us to delegate rather complex tasks off to Claude. Of course, you are not limited to just doing a data analysis. You can use the combination of code execution along with the files API to execute a wide variety of different tasks. And it's really up to you to decide how to integrate this into your application.

### Lesson notes

Download `streaming.zip` from the Downloads section at the end of this lesson, unzip it, and put `streaming.csv` in the same folder as your code. The notebooks for this course aren't available here.

The Anthropic API offers two powerful features that work exceptionally well together: the Files API and Code Execution. While they might seem separate at first, combining them opens up some really interesting possibilities for delegating complex tasks to Claude.

### Files API

The Files API provides an alternative way to handle file uploads. Instead of encoding images or PDFs directly in your messages as base64 data, you can upload files ahead of time and reference them later.

![Our server sends Claude raw image data and the text "What do you see in this image?", and Claude replies "I see a tall tree".](images/ee042cc9aaaa.jpg)

Here's how it works:

- Upload your file (image, PDF, text, etc.) to Claude using a separate API call
- Receive a file metadata object containing a unique file ID
- Reference that file ID in future messages instead of including raw file data

![Our server sends the file ID in an image block plus "What do you see in this image?", and Claude replies "I see a tall tree".](images/96059a1704f4.jpg)

This approach is particularly useful when you want to reference the same file multiple times or when working with larger files that would be cumbersome to include in every request.

### Code Execution Tool

Code execution is a server-based tool that doesn't require you to provide an implementation. You simply include a predefined tool schema in your request, and Claude can optionally execute Python code in an isolated Docker container.

![Our server asks Claude for PI to the 50th decimal place; Claude returns code, the result "3.1415926535" and a text answer.](images/1d10a3e11cdf.jpg)

Key characteristics of the code execution environment:

- Runs in an isolated Docker container
- No network access (can't make external API calls)
- Claude can execute code multiple times during a single conversation
- Results are captured and interpreted by Claude for the final response

### Combining Files API and Code Execution

The real power comes from using these features together. Since the Docker containers have no network access, the Files API becomes the primary way to get data in and out of the execution environment.

![Workflow listed below: a user message with a container upload block and text, then Claude's reply of code, results and text.](images/f680a4ba00bc.jpg)

Here's a typical workflow:

1. Upload your data file (like a CSV) using the Files API
2. Include a container upload block in your message with the file ID
3. Ask Claude to analyze the data
4. Claude writes and executes code to process your file
5. Claude can generate outputs (like plots) that you can download

### Practical Example

Let's look at a real example using streaming service data. The CSV file contains user information including subscription tiers, viewing habits, and whether they've churned (canceled their subscription).

![streaming.csv file with columns such as UserID, SubscriptionTier and TotalViewingHoursLastMonth, and rows from USER_00001.](images/37896049b603.jpg)

First, upload the file using a helper function:

```python
file_metadata = upload('streaming.csv')
```

Then create a message that includes both the uploaded file and a request for analysis:

```python
messages = []
add_user_message(
    messages,
    [
        {
            "type": "text",
            "text": """Run a detailed analysis to determine major drivers of churn.
            Your final output should include at least one detailed plot summarizing your findings."""
        },
        {"type": "container_upload", "file_id": file_metadata.id},
    ],
)

chat(
    messages,
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}]
)
```

### Understanding the Response

When Claude uses code execution, the response contains multiple types of blocks:

- **Text blocks** - Claude's analysis and explanations
- **Server tool use blocks** - The actual code Claude decided to run
- **Code execution tool result blocks** - Output from running the code

![Printed response: a text block about churn drivers, a server tool use block whose code imports pandas, then a tool result.](images/532b74fcf524.jpg)

Claude might execute code multiple times during a single response, iteratively building up its analysis. Each execution cycle includes the code and its results.

### Downloading Generated Files

One of the most powerful features is Claude's ability to generate files (like plots or reports) and make them available for download. When Claude creates a visualization, it gets stored in the container and you can download it using the Files API.

Look for blocks with `type: "bash_code_execution_output"` in the response - these contain file IDs for generated content:

```python
download_file("file_id_from_response")
```

![Downloaded multi-panel churn analysis plot: 500 users, 38.6% churn rate, top churn driver customer service interactions.](images/8c86d9737bcc.jpg)

The result is a comprehensive analysis with professional visualizations that would have taken significant manual coding to produce.

### Beyond Data Analysis

While data analysis is a natural fit, the combination of Files API and code execution opens up many possibilities:

- Image processing and manipulation
- Document parsing and transformation
- Mathematical computations and modeling
- Report generation with custom formatting

The key is that you can delegate complex, computational tasks to Claude while maintaining control over the inputs and outputs through the Files API. This creates a powerful workflow where Claude becomes your coding assistant that can actually execute and iterate on solutions.

### Downloads

- Sample data (streaming.zip)Contains streaming.csv, the streaming service data this lesson analyzes.[Download](https://academy.claude.com/assets/v1/streaming-msdihdug.zip)
