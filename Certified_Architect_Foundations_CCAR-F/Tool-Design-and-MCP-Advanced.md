# Tool Design and MCP Advanced
> CCAR-F — Domain 2: Tool Design & MCP Integration (18%)
> (See also `_Certified_General_Core/Tools-and-MCP-Fundamentals.md` for basic tool/MCP concepts shared with other certs)

## Key tasks

Write effective tool descriptions; structured errors; scope tools; configure MCP

## Structured errors (MCP `isError` flag)

- Return: `errorCategory` (`transient` / `validation` / `permission`), `isRetryable` boolean, human-readable message
- Distinguish **access failures** (retry decision needed) vs **valid empty results** (successful query, no matches)
- Subagents handle transient failures locally; escalate only what they can't resolve (with partial results + what was tried)

## `tool_choice` options

- `"auto"` → model may return text instead of calling a tool
- `"any"` → model must call *some* tool (guarantees structured output)
- `{"type": "tool", "name": "extract_metadata"}` → forces a specific tool
</content>
