# Computer use: Automate desktop software with no API

> Source: https://academy.claude.com/courses/tool-use-with-the-messages-api/computer-use · 9 min

Most companies have at least one app with no API at all. The tools from the earlier lessons can't reach it, because there's nothing for them to call.

Meridian, a fictional engineering consultancy, has one of these apps. It's an old drawing manager called PlotDesk, also fictional. Every Friday, one person spends the day clicking through the same screens to export PDF plot sets. PlotDesk has no API and no command line. It has only windows and buttons.

**Computer use lets Claude operate PlotDesk through those windows and buttons, just as a person would, by looking at screenshots and deciding what to click and which text to type.**

Meridian wants Claude to export today's PDF plot set for project MEG-2026-0142.

### See who carries out each action

Through the API, Claude never connects to the desktop. All Claude produces is a response with tool calls in it. Your program is the Python program that calls the Messages API. It carries out each action on the desktop and sends back the result.

Here's the loop. Claude asks for a screenshot. Your program takes one and sends it back as an image. Claude looks at it and sends the next action, such as a click at given coordinates or some text to type. Your program carries out the action, and the loop repeats until the task is done. **It's the tool loop you already have, except that some of the results are screenshots.**

Meridian's whole export took seven actions.

| Claude's action | What happened |
| --- | --- |
| `screenshot` | Claude finds the PlotDesk window |
| `left_click` | On the Project number field |
| `type` | MEG-2026-0142 |
| `left_click` | On Open |
| `screenshot` | PlotDesk shows the project: Pump Station Replacement, 22 sheets |
| `left_click` | On Export PDF |
| `screenshot` | The status bar reads "Exported MEG-2026-0142_plots.pdf" |

### Run the desktop in a dedicated container

Claude acts on whatever is on the screen. Text in a web page or an image can override your instructions or lead Claude into mistakes. **To limit how much harm one wrong action can do, give the desktop a dedicated container or virtual machine that holds only what the task needs.** Set it up this way:

- Each session gets a dedicated container.
- The container holds no credentials and no directories mounted from the host.
- The container can reach only the network hosts the task uses.

Your program and your API key stay outside the container.

### Write the actions, and let the SDK run the loop

The Python and TypeScript SDKs have a class called the computer toolset. You subclass it and write one method for each action the task needs. The class builds the toolset's `tools` entry for you and is in beta. In Python, it needs version 1.12.0 or later of the SDK.

Meridian implements three of the toolset's actions: `screenshot`, `left_click`, and `type`. Any action you don't implement is sent to the API as disabled.

Each method is one line that hands the work to `backend`. That's your own wrapper around whatever controls the desktop, such as a VNC client or `xdotool`. This [minimal VNC example in Python and TypeScript](https://github.com/anthropics/claude-quickstarts/tree/main/computer-toolset) is a good place to start, but it isn't meant for production.

Pass an instance of your class in `tools`, along with the prompt. **Tool Runner, an SDK helper, runs the loop for you until Claude replies without a tool call.**

As of November 2026, [this toolset](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool) is available on the Claude API, Amazon Bedrock, Claude Platform on AWS, Claude Models on Google Cloud (Google managed), and Microsoft Foundry. The models that support it vary by platform. Meridian's program below calls the Claude API, so on another platform, use that platform's SDK client and model ID. Some older models, such as Claude Opus 4.7, have only the earlier beta tool versions. Those take a different `tools` entry and a beta header, a request header that turns on a beta feature.

### Have a person approve clicks and typing

When you create the instance, pass a function called `confirm`. The SDK calls it before every action. If it returns `True`, the action runs. Anything else refuses the action, and Claude is told that a person turned it down.

`confirm` sees the action and its input, but not the screen. A person watching the desktop can see what sits at the point Claude wants to click. **So Meridian approves screenshots automatically and sends every click and every `type` action to its operator, the person watching the desktop.**

Here's Meridian's program. Three names in it come from Meridian's own code, not the SDK: `backend`, `ask_operator`, and `TASK`. `ask_operator` shows the operator the action and returns their answer, and `TASK` holds the prompt.

Exercise: given a sample program that subclasses the SDK's computer toolset, the learner picks the line matching each of five jobs. A wrong pick gets a hint, and the right line gets a short note on that part of the program.

Select the line of the program that does this job.

Job 1 of 5

You want a person to approve every click and every piece of typing before it happens.

```python
from anthropic import Anthropic
from anthropic.tools.computer import (
    BetaAbstractComputerToolset20260801,
    BetaScreenshotResult,
)

class PlotDeskToolset(BetaAbstractComputerToolset20260801):
    def __init__(self, backend, **options):
        super().__init__(**options)
        self.backend = backend

    def screenshot(self, context, input):
        return BetaScreenshotResult(data=self.backend.png_base64())

    def left_click(self, context, input):
        self.backend.click(input.coordinate)

    def type(self, context, input):
        self.backend.type(input.text)

def confirm(context):
    if context.member == "screenshot":
        return True
    return ask_operator(context.member, context.input.to_dict())

with PlotDeskToolset(backend, confirm=confirm) as toolset:
    runner = Anthropic().beta.messages.tool_runner(
        model="claude-opus-5-5", max_tokens=1024,
        tools=[toolset],
        messages=[{"role": "user", "content": TASK}],
    )
    final = runner.until_done()
print("".join(b.text for b in final.content if b.type == "text"))
```

Next job

Start over

*(interactive: all states captured from the page)*

#### Job 1 of 5 — any other line

Wrong line.

Before every action, the SDK runs confirm, which can ask the operator.

#### Job 1 of 5 — the right line: `def confirm(context):` (also accepted: `return ask_operator(context.member, context.input.to_dict())` and `with PlotDeskToolset(backend, confirm=confirm) as toolset:`)

Right line.

Send actions to the operator

confirm, passed in as confirm=confirm, gets a context object, and the function's last line sends the action to the operator with its input.

#### Job 2 of 5

You want Meridian's toolset to build on the SDK's computer toolset, so Meridian writes only the actions.

#### Job 2 of 5 — any other line

Wrong line.

A subclass names the class it builds on in its first line.

#### Job 2 of 5 — the right line: `class PlotDeskToolset(BetaAbstractComputerToolset20260801):`

Right line.

Subclass the toolset

PlotDeskToolset is a subclass of the SDK's computer toolset class. Its `__init__` stores backend and passes every other option, confirm included, to the SDK's class.

#### Job 3 of 5

You want the SDK to take care of the whole loop, sending requests and carrying out actions for as long as Claude asks.

#### Job 3 of 5 — any other line

Wrong line.

Tool Runner, an SDK helper, loops until Claude replies without a tool call.

#### Job 3 of 5 — the right line: `runner = Anthropic().beta.messages.tool_runner(` (also accepted: `final = runner.until_done()`)

Right line.

Run it

The with block closes the toolset once the run is over. until_done returns Claude's final response from tool_runner, and the program's last line prints its text.

#### Job 4 of 5

When Claude asks for an action at a point on the screen, you want it to happen in PlotDesk.

#### Job 4 of 5 — any other line

Wrong line.

Claude only asks for the click, and your program carries it out.

#### Job 4 of 5 — the right line: `def left_click(self, context, input):` (also accepted: `self.backend.click(input.coordinate)`)

Right line.

Write three actions

left_click and type hand their input to backend. Those two methods return nothing, so the SDK sends Claude a short confirmation for them, Clicked. or Typed. The screenshot method asks backend for the image as base64 text, which is how an image travels inside JSON, and wraps it in the SDK's BetaScreenshotResult. context carries the tool call itself, and Meridian's methods don't need it.

#### Job 5 of 5

You want screenshots to go ahead without waiting for a person.

#### Job 5 of 5 — any other line

Wrong line.

context.member holds the name of the action Claude asked for.

#### Job 5 of 5 — the right line: `if context.member == "screenshot":` (also accepted: `return True`)

Right line.

Let screenshots through

context.member holds the action's name. Screenshots are approved without asking anyone.

### Decide when computer use fits

Every screenshot stays in the conversation, so each step costs more than the one before. So when the software has an MCP server (a service that offers its functions to Claude as tools), an API, or a command line, use that instead. **Computer use is for software that has none of these, like PlotDesk.**

If the task stays inside web pages, the [browser use tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/browser-use-tool) is the closer fit. It reads and acts on the page itself and needs no full desktop.

### Key takeaways

- Claude asks for actions, and your program carries them out.
- The desktop runs in a dedicated container for each session.
- You implement only the actions the task needs.
- Meridian's `confirm` function sends every click and every `type` action to a person to approve.
- Use a direct interface when one exists, and computer use when none does.
