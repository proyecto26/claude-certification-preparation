# Tools and MCP Fundamentals
> Shared across: CCAR-F (Domain 2), CCDV-F (Domain 8), CCAR-P (Domain 3 — protocol part)

## Core concepts

- Tool use / function calling: write good **tool descriptions**, handle errors, choose client-side vs. server-side
- Tool descriptions are the primary mechanism the LLM uses for tool selection — minimal descriptions → misrouting
- Include: input formats, example queries, edge cases, boundaries vs similar tools
- Too many tools (e.g., 18 vs 4–5) degrades selection reliability; scope each agent to its role only
- **MCP server**: authoring, deployment, resources/tools/prompts, communication patterns — **stdio vs. sockets**, client vs. server roles
- MCP server configuration:
  - Project scope: `.mcp.json` (version-controlled, shared with team)
  - User scope: `~/.claude.json` (personal/experimental)
  - Use `${ENV_VAR}` expansion in `.mcp.json` — never commit secrets
  - MCP **resources** expose content catalogs (schemas, issue lists) to reduce exploratory tool calls
- Tradeoffs: **built-in tools vs. custom tools vs. Skills vs. MCPs** — reusability and maintenance are key differentiators
- **Connection protocols:** know when to use **MCP vs. API/CLI vs. agent-to-agent**

## Watch for

- MCP = reusable, independently maintained; built-in tools ≠ access to arbitrary internal APIs

## Sample Q Patterns

- **Fix tool descriptions first** when misrouting occurs — it's the root cause; few-shot and routing layers are over-engineering for this problem
- **Tool reusability:** shared across multiple apps + maintained independently → **MCP server**; pasting data or hard-coding into prompts are wrong
</content>
