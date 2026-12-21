# Claude Certified Developer – Professional Prep Courses

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional (Partner Academy; course pages read signed out)

Validates the ability to run Claude-powered applications and agents in production at scale: orchestrating durable multi-agent systems, engineering reliable integrations and retrieval, instrumenting and monitoring quality and cost, diagnosing complex failures and leading incident response, building evaluations that gate releases, optimizing cost and latency across a fleet, securing tool-using agents with layered defenses, and operating fleets of coding agents.

The exam covers eight domains: advanced agent architecture and orchestration; production integration, reliability, and knowledge grounding; observability and production monitoring; advanced debugging and incident response; evaluation engineering and quality assurance; cost and latency optimization at scale; runtime guardrails and production security; and agent fleet operations for software delivery. Questions present realistic production scenarios that call for analysis and tradeoff judgment rather than recall, and are anchored to Claude — not to generic LLM operations.

## What it validates

The knowledge and skills to:

- Orchestrate durable multi-agent systems and evolve architectures from production evidence
- Keep high-volume Claude integrations and retrieval pipelines reliable through failures, migrations, and model changes
- Instrument Claude systems and monitor for regressions, drift, and cost anomalies
- Isolate the cause of complex multi-agent failures and lead incident response
- Build evaluation systems, calibrate LLM-as-judge evaluators, and gate releases on them
- Reduce cost and latency at fleet scale without sacrificing quality
- Defend tool-using agents with layered guardrails, prompt-injection defenses, and least-privilege identity
- Choose the patterns and controls for operating fleets of coding agents

## Learning objectives

By the end of these courses, you'll be able to:

- Send an API request, choose a model, and build the agent loop by hand
- Make tool use reliable, responsive, and cheaper to run
- Delegate work to subagents that finish on time and report back clearly
- Package repeated procedures as Skills and share them with a team
- Steer, configure, automate, and verify long Claude Code sessions, with hooks for the rules that can't be skipped
- Choose the settings that shape a Claude Enterprise rollout: structure and identity, access, governance, spend, and visibility
- Prepare a team to work with agents as part of the team

## Prerequisites

The Claude Developer - Foundations certification is recommended but not required; Foundations-level knowledge is assumed.

## Who it's for

Experienced engineers who own Claude-powered systems in production and are accountable for their reliability, quality, cost, and security — senior and staff software engineers, platform and site reliability engineers, and solutions engineers.

## Courses

Each course is a Partner Academy course built from public Claude Academy lessons. Each lesson links to its saved copy in this repo and to the public page.

### 1. Production Integration, Reliability, and Knowledge Grounding

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional/production-integration-reliability-and-knowledge-grounding · 13 Minutes

Keep high-volume Claude integrations and retrieval pipelines reliable through failures, migrations, and model changes.

Part of the prep for the Claude Certified Developer – Professional certification, for experienced engineers who operate Claude-powered applications and agents in production at scale.

**What this exam domain covers**
- Keep high-volume Claude integrations and retrieval pipelines reliable through failures, migrations, and model changes

**Prerequisites**
- The Claude Developer - Foundations certification is recommended but not required; Foundations-level knowledge is assumed.

**Curriculum**

1. [Web search: Answers from the sites you trust](../tool-use-with-the-messages-api/06-web-search.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/web-search)
2. [CI/CD integration and deployment](../ai-native-sdlc-playbook/12-ci-cd-integration-and-deployment.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/ci-cd-integration-and-deployment)

### 2. Advanced Agent Architecture and Orchestration

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional/advanced-agent-architecture-and-orchestration · 109 Minutes

Orchestrate durable multi-agent systems and evolve architectures from production evidence.

Part of the prep for the Claude Certified Developer – Professional certification, for experienced engineers who operate Claude-powered applications and agents in production at scale.

**What this exam domain covers**
- Orchestrate durable multi-agent systems and evolve architectures from production evidence

**Prerequisites**
- The Claude Developer - Foundations certification is recommended but not required; Foundations-level knowledge is assumed.

**Curriculum**

1. [What are subagents?](../introduction-to-subagents/01-what-are-subagents.md) · [public page](https://academy.claude.com/courses/introduction-to-subagents/what-are-subagents)
2. [Designing effective subagents](../introduction-to-subagents/03-designing-effective-subagents.md) · [public page](https://academy.claude.com/courses/introduction-to-subagents/designing-effective-subagents)
3. [Using subagents effectively](../introduction-to-subagents/04-using-subagents-effectively.md) · [public page](https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively)
4. [What is tool use?](../claude-platform-101/05-what-is-tool-use.md) · [public page](https://academy.claude.com/courses/claude-platform-101/what-is-tool-use)
5. [What are managed agents?](../claude-platform-101/11-what-are-managed-agents.md) · [public page](https://academy.claude.com/courses/claude-platform-101/what-are-managed-agents)
6. [Building your first managed agent](../claude-platform-101/12-building-your-first-managed-agent.md) · [public page](https://academy.claude.com/courses/claude-platform-101/building-your-first-managed-agent)
7. [Context management](../claude-platform-101/10-context-management.md) · [public page](https://academy.claude.com/courses/claude-platform-101/context-management)
8. [How context affects Claude's performance and cost](../professional-path-tutorials/07-parametric-memory-and-context.md) · [public page](https://academy.claude.com/tutorials/parametric-memory-and-context)
9. [Sharing skills](../introduction-to-agent-skills/05-sharing-skills.md) · [public page](https://academy.claude.com/courses/introduction-to-agent-skills/sharing-skills)
10. [Validating skills for plugins](../introduction-to-claude-cowork/12-validating-skills-for-plugins.md) · [public page](https://academy.claude.com/courses/introduction-to-claude-cowork/validating-skills-for-plugins)
11. [Skills as institutional knowledge](../ai-native-sdlc-playbook/06-skills-as-institutional-knowledge.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge)
12. [Plugins](../claude-code-in-action/09-plugins.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/plugins)

### 3. Observability and Production Monitoring

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional/observability-and-production-monitoring · 29 Minutes

Instrument Claude systems and monitor for regressions, drift, and cost anomalies.

Part of the prep for the Claude Certified Developer – Professional certification, for experienced engineers who operate Claude-powered applications and agents in production at scale.

**What this exam domain covers**
- Instrument Claude systems and monitor for regressions, drift, and cost anomalies

**Prerequisites**
- The Claude Developer - Foundations certification is recommended but not required; Foundations-level knowledge is assumed.

**Curriculum**

1. [Visibility: what you can measure](../deploying-claude-enterprise-with-confidence/11-visibility-what-you-can-measure.md) · [public page](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/visibility-what-you-can-measure)
2. [Closing the loop on metrics](../ai-native-sdlc-playbook/13-closing-the-loop-on-metrics.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/closing-the-loop-on-metrics)
3. [Managing spend](../deploying-claude-enterprise-with-confidence/10-managing-spend.md) · [public page](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/managing-spend)

### 4. Evaluation Engineering and Quality Assurance

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional/evaluation-engineering-and-quality-assurance · 14 Minutes

Build evaluation systems, calibrate LLM-as-judge evaluators, and gate releases on them.

Part of the prep for the Claude Certified Developer – Professional certification, for experienced engineers who operate Claude-powered applications and agents in production at scale.

**What this exam domain covers**
- Build evaluation systems, calibrate LLM-as-judge evaluators, and gate releases on them

**Prerequisites**
- The Claude Developer - Foundations certification is recommended but not required; Foundations-level knowledge is assumed.

**Curriculum**

1. [Continuous evals in CI](../ai-native-sdlc-playbook/09-continuous-evals-in-ci.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/continuous-evals-in-ci)
2. [Creating tools that Claude picks](../tool-use-with-the-messages-api/01-creating-tools-that-claude-picks.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/creating-tools-that-claude-picks)

### 5. Runtime Guardrails and Production Security

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional/runtime-guardrails-and-production-security · 79 Minutes

Defend tool-using agents with layered guardrails, prompt-injection defenses, and least-privilege identity.

Part of the prep for the Claude Certified Developer – Professional certification, for experienced engineers who operate Claude-powered applications and agents in production at scale.

**What this exam domain covers**
- Defend tool-using agents with layered guardrails, prompt-injection defenses, and least-privilege identity

**Prerequisites**
- The Claude Developer - Foundations certification is recommended but not required; Foundations-level knowledge is assumed.

**Curriculum**

1. [Hooks (Claude Code 101)](../claude-code-101/12-hooks.md) · [public page](https://academy.claude.com/courses/claude-code-101/hooks)
2. [Hooks](../claude-code-in-action/05-hooks.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/hooks)
3. [Hooks as approval gates](../ai-native-sdlc-playbook/11-hooks-as-approval-gates.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates)
4. [Permission modes](../claude-code-in-action/04-permission-modes.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/permission-modes)
5. [Trust it: Verifying unsupervised runs](../claude-code-in-action/08-trust-it-verifying-unsupervised-runs.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs)
6. [MCP](../claude-platform-101/09-mcp.md) · [public page](https://academy.claude.com/courses/claude-platform-101/mcp)
7. [Connectors](../deploying-claude-enterprise-with-confidence/07-connectors.md) · [public page](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/connectors)
8. [Claude Tag admin guide](../professional-path-tutorials/01-claude-tag-admin-guide.md) · [public page](https://academy.claude.com/tutorials/claude-tag-admin-guide)
9. [How is a multiplayer agent different from traditional AI tools?](../building-effective-human-agent-teams/02-how-multiplayer-agents-differ.md) · [public page](https://academy.claude.com/courses/building-effective-human-agent-teams/how-multiplayer-agents-differ)

### 6. Advanced Debugging and Incident Response

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional/advanced-debugging-and-incident-response · 40 Minutes

Isolate the cause of complex multi-agent failures and lead incident response.

Part of the prep for the Claude Certified Developer – Professional certification, for experienced engineers who operate Claude-powered applications and agents in production at scale.

**What this exam domain covers**
- Isolate the cause of complex multi-agent failures and lead incident response

**Prerequisites**
- The Claude Developer - Foundations certification is recommended but not required; Foundations-level knowledge is assumed.

**Curriculum**

1. [Triage on-call alerts and diagnose incidents](../professional-path-tutorials/02-triage-on-call-alerts-and-diagnose-incidents.md) · [public page](https://academy.claude.com/use-cases/triage-on-call-alerts-and-diagnose-incidents)
2. [Triage escalations automatically and alert a person only for a P1](../professional-path-tutorials/03-watch-the-escalations-channel-and-page-only-for-p1.md) · [public page](https://academy.claude.com/use-cases/watch-the-escalations-channel-and-page-only-for-p1)
3. [Draft the incident postmortem](../professional-path-tutorials/04-incident-postmortem.md) · [public page](https://academy.claude.com/use-cases/incident-postmortem)
4. [Support incident postmortem](../professional-path-tutorials/05-support-incident-postmortem.md) · [public page](https://academy.claude.com/use-cases/support-incident-postmortem)

### 7. Agent Fleet Operations for Software Delivery

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional/agent-fleet-operations-for-software-delivery · 52 Minutes

Choose the patterns and controls for operating fleets of coding agents.

Part of the prep for the Claude Certified Developer – Professional certification, for experienced engineers who operate Claude-powered applications and agents in production at scale.

**What this exam domain covers**
- Choose the patterns and controls for operating fleets of coding agents

**Prerequisites**
- The Claude Developer - Foundations certification is recommended but not required; Foundations-level knowledge is assumed.

**Curriculum**

1. [Parallel sessions and subagents](../ai-native-sdlc-playbook/07-parallel-sessions-and-subagents.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents)
2. [Give Claude a feedback loop](../ai-native-sdlc-playbook/08-give-claude-a-feedback-loop.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop)
3. [AI in the PR review loop](../ai-native-sdlc-playbook/10-ai-in-the-pr-review-loop.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/ai-in-the-pr-review-loop)
4. [GitHub Actions and Code Review](../claude-code-in-action/07-github-actions-and-code-review.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/github-actions-and-code-review)
5. [Scheduled tasks and headless](../claude-code-in-action/06-routines-and-headless.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/routines-and-headless)
6. [Steering long sessions](../claude-code-in-action/01-steering-long-sessions.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/steering-long-sessions)
7. [Governing customizations](../deploying-claude-enterprise-with-confidence/08-governing-customizations.md) · [public page](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/governing-customizations)
8. [Put recurring work on a schedule](../introduction-to-claude-tag/08-put-recurring-work-on-a-schedule.md) · [public page](https://academy.claude.com/courses/introduction-to-claude-tag/put-recurring-work-on-a-schedule)

### 8. Cost and Latency Optimization at Scale

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-developer-professional/cost-and-latency-optimization-at-scale · 58 Minutes

Reduce cost and latency at fleet scale without sacrificing quality.

Part of the prep for the Claude Certified Developer – Professional certification, for experienced engineers who operate Claude-powered applications and agents in production at scale.

**What this exam domain covers**
- Reduce cost and latency at fleet scale without sacrificing quality

**Prerequisites**
- The Claude Developer - Foundations certification is recommended but not required; Foundations-level knowledge is assumed.

**Curriculum**

1. [Choosing the right model](../claude-platform-101/03-choosing-the-right-model.md) · [public page](https://academy.claude.com/courses/claude-platform-101/choosing-the-right-model)
2. [Choosing the right effort level in Claude Code](../professional-path-tutorials/06-choosing-the-right-effort-level-in-claude-code.md) · [public page](https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code)
3. [What is thinking?](../claude-platform-101/06-what-is-thinking.md) · [public page](https://academy.claude.com/courses/claude-platform-101/what-is-thinking)
4. [Cut the cost of tool-heavy workflows](../tool-use-with-the-messages-api/08-cut-the-cost-of-tool-heavy-workflows.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/cut-the-cost-of-tool-heavy-workflows)
5. [Parallel tool calling: Cut the latency](../tool-use-with-the-messages-api/03-parallel-tool-calling.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/parallel-tool-calling)
6. [Streaming tool calls: No more frozen spinners](../tool-use-with-the-messages-api/04-streaming-tool-calls.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/streaming-tool-calls)

## Resources by exam domain

From the path page's "Exam domain" view (resources listed for each domain).

### Production Integration, Reliability, and Knowledge Grounding

**Why can you get a 429 when you're under your limit?**

- Docs: [Rate limits](https://platform.claude.com/docs/en/api/rate-limits) — Claude Platform docs
- Docs: [Claude API errors](https://platform.claude.com/docs/en/api/errors) — Claude Platform docs

**How do you recover from an interrupted stream?**

- Docs: [Streaming messages](https://platform.claude.com/docs/en/build-with-claude/streaming) — Claude Platform docs

**How do you stream a tool call?**

- Lesson: [Streaming tool calls: No more frozen spinners](../tool-use-with-the-messages-api/04-streaming-tool-calls.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/streaming-tool-calls) — Cost and Latency Optimization at Scale

**How do you improve retrieval in a RAG system?**

- Article: [Contextual retrieval in AI systems](https://www.anthropic.com/engineering/contextual-retrieval) — Anthropic
- Code: [Enhancing RAG with contextual retrieval](https://platform.claude.com/cookbook/capabilities-contextual-embeddings-guide) — Claude Cookbook
- Code: [Retrieval augmented generation](https://platform.claude.com/cookbook/capabilities-retrieval-augmented-generation-guide) — Claude Cookbook

**How do you get Claude to cite your own content?**

- Docs: [Search results](https://platform.claude.com/docs/en/build-with-claude/search-results) — Claude Platform docs
- Docs: [Citations](https://platform.claude.com/docs/en/build-with-claude/citations) — Claude Platform docs
- Docs: [Reduce hallucinations](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) — Claude Platform docs

### Advanced Agent Architecture and Orchestration

**How does a lead agent delegate to other agents?**

- Lesson: [Designing effective subagents](../introduction-to-subagents/03-designing-effective-subagents.md) · [public page](https://academy.claude.com/courses/introduction-to-subagents/designing-effective-subagents) — Advanced Agent Architecture and Orchestration
- Article: [How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) — Anthropic
- Docs: [Multiagent orchestration](https://platform.claude.com/docs/en/managed-agents/multiagent-orchestration) — Claude Platform docs

**How does an agent keep working across context windows?**

- Article: [Effective harnesses for long-running agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents) — Anthropic
- Code: [Context engineering: memory, compaction, and tool clearing](https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools) — Claude Cookbook
- Talk: [Memory and dreaming for self-learning agents](https://claude.com/code-with-claude/session/sf-memory-and-dreaming-for-self-learning-agents) — Code w/ Claude 2026

**What are Managed Agents, and how do you build one?**

- Lesson: [Building your first managed agent](../claude-platform-101/12-building-your-first-managed-agent.md) · [public page](https://academy.claude.com/courses/claude-platform-101/building-your-first-managed-agent) — Advanced Agent Architecture and Orchestration
- Article: [The evolution of agentic surfaces: building with Claude Managed Agents](https://claude.com/blog/building-with-claude-managed-agents) — Claude blog
- Lesson: [What are managed agents?](../claude-platform-101/11-what-are-managed-agents.md) · [public page](https://academy.claude.com/courses/claude-platform-101/what-are-managed-agents) — Advanced Agent Architecture and Orchestration

**How do you share a skill across a team?**

- Lesson: [Sharing skills](../introduction-to-agent-skills/05-sharing-skills.md) · [public page](https://academy.claude.com/courses/introduction-to-agent-skills/sharing-skills) — Advanced Agent Architecture and Orchestration
- Article: [Equipping agents with Agent Skills](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills) — Anthropic

**When should you use a subagent?**

- Lesson: [What are subagents?](../introduction-to-subagents/01-what-are-subagents.md) · [public page](https://academy.claude.com/courses/introduction-to-subagents/what-are-subagents) — Advanced Agent Architecture and Orchestration
- Lesson: [Using subagents effectively](../introduction-to-subagents/04-using-subagents-effectively.md) · [public page](https://academy.claude.com/courses/introduction-to-subagents/using-subagents-effectively) — Advanced Agent Architecture and Orchestration

**How does Claude use tools, MCP and web search?**

- Lesson: [What is tool use?](../claude-platform-101/05-what-is-tool-use.md) · [public page](https://academy.claude.com/courses/claude-platform-101/what-is-tool-use) — Advanced Agent Architecture and Orchestration
- Lesson: [MCP](../claude-platform-101/09-mcp.md) · [public page](https://academy.claude.com/courses/claude-platform-101/mcp) — Runtime Guardrails and Production Security
- Lesson: [Web search: Answers from the sites you trust](../tool-use-with-the-messages-api/06-web-search.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/web-search) — Production Integration, Reliability, and Knowledge Grounding

**How do you get Claude to pick the right tool?**

- Lesson: [Creating tools that Claude picks](../tool-use-with-the-messages-api/01-creating-tools-that-claude-picks.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/creating-tools-that-claude-picks) — Evaluation Engineering and Quality Assurance

**How do you check a skill before you share it?**

- Lesson: [Validating skills for plugins](../introduction-to-claude-cowork/12-validating-skills-for-plugins.md) · [public page](https://academy.claude.com/courses/introduction-to-claude-cowork/validating-skills-for-plugins) — Advanced Agent Architecture and Orchestration

### Observability and Production Monitoring

**How do you trace requests and agent runs?**

- Docs: [OpenTelemetry tracing for the Claude API](https://platform.claude.com/docs/en/manage-claude/opentelemetry) — Claude Platform docs
- Code: [Trace Claude API requests and Managed Agents sessions with OpenTelemetry](https://platform.claude.com/cookbook/observability-opentelemetry-tracing) — Claude Cookbook
- Article: [Trace agents with OpenTelemetry on the Claude Platform](https://claude.com/resources/articles/agent-observability-on-the-claude-platform) — Claude resources
- Docs: [Observability with OpenTelemetry (Agent SDK)](https://code.claude.com/docs/en/agent-sdk/observability) — Claude Code docs

**How do you monitor Claude Code usage?**

- Docs: [Monitoring](https://code.claude.com/docs/en/monitoring-usage) — Claude Code docs

**What records can a Claude Enterprise admin keep?**

- Lesson: [Visibility: what you can measure](../deploying-claude-enterprise-with-confidence/11-visibility-what-you-can-measure.md) · [public page](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/visibility-what-you-can-measure) — Observability and Production Monitoring

**How do you use production metrics to decide what to work on next?**

- Lesson: [Closing the loop on metrics](../ai-native-sdlc-playbook/13-closing-the-loop-on-metrics.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/closing-the-loop-on-metrics) — Observability and Production Monitoring

### Evaluation Engineering and Quality Assurance

**How do you catch drift in production?**

- Lesson: [Evals in production: CI, batch, and drift](https://academy.claude.com/courses/introduction-to-evals/evals-in-production) — Introduction to evals

**How do you run evals in CI?**

- Lesson: [Continuous evals in CI](../ai-native-sdlc-playbook/09-continuous-evals-in-ci.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/continuous-evals-in-ci) — Evaluation Engineering and Quality Assurance

**How do you evaluate an agent whose results vary between runs?**

- Article: [Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) — Anthropic
- Article: [Infrastructure noise in agentic coding evals](https://www.anthropic.com/engineering/infrastructure-noise) — Anthropic

**How do you evaluate an agent's tools?**

- Code: [Tool evaluation](https://platform.claude.com/cookbook/tool-evaluation-tool-evaluation) — Claude Cookbook
- Article: [Writing effective tools for AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents) — Anthropic

### Runtime Guardrails and Production Security

**How do you isolate an agent in production?**

- Docs: [Securely deploying AI agents](https://code.claude.com/docs/en/agent-sdk/secure-deployment) — Claude Code docs
- Docs: [Hosting the Agent SDK](https://code.claude.com/docs/en/agent-sdk/hosting) — Claude Code docs
- Article: [How we contain Claude across products](https://www.anthropic.com/engineering/how-we-contain-claude) — Anthropic

**How do you protect an agent from prompt injection?**

- Docs: [Mitigate jailbreaks and prompt injections](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/mitigate-jailbreaks) — Claude Platform docs
- Article: [CISO's guide to agentic AI](https://claude.com/blog/ciso-guide-to-agentic-ai) — Claude blog

**How do you require a person's approval before an action?**

- Lesson: [Hooks as approval gates](../ai-native-sdlc-playbook/11-hooks-as-approval-gates.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/hooks-as-approval-gates) — Runtime Guardrails and Production Security
- Lesson: [Hooks](../claude-code-in-action/05-hooks.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/hooks) — Runtime Guardrails and Production Security
- Lesson: [Permission modes](../claude-code-in-action/04-permission-modes.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/permission-modes) — Runtime Guardrails and Production Security
- Lesson: [Hooks (Claude Code 101)](../claude-code-101/12-hooks.md) · [public page](https://academy.claude.com/courses/claude-code-101/hooks) — Runtime Guardrails and Production Security

**How do you control connectors, skills and plugins across an organization?**

- Lesson: [Governing customizations](../deploying-claude-enterprise-with-confidence/08-governing-customizations.md) · [public page](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/governing-customizations) — Agent Fleet Operations for Software Delivery
- Lesson: [Connectors](../deploying-claude-enterprise-with-confidence/07-connectors.md) · [public page](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/connectors) — Runtime Guardrails and Production Security

**What changes when an agent has its own identity and access?**

- Lesson: [How is a multiplayer agent different from traditional AI tools?](../building-effective-human-agent-teams/02-how-multiplayer-agents-differ.md) · [public page](https://academy.claude.com/courses/building-effective-human-agent-teams/how-multiplayer-agents-differ) — Runtime Guardrails and Production Security

### Advanced Debugging and Incident Response

**How do you find the root cause of a quality problem?**

- Article: [An update on Claude Code quality reports](https://www.anthropic.com/engineering/april-23-postmortem) — Anthropic
- Article: [A postmortem of three recent issues](https://www.anthropic.com/engineering/a-postmortem-of-three-recent-issues) — Anthropic

**How do you use Claude to triage alerts?**

- Lesson: [Triage on-call alerts and diagnose incidents](../professional-path-tutorials/02-triage-on-call-alerts-and-diagnose-incidents.md) · [public page](https://academy.claude.com/use-cases/triage-on-call-alerts-and-diagnose-incidents) — Advanced Debugging and Incident Response
- Lesson: [Triage escalations automatically and alert a person only for a P1](../professional-path-tutorials/03-watch-the-escalations-channel-and-page-only-for-p1.md) · [public page](https://academy.claude.com/use-cases/watch-the-escalations-channel-and-page-only-for-p1) — Advanced Debugging and Incident Response

**How do you write an incident postmortem?**

- Lesson: [Draft the incident postmortem](../professional-path-tutorials/04-incident-postmortem.md) · [public page](https://academy.claude.com/use-cases/incident-postmortem) — Advanced Debugging and Incident Response
- Lesson: [Support incident postmortem](../professional-path-tutorials/05-support-incident-postmortem.md) · [public page](https://academy.claude.com/use-cases/support-incident-postmortem) — Advanced Debugging and Incident Response

**How do you troubleshoot a tool call?**

- Docs: [Troubleshooting tool use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/troubleshooting-tool-use) — Claude Platform docs

### Agent Fleet Operations for Software Delivery

**How do you run several coding agents at once?**

- Lesson: [Parallel sessions and subagents](../ai-native-sdlc-playbook/07-parallel-sessions-and-subagents.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/parallel-sessions-and-subagents) — Agent Fleet Operations for Software Delivery
- Docs: [Run agents in parallel](https://code.claude.com/docs/en/agents) — Claude Code docs
- Code: [Orchestrate subagents at scale with dynamic workflows](https://platform.claude.com/cookbook/claude-agent-sdk-08-dynamic-workflows) — Claude Cookbook

**How do you use agents in code review and deployment?**

- Lesson: [CI/CD integration and deployment](../ai-native-sdlc-playbook/12-ci-cd-integration-and-deployment.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/ci-cd-integration-and-deployment) — Production Integration, Reliability, and Knowledge Grounding
- Lesson: [AI in the PR review loop](../ai-native-sdlc-playbook/10-ai-in-the-pr-review-loop.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/ai-in-the-pr-review-loop) — Agent Fleet Operations for Software Delivery
- Lesson: [GitHub Actions and Code Review](../claude-code-in-action/07-github-actions-and-code-review.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/github-actions-and-code-review) — Agent Fleet Operations for Software Delivery

**How do you verify an unsupervised run?**

- Lesson: [Trust it: Verifying unsupervised runs](../claude-code-in-action/08-trust-it-verifying-unsupervised-runs.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/trust-it-verifying-unsupervised-runs) — Runtime Guardrails and Production Security
- Lesson: [Give Claude a feedback loop](../ai-native-sdlc-playbook/08-give-claude-a-feedback-loop.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/give-claude-a-feedback-loop) — Agent Fleet Operations for Software Delivery

**Where should you run long or scheduled tasks?**

- Tutorial: [Choose between a cloud session and Remote Control for a long task](https://academy.claude.com/tutorials/cloud-session-or-remote-control) — Claude Academy
- Lesson: [Scheduled tasks and headless](../claude-code-in-action/06-routines-and-headless.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/routines-and-headless) — Agent Fleet Operations for Software Delivery
- Lesson: [Put recurring work on a schedule](../introduction-to-claude-tag/08-put-recurring-work-on-a-schedule.md) · [public page](https://academy.claude.com/courses/introduction-to-claude-tag/put-recurring-work-on-a-schedule) — Agent Fleet Operations for Software Delivery
- Lesson: [Claude Tag admin guide](../professional-path-tutorials/01-claude-tag-admin-guide.md) · [public page](https://academy.claude.com/tutorials/claude-tag-admin-guide) — Runtime Guardrails and Production Security

**How does a team share plugins and skills?**

- Lesson: [Plugins](../claude-code-in-action/09-plugins.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/plugins) — Advanced Agent Architecture and Orchestration
- Lesson: [Skills as institutional knowledge](../ai-native-sdlc-playbook/06-skills-as-institutional-knowledge.md) · [public page](https://academy.claude.com/courses/ai-native-sdlc-playbook/skills-as-institutional-knowledge) — Advanced Agent Architecture and Orchestration

**How do you steer a long Claude Code session?**

- Lesson: [Steering long sessions](../claude-code-in-action/01-steering-long-sessions.md) · [public page](https://academy.claude.com/courses/claude-code-in-action/steering-long-sessions) — Agent Fleet Operations for Software Delivery

### Cost and Latency Optimization at Scale

**How do you cut costs in a tool-heavy app?**

- Lesson: [Cut the cost of tool-heavy workflows](../tool-use-with-the-messages-api/08-cut-the-cost-of-tool-heavy-workflows.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/cut-the-cost-of-tool-heavy-workflows) — Cost and Latency Optimization at Scale
- Docs: [Optimizing for cost and intelligence](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence) — Claude Platform docs
- Code: [Cost optimization on the Claude API](https://platform.claude.com/cookbook/cost-optimization-cost-optimization) — Claude Cookbook

**How do you reduce latency with parallel tool calls?**

- Lesson: [Parallel tool calling: Cut the latency](../tool-use-with-the-messages-api/03-parallel-tool-calling.md) · [public page](https://academy.claude.com/courses/tool-use-with-the-messages-api/parallel-tool-calling) — Cost and Latency Optimization at Scale

**How do you raise the cache hit rate?**

- Docs: [Prompt caching](https://platform.claude.com/docs/en/build-with-claude/prompt-caching) — Claude Platform docs
- Article: [Lessons from building Claude Code: Prompt caching is everything](https://claude.com/blog/lessons-from-building-claude-code-prompt-caching-is-everything) — Claude blog
- Article: [Reducing cost and improving performance with Claude Platform](https://claude.com/blog/reducing-cost-and-improving-performance-with-claude-platform) — Claude blog
- Talk: [Caching, harnesses, and advisors: Building on Claude at GitHub scale](https://claude.com/code-with-claude/session/sf-caching-harnesses-and-advisors-building-on-claude-at-github-scale) — Code w/ Claude 2026

**When should you use batch processing?**

- Docs: [Batch processing](https://platform.claude.com/docs/en/build-with-claude/batch-processing) — Claude Platform docs

**How do you cap and track spend?**

- Lesson: [Managing spend](../deploying-claude-enterprise-with-confidence/10-managing-spend.md) · [public page](https://academy.claude.com/courses/deploying-claude-enterprise-with-confidence/managing-spend) — Observability and Production Monitoring

**How do you choose a model and effort level?**

- Lesson: [Choosing the right model](../claude-platform-101/03-choosing-the-right-model.md) · [public page](https://academy.claude.com/courses/claude-platform-101/choosing-the-right-model) — Cost and Latency Optimization at Scale
- Lesson: [What is thinking?](../claude-platform-101/06-what-is-thinking.md) · [public page](https://academy.claude.com/courses/claude-platform-101/what-is-thinking) — Cost and Latency Optimization at Scale
- Lesson: [Choosing the right effort level in Claude Code](../professional-path-tutorials/06-choosing-the-right-effort-level-in-claude-code.md) · [public page](https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code) — Cost and Latency Optimization at Scale

**How does context affect performance and cost?**

- Lesson: [Context management](../claude-platform-101/10-context-management.md) · [public page](https://academy.claude.com/courses/claude-platform-101/context-management) — Advanced Agent Architecture and Orchestration
- Lesson: [How context affects Claude's performance and cost](../professional-path-tutorials/07-parametric-memory-and-context.md) · [public page](https://academy.claude.com/tutorials/parametric-memory-and-context) — Advanced Agent Architecture and Orchestration
