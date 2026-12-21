# Claude Code Fundamentals
> Shared across: CCAR-F (Domain 3), CCDV-F (Domain 3), CCAR-P (Domain 7)

## Core components

- **Rules, Skills, Commands, Agents, Agent Memory**
- **CLAUDE.md hierarchy** (each level supplements, not replaces):
  - User: `~/.claude/CLAUDE.md` — personal only, **not** shared via version control
  - Project: `.claude/CLAUDE.md` or root `CLAUDE.md` — shared with team via git
  - Directory: subdirectory `CLAUDE.md` files
  - `@import` syntax for modular includes; `.claude/rules/` for topic-specific rule files
- **settings.json** for configuration
- **Commands & Skills:**
  - `.claude/commands/` (project, version-controlled) vs `~/.claude/commands/` (personal)
  - `.claude/skills/` with `SKILL.md` frontmatter options:
    - `context: fork` → runs in isolated sub-agent, **prevents context pollution**
    - `allowed-tools` → restricts tools during skill execution
    - `argument-hint` → prompts for required parameters if invoked without args

## Plan mode vs direct execution

- Plan mode: large-scale changes, multiple valid approaches, architectural decisions, multi-file
- Direct execution: single-file, well-scoped, clear stack trace
- Explore subagent → isolates verbose discovery, returns summary to main session

## Watch for

- Low weight in CCAR-P — know Claude Code exists and what it enables; not a deep-dive domain there
</content>
