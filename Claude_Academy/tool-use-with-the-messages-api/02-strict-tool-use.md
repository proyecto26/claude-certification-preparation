# Strict tool use: Stop rejecting your own calls

> Source: https://academy.claude.com/courses/tool-use-with-the-messages-api/strict-tool-use · 10 min

### Video: Strict tool use: Stop rejecting your own calls

> **Correction:** The video says strict tool input can never be invalid. It can still fail to match the schema in three cases. The words in brackets correct what the video says.

<!-- visual at 00:00 skipped: title card "Strict tool use: stop rejecting your own calls" -->

If your backend ever rejected a tool call the model itself produced, well, this is the fix.

<!-- diagram from video at 00:04 (two value cards; at about 6 s the "≠" and the "400" badge appear) -->
```mermaid
flowchart LR
  A["pe_license_number<br/>&quot;PE 46196&quot;"] ~~~ NE["≠"] ~~~ B["pe_license_number<br/>&quot;PE-46196&quot;"]
  NE ~~~ E["400"]
```

With strict: true on a tool, the API constrains sampling to your schema's grammar, so Claude cannot emit invalid input.

<!-- visual at 00:09 skipped: title card "Grammar-constrained sampling" -->

Not "usually valid," just simply cannot. [The exceptions are a refusal, a response cut off at max_tokens, and an enum or const string in different capitalization.] A string where an integer belongs is no longer in the space of things that the model can produce.

<!-- diagram from video at 00:12 (the revision line is highlighted; the arrow points to the next-token panel) -->
*(on screen at 00:12, code slide; at about 13.3 s the tag "strict: true" appears and only `3` can still be picked)*

```json
"input_schema": {
  "type": "object",
  "properties": {
    "revision": {"type": "integer"},
    "pe_license_number": {"type": "string"}
  },
  "required": ["revision", "pe_license_number"],
  "additionalProperties": false
}
```

<!-- diagram from video at 00:13 (the next-token panel once "strict: true" appears: five candidates in a column, each with a bar; the one arrow on screen runs from the highlighted code line to `3`, the only candidate whose bar is still filled; the "strict: true" tag sits under the code) -->
```mermaid
flowchart LR
  C["&quot;revision&quot;: {&quot;type&quot;: &quot;integer&quot;},"]
  S["strict: true"]
  subgraph N["Next token for revision"]
    T1["&quot;3&quot;"]
    T2["3"]
    T3["three"]
    T4["3.0"]
    T5["null"]
  end
  C ~~~ T1
  C --> T2
  C ~~~ T3
  C ~~~ T4
  C ~~~ T5
  S ~~~ T5
```

The schema needs additionalProperties: false, and the cleanest way to keep the API and your backend agreeing is to generate the schema from the same source of truth that your validator uses.

<!-- diagram from video at 00:29 -->
*(on screen at 00:29, code slide labeled "one source of truth", typed in up to `revision: int`)*

```python
from typing import Literal
from pydantic import BaseModel
class StampRequest(BaseModel):
    drawing_set_id: str
    project_id: str
    discipline: Literal["structural", "civil", "mechanical", "electrical"]
    revision: int
```

<!-- on-screen at 00:30 -->
*(on screen at 00:30, the slide complete, the last two lines highlighted)*

```python
from typing import Literal
from pydantic import BaseModel
class StampRequest(BaseModel):
    drawing_set_id: str
    project_id: str
    discipline: Literal["structural", "civil", "mechanical", "electrical"]
    revision: int
    pe_license_number: str | None
    sealed_date: date
schema = StampRequest.model_json_schema()
schema["additionalProperties"] = False
```

So this could be Pydantic in Python, Zod in TypeScript, etc.

<!-- diagram from video at 00:34 (highlight removed; two arrows branch from the code) -->
```mermaid
flowchart LR
  P["one source of truth<br/>class StampRequest(BaseModel)"] --> T["Tool definition"]
  P --> B["Your backend"]
```

Structured outputs are generally available, so the standard path needs no beta header. A schema and a backend that drifts apart is exactly what you'll see in a minute.

The backend wants PE license numbers, and the tool file never says so. Keep the schema itself simple.

<!-- diagram from video at 00:58 -->
*(on screen at 00:58, code slide)*

```json
"revision": {
  "type": "integer",
  "minimum": 1,
  "maximum": 99,
  "description": "Drawing revision number."
}
```

Put numeric bounds and soft constraints in the field descriptions instead.

<!-- on-screen at 01:00 -->
*(on screen at 01:00, the bounds moved into the description, which is then highlighted)*

```json
"revision": {
  "type": "integer",
  "description": "Drawing revision number, 1 to 99."
}
```

If you use the SDK's Structured Output Helpers, they make that move for you.

If you need Claude to definitely call one of your tools, well, pair strict with tool_choice, type "any".

<!-- diagram from video at 01:07 -->
```mermaid
flowchart LR
  S["strict: true"] ~~~ P["+"] ~~~ T["tool_choice: {&quot;type&quot;: &quot;any&quot;}"]
```

Together, they mean a tool will be called, and its input will be valid.

<!-- diagram from video at 01:14 -->
```mermaid
flowchart LR
  S["strict: true"] ~~~ P["+"] ~~~ T["tool_choice: {&quot;type&quot;: &quot;any&quot;}"] ~~~ E["="] ~~~ C["(check) called"]
  E ~~~ V["(check) valid"]
```

One caveat though is that the newest models drop forced tool choice. So on Claude Fable 5.1, that pairing returns a 400.

<!-- diagram from video at 01:21 (a model card below the equation) -->
```mermaid
flowchart TB
  M1["Claude Opus 5.5<br/>Claude Sonnet 5.5<br/>Fable 5.1<br/>Mythos 5.1<br/>400"]
  N["AS OF SEPTEMBER 2026"]
  M1 ~~~ N
```

It still works on Opus 5 and earlier.

<!-- diagram from video at 01:25 -->
```mermaid
flowchart LR
  M1["Claude Opus 5.5<br/>Claude Sonnet 5.5<br/>Fable 5.1<br/>Mythos 5.1<br/>400"] ~~~ M2["Claude Opus 5 and earlier<br/>200"]
```

Where forced tool choice isn't supported, leave tool_choice on auto and keep strict: true and ask for the tool in your prompt.

<!-- diagram from video at 01:27 (third card fills in) -->
```mermaid
flowchart LR
  M1["Claude Opus 5.5<br/>Claude Sonnet 5.5<br/>Fable 5.1<br/>Mythos 5.1<br/>400"] ~~~ M2["Claude Opus 5 and earlier<br/>200"] ~~~ O["Otherwise<br/>tool_choice: auto<br/>strict: true<br/>ask for the tool in the prompt"]
```

Make sure you check out the documentation just for the up-to-date specs.

<!-- diagram from video at 01:33 -->
```mermaid
flowchart LR
  O["Otherwise<br/>tool_choice: auto<br/>strict: true<br/>ask for the tool in the prompt"] ~~~ D["Docs › Define tools"]
```

<!-- visual at 01:38 skipped: title card "Let's break it, then fix it" -->

So here's the stamp request tool without strict.

<!-- diagram from video at 01:41 -->
*(on screen at 01:41, VS Code, project `meridian-tools`, file `tools/stamp_request.json`, sticky lines 2, 5, 7 and lines 15–38; line 34 runs off the right edge)*

```json
  {
    "input_schema": {
      "properties": {
        },
        "discipline": {
          "type": "string",
          "enum": ["structural", "civil", "mechanical", "electrical"],
          "description": "Engineering discipline of the drawing set."
        },
        "revision": {
          "type": "integer",
          "description": "Revision number."
        },
        "pe_license_number": {
          "type": "string",
          "description": "Stamping engineer's license number."
        },
        "sealed_date": {
          "type": "string",
          "description": "Seal date."
        }
      },
      "required": ["drawing_set_id", "project_id", "discipline", "revision", "pe_lic
    }
  }
]
```

The license number is just a string, nothing about the format.

<!-- on-screen at 01:45 -->
*(on screen at 01:45, lines 25–27, the `"pe_license_number"` block, boxed in red)*

So I'm going to run 100 submissions through it and look at the license number.

<!-- on-screen at 01:50 -->
*(on screen at 01:50, terminal, command typed: `python strict_stamps.py --n 100`)*

Every rejection is that one field.

<!-- on-screen at 01:52 -->
*(on screen at 01:52, the loose run streams rejections)*

```text
((.venv) ) ➜  meridian-tools git:(main) python strict_stamps.py --n 100
Submitting 100 stamp requests (loose, claude-haiku-4-5) ...
  REJECTED q095: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q045: pe_license_number = "PE 51330"  (String should match pattern '^PE-\d{5}$')
  REJECTED q038: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q029: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q023: pe_license_number = "PE 82178"  (String should match pattern '^PE-\d{5}$')
  REJECTED q050: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q100: pe_license_number = "98629"  (String should match pattern '^PE-\d{5}$')
  REJECTED q026: pe_license_number = "PE 97987"  (String should match pattern '^PE-\d{5}$')
  REJECTED q056: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q087: pe_license_number = "86672"  (String should match pattern '^PE-\d{5}$')
  REJECTED q054: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q012: pe_license_number = "PE 75464"  (String should match pattern '^PE-\d{5}$')
  REJECTED q025: pe_license_number = "44604"  (String should match pattern '^PE-\d{5}$')
  REJECTED q005: pe_license_number = "57092"  (String should match pattern '^PE-\d{5}$')
  REJECTED q079: pe_license_number = "PE 38861"  (String should match pattern '^PE-\d{5}$')
  REJECTED q092: pe_license_number = "PE 12846"  (String should match pattern '^PE-\d{5}$')
  REJECTED q067: pe_license_number = "84634"  (String should match pattern '^PE-\d{5}$')
  REJECTED q047: pe_license_number = "PE 79884"  (String should match pattern '^PE-\d{5}$')
  REJECTED q065: pe_license_number = "PE 90155"  (String should match pattern '^PE-\d{5}$')
  25/100 submitted
  REJECTED q081: pe_license_number = "PE 35494"  (String should match pattern '^PE-\d{5}$')
  REJECTED q040: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q089: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q046: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q059: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q003: pe_license_number = "PE 32491"  (String should match pattern '^PE-\d{5}$')
  REJECTED q027: pe_license_number = "71891"  (String should match pattern '^PE-\d{5}$')
  REJECTED q015: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q002: pe_license_number = "PE 46196"  (String should match pattern '^PE-\d{5}$')
```

So you can see right here "PE 46196" with the space right there.

<!-- on-screen at 02:03 -->
*(on screen at 02:03, the run finished)*

```text
  REJECTED q052: pe_license_number = "PE 36211"  (String should match pattern '^PE-\d{5}$')
  REJECTED q068: pe_license_number = "29833"  (String should match pattern '^PE-\d{5}$')
  REJECTED q069: pe_license_number = "PE 43288"  (String should match pattern '^PE-\d{5}$')
  REJECTED q007: pe_license_number = "53978"  (String should match pattern '^PE-\d{5}$')
  REJECTED q084: pe_license_number = "<UNKNOWN>"  (String should match pattern '^PE-\d{5}$')
  REJECTED q080: pe_license_number = "28604"  (String should match pattern '^PE-\d{5}$')
  100/100 submitted
                        What came through malformed
┌──────┬───────────────────┬─────────────┬──────────────────────────────────────────┐
│ Case │ Field             │ Value sent  │ Validator message                        │
├──────┼───────────────────┼─────────────┼──────────────────────────────────────────┤
│ q001 │ pe_license_number │ "<UNKNOWN>" │ String should match pattern '^PE-\d{5}$' │
│ q002 │ pe_license_number │ "PE 46196"  │ String should match pattern '^PE-\d{5}$' │
│ q003 │ pe_license_number │ "PE 32491"  │ String should match pattern '^PE-\d{5}$' │
│ q004 │ pe_license_number │ "68766"     │ String should match pattern '^PE-\d{5}$' │
│ q005 │ pe_license_number │ "57092"     │ String should match pattern '^PE-\d{5}$' │
│ q006 │ pe_license_number │ "97689"     │ String should match pattern '^PE-\d{5}$' │
│ q007 │ pe_license_number │ "53978"     │ String should match pattern '^PE-\d{5}$' │
│ q008 │ pe_license_number │ "44900"     │ String should match pattern '^PE-\d{5}$' │
│ q009 │ pe_license_number │ "71057"     │ String should match pattern '^PE-\d{5}$' │
│ q010 │ pe_license_number │ "98385"     │ String should match pattern '^PE-\d{5}$' │
│ q011 │ pe_license_number │ "<UNKNOWN>" │ String should match pattern '^PE-\d{5}$' │
│ q012 │ pe_license_number │ "PE 75464"  │ String should match pattern '^PE-\d{5}$' │
└──────┴───────────────────┴─────────────┴──────────────────────────────────────────┘
                 Stamp queue — no strict
┌─────────────┬───────────────────────┬────────────────┬─────────┐
│ Submissions │ Rejected by validator │ Rejection rate │    Cost │
├─────────────┼───────────────────────┼────────────────┼─────────┤
│         100 │                    79 │            79% │ $0.1740 │
└─────────────┴───────────────────────┴────────────────┴─────────┘

Saved: /Users/[user]/Videos/tooluse201/meridian-tools/results/20260928_144134_stamps_loose.json
((.venv) ) ➜  meridian-tools git:(main) ✗
```

You have just the numbers alone, 71057, and then a couple of unknowns, 79 out of 100 rejected.

<!-- on-screen at 02:06 -->
*(on screen at 02:06, zoom on the malformed table; the value `71057` (q009) is selected)*

Here's the definition that the strict run sends.

<!-- on-screen at 02:13 -->
*(on screen at 02:13, terminal cleared, command typed: `python strict_stamps.py --show-schema`)*

<!-- on-screen at 02:16 -->
*(on screen at 02:16, the strict tool definition is printed; the last description line is cut off at the right edge)*

```text
((.venv) ) ➜  meridian-tools git:(main) ✗ python strict_stamps.py --show-schema
queue_stamp_request — tool definition (strict):
{
  "name": "queue_stamp_request",
  "strict": true,
  "input_schema": {
    "additionalProperties": false,
    "properties": {
      "drawing_set_id": {"description": "Format DS-NNNN.", "pattern": "^DS-\\d{4}$", "type": "string"},
      "project_id": {
        "description": "Full job number, format MEG-YYYY-NNNN.",
        "pattern": "^MEG-\\d{4}-\\d{4}$",
        "type": "string"
      },
      "discipline": {
        "description": "Engineering discipline of the drawing set.",
        "enum": ["structural", "civil", "mechanical", "electrical"],
        "type": "string"
      },
      "revision": {"description": "Revision number as an integer. Business rule: revisions start at 0.",
"type": "integer"},
      "pe_license_number": {
        "anyOf": [{"pattern": "^PE-\\d{5}$", "type": "string"}, {"type": "null"}],
        "description": "Stamping engineer's license, format PE-NNNNN (two letters, a hyphen, five digits). Use
null if the request does not state one — never guess."
      },
      "sealed_date": {"description": "ISO 8601 date, YYYY-MM-DD.", "format": "date", "type": "string"}
    },
    "required": ["drawing_set_id", "project_id", "discipline", "revision", "pe_license_number", "sealed_date"],
    "type": "object"
  },
  "description": "Queues a drawing set for PE stamping. Use this when a drawing set is ready for a professional
engineer's seal. The stamping queue's backend validator rejects malformed input outright, so every field must
be present and correctly typed. Do not guess missing values — pass through what the request …
}
```

Okay, we have strict: true right here.

<!-- on-screen at 02:18 -->
*(on screen at 02:18, zoom on the top; `"strict": true,` selected)*

And we can see that the license number here can be null.

<!-- on-screen at 02:20 -->
*(on screen at 02:20, zoom on the `pe_license_number` block with `anyOf` and its null option)*

All right, so we have the same 100 requests, but this time with strict: true right here.

<!-- on-screen at 02:24 -->
*(on screen at 02:24, terminal cleared, command typed: `python strict_stamps.py --n 100 --strict`)*

Let's try it.

<!-- on-screen at 02:27 -->
*(on screen at 02:27, "Submitting 100 stamp requests (strict, claude-haiku-4-5) ..." then progress lines)*

And you can see right here that we got zero rejections.

<!-- on-screen at 02:38 -->
*(on screen at 02:38, the strict run finished)*

```text
((.venv) ) ➜  meridian-tools git:(main) ✗ python strict_stamps.py --n 100 --strict
Submitting 100 stamp requests (strict, claude-haiku-4-5) ...
  25/100 submitted
  50/100 submitted
  75/100 submitted
  100/100 submitted
                    Stamp queue — no strict vs strict: true
┌───────────────────┬─────────────┬───────────────────────┬────────────────┬─────────┐
│ Run               │ Submissions │ Rejected by validator │ Rejection rate │    Cost │
├───────────────────┼─────────────┼───────────────────────┼────────────────┼─────────┤
│ loose (--n 100)   │         100 │                    79 │            79% │ $0.1740 │
│ strict (--n 100)  │         100 │                     0 │             0% │ $0.1967 │
└───────────────────┴─────────────┴───────────────────────┴────────────────┴─────────┘

Zero rejections with strict: true.
Requests with no license stated: 28 · returned null: 28 · invented: 0

Saved: /Users/[user]/Videos/tooluse201/meridian-tools/results/20260928_144526_stamps_strict.json
((.venv) ) ➜  meridian-tools git:(main) ✗
```

That's what grammar constraint means. Strict controls the shape, not the truth. So 28 requests had no license right here.

<!-- on-screen at 02:42 -->
*(on screen at 02:42, zoom on the comparison table and the line "Requests with no license stated: 28 · returned null: 28 · invented: 0")*

And you can see that all 28 came back null. So none were invented. So that's the whole trick. The API now guarantees the shape of every single call [outside those exceptions]. And the only thing that your validator still checks is the business rules [and those exceptions].

<!-- visual at 02:57 skipped: title card "The fine print" -->

Now, four things to know before you ship this.

<!-- diagram from video at 03:00 -->
```mermaid
flowchart LR
  subgraph L[" "]
    direction TB
    I1["1 Grammar cache"] ~~~ I2["2 Folded constraints"]:::dim ~~~ I3["3 Interacting limits"]:::dim ~~~ I4["4 Citations"]:::dim
  end
  L ~~~ D["~1 day"]
  classDef dim opacity:0.4
```

Compiled grammars sit on their own cache, separate from message content for about a day.

<!-- diagram from video at 03:08 (the property lines are then highlighted) -->
*(on screen at 03:08, a code slide under the "~1 day" card, with a red tag "PHI")*

```json
"properties": {
  "patient_ssn_123456789": {"type": "string"},
  "diagnosis": {"enum": ["J. Doe — HIV positive"]},
  "mrn": {"pattern": "^PHI-[0-9]{6}$"}
}
```

So keep sensitive data like PHI out of property names, enums, and regex patterns.

<!-- diagram from video at 03:14 (item 2 "Folded constraints" highlighted) -->
*(on screen at 03:14, code slide labeled "your schema", the bounds lines highlighted)*

```json
"revision": {
  "type": "integer",
  "minimum": 1,
  "maximum": 50
}
```

Numeric bounds like minimum and maximum aren't part of the grammar, so write them into the description yourself.

<!-- diagram from video at 03:18 (one arrow from the "your schema" card to a second card "what you send instead"; each card is shown with its highlighted lines) -->
```mermaid
flowchart LR
  subgraph L[" "]
    direction TB
    I1["1 Grammar cache"]:::dim ~~~ I2["2 Folded constraints"] ~~~ I3["3 Interacting limits"]:::dim ~~~ I4["4 Citations"]:::dim
  end
  L ~~~ Y["your schema<br/>&quot;minimum&quot;: 1,<br/>&quot;maximum&quot;: 50"]
  Y --> S["what you send instead<br/>&quot;description&quot;: &quot;minimum 1, maximum 50&quot;"]
  classDef dim opacity:0.4
```

*(on screen at 03:18, the second code slide, labeled "what you send instead", in full, the description line highlighted)*

```json
"revision": {
  "type": "integer",
  "description": "minimum 1, maximum 50"
}
```

That's why this schema stays simple and why you still validate client-side.

<!-- diagram from video at 03:21 (green pill "validate client-side" added under the "your schema" card) -->
```mermaid
flowchart LR
  subgraph L[" "]
    direction TB
    I1["1 Grammar cache"]:::dim ~~~ I2["2 Folded constraints"] ~~~ I3["3 Interacting limits"]:::dim ~~~ I4["4 Citations"]:::dim
  end
  L ~~~ Y["your schema<br/>&quot;minimum&quot;: 1,<br/>&quot;maximum&quot;: 50"]
  Y --> S["what you send instead<br/>&quot;description&quot;: &quot;minimum 1, maximum 50&quot;"]
  Y ~~~ P["(check icon) validate client-side"]
  classDef dim opacity:0.4
```

Schema limits interact across tools.

<!-- diagram from video at 03:24 -->
```mermaid
flowchart TB
  I1["1 Grammar cache"]:::dim ~~~ I2["2 Folded constraints"]:::dim ~~~ I3["3 Interacting limits"] ~~~ I4["4 Citations"]:::dim
  classDef dim opacity:0.4
```

Four strict tools with six optional parameters each hits the 24-parameter ceiling even though no single tool looks complex.

<!-- diagram from video at 03:27 (the counter counts up from 0) -->
```mermaid
flowchart TB
  subgraph R[" "]
    direction LR
    T1["tool_1<br/>6 optional params"] ~~~ T2["tool_2<br/>6 optional params"] ~~~ T3["tool_3<br/>6 optional params"] ~~~ T4["tool_4<br/>6 optional params"]
  end
  R ~~~ C["24<br/>optional parameters"]
```

Past the compiled grammar limits, the API returns a 400 that says "Schema is too complex for compilation." If you're seeing that error right now, split your strict tools across requests or trim optional parameters.

<!-- diagram from video at 03:36 -->
```mermaid
flowchart TB
  C["24<br/>optional parameters"] ~~~ E["400 · Schema is too complex for compilation"]
```

<!-- diagram from video at 03:47 -->
```mermaid
flowchart TB
  E["400 · Schema is too complex for compilation"] ~~~ S["split"]
  E ~~~ T["trim"]
```

And JSON outputs refuse to combine with document citations.

<!-- diagram from video at 03:51 (item 4 "Citations" highlighted) -->
```mermaid
flowchart LR
  C["citations: {&quot;enabled&quot;: true}"]
```

Enable citations on a document you provide. Add JSON output and the API returns a 400.

<!-- diagram from video at 03:56 -->
```mermaid
flowchart LR
  C["citations: {&quot;enabled&quot;: true}"] ~~~ P["+"] ~~~ O["output_config.format: json_schema"]
  C ~~~ E["400"]
```

Web search is different though.

<!-- diagram from video at 03:58 (at about 240 s the docs chip appears) -->
```mermaid
flowchart LR
  W["web search + JSON output"] ~~~ R["runs, but no citations"]
  D["Docs › Build with Claude › Citations"]
  W ~~~ D
```

In my test, it ran fine with JSON output, but the JSON came back without any citations. So you'll lose the receipts.

<!-- on-screen at 04:05 -->
*(on screen at 04:05, cut back to the terminal: the loose run streaming again, as at 01:52)*

<!-- on-screen at 04:07 -->
*(on screen at 04:07, zoom on the strict comparison table, as at 02:42, with the caption "CLAUDE-HAIKU-4-5 · PRICES AS OF SEPTEMBER 2026")*

strict: true makes invalid tool input impossible.

<!-- diagram from video at 04:10 (recap tile 1) -->
```mermaid
flowchart LR
  A["(shield icon)<br/>Invalid input impossible, not unlikely<br/>strict: true"]
```

Generate the schema from Pydantic or Zod.

<!-- diagram from video at 04:12 -->
```mermaid
flowchart LR
  A["(shield icon)<br/>Invalid input impossible, not unlikely<br/>strict: true"] ~~~ B["(code icon)<br/>Generate the schema from Pydantic or Zod"]
```

Keep it simple and put soft constraints in descriptions.

<!-- diagram from video at 04:15 -->
```mermaid
flowchart LR
  A["(shield icon)<br/>Invalid input impossible, not unlikely<br/>strict: true"] ~~~ B["(code icon)<br/>Generate the schema from Pydantic or Zod"] ~~~ C["(book icon)<br/>Simple schema, soft constraints in descriptions"]
```

Watch for interacting limits across tools.

<!-- diagram from video at 04:19 -->
```mermaid
flowchart LR
  A["(shield icon)<br/>Invalid input impossible, not unlikely<br/>strict: true"] ~~~ B["(code icon)<br/>Generate the schema from Pydantic or Zod"] ~~~ C["(book icon)<br/>Simple schema, soft constraints in descriptions"] ~~~ D["(alert icon)<br/>Limits interact; citations and JSON don't mix"]
```

And remember that document citations and JSON outputs don't mix. Your backend has a validator.

<!-- diagram from video at 04:25 -->
```mermaid
flowchart LR
  B["Your backend"]
```

With strict, Claude can't produce input that fails it.

<!-- diagram from video at 04:29 (at about 270.5 s the end card "claude.com/courses") -->
```mermaid
flowchart LR
  B["Your backend"] <--> A["The API"]
```

**Summary:** When your backend rejects a tool call that Claude itself produced, strict tool use is the fix. The video turns it on for one tool at Meridian, a fictional engineering consultancy, and runs the same 100 requests with it off and on.

> **Update:** The demo in this video was recorded in September 2026. It ran on Claude Haiku 4.5 (`claude-haiku-4-5`). Results may differ on newer models.

Claude usually follows a tool's `input_schema`, but nothing enforces it by default. So sometimes your backend rejects a tool call Claude made, because the call's input has one of these:

- The string `"2"` instead of the integer `2`
- A missing required field

Strict tool use fixes this. **One flag, `strict: true`, makes the input Claude writes match your schema.**

At Meridian, an assistant uses the `queue_stamp_request` tool to queue drawing sets for a licensed engineer's stamp. Meridian's validator is the code that checks every tool call. With strict off, it rejects 79 of 100 requests. With strict on and the schema generated from the validator, it rejects none.

### How strict tool use works

With `strict: true`, the API first compiles your JSON Schema into a grammar. **A grammar is a set of rules that says which tokens may come next at each point in the input.** Then, each time Claude picks the next token of the tool call, it can pick only a token that the grammar allows. This is called [grammar-constrained sampling](https://platform.claude.com/docs/en/agents-and-tools/tool-use/strict-tool-use).

![The schema says revision is an integer, and Claude has written up to "revision":. Without strict, five next tokens can be picked: 3, "3", three, 3.0, and null. With strict: true, only 3 can be picked and the other four are crossed out.](images/796f0b3bedcc.png)

*With `strict: true`, only tokens your schema allows can be picked, so an integer field gets an integer.*

This is Meridian's tool definition, cut down. Strict needs two of its lines, the flag and a setting the flag requires.

```json
{
  "name": "queue_stamp_request",
  "description": "Queues a drawing set for a professional engineer's stamp.",
  "strict": true,
  "input_schema": {
    "type": "object",
    "properties": {
      "drawing_set_id": {"type": "string"},
      "revision": {"type": "integer"}
    },
    "required": ["drawing_set_id", "revision"],
    "additionalProperties": false
  }
}
```

- `"strict": true` is the flag. It sits at the top level, beside `name`, `description`, and `input_schema`, outside the schema.
- `"additionalProperties": false` is the setting. It means the input can't carry a field the schema doesn't name, and strict requires it on every object.

### Build the schema from your validator

Strict tool use makes the input Claude writes match your schema, so the schema must say what your validator says. When you write the schema by hand, the two drift apart. **A tool call can then match the schema and still be rejected.** At Meridian, a handwritten schema made the license number a plain string with no pattern. So `"PE 46196"` passed the schema and failed the validator, which requires `PE-` and five digits.

Write the rules once, in your validator, and generate the schema from it. In Python the validator is usually a Pydantic class. In TypeScript it's usually written with Zod.

Below is Meridian's Pydantic class, `StampRequest`, with the code that uses it, then the schema that `StampRequest.model_json_schema()` returns. Each `# ...` stands for code not shown, and the schema shows only the license number.

```python
class StampRequest(BaseModel):
    model_config = {"extra": "forbid"}
    # ...
    pe_license_number: str | None = Field(pattern=r"^PE-\d{5}$")
    # ...
stamp_tool = {
    # ...
    "input_schema": StampRequest.model_json_schema(),
    "strict": True,
}
stamp_request = StampRequest.model_validate(call.input)
```

```json
{
  "additionalProperties": false,
  "properties": {
    "pe_license_number": {
      "anyOf": [
        {"pattern": "^PE-\\d{5}$", "type": "string"},
        {"type": "null"}
      ],
      "title": "Pe License Number"
    }
  }
}
```

- `"extra": "forbid"` becomes `"additionalProperties": false`, the setting strict requires.
- `str | None` becomes `anyOf`, so the license number is a string with that `pattern`, or null.
- `model_validate()` checks `call.input`, the input Claude wrote, against the same class.

### Compare the runs with strict off and on

Meridian's test sends 100 plain-language stamp requests to Claude Haiku 4.5 with the `queue_stamp_request` tool, and `StampRequest` validates every tool call. The same 100 requests run twice, first with a handwritten schema and strict off, then with the generated schema and strict on.

Replay both runs below.

Simulation: replays a recorded test of sending 100 stamp-request tool calls with a handwritten definition and strict off, then a generated schema with strict on, revealing how many the validator rejected each time. It teaches that a schema generated from your validator plus strict tool use matches Claude's calls to your backend's format.

This replays Meridian's two recorded runs. Nothing is sent to Claude.

Send the requests with strict off. Then turn strict on and send them again.

Request

model

claude-haiku-4-5

tool_choice

{"type": "any"}

messages

One stamp request per tool call, 100 tool calls in the run

tools

strict

Off

It adds `strict: true` and replaces the schema with the one generated from the Pydantic class.

{

"name": "queue_stamp_request",

"input_schema": {

"properties": {

…

"pe_license_number": {

"type": "string",

"description": "Stamping engineer's license number."

}

},

…

},

…

}

Each "…" line stands for parts of the definition not shown.

The backend validator wants `pe_license_number` to match `^PE-\d{5}$`.

Send 100 requests

Start over

No strict

Not sent yet

`strict: true`

Not sent yet

*(interactive: all states captured from the page)*

#### After "Send 100 requests" with strict off — No strict

79 of 100 rejected by the validator

Three of the values Claude sent for pe_license_number

| Case | Value sent |
| --- | --- |
| q002 | "PE 46196" |
| q009 | "71057" |
| q001 | "`<UNKNOWN>`" |

Each one failed with String should match pattern '^PE-\d{5}$'.

Every rejection in this run was on this one field.

Without strict, the validator rejected 79 of 100 tool calls.

#### Strict switched on — the tool definition

strict

On

```json
{
  "name": "queue_stamp_request",
  "strict": true,
  "input_schema": {
    "properties": {
      …
      "pe_license_number": {
        "anyOf": [
          {"pattern": "^PE-\\d{5}$", "type": "string"},
          {"type": "null"}
        ],
        …
      }
    },
    …
  },
  …
}
```

Changed: `"strict": true,`, `"anyOf": [`, `{"pattern": "^PE-\\d{5}$", "type": "string"},`, `{"type": "null"}`, `],`

The highlighted lines are what turning strict on changed.

#### After "Send 100 requests" with strict on — strict: true

0 of 100 rejected by the validator

Requests with no license stated: 28

Came back null: 28

Licenses invented: 0

Null fits the schema, so the validator accepts it.

With strict, the validator rejected 0 of 100 tool calls.

With strict on, every tool call fit the format the validator wants. The 28 requests that never stated a license still have none, and each came back null.

**The schema's `pattern` says what format is allowed, and strict makes Claude keep to it.**

Strict controls the input's shape but can't supply a fact the request never gave. Of the 100 requests, 28 never mention a license. The generated schema allows null for the license number, and all 28 came back null.

### Limits of strict tool use

Six things to know, as of November 2026:

1. **Keep protected health information (PHI) out.** Compiled schemas don't get the same PHI protections as prompts and responses, so leave PHI out of property names, `enum` values, `const` values, and `pattern` expressions.
2. **Bounds aren't supported.** A request whose schema uses `minimum`, `maximum`, `minLength`, or `maxLength` returns a 400 error. Check bounds in a validator function, such as Pydantic's `@field_validator`, and state them in the field's description.
3. **Limits add up across tools.** One request can hold at most [20 strict tools](https://platform.claude.com/docs/en/build-with-claude/structured-outputs#schema-complexity-limits). Across those tools, it can hold at most 24 optional parameters. It can also hold at most 16 parameters that use `anyOf` or a type array, which is what a nullable field like `str | None` generates.
4. **Input can still fail to match the schema.** This happens after a refusal, when a response is cut off at `max_tokens`, or when an `enum` or `const` string comes back in different capitalization.
5. **Some models reject a forced tool call.** Setting `tool_choice` to `any` or `tool` forces a tool call. That returns a 400 error on Claude Fable 5.2, Claude Mythos 5.2, Claude Opus 5.5, Claude Sonnet 5.5, Claude Fable 5.1, and Claude Mythos 5.1. On those models, leave `tool_choice` on `auto`, its default.
6. **Programmatic tool calling can't use strict tools.** In programmatic tool calling, Claude writes code that calls your tools. Lesson 8 covers it.

### Key takeaways

- `strict: true` makes tool input match your schema, except after a refusal or a cut-off response, or when an `enum` or `const` string changes case.
- Generate the schema from your validator, such as a Pydantic class.
- Keep bounds out of the schema, and count tools, optional parameters, and nullable parameters across the whole request.
