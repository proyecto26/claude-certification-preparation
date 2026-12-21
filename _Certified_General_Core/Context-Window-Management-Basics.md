# Context Window Management Basics
> Shared across: CCAO-F (Domain 3), CCAR-F (Domain 5 — basic part), CCAR-P (Domain 2), CCDV-F (Domain 6)

## Core concepts

- Manage **context window limits** (when to restart, summarize, or persist)
- Context filling up → restart or summarize; don't keep stuffing a long conversation
- Context window optimization = token management, not just truncation
- Context management: **tool output pruning**, **compaction**, context isolation via subagents

## "Lost in the middle"

- Models reliably process beginning/end; place key findings at start + use section headers

## Watch for

- Context drift and bloat
- Prompt and instruction placement across system/user/assistant turns
</content>
