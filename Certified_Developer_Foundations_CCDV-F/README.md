# Claude Certified Developer – Foundations

> 53 questions · 120 min · Passing score: 720/1000 · Exam code: CCDV-F

## Domain Weights

| Domain | Weight |
|--------|--------|
| 1. Agents and Workflows | 14.7% |
| 2. Applications and Integration | 33.1% |
| 3. Claude Code | 3.1% |
| 4. Eval, Testing, and Debugging | 2.6% |
| 5. Model Selection and Optimization | 16.8% |
| 6. Prompt and Context Engineering | 11.0% |
| 7. Security and Safety | 8.1% |
| 8. Tools and MCPs | 10.6% |

## Study Files

**In this folder (cert-specific):**
- `Agent-Construction-and-Frameworks.md` — Domain 1
- `API-Mechanics-and-Application-Design.md` — Domain 2
- `Configuration-Management-and-SDLC.md` — Domain 2
- `Claude-Code-Modes.md` — Domain 3
- `Debugging-and-Trace-Analysis.md` — Domain 4
- `LLM-Fundamentals-and-Thinking-Modes.md` — Domain 5
- `Prompt-Placement-and-Output-Validation.md` — Domain 6
- `Prompt-Injection-and-Technical-Security.md` — Domain 7
- `MCP-Server-Authoring-and-Tool-Tradeoffs.md` — Domain 8
- `Official_Anthropic_CCDV-F_Study__Guide.pdf` — full original guide

**In `../_Certified_General_Core/` (shared across certs):**
- `Agent-and-Workflow-Patterns.md` — Domain 1 (basics)
- `Claude-Code-Fundamentals.md` — Domain 3 (basics)
- `Model-Selection-Fundamentals.md` — Domain 5 (basics)
- `Prompting-Fundamentals.md` / `Output-Reliability-and-Hallucinations.md` — Domain 6 (basics)
- `Governance-Risk-and-Responsible-AI.md` — Domain 7 (basics)
- `Tools-and-MCP-Fundamentals.md` — Domain 8 (basics)
</content>

---

## Domain 2 – Applications and Integration (33.1%)

**Sub-areas:** Understanding Requirements (3.4%) · Systems Life Cycle (2.8%) · **Claude API Mechanics (6.8%)** · **Software Engineering Foundations (7.4%)** · **Claude Application Design (8.6%)** · Configuration Management (4.1%)

**Key tasks:**
- Know when to use **Message Batches API** (latency-tolerant, high-volume, cost-priority) vs. realtime Messages API
- Understand **streaming**, vision, thinking, and **prompt caching** in the API
- Know how Claude interprets instructions across interfaces: **Claude Code, Desktop, claude.ai, API, SDKs**
- Configuration: **CLAUDE.md**, **settings.json**, model version pinning, prompt versioning, plugin dependencies

**Watch for:** `batch API ≠ cheaper sync parallel calls` · session hygiene · schema design · third-party vendor integration · async programming patterns

---

## Domain 5 – Model Selection and Optimization (16.8%)

**Sub-areas:** LLM Fundamentals (5.2%) · **Technical Fundamentals (6.1%)** · Model Selection & Tradeoffs (2.7%) · Cost & Token Management (2.8%)

**Key tasks:**
- Tokens, context windows, sampling, non-determinism, next-token generation
- Model modes: **fast mode**, **extended thinking**, **adaptive thinking**, effort levels
- **Opus vs. Sonnet vs. Haiku**: quality/latency/cost tradeoffs; know which supports adaptive thinking
- Prompting basics: **zero-shot, single-shot, multi-shot**
- Cost control: **prompt caching**, **cache checkpointing**, token budgeting, cost modeling

**Watch for:** Breaking behavior changes across model releases · SDK wrapping REST APIs · websockets

---

## Domain 1 – Agents and Workflows (14.7%)

**Sub-areas:** Agent Architecture (4.5%) · **Agent Construction with Claude (5.3%)** · Agent Patterns & Frameworks (4.9%)

**Key tasks:**
- Workflow vs. agent decision criteria; **manager/supervisor hierarchies**; subagent roles
- Build agents with: **Claude Agent SDK**, custom agent loops/harnesses
- Deployment: **self-hosted vs. Anthropic-hosted** managed agents
- **Hooks** for deterministic actions in agent pipelines
- Frameworks: **Strands, LangGraph, PydanticAI** — know each at a conceptual level

**Watch for:** tool-use loops · memory and context-window management in agents · when subagents improve execution

---

## Domain 6 – Prompt and Context Engineering (11.0%)

**Sub-areas:** Context Engineering (3.8%) · **Prompt Engineering (4.6%)** · Output Handling (2.6%)

**Key tasks:**
- Prompt placement: **system prompt vs. user turn** — know which is trusted/authoritative
- Few-shot examples, instruction clarity, output constraints, input sanitization, iterative refinement
- Context management: **tool output pruning**, **compaction**, context isolation via subagents
- Output: **structured output patterns**, defensive parsing, response validation; treat confident output with skepticism

**Watch for:** context drift and bloat · prompt and instruction placement across system/user/assistant turns

---

## Domain 8 – Tools and MCPs (10.6%)

**Sub-areas:** **Tool Implementation (4.4%)** · MCP Server Development (2.1%) · **Agentic Customization (4.1%)**

**Key tasks:**
- Tool use / function calling: write good **tool descriptions**, handle errors, choose client-side vs. server-side
- **Approval patterns** (when to require human confirmation before tool execution)
- **MCP server**: authoring, deployment, resources/tools/prompts, communication patterns — **stdio vs. sockets**, client vs. server roles
- Tradeoffs: **built-in tools vs. custom tools vs. Skills vs. MCPs** — reusability and maintenance are key differentiators

**Watch for:** MCP = reusable, independently maintained; built-in tools ≠ access to arbitrary internal APIs

---

## Domain 7 – Security and Safety (8.1%)

**Key tasks:**
- **Prompt injection**: isolate untrusted input from trusted instructions; use **hooks/guardrails** to block sensitive actions
- Jailbreak defense, PII handling, data leakage prevention
- **Least-privilege** design; guardrail layering; content policy
- **Hooks** for safety controls (separate sub-area with 1.0% weight — likely ≈1 question)
- Secrets/API key management; identity validation; access level verification

**Watch for:** Temperature does NOT prevent injection · larger/smaller models are not security controls

---

## Domain 3 – Claude Code (3.1%) · Domain 4 – Eval & Debugging (2.6%)

**Claude Code:** Core components — **Rules, Skills, Commands, Agents, Agent Memory** · CLAUDE.md hierarchy · settings.json · headless mode, streaming mode, auto-mode · built-in and custom slash commands

**Eval & Debugging:** Identify error type → choose recovery strategy → **trace analysis** to isolate whether failure is in the **integration layer vs. model output** · structured output validation

---

## Sample Q Patterns

- **Batch vs. realtime:** overnight + cost-priority + non-urgent → **Message Batches API**; sync-parallel does not cut per-token cost
- **Prompt injection:** untrusted content isolation + hooks/guardrails beats any model-level fix (temperature or model size are wrong answers)
- **Tool reusability:** shared across multiple apps + maintained independently → **MCP server**; pasting data or hard-coding into prompts are wrong
- **Tradeoff questions:** always tie Opus → quality, Haiku → speed/cost, Sonnet → balanced; confirm adaptive thinking support per model
