# Creating tools that Claude picks

> Source: https://academy.claude.com/courses/tool-use-with-the-messages-api/creating-tools-that-claude-picks · 9 min

### Video: Creating tools that Claude picks

<!-- visual at 00:00 skipped: title card "Creating tools that Claude picks" -->

The most common reason "Claude misused my tool" is the description.

<!-- diagram from video at 00:04 (the assistant calls the wrong tool) -->
```mermaid
flowchart LR
  subgraph M["Meridian assistant"]
    Q["How many hours are logged on<br/>MEG-2026-0142?"]
    C["(spinner) get_invoice_totals"]
  end
  M --> T1["get_invoice_totals (x icon)<br/>Gets project data."]
  T2["get_project_hours<br/>Gets project data."]:::dim
  T1 ~~~ T2
  classDef dim opacity:0.4
```

<!-- diagram from video at 00:08 (zoomed in; the description of get_invoice_totals is highlighted) -->
```mermaid
flowchart LR
  P["(chat card)"] --> T1["get_invoice_totals (x icon)<br/>[Gets project data.]"]
  T2["get_project_hours<br/>Gets project data."]:::dim
  T1 ~~~ T2
  classDef dim opacity:0.4
```

<!-- visual at 00:15 skipped: title card "Descriptions do the selecting" -->

Claude picks tools by reading your descriptions, so a one-line description is a one-line argument for using it.

<!-- diagram from video at 00:18 (description builder, one-line description) -->
```mermaid
flowchart LR
  T["lookup_project_status<br/>Gets project data."] ~~~ L["Description length"] ~~~ S1["too little"] ~~~ S2["at least 3–4 sentences"] ~~~ DOT["(dot at the left)"]
```

Write about 3-4 sentences at the minimum, what the tool returns, when to use it, when not to, and what the edge cases might look like.

<!-- diagram from video at 00:24 (four chips appear) -->
```mermaid
flowchart LR
  subgraph T["lookup_project_status"]
    D["Gets project data."]
    C1["what it returns"] ~~~ C2["when to use"] ~~~ C3["when not to"] ~~~ C4["edge cases"]
  end
  T ~~~ L["Description length"] ~~~ S1["too little"] ~~~ S2["at least 3–4 sentences"] ~~~ DOT["(dot at the left)"]
```

<!-- diagram from video at 00:27 (first sentence written) -->
```mermaid
flowchart LR
  subgraph T["lookup_project_status"]
    D1["Returns the current phase, logged hours, lead engineer, and<br/>budget status for one project."] ~~~ G1["what it returns"]
  end
  T ~~~ L["Description length"] ~~~ S1["too little"] ~~~ S2["at least 3–4 sentences"] ~~~ DOT["(dot at the left)"]
```

<!-- diagram from video at 00:29 (second sentence) -->
```mermaid
flowchart LR
  subgraph T["lookup_project_status"]
    D1["Returns the current phase, logged hours, lead engineer, and<br/>budget status for one project."] ~~~ G1["what it returns"]
    D2["Use only when the user asks about a specific project by name or<br/>job number (MEG-YYYY-NNNN)."] ~~~ G2["when to use"]
  end
  T ~~~ L["Description length"] ~~~ S1["too little"] ~~~ S2["at least 3–4 sentences"]
```

<!-- diagram from video at 00:31 (third sentence) -->
```mermaid
flowchart LR
  subgraph T["lookup_project_status"]
    D1["Returns the current phase, logged hours, lead engineer, and<br/>budget status for one project."] ~~~ G1["what it returns"]
    D2["Use only when the user asks about a specific project by name or<br/>job number (MEG-YYYY-NNNN)."] ~~~ G2["when to use"]
    D3["Do not use for invoice or billing questions; those come from<br/>get_invoice_totals."] ~~~ G3["when not to"]
  end
  T ~~~ L["Description length"] ~~~ S1["too little"] ~~~ S2["at least 3–4 sentences"]
```

<!-- diagram from video at 00:32 (fourth sentence; the meter reaches the "at least 3–4 sentences" zone) -->
```mermaid
flowchart LR
  subgraph T["lookup_project_status"]
    D1["Returns the current phase, logged hours, lead engineer, and<br/>budget status for one project."] ~~~ G1["what it returns"]
    D2["Use only when the user asks about a specific project by name or<br/>job number (MEG-YYYY-NNNN)."] ~~~ G2["when to use"]
    D3["Do not use for invoice or billing questions; those come from<br/>get_invoice_totals."] ~~~ G3["when not to"]
    D4["If the job number is ambiguous, ask the user rather than guessing."] ~~~ G4["edge cases"]
  end
  T ~~~ L["Description length"] ~~~ S1["too little"] ~~~ S2["at least 3–4 sentences"] ~~~ DOT["(dot in the middle)"]
```

Single-sentence descriptions degrade selections in evaluations. So let's look at this definition.

<!-- diagram from video at 00:38 -->
*(on screen at 00:38, code slide labeled "Python")*

```python
lookup_project_status = {
  "name": "lookup_project_status",
  "description":
    "Returns the current phase, logged hours, lead engineer, and budget status for one project. "
    "Use only when the user asks about a specific project by name or job number. "
    "Job numbers look like MEG-YYYY-NNNN. "
    "Does not return invoices or billing totals.",
  "input_schema": {"type": "object", "properties": {"project_id": {"type": "string"}}}
}
```

It says what comes back.

<!-- on-screen at 00:40 -->
*(on screen at 00:40, same slide with this line highlighted)*

```text
    "Returns the current phase, logged hours, lead engineer, and budget status for one project. "
```

It names the trigger: "only when the user asks about a specific project by name or job number." It gives the job number format and says what the tool does not return.

<!-- on-screen at 00:42 -->
*(on screen at 00:42, this line highlighted)*

```text
    "Use only when the user asks about a specific project by name or job number. "
```

<!-- on-screen at 00:47 -->
*(on screen at 00:47, this line highlighted)*

```text
    "Job numbers look like MEG-YYYY-NNNN. "
```

<!-- on-screen at 00:50 -->
*(on screen at 00:50, this line highlighted)*

```text
    "Does not return invoices or billing totals.",
```

That last sentence keeps Claude from calling it for invoice questions, for example.

<!-- visual at 00:56 skipped: title card "Consolidate over proliferate" -->

Five thin tools compete with each other.

<!-- diagram from video at 00:59 (five thin tools) -->
```mermaid
flowchart TB
  A["get_project_phase"] ~~~ B["get_project_hours"] ~~~ C["get_project_lead"] ~~~ D["get_project_budget"] ~~~ E["get_project_permits"]
```

One lookup_project_status with a fields parameter beats get_project_phase, get_project_hours, get_project_lead, and whatever siblings they might have.

<!-- diagram from video at 01:02 (the five collapse into one tool) -->
```mermaid
flowchart TB
  subgraph L["lookup_project_status"]
    F["fields"] ~~~ P["project_id"]
  end
  L ~~~ V1["fields: &quot;phase&quot;"] & V2["fields: &quot;hours&quot;"] & V3["fields: &quot;lead&quot;"]
```

<!-- diagram from video at 01:05 (two more field values) -->
```mermaid
flowchart TB
  subgraph L["lookup_project_status"]
    F["fields"] ~~~ P["project_id"]
  end
  L ~~~ V1["fields: &quot;phase&quot;"] & V2["fields: &quot;hours&quot;"] & V3["fields: &quot;lead&quot;"] & V4["fields: &quot;budget&quot;"] & V5["fields: &quot;permits&quot;"]
```

And the docs recommend an action parameter over splitting each verb into its own tool.

<!-- diagram from video at 01:12 (action parameter) -->
```mermaid
flowchart TB
  subgraph L["lookup_project_status"]
    F["fields"] ~~~ P["project_id"]
  end
  L ~~~ V1["fields: &quot;phase&quot;"] & V2["fields: &quot;hours&quot;"] & V3["fields: &quot;lead&quot;"] & V4["fields: &quot;budget&quot;"] & V5["fields: &quot;permits&quot;"]
  V3 ~~~ ACT["action: &quot;…&quot;"]
```

Namespaces help once the surface grows.

<!-- diagram from video at 01:18 (three tools without a namespace) -->
```mermaid
flowchart LR
  A["list_prs"] ~~~ B["send_message"] ~~~ C["create_issue"]
```

So github_list_prs, slack_send_message.

<!-- diagram from video at 01:20, 01:21 (namespace prefixes typed in) -->
```mermaid
flowchart LR
  A["github_list_prs"] ~~~ B["slack_send_message"] ~~~ C["github_create_issue"]
```

Past what namespacing can manage, say 50-plus tools whose definitions eat the context window, the tool search tool loads definitions on demand.

<!-- diagram from video at 01:24 (a grid of 50 tools, 12 per row, the last two centred under the grid) -->
```mermaid
flowchart LR
  T1["tool_01"] ~~~ T2["tool_02"] ~~~ T3["tool_03"] ~~~ T4["tool_04"] ~~~ T5["tool_05"] ~~~ T6["tool_06"] ~~~ T7["tool_07"] ~~~ T8["tool_08"] ~~~ T9["tool_09"] ~~~ T10["tool_10"] ~~~ T11["tool_11"] ~~~ T12["tool_12"]
  T13["tool_13"] ~~~ T14["tool_14"] ~~~ T15["tool_15"] ~~~ T16["tool_16"] ~~~ T17["tool_17"] ~~~ T18["tool_18"] ~~~ T19["tool_19"] ~~~ T20["tool_20"] ~~~ T21["tool_21"] ~~~ T22["tool_22"] ~~~ T23["tool_23"] ~~~ T24["tool_24"]
  T25["tool_25"] ~~~ T26["tool_26"] ~~~ T27["tool_27"] ~~~ T28["tool_28"] ~~~ T29["tool_29"] ~~~ T30["tool_30"] ~~~ T31["tool_31"] ~~~ T32["tool_32"] ~~~ T33["tool_33"] ~~~ T34["tool_34"] ~~~ T35["tool_35"] ~~~ T36["tool_36"]
  T37["tool_37"] ~~~ T38["tool_38"] ~~~ T39["tool_39"] ~~~ T40["tool_40"] ~~~ T41["tool_41"] ~~~ T42["tool_42"] ~~~ T43["tool_43"] ~~~ T44["tool_44"] ~~~ T45["tool_45"] ~~~ T46["tool_46"] ~~~ T47["tool_47"] ~~~ T48["tool_48"]
  T49["tool_49"] ~~~ T50["tool_50"]
```

<!-- diagram from video at 01:29 (tool_search appears under the grid) -->
```mermaid
flowchart TB
  subgraph G[" "]
    direction LR
    T1["tool_01"] ~~~ T2["tool_02"] ~~~ T3["tool_03"] ~~~ T4["tool_04"] ~~~ T5["tool_05"] ~~~ T6["tool_06"] ~~~ T7["tool_07"] ~~~ T8["tool_08"] ~~~ T9["tool_09"] ~~~ T10["tool_10"] ~~~ T11["tool_11"] ~~~ T12["tool_12"]
    T13["tool_13"] ~~~ T14["tool_14"] ~~~ T15["tool_15"] ~~~ T16["tool_16"] ~~~ T17["tool_17"] ~~~ T18["tool_18"] ~~~ T19["tool_19"] ~~~ T20["tool_20"] ~~~ T21["tool_21"] ~~~ T22["tool_22"] ~~~ T23["tool_23"] ~~~ T24["tool_24"]
    T25["tool_25"] ~~~ T26["tool_26"] ~~~ T27["tool_27"] ~~~ T28["tool_28"] ~~~ T29["tool_29"] ~~~ T30["tool_30"] ~~~ T31["tool_31"] ~~~ T32["tool_32"] ~~~ T33["tool_33"] ~~~ T34["tool_34"] ~~~ T35["tool_35"] ~~~ T36["tool_36"]
    T37["tool_37"] ~~~ T38["tool_38"] ~~~ T39["tool_39"] ~~~ T40["tool_40"] ~~~ T41["tool_41"] ~~~ T42["tool_42"] ~~~ T43["tool_43"] ~~~ T44["tool_44"] ~~~ T45["tool_45"] ~~~ T46["tool_46"] ~~~ T47["tool_47"] ~~~ T48["tool_48"]
    T49["tool_49"] ~~~ T50["tool_50"]
  end
  G ~~~ S["(search icon) tool_search"]
```

For nested or format-sensitive inputs, add input_examples.

<!-- diagram from video at 01:32, 01:34 -->
*(on screen at 01:32, code slide; from 01:34 the `"input_examples"` lines are highlighted)*

```json
"input_schema": {
  "properties": {
    "project_id": {"type": "string"},
    "date_range": {"type": "object", "properties": {"from": {...}, "to": {...}}}
  }
},
"input_examples": [
  {"project_id": "MEG-2026-0142", "date_range": {"from": "2026-01-01", "to": "2026-03-31"}}
]
```

The API validates them against your schema and they cost about 20 to 200 tokens.

<!-- diagram from video at 01:38 (token badge under the slide) -->
```mermaid
flowchart LR
  S["(code slide, input_examples highlighted)"] ~~~ B["~20-200 tokens"]
```

<!-- visual at 01:40 skipped: title card "Let's prove it" -->

So I got a 30-case selection evaluation: 30 questions an employee would ask, each labeled with the tool that should fire.

<!-- diagram from video at 01:43 -->
*(on screen at 01:43, VS Code, project `meridian-tools`, file `data/selection_cases.json`, lines 1–31)*

```json
[
  {
    "id": "s001",
    "category": "clean",
    "question": "When is MEG-2026-0142 due?",
    "project_id": "MEG-2026-0142",
    "fields": [
      "deadline"
    ]
  },
  {
    "id": "s002",
    "category": "clean",
    "question": "Who is the project lead on MEG-2024-0816?",
    "project_id": "MEG-2024-0816",
    "fields": [
      "lead"
    ]
  },
  {
    "id": "s003",
    "category": "clean",
    "question": "When is MEG-2026-0735 due?",
    "project_id": "MEG-2026-0735",
    "fields": [
      "deadline"
    ]
  },
  {
    "id": "s004",
    "category": "clean",
```

<!-- diagram from video at 01:51 -->
*(on screen at 01:51, the same file scrolled to lines 42–62)*

```json
    "project_id": "MEG-2024-0168",
    "fields": [
      "hours"
    ]
  },
  {
    "id": "s006",
    "category": "clean",
    "question": "How many hours have been burned on MEG-2025-0680?",
    "project_id": "MEG-2025-0680",
    "fields": [
      "hours"
    ]
  },
  {
    "id": "s007",
    "category": "clean",
    "question": "Is MEG-2026-0103 on schedule?",
    "project_id": "MEG-2026-0103",
    "fields": [
      "status"
    ]
```

So our first run here uses the tall, thin tool surface.

<!-- diagram from video at 01:54 -->
*(on screen at 01:54, terminal, the thin-surface run streaming, first seven results)*

```text
((.venv) ) ➜  meridian-tools git:(video-1) ✗ python tool_selection.py --tools tools/thin.json
Running 30 selection cases against tools/thin.json (6 tools, claude-sonnet-5) ...
  [ 1/30] s030     miss picked get_project_deadline
  [ 2/30] s019     miss picked get_permit_status, get_project_phase
  [ 3/30] s011     miss picked get_permit_status, get_project_deadline, get_project_hours, get_project_lead,
get_project_phase
  [ 4/30] s012     ok  picked get_project_deadline, get_project_hours
  [ 5/30] s028     miss picked get_project_hours
  [ 6/30] s006     ok  picked get_project_hours
  [ 7/30] s008     miss picked get_project_deadline, get_project_hours, get_project_phase
```

The thin surface is six one-line tools, one per field.

And you can see here that the selection accuracy is pretty mediocre and the misses cluster where two thin tools overlap.

<!-- diagram from video at 02:02 (callout over the run) -->
```mermaid
flowchart LR
  R["[ 3/30] s011     miss picked get_permit_status, get_project_deadline, get_project_hours, get_project_lead,<br/>get_project_phase"] ~~~ C["s011 should call get_project_phase + get_project_lead. Claude called all five."]
```

<!-- diagram from video at 02:10 -->
*(on screen at 02:10, the thin run finished, header "CLAUDE-SONNET-5 · PRICES AS OF SEPTEMBER 2026", caption bar "Clean: full job number · Multi-field: two facts · Messy: partial job number")*

```text
  [ 8/30] s023     ok  picked get_project_lead
  [ 9/30] s014     miss picked get_permit_status, get_project_deadline, get_project_hours, get_project_lead,
get_project_phase
  [10/30] s017     miss picked get_permit_status, get_project_deadline, get_project_hours, get_project_lead,
get_project_phase
  [11/30] s024     ok  picked get_project_phase
  [12/30] s016     ok  picked get_project_deadline, get_project_phase
  [13/30] s004     ok  picked get_project_hours
  [14/30] s022     miss picked get_project_lead
  [15/30] s029     miss picked get_project_hours
  [16/30] s015     miss picked get_project_deadline, get_project_hours, get_project_lead, get_project_phase
  [17/30] s003     ok  picked get_project_deadline
  [18/30] s005     ok  picked get_project_hours
  [19/30] s025     miss picked get_project_phase
  [20/30] s013     ok  picked get_project_hours, get_project_lead
  [21/30] s002     ok  picked get_project_lead
  [22/30] s009     miss picked get_project_deadline, get_project_hours, get_project_phase
  [23/30] s007     miss picked get_project_deadline, get_project_hours, get_project_phase
  [24/30] s021     ok  picked get_project_phase
  [25/30] s027     miss picked get_project_hours
  [26/30] s001     ok  picked get_project_deadline
  [27/30] s020     ok  picked get_project_hours, get_project_lead
  [28/30] s010     miss picked get_project_deadline, get_project_hours, get_project_phase
  [29/30] s026     miss picked get_project_lead
  [30/30] s018     ok  picked get_project_deadline, get_project_phase
                Tool selection — thin surface
┌───────┬─────────────┬─────────────────┬─────────┬─────────┐
│ Clean │ Multi-field │ Messy reference │ Overall │    Cost │
├───────┼─────────────┼─────────────────┼─────────┼─────────┤
│   60% │         50% │             30% │     47% │ $0.0963 │
└───────┴─────────────┴─────────────────┴─────────┴─────────┘
```

Same 30 questions, same model. The only change is the tool definitions.

Now the consolidated version with the fuller descriptions with the same 30 cases that we just ran before.

<!-- diagram from video at 02:15 -->
*(on screen at 02:15, the results path is printed and the consolidated run starts)*

```text
Saved: /Users/[user]/Videos/tooluse201/meridian-tools/results/20260916_105826_selection_thin.json
((.venv) ) ➜  meridian-tools git:(video-1) ✗ python tool_selection.py --tools tools/consolidated.json
Running 30 selection cases against tools/consolidated.json (3 tools, claude-sonnet-5) ...
```

And we can see that our accuracy is climbing a lot. And the overlap misses disappear because there's not really any overlap left to miss.

<!-- diagram from video at 02:28 -->
*(on screen at 02:28, the consolidated run at 23/30 with the caption bar "Thin surface 47% · Consolidated 87% (26 of 30)"; the video cuts away before lines 24–30)*

```text
  [ 1/30] s030     miss picked -
  [ 2/30] s019     ok  picked lookup_project_status
  [ 3/30] s011     ok  picked lookup_project_status
  [ 4/30] s012     ok  picked lookup_project_status
  [ 5/30] s028     miss picked -
  [ 6/30] s006     ok  picked lookup_project_status
  [ 7/30] s008     ok  picked lookup_project_status
  [ 8/30] s023     ok  picked lookup_project_status
  [ 9/30] s014     ok  picked lookup_project_status
  [10/30] s017     ok  picked lookup_project_status
  [11/30] s024     ok  picked lookup_project_status
  [12/30] s016     ok  picked lookup_project_status
  [13/30] s004     ok  picked lookup_project_status
  [14/30] s022     ok  picked lookup_project_status
  [15/30] s029     miss picked -
  [16/30] s015     ok  picked lookup_project_status
  [17/30] s003     ok  picked lookup_project_status
  [18/30] s005     ok  picked lookup_project_status
  [19/30] s025     ok  picked lookup_project_status
  [20/30] s013     ok  picked lookup_project_status
  [21/30] s002     ok  picked lookup_project_status
  [22/30] s009     ok  picked lookup_project_status
  [23/30] s007     ok  picked lookup_project_status
```

<!-- visual at 02:30 skipped: title card "Instructive errors" -->

We have one more knob that we can tune. Your error messages are prompts too.

<!-- diagram from video at 02:33 (the assistant calls with a partial job number) -->
```mermaid
flowchart TB
  subgraph M["Meridian assistant"]
    C1["(spinner) lookup_project_status(&quot;MEG-142&quot;)"]
  end
```

"Error 404" teaches Claude nothing.

<!-- diagram from video at 02:34 (the same failing call three times) -->
```mermaid
flowchart TB
  subgraph M["Meridian assistant"]
    C1["(x) lookup_project_status(&quot;MEG-142&quot;)"] ~~~ E1["Error 404"]
    C2["(x) lookup_project_status(&quot;MEG-142&quot;)"] ~~~ E2["Error 404"]
    C3["(x) lookup_project_status(&quot;MEG-142&quot;)"] ~~~ E3["Error 404"]
  end
  M ~~~ R["(three retry arrows)"]
```

"Job number not found, verify format" teaches it exactly what to fix, and it usually self-corrects on the next call.

<!-- diagram from video at 02:41 (a second card, labeled ILLUSTRATIVE) -->
```mermaid
flowchart TB
  subgraph N["Meridian assistant"]
    IL["ILLUSTRATIVE"]
    C1["(x) lookup_project_status(&quot;MEG-142&quot;)"] ~~~ E1["Job number not found. Verify format<br/>MEG-YYYY-NNNN"]
  end
```

<!-- diagram from video at 02:44 (the retry succeeds) -->
```mermaid
flowchart TB
  subgraph N["Meridian assistant"]
    IL["ILLUSTRATIVE"]
    C1["(x) lookup_project_status(&quot;MEG-142&quot;)"] ~~~ E1["Job number not found. Verify format<br/>MEG-YYYY-NNNN"]
    C2["(check) lookup_project_status(&quot;MEG-2026-0142&quot;)"] ~~~ A["MEG-2026-0142 is in the design phase with 412<br/>hours logged."]
  end
```

Write descriptions of three to four sentences that say what the tool returns, when to use it, and when not to.

<!-- diagram from video at 02:55 (recap tile 1) -->
```mermaid
flowchart LR
  A["(book icon)<br/>3–4 sentences:<br/>returns, when,<br/>when not"]
```

Consolidate thin tools into one with parameters.

<!-- diagram from video at 03:00 (tiles 2 and 3) -->
```mermaid
flowchart LR
  A["(book icon)<br/>3–4 sentences:<br/>returns, when,<br/>when not"] ~~~ B["(arrows-in icon)<br/>Consolidate thin tools<br/>into one<br/>fields"] ~~~ C["(code icon)<br/>Examples for tricky<br/>formats<br/>input_examples"]
```

Add input_examples for tricky formats and return errors that tell Claude how to fix the call.

<!-- diagram from video at 03:03 (tile 4) -->
```mermaid
flowchart LR
  A["(book icon)<br/>3–4 sentences:<br/>returns, when,<br/>when not"] ~~~ B["(arrows-in icon)<br/>Consolidate thin tools<br/>into one<br/>fields"] ~~~ C["(code icon)<br/>Examples for tricky<br/>formats<br/>input_examples"] ~~~ D["(alert icon)<br/>Errors that say how to<br/>fix the call"]
```

Your tool definitions are prompts, so write them like it.

<!-- diagram from video at 03:06 (the tool definition tagged as a prompt) -->
```mermaid
flowchart LR
  T["lookup_project_status<br/>Returns the current phase, logged hours, lead engineer, and budget<br/>status for one project. Use only when the user asks about a<br/>specific project by name or job number…"] ~~~ P["a prompt"]
```

<!-- visual at 03:10 skipped: end card "claude.com/courses" -->

**Summary:** When Claude picks the wrong tool, look first at the tool's definition. The video follows Meridian, a fictional engineering consultancy. Meridian rewrites its tool definitions and runs the same 30 questions before and after the rewrite.

> **Update:** The demo in this video was recorded in September 2026. It ran on Claude Sonnet 5 (`claude-sonnet-5`). Results may differ on newer models.

Say your tool loop works, and then one of these happens:

- Claude calls the wrong tool.
- It makes three tool calls for one fact.
- It passes `0142` where your code wants `MEG-2026-0142`.

Claude never receives the function that runs your tool. It sees only the definition you send and the results you return. **So when Claude misuses a tool, look at the definition first.**

Meridian has an internal assistant for employees' questions about projects, permits, and billing. Rewriting its tool definitions raised its score from 14 to 26 of 30 test questions, on the same model.

### What Claude sees of your tool

**A tool definition is a block of JSON that tells Claude a tool exists.** You send it in the `tools` list of each request.

Here is the rewritten definition of Meridian's project tool. It has four parts.

```json
{
  "name": "lookup_project_status",
  "description": "Returns current facts about a single Meridian …",
  "input_schema": {
    "type": "object",
    "properties": {
      "project_id": {
        "type": "string",
        "description": "Full Meridian job number in the format MEG-YYYY-NNNN, e.g. MEG-2026-0142."
      },
      "fields": {
        "type": "array",
        "items": {
          "type": "string",
          "enum": ["phase", "status", "lead", "hours", "deadline", "site", "client"]
        },
        "description": "Which fields to return. Omit to return everything."
      }
    },
    "required": ["project_id"]
  },
  "input_examples": [
    {"project_id": "MEG-2026-0142", "fields": ["phase", "status"]},
    {"project_id": "MEG-2025-0417", "fields": ["lead", "hours"]},
    {"project_id": "MEG-2024-0233"}
  ]
}
```

- `name` is what Claude calls the tool by.
- `description` is plain text that you write and Claude reads. It's cut short here and shown in full in the next section.
- `input_schema` lists the tool's parameters in JSON Schema, each with a name, a type, and its own description. `required` says which ones must be given.
- `input_examples` is optional. It shows Claude what a good input looks like, such as a full job number. Each example must be valid against `input_schema`, or the API returns a 400 error.

Claude decides whether to make a tool call by reading the user's request and each tool's description.

### Write a detailed description

**Of the four parts, the description does the most.**

Aim for at least three to four sentences, more if the tool is complex. Cover four things:

1. What the tool does
2. When to use it, and when not to
3. What each parameter means
4. What it doesn't return

Here is Meridian's full description:

```text
Returns current facts about a single Meridian project: phase,
schedule status, project lead, hours budgeted and consumed,
deadline, site city, and client. Use this only when the user asks
about a specific project by name or job number; if only a partial
number is given (e.g. 'the 0142 job'), normalize it to the full
MEG-YYYY-NNNN format before calling. Pass the fields parameter to
fetch just the fields the question needs instead of the whole
record. This tool does not return permit or invoicing information.
Use get_permit_status or get_billing_summary for those.
```

![Meridian's tool description, with each stretch tinted by which of the four things it covers.](images/e0b09ed3565b.png)

*Meridian's description covers all four things a good description needs.*

Saying when to use the tool, and when not to, helps Claude avoid calling the wrong one. Meridian's description limits the tool to questions about one project. For permits and billing, it names the tools to use.

### Combine overlapping tools into one

A good description can't help much when several tools do nearly the same job.

Meridian's first set had six thin tools, each with a one-line description. Four of them returned one project fact each. Those four overlapped, so Claude had to guess which ones a question needed.

**The fix is to combine the four into one tool, `lookup_project_status`, with a `fields` parameter that says which facts to return.** The other two, for permits and billing, do different jobs, so they stay. Six tools become three.

### Measure the change with an eval

**An eval is a fixed set of test questions with known right answers, run against Claude and scored.** It shows whether the new definitions are better.

Meridian's eval checks whether Claude calls the right tools. It has 30 questions an employee would ask, each labeled with the right tool calls. Meridian ran the 30 questions twice on `claude-sonnet-5`, once with each set of tools.

| Set of tools | Number of tools | Score |
| --- | --- | --- |
| Thin | 6 | 14/30 (47%) |
| Consolidated | 3 | **26/30 (87%)** |

### Fix only the part at fault

**To fix one failure, find the part of the definition that's at fault, change only that part, and rerun your eval.**

| What Claude does wrong | Part to change | What to do |
| --- | --- | --- |
| Calls the wrong tool, or more tools than the question needs | The description | Say what each tool does and when to use it. Combine tools that overlap. |
| Passes a value of the wrong type or format | The schema and the examples | Give the format in the parameter's own `description`. Add `input_examples`. |

[Troubleshooting tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/troubleshooting-tool-use#claude-calls-the-wrong-tool) lists more symptoms and fixes.

### Key takeaways

- Write descriptions of at least three to four sentences, and say when not to use the tool.
- Combine overlapping tools into one tool with parameters.
- Measure changes with an eval.
- To fix one failure, change only the part at fault.
