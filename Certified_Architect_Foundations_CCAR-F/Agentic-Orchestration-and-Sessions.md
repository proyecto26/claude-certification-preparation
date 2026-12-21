# Agentic Orchestration and Sessions
> CCAR-F — Domain 1: Agentic Architecture & Orchestration (27%)
> (See also `_Certified_General_Core/Agent-and-Workflow-Patterns.md` for basic workflow/agent concepts shared with other certs)

## Key tasks

Design agentic loops; orchestrate coordinator–subagent systems; use hooks; manage sessions

## Agentic loop control

- Continue loop when `stop_reason == "tool_use"`; terminate when `stop_reason == "end_turn"`
- Anti-patterns: parsing LLM text to decide termination, arbitrary iteration caps, checking assistant text content

## Multi-agent (coordinator–subagent)

- Coordinator owns all routing, error handling, and information flow — subagents have **isolated context** (no automatic inheritance)
- `allowedTools` **must include `"Task"`** for a coordinator to spawn subagents
- Parallel execution: emit **multiple Task tool calls in a single coordinator response** (not across turns)
- Task decomp too narrow (e.g., only visual arts subtopics) = coordinator bug, not downstream agents

## Hooks (Agent SDK)

- `PostToolUse` → normalize heterogeneous data (timestamps, status codes) before model sees results
- Tool call interception → block policy violations (e.g., refunds > $500) and redirect to escalation
- **Hooks > prompt instructions** when deterministic compliance is required (non-zero LLM failure rate)

## Session management

- `--resume <session-name>` → continue named session; inform agent about changed files
- `fork_session` → create parallel branches from shared analysis baseline
- Fresh session + injected summary > resumption when prior tool results are stale

## Sample Q Patterns

- **Programmatic enforcement always beats prompt-based** when a specific sequence is required for financial/critical ops — prompt instructions have non-zero failure rate
- **Root cause of incomplete multi-agent output is usually the coordinator's task decomposition**, not downstream agents that executed their (too-narrow) assignments correctly
</content>
