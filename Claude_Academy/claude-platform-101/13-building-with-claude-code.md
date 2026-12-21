# Building with Claude Code

> Source: https://academy.claude.com/courses/claude-platform-101/building-with-claude-code · 5 min

### Video: Building with Claude Code

<!-- visual at 00:00, 00:03 skipped: title card "Building with Claude Code" -->

Writing code that calls the Claude API by hand is fine, but there's an even faster path. Have Claude write it for you.

<!-- diagram from video at 00:06 -->
*(on screen at 00:06: Claude Code, `/claude` typed into the prompt and the slash-command menu below it; descriptions truncated on screen end in "…")*

```text
❯ /claude

/claude-api       Build, debug, and optimize Claude API / Anthropic
                  SDK apps. Apps built with this skill should includ…
/init             Initialize a new CLAUDE.md file with codebase
                  documentation
/update-config    Use this skill to configure the Claude Code harness
                  via settings.json. Automated behaviors ("from now …
/teleport         Resume a Claude Code session from claude.ai
/ultrareview      ~5-10 min · Est. cost $5-$25 USD · Finds and
                  verifies bugs in your branch. Runs in Claude Code …
/ultraplan        a few minutes · Claude Code on the web drafts a
                  plan you can edit and approve. See https://code.cl…
```

<!-- diagram from video at 00:08 -->
*(on screen at 00:08: the Claude Code welcome box, zoomed in; the organization line contains an e-mail address and is left out; the right-hand column, cut off on screen with "…", reads as below)*

```text
Claude Code v2.1.146

Welcome back Lewis!

Opus 4.7 (1M context) · Claude Max ·
~/cdpcourse/projects/apps/lessons-simple
```

```text
Tips for getting started
Run /init to create a CLAUD…
What's new
Renamed `/simplify` to `/co…
Auto mode no longer suppres…
Fixed Windows PowerShell to…
/release-notes for more
```

#### Starting from a stub

<!-- visual at 00:10 skipped: section card "The starter file" -->

In my simple project, I have this TypeScript file that gets weather for me. There are two stubs. First, we have get weather, which will accept a city and return the temperature and conditions, and the run function, which I want to use the tool runner in the Claude TypeScript SDK.

<!-- diagram from video at 00:24 -->
*(on screen at 00:24, `src/weather.ts`)*

```ts
import "dotenv/config";
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

/** Get the current weather for a city. Returns mock data. */
function getWeather({ city }: { city: string }): { tempC: number; conditions: string } {
  // TODO: implement with hardcoded responses for five cities and a sensible default
  return { tempC: 0, conditions: "" };
}

async function run(userQuestion: string): Promise<string> {
  // TODO: build a tool runner that exposes getWeather and answers userQuestion
  return "";
}
```

The tool runner handles the tool calling and agent loop for me.

#### The Claude API skill

<!-- visual at 00:30 skipped: section card "The claude-api skill" -->

Claude Code comes with a built-in skill called Claude API. You can invoke it directly by using the slash Claude API, or it will automatically invoke it when it detects that you're using the TypeScript SDK.

<!-- diagram from video at 00:37 -->
*(on screen at 00:37: the same frame as 00:24, the starter `src/weather.ts`)*

If you don't see it, though, you can run slash plugin, marketplace, add, anthropics, slash skills, taking into consideration the S at the end of anthropic.

<!-- diagram from video at 00:42 -->
*(on screen at 00:42: `/plu` typed into the prompt and the slash-command menu below it; descriptions truncated on screen end in "…")*

```text
❯ /plu

/plan               Enable plan mode or view the current session plan
/plugin (plugins)   Manage Claude Code plugins
/reload-plugins     Activate pending plugin changes in the current
                    session
/ultraplan          a few minutes · Claude Code on the web drafts a
                    plan you can edit and approve. See https://code.cl…
/code-review        Review changed code for reuse, quality, and
                    efficiency, then fix any issues found.
/batch              Research and plan a large-scale change, then
                    execute it in parallel across 5-30 isolated worktr…
/usage              Show session cost, plan usage, and activity stats
```

<!-- diagram from video at 00:50 -->
*(on screen at 00:50: the command is sent and the "Add Marketplace" dialog opens)*

```text
❯ /plugin marketplace add anthropics/skills

Add Marketplace

Enter marketplace source:
Examples:
 · owner/repo (GitHub)
 · git@github.com:owner/repo.git (SSH)
 · https://example.com/marketplace.json
 · ./path/to/marketplace

anthropics/skills

✳ Adding marketplace to configuration…

Enter to add · Esc to cancel
```

#### One prompt, working code

<!-- visual at 00:51 skipped: section card "Using Claude Code" -->

Now, I open the project folder in my terminal and launch Claude Code. Then, I'm going to give it this one prompt.

<!-- diagram from video at 01:02–01:05 -->
*(on screen at 01:02, session "Implement weather agent with tool runner"; tip shown: "Use /permissions to pre-approve and pre-deny bash, edit, and MCP tools")*

> Implement the two functions in @src/weather.ts.
> getWeather should return mock data. No real API call. Hardcode responses for four or five cities and return a sensible default for anything else.
> run should use Tool Runner. call client.beta.messages.toolRunner with getWeather passed in as a tool, then return the final text reply from runner.untilDone().
> After implementing both, append a call to run() at the bottom of the file that asks something a weather assistant would actually be useful for, and console.log the result. Then run the file with npx tsx and confirm it works.

The prompt names the file, names the pattern, and it names the end state. Claude Code will then fill in the get weather and run against the types.

It will append a call at the bottom, execute the script, and report the output. And if something errors out, it reads the error message and patches it in place. Claude Code created a zod tool that parsed the input and returned the output based on the city type. It also created a tool runner in the run function, like we asked for, and output the final results of the agent loop.

<!-- diagram from video at 01:20–01:26 -->
*(on screen at 01:20: generated code (excerpt))*

```ts
async function run(prompt: string): Promise<string> {
  const runner = client.beta.messages.toolRunner({
    model: "claude-sonnet-4-6",
    max_tokens: 1024,
    tools: [getWeather],
    messages: [{ role: "user", content: prompt }],
  });

  const finalMessage = await runner.runUntilDone();

  return finalMessage.content
    .filter((block): block is Anthropic.TextBlock => block.type === "text")
    .map((block) => block.text)
    .join("\n");
}

const reply = await run(
  "I'm flying from Seattle to Austin tomorrow. What should I wear on the plane so I'm comfortable on both ends?",
);
console.log(reply);
```

#### The pattern to remember

<!-- visual at 01:26 skipped: section card "Why this workflow matters" -->

Most of what you write against the Claude API has a familiar shape.

<!-- diagram from video at 01:27–01:31 -->
```ts
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const msg = await client.messages.create({
  model: "claude-opus-4-7",
  max_tokens: 1024,
  messages: [{
    role: "user",
    content: "Hello, Claude"
  }],
});
console.log(msg.content[0].text);
```

Define a tool, hand it to a runner, return the result.

<!-- diagram from video at 01:31 -->
*(on screen at 01:31: editor `lesson-06-thinking.ts — lessons-simple`, lines 29–52, in the older style that Claude Code is asked to update)*

```ts
const messages: Anthropic.MessageParam[] = [
  {
    role: "user",
    content:
      "Plan a 3-stop weekend road trip from San Francisco. Weigh weather and drive time. Pick the two best stops.",
  },
];

while (true) {
  const res = await client.messages.create({
    model: "claude-opus-4-7",
    max_tokens: 8192,
    thinking: { type: "enabled", budget_tokens: 4096 },
    tools,
    messages,
  });

  console.log(`\nstop_reason=${res.stop_reason}`);
  messages.push({ role: "assistant", content: res.content });

  for (const block of res.content) {
    if (block.type === "thinking") console.log(`\n[thinking]\n${block.thinking}`);
    if (block.type === "text") console.log(`\n[text]\n${block.text}`);
  }
```

You don't need to type that from memory every single time. You stub the file and then hand it to Claude Code, and then just review the diff.

Claude Code is an agent that edits files and runs commands inside your terminal.

<!-- diagram from video at 01:45 -->
*(on screen at 01:45: Claude Code session, zoomed in; every summary line is cut off at the right edge of the frame; a new prompt is being typed below it)*

```text
Here's a summary of what was done:

1. Installed sharp — added to package.json depende
2. src/middleware/upload.ts — switched from multer
bumped file size limit from 5MB to 10MB, removed u
3. src/routes/auth.ts — imported sharp, made the a
at quality 80, writes the .webp file to disk manua

❯ Can you exl

⏵⏵ accept edits on (shift+tab to cycle)
```

Run Claude in your project and give it a prompt that names the file and the pattern that you want.

<!-- diagram from video at 01:49 -->
*(on screen at 01:49: `~/sample-project ❯ claude`)*

<!-- visual at 01:53, 01:56 skipped: end card "claude.com/courses" -->

### Lesson notes

### Starting from a stub

The project is simple: a TypeScript file that gets weather. It contains two stubs:

- **getWeather** — accepts a city and returns the temperature and conditions.
- **run** — a function that should use the **tool runner** and the Claude TypeScript SDK.

The tool runner is the piece that handles tool calling and the agent loop for you, so you don't have to wire that up manually.

### The Claude API skill

Claude Code comes with a built-in skill called **Claude API** . You can invoke it directly with `/claude-api`, or Claude Code will invoke it automatically when it detects that you're using the TypeScript SDK.

### One prompt, working code

Open the project folder in your terminal and launch Claude Code.

From there, it takes a single prompt. A good prompt does three things:

- It **names the file** you want changed.
- It **names the pattern** you want used.
- It **names the end state** you expect.

Claude Code then fills in `getWeather` and `run` against the types, appends a call at the bottom of the file, executes the script, and reports the output. If something errors out, it reads the error message and patches the code in place.

![Claude Code in the terminal reading weather.ts and the tool runner file after receiving the prompt](images/2a4537bcd384.png)

### What Claude Code produced

In this run, Claude Code created a **Zod tool** that parsed the input and returned the output based on the city type. It also created the tool runner and the `run` function we asked for, and printed the final results of the agent loop.

![Claude Code generating the weather code in the terminal, with the betaZodTool import and hardcoded city data visible](images/d78d1f952202.png)

### The pattern to remember

Most of what you write against the Claude API has a familiar shape:

1. Define a tool.
2. Hand it to a runner.
3. Return the result.

You don't need to type that from memory every single time. Instead, stub the file, hand it to Claude Code, and just review the diff.

### Recap

- **Claude Code** is an agent that edits files and runs commands inside your terminal.
- The built-in **Claude API** skill loads automatically when Claude Code detects the TypeScript SDK, or you can invoke it with `/claude-api`.
- Give it a prompt that names the file, the pattern, and the end state — it writes the code, runs it, and fixes errors in place.
- Claude API code follows a familiar shape: define a tool, hand it to a runner, return the result. Stub it, delegate it, review the diff.
