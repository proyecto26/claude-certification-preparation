# SKILLs

Skills let you package expertise, specific knowledge for Claude to automatically apply across conversations.

## Tips 

- Add bundled scripts for deterministic execution: Use scripts for specific color application, file transformations, data formatting, or anything where consistency matters more than flexibility.
- Step-by-step format: Keep instructions for decision-making, creative choices, and context-dependent behavior.


## How progressive disclosure works?

When Claude evaluates a task, it first scans skill metadata (the description at the top) to see if the skill is relevant. Only if it matches does Claude load the full instructions. Reference files load only when actually needed. This means you can have many skills available without overwhelming Claude's context.

## context: fork

Claude use a sub-agent to run the task, with a different context 


## Credits

- [Claude in action: use-cases by role](https://anthropic.skilljar.com/claude-101/383401)