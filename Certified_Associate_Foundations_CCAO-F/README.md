# Claude Certified Associate – Foundations

> 60 questions · 120 min · Passing score: 720/1000 · Exam code: CCAO-F

## Domain Weights

| Domain | Weight |
|--------|--------|
| 1. Prompting and Task Execution | 14% |
| 2. Output Evaluation and Validation | 21% |
| 3. Product and Model Selection | 12% |
| 4. Workflow Integration and Solution Design | 16% |
| 5. Configuration and Knowledge Management | 12% |
| 6. Governance, Risk, and Responsible Use | 15% |
| 7. Troubleshooting and Optimization | 10% |

## Study Files

**In this folder (cert-specific):**
- `Output-Format-and-Audience-Adaptation.md` — Domain 2
- `Product-Feature-Selection.md` — Domain 3
- `Workflow-Integration-and-Solution-Design.md` — Domain 4
- `Projects-and-Knowledge-Management.md` — Domain 5
- `Troubleshooting-and-Optimization.md` — Domain 7
- `Official_Anthropic_CCAO-F_Study_Guide.pdf` — full original guide

**In `../_Certified_General_Core/` (shared across certs):**
- `Prompting-Fundamentals.md` — Domain 1
- `Output-Reliability-and-Hallucinations.md` — Domain 2
- `Model-Selection-Fundamentals.md` — Domain 3
- `Context-Window-Management-Basics.md` — Domain 3
- `Governance-Risk-and-Responsible-AI.md` — Domain 6
</content>

---

## Domain 2 — Output Evaluation and Validation (21%)

**Key tasks:** Spot hallucinations, inconsistencies, and bias · Apply fact-checking · Know when to escalate for human review · Choose the right output format (artifact, inline, structured data) · Edit and adapt outputs for the intended audience

**Watch for:**
- **Hallucinations** = confident-sounding but fabricated details (citations, subsection numbers, statistics)
- **Self-reported confidence is NOT a reliability signal** — always validate factual/compliance outputs against authoritative sources
- Human review is required before sharing outputs with regulated or compliance audiences

---

## Domain 4 — Workflow Integration and Solution Design (16%)

**Key tasks:** Analyze requirements with Claude · Leverage Claude for research, planning, and process optimization · Integrate Claude into existing workflows to augment or redesign them · Communicate Claude's **value AND limitations** to stakeholders

**Watch for:**
- Questions on when to use Claude vs. when to escalate to an Architect or Developer
- Recognizing Claude as a workflow *augmentation* tool, not a replacement for domain expertise
- Identifying opportunities to redesign, not just automate, existing processes

---

## Domain 6 — Governance, Risk, and Responsible Use (15%)

**Key tasks:** Identify appropriate vs. inappropriate use cases · Apply **data sensitivity, regulatory, and privacy** controls · Follow organizational AI policies · Understand ethical implications

**Watch for:**
- **Anonymize/redact PII before uploading** — "instruct Claude not to retain data" does NOT satisfy a policy control
- Uploading regulated personal data as-is violates policy even for internal analysis
- Escalation to human review is the answer when ethical or regulatory risk is present

---

## Domain 1 — Prompting and Task Execution (14%)

**Key tasks:** Craft effective prompts · **Task decomposition** for complex requests · Iterate to improve quality · Adapt strategy by task type: analysis, research, drafting, brainstorming

**Watch for:**
- Breaking large tasks into sub-prompts (decomposition) is the correct approach for complex asks
- Iterating on a prompt is preferred over accepting a poor first output
- Different task types call for different prompting strategies — no one-size-fits-all

---

## Domain 5 — Configuration and Knowledge Management (12%)

**Key tasks:** Configure **Claude Projects** with system instructions and knowledge sources · Manage **connectors** (Google Drive, Gmail) · Create and maintain **system-level instructions** · Update configurations as knowledge evolves

**Watch for:**
- **Projects** = persistent, configured workspace with instructions + knowledge sources
- System instructions set behavior for all conversations in a Project
- Connectors link live external sources (Drive, Gmail) — distinct from uploaded static files

---

## Domain 3 — Product and Model Selection (12%)

**Key tasks:** Match features to task: **Projects, research mode, chat, artifacts** · Differentiate **Haiku / Sonnet / Opus** · Align model choice with cost, speed, quality trade-offs · Manage **context window limits** (when to restart, summarize, or persist)

**Watch for:**
- **Haiku** = fast, low-cost → high-volume, simple tasks
- **Opus** = most capable, highest cost → complex reasoning only
- **Sonnet** = balanced middle tier
- Always-use-Opus is a trap answer — wastes cost/latency budget on simple work
- Context filling up → restart or summarize; don't keep stuffing a long conversation

---

## Domain 7 — Troubleshooting and Optimization (10%)

**Key tasks:** Diagnose underperforming prompts or poor outputs · Adjust approach based on feedback · Optimize workflows for efficiency

**Watch for:**
- Root cause first: vague prompt → add specificity; wrong format → specify format explicitly
- Iterative refinement is the preferred path, not switching tools or models wholesale
- Workflow optimization = reduce steps, reuse configurations, standardize prompts

---

## Sample Q Patterns

- **Verification trap:** Claude sounds confident citing a specific detail → correct answer is always *verify against the authoritative source*, not trust the confidence or ask Claude to self-rate
- **Model selection:** High-volume + simple = lower-cost model; complex reasoning = premium model; "always use best model" is always wrong
- **Data privacy:** Regulated PII question → anonymize first, then proceed; "tell Claude not to store it" is never a valid control
- **Escalation:** When a task requires API design, enterprise architecture, or agentic systems → escalate to Architect/Developer, don't attempt as an Associate
