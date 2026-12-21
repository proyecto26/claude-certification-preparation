# MCP

> Source: https://academy.claude.com/courses/claude-platform-101/mcp · 6 min

### Video: MCP

<!-- visual at 00:00 skipped: title card "MCP" -->

We have tools, skills, connectors, so why does MCP exist? It looks like a second API on top of the API. Well, fair question.

<!-- diagram from video at 00:02 -->
```mermaid
flowchart LR
  T["Tools<br/>Connects to internal systems<br/>You own the code<br/>You own the maintenance"]
  S["Skills<br/>Teaches Claude a procedure<br/>Skills are instructions<br/>Skills aren't integrations"]
  M["MCP<br/>Connects Claude to 3rd party services<br/>Service provider managed"]
```

*(on screen at 00:02)* A brief preview of all three cards flashes, before the icon animation.

<!-- diagram from video at 00:05 -->
```mermaid
flowchart TD
  T1["(tool icon)"] ~~~ R["(robot icon)"]
  T2["(tool icon)"] ~~~ R
  T3["(tool icon)"] ~~~ R
```

#### The problem MCP solves

<!-- visual at 00:11 skipped: section card "The problem MCP solves" -->

Now let's say my agent needs to pull tasks from Asana, check a Google Calendar, or search Slack all in one go.

<!-- diagram from video at 00:14 -->
*(on screen at 00:14)* After the title card, tool icons appear and fade one by one above the robot icon.

With custom tools, I have to write three integrations here, but then I have to also maintain those integrations every time an API changes for every single server. which happens often. Congratulations, you're now maintaining a pile of third-party API wrappers.

<!-- diagram from video at 00:35 -->
*(on screen at 00:35)* Only the robot remains.

Well, MCP shifts that maintenance to the service provider.

<!-- diagram from video at 00:38 -->
```mermaid
flowchart TD
  L1["(Slack logo)"] ~~~ R["(robot icon)"]
  L2["(three-dots logo)"] ~~~ R
  L3["(calendar icon '31')"] ~~~ R
```

So Asana publishes an MCP server, Slack publishes one, Google publishes one, each server exposes its own tools with descriptions, schemas, and authentication through a standard protocol. You change nothing.

<!-- diagram from video at 00:41 -->
```mermaid
flowchart TD
  L1["(Slack logo)"] ~~~ T1["(tool icon)"]
  L2["(three-dots logo)"] ~~~ T2["(tool icon)"]
  L3["(calendar icon '31')"] ~~~ T3["(tool icon)"]
  T1 ~~~ R["(robot icon)"]
  T2 ~~~ R
  T3 ~~~ R
```

#### Tools vs. skills vs. MCP

<!-- visual at 00:51 skipped: section card "Tools vs. skills vs. MCP" -->

These three features do different jobs.

<!-- diagram from video at 00:53 -->
```mermaid
flowchart LR
  T["Tools<br/>Connects to internal systems<br/>You own the code<br/>You own the maintenance"]
  S["Skills<br/>Teaches Claude a procedure<br/>Skills are instructions<br/>Skills aren't integrations"]
  M["MCP<br/>Connects Claude to 3rd party services<br/>Service provider managed"]
```

*(on screen at 00:53)* All three cards fading in.

Tools connect Claude to your internal systems, your database, your project tracker, your preparedness, proprietary APIs.

<!-- diagram from video at 00:56 -->
*(on screen at 00:56)* Tools card highlighted, Skills and MCP dimmed.

You own the code, so you also own the maintenance. Skills teach Claude a procedure.

<!-- diagram from video at 01:05 -->
*(on screen at 01:05)* Skills card highlighted, Tools and MCP dimmed.

Your report template, your review checklist. Skills are instructions, not necessarily integrations. And MCP connects Claude to third-party services where the service provider maintains the integration.

<!-- diagram from video at 01:14 -->
*(on screen at 01:14)* MCP card highlighted, Tools and Skills dimmed.

You don't write the Asana wrapper, Asana did.

<!-- diagram from video at 01:21 -->
*(on screen at 01:21)* All three cards shown at full color.

And so the short version of all this is that tools is for your stuff, skills for your processes, and MCP for everyone else's stuff.

<!-- diagram from video at 01:23, 01:26 -->
*(on screen at 01:23)* Tools card highlighted again; ≈01:26 — MCP card highlighted again.

<!-- visual at 01:31 skipped: section card "Using MCP in the API" -->

The cleanest way to feel MCP is to point Claude at any MCP server and let it discover what's there. For my example, I'm going to use the linear MCP server.

<!-- diagram from video at 01:36 -->
*(on screen at 01:36–02:21)* `src/lesson-09-mcp.ts`:

```ts
const MCP_SERVER_URL = process.env.MCP_SERVER_URL;
const MCP_AUTH_TOKEN = process.env.MCP_AUTH_TOKEN;

const client = new Anthropic();

const message = await client.beta.messages.create({
  model: "claude-sonnet-4-6",
  max_tokens: 2048,
  betas: ["mcp-client-2025-11-20"],
  mcp_servers: [
    {
      type: "url",
      url: MCP_SERVER_URL,
      name: "external",
      ...(MCP_AUTH_TOKEN ? { authorization_token: MCP_AUTH_TOKEN } : {}),
    },
  ],
  tools: [{ type: "mcp_toolset", mcp_server_name: "external" }],
  messages: [
    {
      role: "user",
      content: "List the tools you can see on the connected MCP server, then use one of them to fetch something useful.",
    },
  ],
});

for (const block of message.content) {
  if (block.type === "text") console.log(block.text);
}
```

I've put all that in my .emv file. I've put all that in my .emv file. And it's going to connect and see the tools that is available. As you can see, the MCP servers key declares the connection. We have a type, we have a URL, a name to refer it to by, and then optionally, an auth token. And tools with the type MCP toolset configures which tools Claude can use from that server. The default is all of them. But if you are trying to scope it down, definitely put it here. Now notice that we never wrote a single tool schema. Claude introspects the server, gets the list of tools and their schemas back, and picks the right one for the prompt. And as of this video, this is currently in beta. Note the beta header. So let's run it. If your MCP URL points at, say, linear's MCP endpoint, Claude lists linear tools and then calls one. Same for basically any compliant server.

<!-- diagram from video at 02:36 -->
*(on screen at 02:36–02:56: terminal, window title "npx tsx src/lesson-09-mcp.ts"; a numbered table of the server's tools has scrolled so that rows 9–30 are visible, then Claude's next message streams in; wrapped as on screen)*

```text
| 9 | `external_list_documents` | List documents in the Linear workspace |
| 10 | `external_save_document` | Create or update a Linear document |
| 11 | `external_extract_images` | Extract and fetch images from markdown content |
| 12 | `external_get_issue` | Retrieve detailed information about an issue |
| 13 | `external_list_issues` | List issues in the Linear workspace |
| 14 | `external_save_issue` | Create or update a Linear issue |
| 15 | `external_list_issue_statuses` | List available issue statuses in a Linear team |
| 16 | `external_get_issue_status` | Retrieve detailed information about an issue status |
| 17 | `external_list_issue_labels` | List available issue labels in a workspace or team |
| 18 | `external_create_issue_label` | Create a new Linear issue label |
| 19 | `external_list_projects` | List projects in the Linear workspace |
| 20 | `external_get_project` | Retrieve details of a specific project |
| 21 | `external_save_project` | Create or update a Linear project |
| 22 | `external_list_project_labels` | List available project labels in the workspace |
| 23 | `external_list_milestones` | List all milestones in a Linear project |
| 24 | `external_get_milestone` | Retrieve details of a specific milestone |
| 25 | `external_save_milestone` | Create or update a milestone in a Linear project |
| 26 | `external_list_teams` | List teams in the Linear workspace |
| 27 | `external_get_team` | Retrieve details of a specific Linear team |
| 28 | `external_list_users` | Retrieve users in the Linear workspace |
| 29 | `external_get_user` | Retrieve details of a specific Linear user |
| 30 | `external_search_documentation` | Search Linear's documentation |

---

These are all **Linear** project management tools! Now let me fetch something useful — I'll
 simultaneously grab the **teams**, **recent issues**, and the **current user** to give a g
reat snapshot of the workspace:
```

We didn't define a single tool. We didn't write a linear client. Linear is maintaining that.

#### Filtering which tools Claude can use

MCP servers often expose many, many tools, and you don't always want Claude using all of them. That might be, you don't want it to do some write permissions, or you just don't want to store all of that in context. So let's disable everything by default and then enable specific tools that we want.

<!-- diagram from video at 02:58 -->
*(on screen at 02:58)*

```js
tools: [{
  type: "mcp_toolset",
  mcp_server_name: "slack",
  default_config: { enabled: false },
  configs: {
    search_messages: { enabled: true },
    list_channels: { enabled: true },
  },
}],
```

<!-- diagram from video at 03:00 -->
*(on screen at 03:00)* Only the `default_config: { enabled: false },` line is highlighted, the rest dimmed.

Now Claude can search Slack and list channels, but can't post or delete.

<!-- diagram from video at 03:02 -->
*(on screen at 03:02)* The `default_config`, `search_messages` and `list_channels` lines are highlighted, the rest dimmed.

Useful when you trust a service to read things, but don't want Claude writing on your behalf by accident.

<!-- diagram from video at 03:06, 03:11 -->
*(on screen at 03:06)* All lines shown normally again:

```js
tools: [{
  type: "mcp_toolset",
  mcp_server_name: "slack",
  default_config: { enabled: false },
  configs: {
    search_messages: { enabled: true },
    list_channels: { enabled: true },
  },
}],
```

#### Recap

MCP exists so you don't have to maintain integrations someone else has already built.

<!-- diagram from video at 03:12 -->
```mermaid
flowchart TD
  L1["(Slack logo)"] ~~~ T1["(tool icon)"]
  L2["(three-dots logo)"] ~~~ T2["(tool icon)"]
  L3["(calendar icon '31')"] ~~~ T3["(tool icon)"]
  T1 ~~~ R["(robot icon)"]
  T2 ~~~ R
  T3 ~~~ R
```

Tools for your data.

<!-- diagram from video at 03:17 -->
```mermaid
flowchart LR
  T["Tools<br/>Connects to internal systems<br/>You own the code<br/>You own the maintenance"]
  S["Skills<br/>Teaches Claude a procedure<br/>Skills are instructions<br/>Skills aren't integrations"]
  M["MCP<br/>Connects Claude to 3rd party services<br/>Service provider managed"]
```

*(on screen at 03:17)* Tools card highlighted.

Skills for your process.

<!-- diagram from video at 03:18 -->
*(on screen at 03:18)* Skills card highlighted.

MCP for third-party services.

<!-- diagram from video at 03:20 -->
*(on screen at 03:20)* MCP card highlighted.

Go to modelcontactprotocol.io for the list of available servers and to learn more about this protocol.

<!-- diagram from video at 03:22 -->
*(on screen at 03:22)* MCP card still highlighted, Tools and Skills dimmed.

<!-- visual at 03:31 skipped: end card "claude.com/courses" -->

### Lesson notes

### The maintenance problem

Say your agent needs to pull tasks from Asana, check a Google Calendar, and search Slack — all in one go. With custom tools, you have to write three integrations. That part is doable. The painful part comes after: you also have to **maintain** those integrations every time one of those services changes its API, which happens often. Congratulations, you're now maintaining a pile of third-party API wrappers.

MCP shifts that maintenance to the service provider. Asana publishes an MCP server. Slack publishes one. Google publishes one. Each server exposes its own tools — with descriptions, schemas, and authentication — through a standard protocol. When their API changes, they update their server. You change nothing.

### Tools vs. skills vs. MCP

These three features do different jobs:

- **Tools** connect Claude to your internal systems — your database, your project tracker, your proprietary APIs. You own the code, so you also own the maintenance.
- **Skills** teach Claude a procedure — your report template, your review checklist. Skills are instructions, not necessarily integrations.
- **MCP** connects Claude to third-party services, where the service provider maintains the integration. You don't write the Asana wrapper — Asana did.

The short version: **tools are for your stuff, skills are for your processes, and MCP is for everyone else's stuff.**

![Comparison cards for Tools, Skills, and MCP, with the MCP card highlighted: connects Claude to third-party services, maintained by the service provider](images/821da22122ca.png)

### Connecting to an MCP server

The cleanest way to get a feel for MCP is to point Claude at any MCP server and let it discover what's there. For this example, we'll use the Linear MCP server. It needs an auth token, and Linear [accepts an API key](https://linear.app/docs/mcp) as that token.

Create a personal API key in your Linear account settings. Give it only the Read permission, so Claude can't change your workspace. Add the key to your `.env.local` file on a new line: `LINEAR_MCP_TOKEN=` followed by its value.

Two pieces work together in the request. The `mcp_servers` key declares the connection — a type, a URL, a name to refer to it by, and optionally an auth token. Then a tool with the type `mcp_toolset` configures which tools Claude can use from that server. The default is all of them, but if you want to scope it down, this is where you do it.

```python
import os
import anthropic
from dotenv import load_dotenv

load_dotenv(".env.local")  # loads ANTHROPIC_API_KEY and LINEAR_MCP_TOKEN
client = anthropic.Anthropic()

response = client.beta.messages.create(
    model="claude-opus-5",
    max_tokens=1024,
    messages=[
        {"role": "user", "content": "What tools do you have available?"}
    ],
    mcp_servers=[
        {
            "type": "url",
            "url": "https://mcp.linear.app/mcp",
            "name": "linear",
            "authorization_token": os.environ["LINEAR_MCP_TOKEN"],
        }
    ],
    tools=[
        {
            "type": "mcp_toolset",
            "mcp_server_name": "linear",
        }
    ],
    betas=["mcp-client-2025-11-20"],
)

print(response)
```

Notice that we never wrote a single tool schema. Claude **introspects** the server, gets the list of tools and their schemas back, and picks the right one for the prompt. As of this lesson, the MCP connector is in beta — note the beta header in the request.

Run it, and if your MCP URL points at Linear's MCP endpoint, Claude lists Linear's tools and then calls one. The same works for basically any compliant server. We didn't define a single tool. We didn't write a Linear client. Linear is maintaining that.

![Terminal output listing the Linear MCP server's discovered tools, followed by Claude noting they are Linear project management tools and choosing which to call](images/68fe5bf6c401.png)

### Filtering which tools Claude can use

MCP servers often expose many, many tools — and you don't always want Claude using all of them. Maybe you don't want it to have write permissions, or you just don't want all those tool definitions taking up context.

The fix: disable everything by default, then enable only the specific tools you want. Here's that pattern for the Linear server. It replaces the `tools=[...],` lines in the script above, comma included:

```python
tools=[
    {
        "type": "mcp_toolset",
        "mcp_server_name": "linear",
        "default_config": {
            "enabled": False,
        },
        "configs": {
            "list_issues": {"enabled": True},
            "get_issue": {"enabled": True},
        },
    }
],
```

Now Claude can list and read issues, but it can't create or change them. This is useful when you trust a service for reads but don't want Claude writing on your behalf by accident.

Claude may show a tool with your server name in front, such as `linear_list_issues`. Leave that prefix out of `configs`. The API [ignores unknown names](https://platform.claude.com/docs/en/agents-and-tools/mcp-connector#validation-rules) without an error, so a prefixed name leaves the tool off.

### Recap

- **MCP exists so you don't have to maintain integrations** someone else has already built. The service provider publishes an MCP server and keeps it up to date — you change nothing when their API changes.
- Pick the right feature for the job: **tools for your data, skills for your process, MCP for third-party services** .
- Declare the connection in `mcp_servers` (type, URL, name, optional auth token) and grant access with an `mcp_toolset` entry in `tools`. Claude introspects the server and discovers the tools on its own — no schemas to write.
- Scope down access by setting `default_config: {"enabled": False}` and enabling specific tools in `configs` — handy for keeping a server read-only.
- The MCP connector is currently in beta, so include the beta header on your requests.
- Visit **modelcontextprotocol.io** for the list of available servers and to learn more about the protocol.
