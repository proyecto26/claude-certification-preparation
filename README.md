# Claude Certification Preparation

Personal study repo for Anthropic's Claude certification exams (Associate, Architect, and Developer tracks) plus supplementary AI Fluency / Claude 101 course material.

## Folders

In each Cert-specific folder, there is the official Anthropic PDF study guide and related study materials (archived original markdown guide + a `README.md` with domain weights and a file index).

### `_Certified_General_Core/`
Topic files with content **shared across certification exams** (Claude 101 and AI Fluency notes in `CLAUDE_101.md` and `AI_FLUENCY.md` with their PDFs, model selection, prompting fundamentals, context window management, output reliability/hallucinations, governance & responsible AI, Claude Code basics, tools/MCP basics, agent & workflow patterns). Check here first before looking in a specific cert folder — if a topic isn't in the cert folder, it's here.

### `Certified_Architect_Foundations_CCAR-F/`
Agentic orchestration & sessions, tool/MCP design (advanced), Claude Code CI & advanced config, structured output & Batch API, context reliability & escalation design.

### `Certified_Architect_Professional_CCAR-P/`
Solution design & business alignment, prompt caching & context optimization, integration/RAG & protocol selection, evaluation/testing & RAG debugging, regulatory compliance & controls, stakeholder communication & lifecycle, developer productivity overview.

### `Certified_Associate_Foundations_CCAO-F/`
Output format/audience adaptation, product/feature selection, workflow integration & solution design, Projects/knowledge management, troubleshooting & optimization.


### `Certified_Developer_Foundations_CCDV-F/`
Agent construction & frameworks, API mechanics & application design, configuration management & SDLC, Claude Code modes, debugging & trace analysis, LLM fundamentals & thinking modes, prompt placement & output validation, prompt injection & technical security, MCP server authoring & tool tradeoffs. Also includes sample `managed_agents/` definitions.

### `docs/`
Currently empty — reserved for future documentation.

### `Claude_Academy/`
The [Claude Academy](https://academy.claude.com) courses (formerly on anthropic.skilljar.com) of the Claude FDE certification path and of the Claude Certified Developer – Professional prep path, one folder per course and one Markdown file per lesson, in page order: the lesson text, the full spoken transcript of every video (no intros/outros), the page images, Mermaid versions of the diagrams shown in the videos, and the "this video has changed since" update notes. Interactive widgets and self-playing films are written out state by state. Quizzes and certificate pages are not included.

| Course | Lessons |
|---|---|
| [Claude 101](Claude_Academy/claude-101/README.md) | 13 |
| [AI Fluency: Framework and foundations](Claude_Academy/ai-fluency-framework-foundations/README.md) | 14 |
| [AI capabilities and limitations](Claude_Academy/ai-capabilities-and-limitations/README.md) | 13 |
| [AI Fluency for builders](Claude_Academy/ai-fluency-for-builders/README.md) | 9 |
| [AI Fluency for nonprofits](Claude_Academy/ai-fluency-for-nonprofits/README.md) | 9 |
| [Claude Platform 101](Claude_Academy/claude-platform-101/README.md) | 13 |
| [Introduction to Model Context Protocol](Claude_Academy/introduction-to-model-context-protocol/README.md) | 10 |
| [Claude Code 101](Claude_Academy/claude-code-101/README.md) | 12 |
| [Claude Code in action](Claude_Academy/claude-code-in-action/README.md) | 9 |
| [Introduction to agent skills](Claude_Academy/introduction-to-agent-skills/README.md) | 6 |
| [Introduction to subagents](Claude_Academy/introduction-to-subagents/README.md) | 4 |
| [Tool use with the Messages API](Claude_Academy/tool-use-with-the-messages-api/README.md) | 9 |
| [Introduction to Claude Cowork](Claude_Academy/introduction-to-claude-cowork/README.md) | 14 |
| [Introduction to Claude Tag](Claude_Academy/introduction-to-claude-tag/README.md) | 11 |
| [Building effective human-agent teams (beta)](Claude_Academy/building-effective-human-agent-teams/README.md) | 5 |
| [The AI-native SDLC playbook](Claude_Academy/ai-native-sdlc-playbook/README.md) | 14 |
| [Deploying Claude Enterprise with confidence](Claude_Academy/deploying-claude-enterprise-with-confidence/README.md) | 14 |
| [Tutorials and use cases used by the Professional paths](Claude_Academy/professional-path-tutorials/README.md) | 7 |

[`Claude_Academy/_paths/`](Claude_Academy/_paths/README.md) holds the two Professional prep path pages from the Partner Academy ([Developer – Professional](Claude_Academy/_paths/claude-certified-developer-professional.md), [Architect – Professional](Claude_Academy/_paths/claude-certified-architect-professional.md)): each path lesson linked to its saved file, and the Developer path's resources by exam domain. The five Architect – Professional modules are partner-only; they are saved from a signed-in Partner Academy session as `Claude_Academy/architect-professional-01…05-*/` (one file per menu section, graded quizzes left out).

The earlier single-file notes (`_Certified_General_Core/CLAUDE_101.md`, `_Certified_General_Core/AI_FLUENCY.md`, `extra_materials/DATA_ANALYSIS.md`) are kept as they were; their content is carried into the matching course folders.

### `extra_materials/`
Everything **not** tied to a specific certification exam: general notes (`DATA_ANALYSIS.md`, `EVALs.md`, `PROMPTs.md`, `SKILLs.md`, `QUESTIONS.md`), hands-on `exercises/` for the 4D Framework, the `comic-claude-cert-onboarding/` manga-style onboarding comic project, workshop slides (`SLIDES_PROMPT.md`, `Workshop-Claude.html`), supplementary PDFs, third-party Skills (`.agents/`, `.claude/`, `skills-lock.json`).

## External Practice Resources

Third-party sites offering practice questions / mock exams for the Anthropic certification tracks (unofficial, not affiliated with Anthropic):

- **[CertSafari](https://www.certsafari.com/anthropic)** — Free, no-signup practice question banks for all four exams (CCAR-F, CCAR-P, CCAO-F, CCDV-F), with detailed explanations; updated roughly every two weeks.
- **[AI-KB Practice](https://silver-snoopy.github.io/ai-kb/practice/)** — Scenario-based multiple-choice drills filterable by domain, plus a full mock exam (60 Q / 120 min, 70% pass) with source citations and a local "weakness queue" for missed questions. Covers CCAR-F only. Same site also has a *Vault* (the underlying knowledge base of domain notes, quick-reference cheat sheets, scenarios, and exam-guide extracts behind the questions) and a *Dungeon* (off-syllabus gamified bonus mode).
- **[Claude Certification Guide — Mock Exam](https://claudecertificationguide.com/mock-exam/start)** — Simulated CCAR-F exam with a Quick mock (~28 Q / 56 min) or Full-length mock (60 Q / 120 min), domain-weighted scoring scaled to 1000 points (720 pass mark), randomized questions, and post-submission explanations.

</content>
