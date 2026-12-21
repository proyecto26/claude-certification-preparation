# Claude Certified Architect – Professional

> 63 questions · 120 min · Passing score: 720/1000 · Exam code: CCAR-P

## Domain Weights

| Domain | Weight |
|--------|--------|
| 1. Solution Design & Architecture | 17% |
| 2. Claude Models, Prompting & Context Engineering | 13% |
| 3. Integration | 19% |
| 4. Evaluation, Testing & Optimization | 16% |
| 5. Governance, Safety & Risk Management | 14% |
| 6. Stakeholder Communication & Lifecycle Management | 14% |
| 7. Developer Productivity & Operational Enablement | 7% |

## Study Files

**In this folder (cert-specific):**
- `Solution-Design-and-Business-Alignment.md` — Domain 1
- `Prompt-Caching-and-Context-Optimization.md` — Domain 2
- `Integration-RAG-and-Protocol-Selection.md` — Domain 3
- `Evaluation-Testing-and-RAG-Debugging.md` — Domain 4
- `Regulatory-Compliance-and-Controls.md` — Domain 5
- `Stakeholder-Communication-and-Lifecycle.md` — Domain 6
- `Developer-Productivity-Overview.md` — Domain 7
- `Official_Anthropic_CCAR-P_Study_Guide.pdf` — full original guide

**In `../_Certified_General_Core/` (shared across certs):**
- `Agent-and-Workflow-Patterns.md` — Domain 1 (basics)
- `Prompting-Fundamentals.md` / `Context-Window-Management-Basics.md` / `Model-Selection-Fundamentals.md` — Domain 2 (basics)
- `Tools-and-MCP-Fundamentals.md` — Domain 3 (basics)
- `Output-Reliability-and-Hallucinations.md` — Domain 4 (basics)
- `Governance-Risk-and-Responsible-AI.md` — Domain 5 (basics)
- `Claude-Code-Fundamentals.md` — Domain 7 (basics)
</content>

---

## Domain 3 — Integration (19%)
**Key tasks:** RAG pipeline design, tool/agent config, auth/authz gaps, observability, protocol selection  
**Watch for:**
- **Least-privilege** = *remove* unneeded tools entirely, not log/monitor them
- **RAG pipeline:** choose chunking + indexing strategy to match data shape and query pattern
- **Connection protocols:** know when to use **MCP vs. API/CLI vs. agent-to-agent**
- **Progressive discovery vs. monolithic context** strategy trade-offs
- Evaluate **accuracy-latency trade-offs** and justify configuration decisions

---

## Domain 1 — Solution Design & Architecture (17%)
**Key tasks:** translate business problems, design end-to-end architectures, select patterns, multi-agent orchestration  
**Watch for:**
- Three architectural patterns: **workflow**, **agentic**, **augmented LLM**
- Architecture shape: **input → processing → output → feedback loops**
- Multi-agent **decomposition** for complex problem solving
- Align to business value pillars: **efficiency, transformation, productivity, cost, performance SLAs**

---

## Domain 4 — Evaluation, Testing & Optimization (16%)
**Key tasks:** define metrics, design eval datasets, A/B testing, diagnose failures, optimize cost/latency  
**Watch for:**
- **Confident-but-wrong after document refresh** → suspect retrieval/indexing (not model weights, not temperature)
- Core metrics: **accuracy, latency, cost, safety, security**
- Failure modes: **prompt failure, hallucinations, model mismatch**
- Optimization levers: **token usage, latency, cost-performance trade-offs**
- Use **mixed methodologies** for eval datasets

---

## Domain 5 — Governance, Safety & Risk Management (14%)
**Key tasks:** guardrails, risk/failure identification, human-in-the-loop, compliance, ethical AI  
**Watch for:**
- Regulations by name: **GDPR, HIPAA, FedRAMP**
- **Human-in-the-loop** validation as a design strategy
- Ethical AI terms: **bias, fairness, transparency**
- Distinguish detective controls (logging) from preventive controls (guardrails/removal)

---

## Domain 6 — Stakeholder Communication & Lifecycle Management (14%)
**Key tasks:** discovery/requirements, communicate trade-offs, SLA alignment, documentation, lifecycle phases  
**Watch for:**
- Full lifecycle: **discovery → design → handoff → monitoring → iteration**
- Managing **stakeholder feedback loops** and **expectation alignment including SLAs**
- Architect must document decisions *and* provide **implementation guidance**

---

## Domain 2 — Models, Prompting & Context Engineering (13%)
**Key tasks:** model selection trade-offs, system prompt design, prompt engineering techniques, token optimization, caching  
**Watch for:**
- **Prompt caching:** place *static* content (system prompt, policy docs) **before** dynamic content to maximize cache hits → reduces both latency and cost
- Techniques by name: **zero-shot, few-shot, chain-of-thought**
- **Skills** = reusable/modular prompt strategy
- Context window optimization = token management, not just truncation

---

## Domain 7 — Developer Productivity & Operational Enablement (7%)
**Key tasks:** configure Claude tools and environments (e.g., **Claude Code**), AI-assisted workflows, debugging support  
**Watch for:** Low weight — know Claude Code exists and what it enables; not a deep-dive domain.

---

## Sample Q Patterns
- **Least-privilege trap:** answer choices include logging/monitoring as "safe" options — correct answer always removes the unneeded capability entirely
- **Caching trap:** truncation (A) or model downgrade (B) are distractors; correct answer places static content first and enables **prompt caching**
- **RAG debug trap:** when symptoms appear *after a document refresh* with latency/model unchanged, the issue is **retrieval/indexing**, not model behavior
- Questions test **decision-making under constraints** (latency vs. cost vs. accuracy) — pick the option that directly addresses *both* stated concerns

