# Web search: Answers from the sites you trust

> Source: https://academy.claude.com/courses/tool-use-with-the-messages-api/web-search · 7 min

### Video: Web search: Answers from the sites you trust

<!-- visual at 00:00 skipped: title card "Web search: dynamic filtering and citations" -->

A web search tool that dumps 10 raw results into your context window costs you tokens on nine pages that you just simply didn't need.

<!-- diagram from video at 00:03 (the results build up and the context-window bar fills; at about 11 s a "$" icon appears under it) -->
*(on screen at 00:03, ten search results beside the bar "Your context window")*

```text
csagroup.org · CSA S6:19 Canadian Highway Bridge Design Code
ontario.ca · Structural design requirements for provincial bridges
forum.example · Anyone know the S6 live load factor?
blog.example · 10 bridge design tips
canada.ca · National building code references
vendor.example · Buy the S6 PDF now
wiki.example · Bridge (structure)
news.example · Bridge closure after inspection
jobs.example · Structural engineer wanted
video.example · Bridge design explained in 5 minutes
```

Dynamic filtering fixes that.

<!-- visual at 00:12 skipped: title card "Dynamic filtering" -->

Web search is a server-side tool, just like our code execution tool.

<!-- diagram from video at 00:15 -->
```mermaid
flowchart LR
  A["Your app"]
```

Anthropic runs a search, and you write no handler code.

<!-- diagram from video at 00:20 -->
```mermaid
flowchart LR
  A["Your app"] --> B["Anthropic"]
```

With dynamic filtering, Claude writes and runs code in a sandbox on Anthropic's side to post-process the search results before they reach the context window.

<!-- diagram from video at 00:22 (the list headed "10 raw results") -->
```mermaid
flowchart LR
  R["10 raw results<br/>csagroup.org<br/>ontario.ca<br/>forum.example<br/>blog.example<br/>canada.ca<br/>vendor.example<br/>wiki.example<br/>news.example<br/>jobs.example<br/>video.example"]
```

<!-- diagram from video at 00:26 -->
*(on screen at 00:26, an arrow from the list to a dark code card labeled "sandbox")*

```python
keep = [
  r for r in results
  if r.domain in OFFICIAL
  and "S6" in r.snippet
]
print(keep)
```

Only the relevant hits survive.

<!-- diagram from video at 00:32 -->
```mermaid
flowchart LR
  R["10 raw results"] --> S["sandbox<br/>print(keep)"] --> C["Your context window<br/>csagroup.org<br/>ontario.ca"]
```

On search-heavy agents, that's the difference between paying for 10 pages and paying for the two sentences that mattered.

<!-- diagram from video at 00:34 -->
```mermaid
flowchart LR
  P["10 pages"] ~~~ T["2 sentences"]
```

The sandbox is auto-provisioned.

<!-- diagram from video at 00:41 -->
```mermaid
flowchart TB
  A["auto-provisioned"]
```

You don't set anything up. One capability note, though, is that dynamic filtering needs a model that supports programmatic tool calling.

<!-- diagram from video at 00:45 -->
```mermaid
flowchart TB
  A["auto-provisioned"] ~~~ S["supported model"]
```

On models that don't, set allowed_callers to direct, or the API 400s.

<!-- diagram from video at 00:51 -->
```mermaid
flowchart TB
  A["auto-provisioned"] ~~~ S["supported model"]
  A ~~~ U["unsupported model<br/>400<br/>unless<br/>allowed_callers: [&quot;direct&quot;]"]
```

Check the web search tool page for supported models.

<!-- diagram from video at 00:56 -->
```mermaid
flowchart LR
  D["Docs › Tool use › Web search tool"]
```

<!-- visual at 00:59 skipped: title card "Let's validate a citation" -->

Now I have a proposal here that claims a specific CSA structural requirement.

<!-- diagram from video at 01:01 -->
*(on screen at 01:01, VS Code, project `meridian-tools`, file `data/proposal_excerpt.md`, lines 1–24)*

```markdown
# Meridian Engineering — Proposal Excerpt

## Ravenna Water District — Pump Station 7 Replacement (MEG-2026-0142)

### 4.2 Applicable Codes and Standards

Structural design of the pump station superstructure will conform to
**CSA S16, Design of Steel Structures**, including the seismic design
provisions of Clause 27. Anchorage of mechanical equipment will follow
**CSA S832** guidance for seismic risk reduction of operational and
functional components.

Concrete substructure and wet-well design will conform to **CSA A23.3,
Design of Concrete Structures**. In accordance with **CSA A23.3 Clause 8.6.2.2**,
the modulus of elasticity of concrete will be taken as 3300*sqrt(f'c) + 6900,
scaled for concrete density.

Welding of structural steel will be performed by fabricators certified under
**CSA W47.1, Division 3**, which requires the fabricator to retain a full-time
professional engineer responsible for welding design.

*Verification note for reviewers: confirm each clause reference against the
current published standard before this proposal is issued.*
```

I want Claude to verify against the actual standard and I want to control where it looks.

So I'm going to lock the allowed_domains to the official sources.

<!-- on-screen at 01:16 -->
*(on screen at 01:16, zoom into `web_verify_citation.py`, lines 17–44; the lines after 44 are cut off)*

```python
    python web_verify_citation.py --show-trap        # citations x structured outputs 400 (API only)
"""

import argparse
import json
import random
import re
import time
from datetime import datetime
from pathlib import Path
from types import SimpleNamespace

import anthropic
from rich.console import Console

from meridian import WEB_SEARCH_TYPE, cost_of

ROOT = Path(__file__).resolve().parent
PROPOSAL = ROOT / "data" / "proposal_excerpt.md"
RESULTS = ROOT / "results"

MODEL = "claude-sonnet-5"

ALLOWED_DOMAINS = ["csagroup.org", "cwbgroup.org", "ontario.ca", "canada.ca"]

PROMPT = ("Below is an excerpt from a Meridian proposal. Verify each CSA "
          "standard reference against official sources: is the standard real, "
          "and is each specific claim (clause numbers, division requirements) "
```

<!-- diagram from video at 01:19 -->
*(on screen at 01:19, code slide)*

```python
tools=[{
    "type": "web_search_20260209",
    "name": "web_search",
    "allowed_domains": ["csagroup.org", "cwbgroup.org", "ontario.ca", "canada.ca"],
}]
```

<!-- on-screen at 01:24 -->
*(on screen at 01:24, the `"allowed_domains"` line highlighted, with the note "AS OF SEPTEMBER 2026")*

So ontario.ca, canada.ca, csagroup.org, cwbgroup.org.

<!-- diagram from video at 01:26 (chips with lock icons appear one by one) -->
```mermaid
flowchart LR
  A["csagroup.org"] ~~~ B["cwbgroup.org"] ~~~ C["ontario.ca"] ~~~ D["canada.ca"]
```

So when we run it.

<!-- on-screen at 01:29 -->
*(on screen at 01:29, terminal, `python web_verify_citation.py` runs and prints three searches)*

Claude does a search and it filters the run server side.

And we get the answer back with a verification and something that we didn't have to build.

<!-- on-screen at 01:40 -->
*(on screen at 01:40, the answer streams in)*

```text
((.venv) ) ➜  meridian-tools git:(video-6) ✗ python web_verify_citation.py
Verifying CSA citations, search locked to ['csagroup.org', 'cwbgroup.org', 'ontario.ca', 'canada.ca'] ...

I'll verify each of these CSA standard references against official sources.
→ search: 'CSA S16 Design of Steel Structures Clause 27 seismic design'
→ search: 'CSA A23.3 Clause 8.6.2.2 modulus of elasticity of concrete'
→ search: 'CSA W47.1 Division 3 full-time professional engineer requirement'
I verified all four CSA references against official CSA Group and Canadian Welding Bureau (CWB) sources. Three of the
four are accurately described; one contains a clear and significant error.

**CSA S16, Design of Steel Structures — Clause 27 (seismic)**
This standard is real, and the clause reference is correct. CSA's own summary of the standard confirms that seismic
provisions live in Clause 27: "Seismic design has been addressed by the new standard for two new systems:
moderately-ductile plate walls (Clause 27.10) and moderately-ductile truss moment-resisting frames (Annex L)." CSA
further notes that "Throughout Clause 27 the detailing requirements now relate to these seismic categories", confirming
Clause 27 is indeed the home of S16's seismic design provisions, exactly as the proposal states.

**CSA S832 — seismic risk reduction of operational and functional components**
This standard is real and is correctly described. CSA Group's product listing states: "The third edition of CSA S832,
Seismic risk reduction of operational and functional components (OFCs) of buildings, helps reduce seismic risk of OFCs
and improve the post-earthquake functionality of buildings." This matches the proposal's description of S832 as
guidance "for seismic risk reduction of operational and functional components" almost word-for-word.

**CSA A23.3, Design of Concrete Structures — Clause 8.6.2.2 modulus of elasticity**
The standard itself is real and correctly titled: "This is the seventh edition of CSA A23.3, Design of concrete
structures." CSA's summary
```

And automatic citations pointing at the exact source.

<!-- on-screen at 01:48 -->
*(on screen at 01:48, zoom on the S16 and S832 sections; the quote "The third edition of CSA S832…" is selected; the A23.3 and W47.1 sections scroll past only in cropped views)*

Three of the four references check out. The fourth is wrong. The full-time engineer rule is Division 1, not 3.

<!-- on-screen at 01:58 -->
*(on screen at 01:58, the final screen, the sentence "Both sources make clear…" boxed in red)*

```text
**Summary of findings:** Three references (S16 Clause 27, S832, and A23.3's general Clause 8 location for modulus of
elasticity) check out against official CSA descriptions. The A23.3 pinpoint subclause (8.6.2.2) could not be fully
confirmed due to search limitations and should be double-checked manually. The W47.1 reference contains a substantive
drafting error — the "full-time professional engineer" requirement is a Division 1 obligation, not a Division 3 one —
and should be corrected before the proposal is issued, consistent with the reviewer's own verification note.

Follow-up — give me the receipts:

Here is the verbatim sentence from the official CWB source that states which division carries the full-time
professional engineer requirement:

"To be certified in Division 1, the company must employ on a full-time basis a registered professional engineer(s)
responsible for welding related activities specified by the company."

This is corroborated by a second CWB document, which states the same requirement in slightly different phrasing: "A
company certified to CSA W47.1 Division 1 requires having full time engineer(s) and a company certified to Division 2
requires having retained part time engineer(s)."

Both sources make clear that the full-time professional engineer obligation attaches to **Division 1**, not Division 3
as stated in the Meridian proposal.

Sources (5) — nothing to build, they arrive with the response:
  [1] S16 Package (Design of steel structures) | CSA Group — https://www.csagroup.org/store/product/S16%20PACKAGE/
  [2] CSA S832:14 (R2024) Seismic risk reduction of operational and functional components (OFCs) of buildings | CSA
Group — https://www.csagroup.org/store/product/S832-14/
  [3] CSA A23.3:24 Design of concrete structures | CSA Group — https://www.csagroup.org/store/product/2431199/
  [4] A23.3-94 (R2000) Design of concrete structures | CSA Group — https://www.csagroup.org/store/product/2411391/
  [5] CSA W47.1 Fusion Welding of Steel - Certification | CWB Group —
https://www.cwbgroup.org/services/certification/company-certification/csa-w471-fusion-welding-of-steel

searches: 3, cost: $0.5470
Saved: /Users/[user]/Videos/tooluse201/meridian-tools/results/20260916_114751_web_verify.json
((.venv) ) ➜  meridian-tools git:(video-6) ✗
```

And on A23.3, it says plainly it couldn't confirm the exact subclause number.

Nice. We get the sources right here.

<!-- on-screen at 02:07 -->
*(on screen at 02:07, zoom on the sources list, then a closer zoom on the sources and the cost line)*

For a consultancy whose proposals carry actual professional liability, cited answers aren't just like a nice-to-have. They're basically the whole product.

<!-- visual at 02:19 skipped: title card "A trap with JSON outputs" -->

One trap from JSON outputs.

<!-- diagram from video at 02:22 (ILLUSTRATIVE) -->
*(on screen at 02:22, chat card "Meridian proposals" and the list "Automatic citations", marked ILLUSTRATIVE)*

```text
Meridian proposals
  Verify: does CSA S6 set the ULS live load factor at 1.70 for this crossing class?
  web_search · "CSA S6 live load factor ultimate limit state"
  dynamic filter · 10 results → 2
  Verified. CSA S6:19 clause 3.5 gives the ULS live load factor as 1.70 for this class [1] [2]. The proposal's citation is correct.

Automatic citations
  1  csagroup.org   CSA S6:19 · clause 3.5, table 3.1   ILLUSTRATIVE
  2  ontario.ca     MTO structural manual · S6 adoption
```

Document citations refuse to combine with them.

<!-- diagram from video at 02:27 -->
```mermaid
flowchart LR
  C["citations: {&quot;enabled&quot;: true}"]
```

Enable citations on a document you provide.

<!-- diagram from video at 02:31 -->
```mermaid
flowchart LR
  C["citations: {&quot;enabled&quot;: true}"] ~~~ P["+"] ~~~ O["output_config.format: json_schema"]
```

Add JSON output and the API returns a 400.

<!-- diagram from video at 02:34 -->
```mermaid
flowchart LR
  C["citations: {&quot;enabled&quot;: true}"] ~~~ P["+"] ~~~ O["output_config.format: json_schema"] ~~~ E["400"]
  W["web search + JSON output"] ~~~ R["runs, but no citations"]
```

Web search is different though. It runs with JSON output, but the JSON comes back without citations. So you do lose the receipts.

<!-- visual at 02:41 skipped: title card "Setup, pricing, and platforms" -->

So here's everything that I'm deliberately not putting in this video.

<!-- diagram from video at 02:44 -->
```mermaid
flowchart TB
  A["per-search pricing"]
```

Per-search pricing, the org-level enablement toggle, max_uses caps, domain allow versus block rules.

<!-- diagram from video at 02:50 -->
```mermaid
flowchart TB
  A["per-search pricing"] ~~~ B["org-level enablement toggle"] ~~~ C["max_uses caps"] ~~~ D["domain allow vs block rules"]
```

All of this is on the docs page and all of it changes faster than this video will.

<!-- diagram from video at 02:56 -->
```mermaid
flowchart LR
  A["per-search pricing"] --> P["one docs page<br/>search: &quot;web search tool&quot;"]
  B["org-level enablement toggle"] --> P
  C["max_uses caps"] --> P
  D["domain allow vs block rules"] --> P
```

So check out the web search tool and read it the day you build because things are changing.

<!-- diagram from video at 03:00 (an empty table) -->
*(on screen at 03:00, an empty table titled "Availability differs by cloud"; the two column headers fade in)*

| | basic web search | dynamic filtering |
|---|---|---|

And one thing to know is that availability will differ by cloud.

<!-- diagram from video at 03:07 (rows fill in) -->
*(on screen at 03:07, the table "Availability differs by cloud" with three rows; (check) is a green check icon, (x) a red x icon; the note "AS OF SEPTEMBER 2026" is under the table)*

| | basic web search | dynamic filtering |
|---|---|---|
| Claude API | (check) | (check) |
| Amazon Bedrock | (x) | (x) |
| Claude on Google Cloud | (check) | (x) |

As of this recording, web search isn't on Amazon Bedrock at all, and Claude on Google Cloud gets basic search without dynamic filtering.

<!-- diagram from video at 03:15 -->
*(on screen at 03:15, the table "Availability differs by cloud" complete, with the note "AS OF SEPTEMBER 2026" under it; at about 201.5 s an orange chip "Docs › Tool use › Web search tool" appears below)*

| | basic web search | dynamic filtering |
|---|---|---|
| Claude API | (check) | (check) |
| Amazon Bedrock | (x) | (x) |
| Claude on Google Cloud | (check) | (x) |
| Claude Platform on AWS | (check) | (check) |
| Microsoft Foundry | (check) | (check) (hosted on Anthropic) |

So if you're on a cloud platform, check the availability table before you design around this tool.

Quick recap: dynamic filtering runs Claude-written code server side, so only relevant results reach your context.

<!-- diagram from video at 03:23 (recap tile 1) -->
```mermaid
flowchart LR
  A["(sliders icon)<br/>Claude-written code filters results server-side"]
```

Domain locks control where it looks, citations come free, and they don't mix with structured outputs.

<!-- diagram from video at 03:27 -->
```mermaid
flowchart LR
  A["(sliders icon)<br/>Claude-written code filters results server-side"] ~~~ B["(lock icon)<br/>Domain locks control where it looks<br/>allowed_domains"]
```

<!-- diagram from video at 03:30 -->
```mermaid
flowchart LR
  A["(sliders icon)<br/>Claude-written code filters results server-side"] ~~~ B["(lock icon)<br/>Domain locks control where it looks<br/>allowed_domains"] ~~~ C["(badge icon)<br/>Citations come free; not with JSON outputs"]
```

Everything that changes monthly lives in the docs, and platform support varies, so check before you architect.

<!-- diagram from video at 03:34 -->
```mermaid
flowchart LR
  A["(sliders icon)<br/>Claude-written code filters results server-side"] ~~~ B["(lock icon)<br/>Domain locks control where it looks<br/>allowed_domains"] ~~~ C["(badge icon)<br/>Citations come free; not with JSON outputs"] ~~~ D["(book icon)<br/>Monthly changes live in the docs; platforms vary"]
```

Live data filtered before you pay for it, with receipts.

<!-- diagram from video at 03:37 -->
```mermaid
flowchart LR
  L["Live data, filtered before you pay for it"]
```

<!-- visual at 03:41 skipped: end card "claude.com/courses" -->

**Summary:** The web search tool lets Claude search the web while it works on your request. Dynamic filtering keeps only the relevant parts of the search results, so you use fewer tokens on search-heavy requests. Meridian, a fictional engineering consultancy, cites engineering standards in its proposals.

> **Update:** The demo in this video was recorded in September 2026. It ran on Claude Sonnet 5 (`claude-sonnet-5`). Results may differ on newer models.

Claude answers from what it learned in training, so it doesn't know about anything newer than that, or anything that was never in it. When a question needs those facts, someone has to look them up, and that legwork falls to you.

**With the web search tool, Claude does that legwork itself, searching the web while it works on your request and answering from what it finds.**

One of Meridian's proposals cites four Canadian engineering standards by clause, and Meridian carries professional liability if any reference is wrong. So before the proposal goes out, Meridian wants each reference checked against official sources.

### Add the tool to your request

Web search is a server tool. It runs on Anthropic's infrastructure, so you don't write a handler for it or send back a `tool_result`.

**Adding it takes one entry in your `tools` list.** The entry's `type` picks the version of the tool, and Meridian sets it to `web_search_20260209`. Its `name` is always `web_search`. The [tool reference](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-reference#anthropic-provided-tools) lists the current versions, so copy the `type` value from there.

On Claude 4.6 and later models, `web_search_20260209` and later versions use dynamic filtering by default. Claude runs code that filters the search results, so only relevant content reaches the context window.

Claude usually does all its searching during one request. Your code sends that request and gets back the finished answer.

The API can pause a long-running turn and return a `stop_reason` of `pause_turn`. When it does, send the response's content back as an assistant message, with the same `tools`, and Claude continues.

[Each search is billed](https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool#usage-and-pricing) on top of what you pay for tokens. [Not every cloud platform offers web search](https://platform.claude.com/docs/en/build-with-claude/claude-in-amazon-bedrock#features-not-supported).

### Name the sites Claude may use

So far, nothing in the request limits which sites Claude can search, and that's a problem for Meridian. The open web is full of forum posts and reseller sites, but Meridian can stand behind only official sources.

So you tell the search where it may look. **`allowed_domains` is another field in the tool's entry, and it limits search results to the sites you name.** Meridian names four sites. Two belong to the bodies that publish these standards and certify to them, `csagroup.org` and `cwbgroup.org`. Two belong to governments, `ontario.ca` and `canada.ca`.

`allowed_domains` takes a list. Write each item as a bare domain with no `https://`, and its subdomains are included.

### Read the answer and its sources

Claude's answer can arrive in several `text` blocks, with the searches in between. **So join every `text` block to get the whole answer.**

Each search also adds a `web_search_tool_result` block to the response. It holds the list of results the search returned, and each result has a `title` and a `url`.

Of Meridian's four references, Claude found that two check out, a third checks out except for its subclause number, and the fourth is wrong.

### Put the program together

Meridian's program puts these steps together. In the program, `excerpt` holds the passage from the proposal, and `QUESTION` holds Meridian's question.

Exercise: given a displayed Python program using the web search tool, pick the line that performs each of five jobs, such as restricting results to named domains or choosing the tool's version. A wrong pick gets a hint, and the right line gets a short note.

Select the line of the program that does this job.

Job 1 of 5

Claude's reply comes in several pieces with searches in between, and you want to read it whole.

```python
TOOLS = [{
    "type": "web_search_20260209",
    "name": "web_search",
    "allowed_domains": ["csagroup.org", "cwbgroup.org",
                        "ontario.ca", "canada.ca"],
}]

def answer(resp):
    return "".join(b.text for b in resp.content if b.type == "text")

messages = [{"role": "user", "content": QUESTION + excerpt}]
resp = client.messages.create(
    model="claude-sonnet-5", max_tokens=4096,
    tools=TOOLS, messages=messages,
)
print(answer(resp))

for block in resp.content:
    if block.type == "web_search_tool_result":
        if isinstance(block.content, list):
            for result in block.content:
                print(result.title, result.url)
```

Next job

Start over

*(interactive: all states captured from the page)*

#### Job 1 of 5 — any other line

Wrong line.

The answer can span several text blocks, and the program joins them.

#### Job 1 of 5 — the right line: `def answer(resp):`

Right line.

Join the answer

answer joins the text blocks.

#### Job 2 of 5

You want to choose which version of the web search tool Claude gets.

#### Job 2 of 5 — any other line

Wrong line.

The version is set by one field in the tool's entry.

#### Job 2 of 5 — the right line: `"type": "web_search_20260209",`

Right line.

Pick the version

The entry's type picks the version of the tool. On Claude 4.6 and later models, this version filters by default, so no other line is needed.

#### Job 3 of 5

You want to see the address of every page a search returned.

#### Job 3 of 5 — any other line

Wrong line.

Each search result carries the page's title and address in two fields.

#### Job 3 of 5 — the right line: `for result in block.content:`

Right line.

Print the sources

The loop prints each result's title and url. The isinstance check skips a search that failed.

#### Job 4 of 5

You want search results to come only from the official sites Meridian can stand behind.

#### Job 4 of 5 — any other line

Wrong line.

The tool's entry lists the only sites searches may use.

#### Job 4 of 5 — the right line: `"allowed_domains": ["csagroup.org", "cwbgroup.org",`

Right line.

Name the sites

The four bare domains go in the tool's own entry in TOOLS.

#### Job 5 of 5

You want Claude to be able to search on this request.

#### Job 5 of 5 — any other line

Wrong line.

The tool's entry only defines the tool, so look for the argument that hands the tool list to the request.

#### Job 5 of 5 — the right line: `tools=TOOLS, messages=messages,`

Right line.

Send the request with the tool

tools=TOOLS gives Claude the web search tool for this request. The passage and the question go together in one user message.

### Key takeaways

- Web search is a server tool, so you add one entry to `tools` and don't write a handler. Claude usually does all its searching during one request.
- `allowed_domains` limits search results to the sites you name.
- On Claude 4.6 and later models, dynamic filtering is on by default in `web_search_20260209` and later versions, so only relevant content reaches the context window.
