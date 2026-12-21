# Claude Certified Architect – Foundations

> 60 questions · 120 min · Passing score: 720/1000 · Exam code: CCAR-F

## Domain Weights

| Domain | Weight |
|--------|--------|
| 1. Agentic Architecture & Orchestration | 27% |
| 2. Tool Design & MCP Integration | 18% |
| 3. Claude Code Configuration & Workflows | 20% |
| 4. Prompt Engineering & Structured Output | 20% |
| 5. Context Management & Reliability | 15% |

## Study Files

**In this folder (cert-specific):**
- `Agentic-Orchestration-and-Sessions.md` — Domain 1
- `Tool-Design-and-MCP-Advanced.md` — Domain 2
- `Claude-Code-CI-and-Advanced-Config.md` — Domain 3
- `Structured-Output-and-Batch-API.md` — Domain 4
- `Context-Reliability-and-Escalation-Design.md` — Domain 5
- `Official_Anthropic_CCAR-F_Study_Guide.pdf` — full original guide

**In `../_Certified_General_Core/` (shared across certs):**
- `Agent-and-Workflow-Patterns.md` — Domain 1 (basics)
- `Tools-and-MCP-Fundamentals.md` — Domain 2 (basics)
- `Claude-Code-Fundamentals.md` — Domain 3 (basics)
- `Prompting-Fundamentals.md` — Domain 4 (basics)
- `Context-Window-Management-Basics.md` — Domain 5 (basics)
</content>

---

## Domain 1 — Agentic Architecture & Orchestration (27%)
**Key tasks:** Design agentic loops; orchestrate coordinator–subagent systems; use hooks; manage sessions

**Agentic loop control:**
- Continue loop when `stop_reason == "tool_use"`; terminate when `stop_reason == "end_turn"`
- Anti-patterns: parsing LLM text to decide termination, arbitrary iteration caps, checking assistant text content

**Multi-agent (coordinator–subagent):**
- Coordinator owns all routing, error handling, and information flow — subagents have **isolated context** (no automatic inheritance)
- `allowedTools` **must include `"Task"`** for a coordinator to spawn subagents
- Parallel execution: emit **multiple Task tool calls in a single coordinator response** (not across turns)
- Task decomp too narrow (e.g., only visual arts subtopics) = coordinator bug, not downstream agents

**Hooks (Agent SDK):**
- `PostToolUse` → normalize heterogeneous data (timestamps, status codes) before model sees results
- Tool call interception → block policy violations (e.g., refunds > $500) and redirect to escalation
- **Hooks > prompt instructions** when deterministic compliance is required (non-zero LLM failure rate)

**Session management:**
- `--resume <session-name>` → continue named session; inform agent about changed files
- `fork_session` → create parallel branches from shared analysis baseline
- Fresh session + injected summary > resumption when prior tool results are stale

---

## Domain 2 — Tool Design & MCP Integration (18%)
**Key tasks:** Write effective tool descriptions; structured errors; scope tools; configure MCP

**Tool descriptions:**
- Primary mechanism the LLM uses for tool selection — minimal descriptions → misrouting
- Include: input formats, example queries, edge cases, boundaries vs similar tools
- Too many tools (e.g., 18 vs 4–5) degrades selection reliability; scope each agent to its role only

**Structured errors (MCP `isError` flag):**
- Return: `errorCategory` (`transient` / `validation` / `permission`), `isRetryable` boolean, human-readable message
- Distinguish **access failures** (retry decision needed) vs **valid empty results** (successful query, no matches)
- Subagents handle transient failures locally; escalate only what they can't resolve (with partial results + what was tried)

**`tool_choice` options:**
- `"auto"` → model may return text instead of calling a tool
- `"any"` → model must call *some* tool (guarantees structured output)
- `{"type": "tool", "name": "extract_metadata"}` → forces a specific tool

**MCP server configuration:**
- Project scope: `.mcp.json` (version-controlled, shared with team)
- User scope: `~/.claude.json` (personal/experimental)
- Use `${ENV_VAR}` expansion in `.mcp.json` — never commit secrets
- MCP **resources** expose content catalogs (schemas, issue lists) to reduce exploratory tool calls

---

## Domain 3 — Claude Code Configuration & Workflows (20%)
**Key tasks:** CLAUDE.md hierarchy; rules; slash commands; skills; plan mode; CI integration

**CLAUDE.md hierarchy** (each level supplements, not replaces):
- User: `~/.claude/CLAUDE.md` — personal only, **not** shared via version control
- Project: `.claude/CLAUDE.md` or root `CLAUDE.md` — shared with team via git
- Directory: subdirectory `CLAUDE.md` files
- `@import` syntax for modular includes; `.claude/rules/` for topic-specific rule files

**Path-scoped rules (`.claude/rules/`):**
- YAML frontmatter `paths: ["**/*.test.tsx"]` → loads only when editing matching files
- Better than subdirectory CLAUDE.md when conventions span multiple directories (e.g., test files spread throughout)

**Commands & Skills:**
- `.claude/commands/` (project, version-controlled) vs `~/.claude/commands/` (personal)
- `.claude/skills/` with `SKILL.md` frontmatter options:
  - `context: fork` → runs in isolated sub-agent, **prevents context pollution**
  - `allowed-tools` → restricts tools during skill execution
  - `argument-hint` → prompts for required parameters if invoked without args

**Plan mode vs direct execution:**
- Plan mode: large-scale changes, multiple valid approaches, architectural decisions, multi-file
- Direct execution: single-file, well-scoped, clear stack trace
- Explore subagent → isolates verbose discovery, returns summary to main session

**CI/CD integration:**
- `-p` / `--print` → non-interactive mode (prevents pipeline hangs)
- `--output-format json` + `--json-schema` → machine-parseable structured output for inline PR comments
- Provide prior review findings in context; instruct Claude to report only new/unaddressed issues
- `/memory` → verify loaded memory files; `/compact` → reduce context in extended sessions

---

## Domain 4 — Prompt Engineering & Structured Output (20%)
**Key tasks:** Few-shot examples; tool_use with JSON schemas; batch API; multi-pass reviews

**Few-shot examples:**
- Most effective technique for consistent format and handling ambiguous cases
- 2–4 targeted examples showing *why* one action was chosen over plausible alternatives
- Demonstrate correct handling of varied document structures (inline citations vs bibliographies)

**Structured output via `tool_use`:**
- JSON schema via `tool_use` → eliminates **syntax** errors; does NOT prevent **semantic** errors (e.g., line items not summing to total)
- Nullable/optional fields → prevent model from fabricating values when info is absent
- Add `"unclear"` enum + `"other"` + detail string for extensible categorization

**Validation-retry loops:**
- Retry with error feedback: include original doc + failed extraction + specific error
- Retries work for format/structure errors; **ineffective when information is simply absent** from source

**Message Batches API:**
- 50% cost savings, up to 24h processing, **no guaranteed latency SLA**
- **No multi-turn tool calling** within a single batch request
- `custom_id` for correlating request/response pairs; resubmit only failed items by `custom_id`
- Use for: overnight reports, nightly analysis, weekly audits — **NOT** pre-merge blocking checks

**Multi-pass / independent review:**
- Same session = less effective (model retains reasoning context, won't question its own decisions)
- Per-file local passes + separate cross-file integration pass → avoids attention dilution

---

## Domain 5 — Context Management & Reliability (15%)
**Key tasks:** Preserve facts; escalation design; error propagation; long-session management

**Context preservation:**
- Extract transactional facts (amounts, dates, IDs) into a persistent **"case facts" block** outside summarized history
- Trim verbose tool outputs to relevant fields only (e.g., 5 fields from 40-field order lookup)
- **"Lost in the middle"** — models reliably process beginning/end; place key findings at start + use section headers

**Escalation triggers (explicit, not sentiment-based):**
- Customer explicitly requests a human → honor **immediately**
- Policy is ambiguous or silent on the customer's request
- Agent cannot make meaningful progress
- Frustration/sentiment-based escalation = unreliable proxy for complexity

**Error propagation across agents:**
- Structured error context: failure type, attempted query, partial results, alternative approaches
- Generic status ("search unavailable") hides context → prevents intelligent recovery
- Anti-patterns: silently returning empty results as success OR terminating entire workflow on single failure

**Long-session / large codebase management:**
- Scratchpad files for persisting key findings across context boundaries
- Subagent delegation isolates verbose exploration; main agent preserves high-level coordination
- Structured state exports (manifests) enable crash recovery on resume
- `/compact` to reduce context when it fills with verbose discovery output

**Human review workflows:**
- Field-level confidence scores calibrated with labeled validation sets
- Stratified random sampling of high-confidence extractions for ongoing error rate measurement
- Segment accuracy by document type AND field — aggregate metrics (e.g., 97%) can mask poor segments

---

## Sample Q Patterns

- **Programmatic enforcement always beats prompt-based** when a specific sequence is required for financial/critical ops — prompt instructions have non-zero failure rate
- **Root cause of incomplete multi-agent output is usually the coordinator's task decomposition**, not downstream agents that executed their (too-narrow) assignments correctly
- **Fix tool descriptions first** when misrouting occurs — it's the root cause; few-shot and routing layers are over-engineering for this problem
- **Match API to latency requirements**: synchronous for blocking (pre-merge checks), batch for non-blocking (overnight reports) — don't apply batch's 50% savings to blocking workflows
- **Multi-pass > single-pass** for large reviews; requiring developer PR splits or larger context windows don't fix attention dilution

