# Output Reliability and Hallucinations
> Shared across: CCAO-F (Domain 2), CCAR-P (Domain 4), CCDV-F (Domain 4 / Domain 6)

## Core concepts

- **Hallucinations** = confident-sounding but fabricated details (citations, subsection numbers, statistics)
- **Self-reported confidence is NOT a reliability signal** — always validate factual/compliance outputs against authoritative sources
- Human review is required before sharing outputs with regulated or compliance audiences
- Treat confident output with skepticism; use defensive parsing, response validation
- **Confident-but-wrong after document refresh** → suspect retrieval/indexing (not model weights, not temperature)

## Sample Q Patterns

- **Verification trap:** Claude sounds confident citing a specific detail → correct answer is always *verify against the authoritative source*, not trust the confidence or ask Claude to self-rate
- **RAG debug trap:** when symptoms appear *after a document refresh* with latency/model unchanged, the issue is **retrieval/indexing**, not model behavior
</content>
