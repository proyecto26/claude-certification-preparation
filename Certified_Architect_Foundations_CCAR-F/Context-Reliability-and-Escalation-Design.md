# Context Reliability and Escalation Design
> CCAR-F — Domain 5: Context Management & Reliability (15%)
> (See also `_Certified_General_Core/Context-Window-Management-Basics.md` for basic context concepts shared with other certs)

## Key tasks

Preserve facts; escalation design; error propagation; long-session management

## Context preservation

- Extract transactional facts (amounts, dates, IDs) into a persistent **"case facts" block** outside summarized history
- Trim verbose tool outputs to relevant fields only (e.g., 5 fields from 40-field order lookup)

## Escalation triggers (explicit, not sentiment-based)

- Customer explicitly requests a human → honor **immediately**
- Policy is ambiguous or silent on the customer's request
- Agent cannot make meaningful progress
- Frustration/sentiment-based escalation = unreliable proxy for complexity

## Error propagation across agents

- Structured error context: failure type, attempted query, partial results, alternative approaches
- Generic status ("search unavailable") hides context → prevents intelligent recovery
- Anti-patterns: silently returning empty results as success OR terminating entire workflow on single failure

## Long-session / large codebase management

- Scratchpad files for persisting key findings across context boundaries
- Subagent delegation isolates verbose exploration; main agent preserves high-level coordination
- Structured state exports (manifests) enable crash recovery on resume

## Human review workflows

- Field-level confidence scores calibrated with labeled validation sets
- Stratified random sampling of high-confidence extractions for ongoing error rate measurement
- Segment accuracy by document type AND field — aggregate metrics (e.g., 97%) can mask poor segments
</content>
