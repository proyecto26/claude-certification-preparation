# API Mechanics and Application Design
> CCDV-F — Domain 2: Applications and Integration (33.1%) — largest domain

## Sub-areas

Understanding Requirements (3.4%) · Systems Life Cycle (2.8%) · **Claude API Mechanics (6.8%)** · **Software Engineering Foundations (7.4%)** · **Claude Application Design (8.6%)**

## Key tasks

- Know when to use **Message Batches API** (latency-tolerant, high-volume, cost-priority) vs. realtime Messages API
- Understand **streaming**, vision, thinking, and **prompt caching** in the API
- Know how Claude interprets instructions across interfaces: **Claude Code, Desktop, claude.ai, API, SDKs**

## Watch for

`batch API ≠ cheaper sync parallel calls` · session hygiene · schema design · third-party vendor integration · async programming patterns

## Sample Q Patterns

- **Batch vs. realtime:** overnight + cost-priority + non-urgent → **Message Batches API**; sync-parallel does not cut per-token cost
</content>
