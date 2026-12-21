# What is the Claude Platform?

> Source: https://academy.claude.com/courses/claude-platform-101/what-is-the-claude-platform · 6 min

### Video: What is the Claude Platform?

<!-- visual at 00:00 skipped: title card "What is the Claude Platform?" -->

<!-- visual at 00:02 skipped: live product UI whose full text is already reproduced (editor `route.ts` showing only `const client = new Anthropic();`, reproduced in the 01:31 code below) -->

The Claude Platform is Anthropic's infrastructure for building with Claude programmatically.

<!-- diagram from video at 00:07 -->
*(on screen at 00:07: the support demo app, zoomed in on the empty Reply box; the placeholder text and the "Send reply" button are cut off by the frame)*

```text
[ Draft reply with Claude ]
```

<!-- diagram from video at 00:11 -->
*(on screen at 00:11–00:15: code slide morphing between three versions of the same minimal request)*

```bash
curl https://api.anthropic.com/v1/messages \
  -H "content-type: application/json" \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -d '{
    "model": "claude-opus-4-7",
    "max_tokens": 1024,
    "messages": [{
      "role": "user",
      "content": "Hello, Claude"
    }]
  }'
```

```python
import anthropic

client = anthropic.Anthropic()

message = client.messages.create(
  model="claude-opus-4-7"
  max_tokens=1024,
  messages=[{
    "role": "user",
    "content": "Hello, Claude"
  }]
)
print(message.content[0].text)
```

```ts
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const msg = await client.messages.create({
  model: "claude-opus-4-7",
  max_tokens: 1024,
  messages: [{
    role: "user",
    content: "Hello, Claude"
  }],
});
console.log(msg.content[0].text);
```

It's a REST API, SDKs for different programming languages, command line interfaces, and a console where you manage keys, monitor usage, deploy managed agents, and test prompts.

<!-- diagram from video at 00:16 -->
*(on screen at 00:16: Claude Console API keys list (columns Created by, Created at, Last used at) with the "Create API key" dialog on top; the listed keys, the account name and e-mail are left out)*

```text
Create API key
Create in Workspace:
Default
Name your key:
form-production-dev
[ Add ]  [ Cancel ]
```

<!-- diagram from video at 00:18 -->
*(on screen at 00:18: Claude Console usage dashboard, zoomed in, with the "Group by" menu open over the second tile; the stacked bar chart "Token usage" has a y-axis from 0 to 2,500,000 and an x-axis from Apr 01 to Apr 16; its subtitle is cut off behind the menu)*

```text
API key  All    Model  All    Group by: Model                          [ Export ]

Group by:
(•) Model
( ) Token Type
( ) Context Window
( ) Service Tier
( ) API Key
( ) Inference Geo

Total tokens in                          Total web searches
2,645,059                                13

Token usage
Includes usage from both API and Co
legend: claude-sonnet-4-6   claude-haiku-4-5-20251001   claude-sonnet-4-20250514

Rate-limited requests                                          [ View rate limits ]
The number of requests that were blocked due to rate limits
```

<!-- diagram from video at 00:20 -->
*(on screen at 00:20: Claude Console Workbench, zoomed in while a response streams; the prompt on the left is cut off at the frame edge and is not reproduced; the last response line is still being written)*

```text
[ Prompt ]  Evaluate                              [ Get Code ]  [ Stop generating ]
Improve prompt

Response                                                          [ Preview ]  API
Subject: Assistance with Your Request

Dear Customer,

Thank you for reaching out to our customer support team. I'd be glad to help you with your inquiry.

However, I noticed that your email did not include a specific question or request — it appears the message body may have been left blank. To ensure I provide you with the most accurate and helpful response, could you please reply to this email with more details about what you need assistance with?

In the meantime, if you are reaching out regarding a password reset, here are the steps you can follow to reset it securely on your own:

1. Go to our login page.
2. Click the "Forgot Password" link located below the sign-in fields.
3. Enter the email address associated with your account.
4. Check your inbox for a password reset email and click the link provided.
5. Follow the on-screen instructions to create a new password.

Please note that for security purposes, the password reset link will expire after 24 hours. If the link expires before you use it, simply repeat the process to gene
```

It's where developers send structured requests, get structured responses, and control every detail, which model, how many tokens, what tools Claude can use, and what system instructions it follows.

<!-- diagram from video at 00:28 -->
*(on screen at 00:28)* structured-output example, a Pydantic model next to the matching JSON:

```python
class Invoice(BaseModel):
    invoice_number: str
    date: str
    total_amount: float
    line_items: list[dict]
    customer_name: str
```

```json
{
  "invoice_number": "12345",
  "date": "2024-01-15",
  "total_amount": 500.0,
  "line_items": [],
  "customer_name": "Marcus Holloway"
}
```

<!-- visual at 00:29 skipped: live product UI whose full text is already reproduced (editor `route.ts` scrolling through the `client.messages.create({` call, reproduced in full in the 01:31 code below) -->

#### Three layers

<!-- visual at 00:36 skipped: section card "Three layers" -->

Picture the Claude Platform as three layers.

First, we have primitives, which is the API building blocks that is tuned to Claude, the messages API, the tool use, files, web search, code execution, MCP, servers, skills, the pieces you actually call.

<!-- diagram from video at 00:43 -->
*(on screen at 00:43: "Primitives" highlighted, the other cards faded)*

```mermaid
flowchart LR
  subgraph CP["Claude Platform"]
    direction LR
    P["Primitives<br/>Messages API<br/>Tool use<br/>Files<br/>Web Search<br/>Code Execution<br/>MCP"]
    I["Infrastructure<br/>Managed Agents<br/>Retries<br/>Queues<br/>Observability<br/>Prompt Caching<br/>Memory"]
    C["Controls<br/>Dashboards<br/>Evaluations<br/>Workspaces<br/>Usage & spend limits<br/>Request logs"]
  end
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class I,C faded
```

Then you have the infrastructure, what you need to build and scale agentic systems past just a prototype, manage agents, retries, queues, observability, the plumbing that keeps things running when one Claude call becomes a thousand.

<!-- diagram from video at 00:58 -->
*(on screen at 00:58: "Infrastructure" highlighted, the other cards faded)*

```mermaid
flowchart LR
  subgraph CP["Claude Platform"]
    direction LR
    P["Primitives<br/>Messages API<br/>Tool use<br/>Files<br/>Web Search<br/>Code Execution<br/>MCP"]
    I["Infrastructure<br/>Managed Agents<br/>Retries<br/>Queues<br/>Observability<br/>Prompt Caching<br/>Memory"]
    C["Controls<br/>Dashboards<br/>Evaluations<br/>Workspaces<br/>Usage & spend limits<br/>Request logs"]
  end
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class P,C faded
```

And then you have controls for running those systems in production, like dashboards, evals, the dials your team uses once it's live.

<!-- diagram from video at 01:05 -->
*(on screen at 01:05: "Controls" highlighted, the other cards faded)*

```mermaid
flowchart LR
  subgraph CP["Claude Platform"]
    direction LR
    P["Primitives<br/>Messages API<br/>Tool use<br/>Files<br/>Web Search<br/>Code Execution<br/>MCP"]
    I["Infrastructure<br/>Managed Agents<br/>Retries<br/>Queues<br/>Observability<br/>Prompt Caching<br/>Memory"]
    C["Controls<br/>Dashboards<br/>Evaluations<br/>Workspaces<br/>Usage & spend limits<br/>Request logs"]
  end
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class P,I faded
```

<!-- diagram from video at 01:11 -->
*(on screen at 01:11: all three cards at full colour)*

```mermaid
flowchart LR
  subgraph CP["Claude Platform"]
    direction LR
    P["Primitives<br/>Messages API<br/>Tool use<br/>Files<br/>Web Search<br/>Code Execution<br/>MCP"]
    I["Infrastructure<br/>Managed Agents<br/>Retries<br/>Queues<br/>Observability<br/>Prompt Caching<br/>Memory"]
    C["Controls<br/>Dashboards<br/>Evaluations<br/>Workspaces<br/>Usage & spend limits<br/>Request logs"]
  end
```

The shorthand is build with primitives, scale on infrastructure, and then run with control.

<!-- diagram from video at 01:13 -->
*(on screen at 01:13: "Primitives" highlighted again, the other cards faded)*

```mermaid
flowchart LR
  %% shown again at 01:13
  subgraph CP["Claude Platform"]
    direction LR
    P["Primitives<br/>Messages API<br/>Tool use<br/>Files<br/>Web Search<br/>Code Execution<br/>MCP"]
    I["Infrastructure<br/>Managed Agents<br/>Retries<br/>Queues<br/>Observability<br/>Prompt Caching<br/>Memory"]
    C["Controls<br/>Dashboards<br/>Evaluations<br/>Workspaces<br/>Usage & spend limits<br/>Request logs"]
  end
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class I,C faded
```

<!-- diagram from video at 01:14 -->
*(on screen at 01:14: "Infrastructure" highlighted again, the other cards faded)*

```mermaid
flowchart LR
  %% shown again at 01:14
  subgraph CP["Claude Platform"]
    direction LR
    P["Primitives<br/>Messages API<br/>Tool use<br/>Files<br/>Web Search<br/>Code Execution<br/>MCP"]
    I["Infrastructure<br/>Managed Agents<br/>Retries<br/>Queues<br/>Observability<br/>Prompt Caching<br/>Memory"]
    C["Controls<br/>Dashboards<br/>Evaluations<br/>Workspaces<br/>Usage & spend limits<br/>Request logs"]
  end
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class P,C faded
```

<!-- diagram from video at 01:15 -->
*(on screen at 01:15: "Controls" highlighted again, the other cards faded)*

```mermaid
flowchart LR
  %% shown again at 01:15
  subgraph CP["Claude Platform"]
    direction LR
    P["Primitives<br/>Messages API<br/>Tool use<br/>Files<br/>Web Search<br/>Code Execution<br/>MCP"]
    I["Infrastructure<br/>Managed Agents<br/>Retries<br/>Queues<br/>Observability<br/>Prompt Caching<br/>Memory"]
    C["Controls<br/>Dashboards<br/>Evaluations<br/>Workspaces<br/>Usage & spend limits<br/>Request logs"]
  end
  classDef faded fill:#f2f2f2,stroke:#dddddd,color:#bbbbbb
  class P,I faded
```

<!-- visual at 01:16 skipped: section card "An example" -->

So, I manage a basic help desk app. I've been tasked with having to draft a reply based on the contents of a ticket, our tone, and guidelines. So, let's wire up this button. Now, this is a perfect use case for the messages API.

<!-- diagram from video at 01:28 -->
*(on screen at 01:28: the support demo app, zoomed in on the empty Reply box; the left edge is cut off by the frame, so the placeholder and the hint start mid-word)*

```text
                                   [ Draft reply with Claude ]
aft will appear here...

w and edit before sending                        [ Send reply ]
```

I define a client, I've retrieved the ticket that this chat refers to, and do a messages.create call.

<!-- diagram from video at 01:31 -->
*(on screen at 01:31–02:16: `route.ts` (app › api › draft-reply))*

```ts
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

export async function POST(req: Request) {

  const { ticketId } = await req.json();

  const ticket = tickets.find((t) => t.id === ticketId);

  if (!ticket) {
    return Response.json({ error: "Ticket not found" }, { status: 404 });
  }

  const response = await client.messages.create({
    model: "claude-haiku-4-5",
    max_tokens: 1024,
    system: `
      You are a customer support agent.
      Use the following knowledge base to answer questions:
      ${knowledgeBase}
      Tone guidelines: ${tone}
    `,
    messages: [
      {
        role: "user",
        content: `
          Draft a reply to this support ticket:
          Customer: ${ticket.customer}
          Subject: ${ticket.subject}
          Message: ${ticket.message}
        `,
      },
    ],
  });

  const draft =
    response.content[0].type === "text" ? response.content[0].text : "";

  return Response.json({ draft });

}
```

First, we define the model we want to use. I'm using Haiku since this is a simple drafting task.

<!-- diagram from video at 01:43 -->
*(on screen at 01:43: lines 19–20 `model: "claude-haiku-4-5",` / `max_tokens: 1024,` highlighted, the rest dimmed)*

Max tokens caps how long Claude's response can be.

The system prompt is where we define the role that Claude has.

<!-- diagram from video at 01:52 -->
*(on screen at 01:52: the `system` prompt (lines 21–26) highlighted, the rest dimmed)*

I have already put the relevant tone and information here. Then, the messages key takes an array of objects. For this use case, the user role lets Claude know that this is a user input.

<!-- diagram from video at 01:58 -->
*(on screen at 01:58: the `messages` array (lines 27–37) highlighted, the rest dimmed)*

Here, we put the ticket content in there. And then, we retrieve the response and return it to the button to render.

<!-- diagram from video at 02:13 -->
*(on screen at 02:13: the call folded (`const response = await client.messages.create({…` / `});`) with the `draft` and `return` lines)*

<!-- diagram from video at 02:16 -->
*(on screen at 02:16–02:22: the demo app after "Draft reply with Claude" is clicked: under the customer's message the Reply box fills with the draft; the box scrolls, so the draft's first and last lines are cut off)*

```text
I was charged twice for order #8842 on April 2. Can you refund the duplicate?

Reply                                              [ Draft reply with Claude ]
I've located your transaction in our system and can process a full refund for the duplicate charge. You'll receive an email confirmation once the refund is submitted, and it will be processed within 3–5 business days.

The refund is being issued now. Is there anything else I can assist you with regarding this

(i) Review and edit before sending                 [ Discard ]  [ Send reply ]
```

Awesome. You're not building a chatbot from scratch.

You're adding Claude into a product that already exists.

<!-- diagram from video at 02:25 -->
*(on screen at 02:25: "Development Board" demo, zoomed in; the "..." in the cards is on screen; the session ID under the running ticket is left out; the REVIEW column is cut off)*

```text
Development Board
Managed Agents — Drag tickets to "In Progress" to start an agent

BACKLOG  2
TICKET-2   MEDIUM
SaaS pricing audit and weekly report
Track pricing and plan changes across the SaaS tools our company uses. Search th...
Research

TICKET-3   HIGH
Incident response: API latency spike
ALERT: P1 — API response times spiked to 4200ms (threshold: 500ms) at 2026-04-...
Incident

IN PROGRESS  1
TICKET-1   0:00
Optimize website performance
• Starting agent session...

REVIEW
```

And the API is how you wire it in.

<!-- diagram from video at 02:26 -->
*(on screen at 02:26: browser tab "Workbench | Claude Platform", Claude Console Workbench (sidebar: Default; Build: Workbench, Files, Skills, Batches; Managed Agents (New); Analytics; Claude Code; Manage); the workbench URL is left out; the prompt title is spelled "Cusomter" on screen; the variable chips are truncated on screen and the test-case panel on the right is cut off)*

```text
Cusomter Support Draft
Last saved Apr 17, 3:37 PM • Save changes
claude-opus-4-7   { } 2   Examples

System Prompt
You are a customer support agent.

Use the following knowledge base to answer questions:
{{knowledgeBase  ## Password Reset Policy Aft }}

Tone guidelines: {{tone  Write in a warm, professional }}

User
[ Generate Prompt ]  or enter instructions or prompt for Claude...

Pre-fill response   Add message pair
```

The Claude platform is your API-level access to Claude's models, tools, and infrastructure.

<!-- diagram from video at 02:32 -->
```mermaid
flowchart LR
  M["Model<br/>Opus<br/>Sonnet<br/>Haiku"]
  T["Tools<br/>Web search<br/>Code execution<br/>Custom functions<br/>MCP servers<br/>Skills"]
  I["Infrastructure<br/>Authentication<br/>Rate limits<br/>Logging<br/>Batch processing<br/>Prompt caching<br/>Console<br/>Claude Managed Agents"]
```

It's how you go from ask Claude a question to Claude is part of my product.

<!-- diagram from video at 02:33 -->
*(on screen at 02:33: Claude.ai home, the prompt being typed)*

```text
Back at it, Lewis

Write a reply to a customer suppor
+                                             Opus 4.7  Adaptive  [ ↑ ]
```

<!-- diagram from video at 02:36 -->
*(on screen at 02:36: the demo app's ticket T-1002 after the reply is sent; the ticket list on the left is cut off)*

```text
T-1002   Replied
Refund for duplicate charge

JD  You
    Just now
I completely understand your frustration with the duplicate charge on order #8842. I'm happy to help resolve this right away.

I've located your transaction in our system and can process a full refund for the duplicate charge. You'll receive an email confirmation once the refund is submitted, and it will be processed within 3–5 business days.

The refund is being issued now. Is there anything else I can assist you with regarding this order?

Reply                                              [ Draft reply with Claude ]
```

```text
T-1002   Replied
Refund for duplicate charge

JD  You
    Just now

I completely understand your frustration with the duplicate charge on order #8842. I'm happy to help resolve this right away.

I've located your transaction in our system and can process a full refund for the duplicate charge. You'll receive an email confirmation once the refund is submitted, and it will be processed within 3–5 business days.

The refund is being issued now. Is there anything else I can assist you with regarding this order?

Reply                                    Draft reply with Claude
```

And when your product needs agents, the platform doesn't just give you the model.

<!-- diagram from video at 02:38 -->
*(on screen at 02:38–02:41: the "Development Board" again, zoomed in on the columns: first TICKET-1 sits in IN PROGRESS with "Starting agent session...", then TICKET-2 is picked up and dragged towards IN PROGRESS; the session ID under TICKET-1 is left out)*

```text
BACKLOG  2
TICKET-2   MEDIUM
SaaS pricing audit and weekly report
Track pricing and plan changes across the SaaS tools our company uses. Search th...
Research

TICKET-3   HIGH
Incident response: API latency spike
ALERT: P1 — API response times spiked to 4200ms (threshold: 500ms) at 2026-04-...
Incident

IN PROGRESS  1
TICKET-1   0:00
Optimize website performance
• Starting agent session...

REVIEW
No tasks
```

With managed agents, it runs them for you.

<!-- diagram from video at 02:42 -->
```mermaid
flowchart TD
  T["Tools<br/>+ Resources / MCP"]
  S["Session"]
  H["Harness"]
  X["Sandbox"]
  O["Orchestration"]
  H --> T
  T -.-> H
  H --> X
  X -.-> H
  H --> O
  O -.-> H
  H --> S
  S -.-> H
```

<!-- visual at 02:44, 02:47 skipped: end card "claude.com/courses" -->

### Lesson notes

Concretely, the platform is made up of a few pieces:

- A **REST API** you can call from any language
- **SDKs** for different programming languages
- **Command line interfaces**
- A **console** where you manage API keys, monitor usage, deploy managed agents, and test prompts

### The three layers of the platform

A useful way to picture the platform is as three layers stacked on top of each other.

1. **Primitives** — the API building blocks tuned to Claude. This is the Messages API, tool use, files, web search, code execution, MCP servers, and skills. These are the pieces you actually call from your code.
2. **Infrastructure** — what you need to build and scale agentic systems past a prototype. Managed agents, retries, queues, observability — the plumbing that keeps things running when one Claude call becomes a thousand.
3. **Controls** — the tools for running those systems in production, like dashboards and spend limits. These are the dials your team uses once it's live.

![Diagram of the Claude Platform's three layers: Primitives (Messages API, tool use, files, web search, code execution, MCP), Infrastructure (managed agents, retries, queues, observability, prompt caching, memory), and Controls (dashboards, evaluations, workspaces, usage and spend limits, request logs)](images/c0b387c11cfe.png)

*The diagram lists evaluations. Those were part of the legacy Workbench, which closed on August 17, 2026.*

The shorthand: **build with primitives, scale on infrastructure, run with control.**

You can see this structure reflected in the Claude Console itself, where the infrastructure and control layers live. For example, the [Sessions page](https://platform.claude.com/sessions) lists your managed agents' sessions, and the [Usage page](https://platform.claude.com/spending/api-usage) shows your API usage.

### A real example: drafting help desk replies

Say you manage a basic help desk app, and you've been asked to add a feature: draft a reply based on the contents of a ticket, following your team's tone and guidelines. You want to wire this up to a button in the UI.

![A help desk app showing an open support ticket about a duplicate charge, with a Draft reply with Claude button above an empty reply box](images/95d639f35188.png)

This is a perfect use case for the **Messages API** . The flow looks like this:

1. Define a client
2. Retrieve the ticket the chat refers to
3. Call `messages.create`
4. Return the response to the button to render

```python
import anthropic

client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-haiku-4-5",   # Haiku: a good fit for a simple drafting task
    max_tokens=1024,
    system=TONE_AND_GUIDELINES,
    messages=[
        {"role": "user", "content": ticket_content}
    ],
)

draft = "".join(block.text for block in response.content if block.type == "text")
```

Each parameter does a specific job:

- **model** — which model handles the request. Here that's **Haiku** , since drafting a reply is a simple task.
- **max_tokens** — caps how long Claude's response can be.
- **system** — the system prompt, where you define the role Claude plays. The relevant tone and guidelines go here.
- **messages** — an array of objects. The `user` role tells Claude this is user input; the ticket content goes there.

Then you retrieve the response and return it to the button to render. Done.

![The help desk app's reply box populated with a Claude-drafted refund response, with Discard and Send reply buttons and a note to review and edit before sending](images/0d0ae20981f7.png)

### From "ask Claude a question" to "Claude is part of my product"

Notice what happened in that example: you're not building a chatbot from scratch. You're adding Claude into a product that already exists, and the API is how you wire it in.

That's the core idea. The Claude Platform is your API-level access to Claude's models, tools, and infrastructure. It's how you go from *ask Claude a question* to *Claude is part of my product* .

And when your product needs agents, the platform doesn't just hand you the model. With **managed agents** , it runs them for you.

### Recap

- The Claude Platform is Anthropic's infrastructure for building with Claude programmatically: a REST API, SDKs, CLIs, and a console for keys, usage, managed agents, and prompt testing.
- Think of it as three layers: **primitives** (Messages API, tool use, files, web search, code execution, MCP servers, skills), **infrastructure** (managed agents, retries, queues, observability), and **controls** (dashboards, spend limits).
- The shorthand: build with primitives, scale on infrastructure, run with control.
- A single `messages.create` call gives you full control over the model, response length, system prompt, and user input — enough to wire Claude into an existing feature like drafting help desk replies.
- The platform takes you from asking Claude questions to making Claude part of your product — and with managed agents, it can run your agents for you.
