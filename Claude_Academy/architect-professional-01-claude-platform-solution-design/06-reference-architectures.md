# Reference Architectures

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/claude-platform-solution-design/486647/scorm/2gvs1pi0tq0sq

## Reference Architectures

*Teaching · 15 min · Reference Architectures*

### The shapes the industry has already paid to learn

Choosing a pattern gets you the right structure. Patterns give you the shape. The next question to ask is how that structure connects to everything around it. Reference architectures will give you the wiring.

#### Reference architectures: what good looks like and where projects go wrong

Reference architectures are references, not blueprints to adhere to. The goal is not matching a problem to a fixed design and implementing it as drawn. Every partner workload is unique, so your goal here is to understand these common patterns well enough to generalize from them. Ultimately, you should be able to take the shape that fits, adapt it to the workload in front of you, and recognize when a workload draws on more than one pattern at once. Most partner problems map to one of a handful of reference architectures already proven in the Claude ecosystem: documented patterns for how to wire an LLM application together to solve a recurring class of problem. The table below covers common reference architectures, what they look like when they're built well, and the failure modes that show up repeatedly.

Expand each pattern to see what good looks like and where projects go wrong.

##### Agent (see S11)

**What good looks like:** The model works toward a goal by deciding which tools to call and in what order. Autonomy is kept in check by limiting what the tools can do and setting a budget on how many turns the model gets. Use this when the path through the work can't be written in advance: investigating a codebase, pulling from multiple research sources, or triaging complex customer cases.

**Where projects go wrong:** Unbounded autonomy: Giving the model tools that change state with no human review, no turn limit, and no way to measure whether the goal was met.

##### Retrieval-augmented generation (RAG) (see S11)

**What good looks like:** A stable knowledge corpus, such as product manuals, internal docs, or regulatory text, is chunked and indexed. When a question comes in, the most relevant chunks are retrieved and passed to the model as context.

**Where projects go wrong:** Using RAG to answer questions about live state: order status, inventory levels, ticket queues. The index is a snapshot. If the underlying data has changed since the last refresh, the answer will be wrong.

##### Document processing pipeline → Evaluator-optimizer (see S11)

**What good looks like:** Structured extraction from semi-structured documents like claims, invoices, and contracts. The pipeline handles OCR, extracts fields against a schema, validates the output, and routes exceptions. An evaluator-optimizer is common here because first-pass extraction on edge cases isn't reliable enough to trust without a check.

**Where projects go wrong:** No exception path. Low-confidence extractions go through the same pipeline as clean documents, with no human gate to catch the ones the model got wrong.

##### Customer-service / ticket triage → Routing (see S11)

**What good looks like:** Classify intent and what the user is asking for, then route to the right backend: a knowledge retrieval layer for documentation questions, a transactional API for live state queries like order status or account changes, and a human approval layer for high-consequence actions.

**Where projects go wrong:** Using retrieval for live order status instead of calling the API directly. No escalation path to a human. Deploying an agent variant before the simpler routed workflow has been properly measured.

##### Coding agent (agentic exploration with deterministic edit/test/review steps) (see S11)

**What good looks like:** The work splits into two phases. First, the agent investigates the codebase to understand what needs to change: this part is agentic because the path through an unfamiliar codebase can't be written in advance. Second, the actual edits follow deterministic steps: parse, plan, propose, test, review. Subagents handle isolated tasks with enough context to do the job but not so much that the steps become unmanageable.

**Where projects go wrong:** Letting the agent edit and commit without a human review gate. Not tracking regression rates against an eval set for each language or framework in the codebase. Treating the whole thing as a conversation rather than a structured pipeline with defined handoffs.

Full RAG implementation depth, including chunking strategies, embedding approaches, hybrid lexical-plus-semantic retrieval, and reciprocal rank fusion, is covered in the RAG pipeline design screen that follows.

#### How to decide if a problem needs one or several patterns

Real partner problems frequently sit at the boundary between two architectures. A routing workflow might hand certain intents to an agentic investigation loop. A document processing pipeline might use RAG over policy text when it hits an exception case. Drawing on more than one pattern is sometimes the right answer.

What matters is why you are reaching for a second pattern. Don't think of patterns as pieces you snap together. Look at why each one works and shape the idea to fit your problem. Draw on a second pattern when the two parts of your problem break in different ways that are worth managing separately. If you are reaching for a second pattern because you haven't decided what problem you're solving, adapt a single pattern instead. That's a design decision you're deferring, not a pattern you're applying.

#### The most common mistake: retrieval applied to live state

The most common reference architecture mistake is using retrieval where a tool call belongs. You can recognize it by looking for these symptoms: stale chunks, results that shift with each index refresh, answers that contradict what's in the database. A better embedding model or a shorter refresh interval won't fix this issue. Instead, call the system that owns the live state directly rather than retrieving a cached version of it.

> **Cost · Complexity · Risk**
>
> **Cost:** Composing two reference architectures roughly double the surface area you must maintain. When in doubt, pick one.
>
> **Complexity:** Each reference architecture carries its own eval contract. You need separate eval sets per architecture, not a single eval set for the composed system. A system that looks healthy at the top level can be masking failures in one of its components.
>
> **Risk:** Misapplying retrieval to live state produces stale but confident answers. The system looks healthy from the outside: normal latency, no errors. Detection cost is high because there's no signal that something is wrong until a user notices the answer doesn't match reality.

*(Hover definitions on highlighted terms in this screen.)*

- **RAG**: A pattern where Claude retrieves relevant external content at request time and uses it to ground its response.

## Watch Out: Retrieval vs Tool Call

*Watch Out · 4 min · Reference Architectures*

### When retrieval got reached for instead of a tool call

> **Setup hook: how RAG fails when applied to live state**
>
> The broader underlying skill here is context engineering: deciding which mechanism is responsible for getting each kind of data in front of the model. Retrieval over a vector index is one example, and this trace shows what happens when it is asked to own data it cannot own. This often happens when a team reaches for RAG because it worked on a previous use case, without stopping to ask whether the new one shares the same properties. RAG works well when the answer lives in a body of reference material that remains stable between index refreshes, e.g., documentation, policy text, product manuals. It breaks for live state because retrieval treats your data as text snapshots, not as a system with current values. When those snapshots disagree, the model picks the most similar one and answers confidently. There is no way to know which snapshot is current. The trace below shows exactly how this plays out.

#### The trace: electronics retailer customer service assistant

```text
User asks: "Where's my order?"

RETRIEVED CHUNK #1 (similarity 0.78): "Order #88412 was placed on the 11th of June and shipped on the 12th via standard courier. Tracking number AB123…"
RETRIEVED CHUNK #2 (similarity 0.74): "Order #88412 is currently being processed. Expected dispatch within 24 hours."

MODEL OUTPUT: "Your order shipped on the 12th of June via standard courier. Tracking: AB123…"
```

Both chunks were real strings that existed in the corpus at different points in time. The index conflated them. The order had shipped, been returned to depot due to a damaged label, and was awaiting re-dispatch. Note that this current state appears in neither chunk: the corpus held two stale snapshots and no record of where the order was, because an index captures what was true when it was written, not at the present. A customer service tool to fetch live order status existed in the partner's API. It was not called.

#### What broke and why

##### The category error

Retrieval is the right mechanism for knowledge: FAQs, policies, manuals. It's the wrong mechanism for transactional state. Order status wasn't failing because retrieval is broken. It was failing because current state had been represented as historical text snapshots in the first place.

##### A data-architecture failure, not a retrieval failure

Live state was indexed as text, so the system searched a corpus of past snapshots rather than querying the system of record.

##### Similarity is not truth

Embedding similarity confidently merged two stale snapshots into one answer. A higher similarity score does not mean a truer answer; it means the retrieved text was semantically close to the query, which is not the same thing when the underlying state has changed since the text was written.

##### The fix is a tool call

Not a better chunker, a shorter refresh interval, or a higher similarity threshold: a tool call to the order-status service. The knowledge base keeps the FAQ content. The transactional database keeps the orders. Two types of data, two access patterns, two mechanisms.

#### The retrieval principle

Retrieval is for stable knowledge: things that were true yesterday and will be true tomorrow. Tool use is for live state: things whose current value is owned by a system and changes independently of your index. Conflating them produces answers that are fluent, confident, and wrong in ways that are hard to detect because the system shows no error signal. The model returned a response. The response looked correct. The customer got false information about their own order.

*(Hover definitions on highlighted terms in this screen.)*

- **RAG**: A pattern where Claude retrieves relevant external content at request time and uses it to ground its response.

## Checkpoint: Critique the Diagram

*Checkpoint · 6 min · Reference Architectures*

### Critique the diagram

> **Practice: review a partner's draft architecture**
>
> Below is a reference-architecture sketch of a customer-service assistant. Six components are listed. Select the three that are misapplied for this routing design.

Select **exactly 3** components that are misapplied.

<!-- diagram from the module -->

```mermaid
flowchart TD
    n1["1. Intent classifier (Claude call)"]
    n2["2. Retrieval over #quot;Order Status Index#quot;"]
    n3["3. Retrieval over #quot;Product Manual Corpus#quot;"]
    n4["4. Agent loop with tool entry point: refund, cancel, update-address"]
    n5["5. (missing) Escalation path to human agent"]
    n6["6. Response composer (Claude call)"]
    n1 --> n2
    n1 --> n3
    n2 --> n4
    n3 --> n5
    n4 --> n6
    n5 --> n6
```

| *(#)* | *(Component, with a checkbox)* | *(Is selecting it correct?)* |
|---|---|---|
| 1 | Intent classifier (Claude call) | *(no)* |
| 2 | Retrieval over "Order Status Index" | *(yes)* |
| 3 | Retrieval over "Product Manual Corpus" | *(no)* |
| 4 | Agent loop with tool entry point: refund, cancel, update-address | *(yes)* |
| 5 | (missing) Escalation path to human agent | *(yes)* |
| 6 | Response composer (Claude call) | *(no)* |

*(Feedback)*

- *(Exactly the three correct components selected)* **You read the architecture cleanly.** The three problems are a retrieval index standing in for live state, an unguarded high-consequence tool loop, and a missing escalation path, the failures that most often sink a routing design.
- *(No correct selection, or two or more incorrect)* **N of 3 correct defects selected; M incorrect.** Re-read the reference-architectures lesson, especially retrieval-versus-live-state and the human-gate requirement. Then look for: data that should be a tool call, high-consequence tools without a gate, and no exception path.
- *(Otherwise)* **N of 3 correct defects selected; M incorrect.** The one most learners miss is the missing escalation path, it's easy to overlook because it isn't drawn. Re-check the design for live-state-via-retrieval, an unguarded tool loop, and the absent human route, then reselect.
- *(Skip for now)* **Skipped.** You can return to this from the recap, but the cumulative assembly assumes you can spot these misapplications on your own.
