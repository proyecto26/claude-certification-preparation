# Claude Code CI and Advanced Config
> CCAR-F — Domain 3: Claude Code Configuration & Workflows (20%)
> (See also `_Certified_General_Core/Claude-Code-Fundamentals.md` for CLAUDE.md hierarchy, Commands/Skills basics shared with other certs)

## Key tasks

CLAUDE.md hierarchy; rules; slash commands; skills; plan mode; CI integration

## Path-scoped rules (`.claude/rules/`)

- YAML frontmatter `paths: ["**/*.test.tsx"]` → loads only when editing matching files
- Better than subdirectory CLAUDE.md when conventions span multiple directories (e.g., test files spread throughout)

## CI/CD integration

- `-p` / `--print` → non-interactive mode (prevents pipeline hangs)
- `--output-format json` + `--json-schema` → machine-parseable structured output for inline PR comments
- Provide prior review findings in context; instruct Claude to report only new/unaddressed issues
- `/memory` → verify loaded memory files; `/compact` → reduce context in extended sessions
</content>
