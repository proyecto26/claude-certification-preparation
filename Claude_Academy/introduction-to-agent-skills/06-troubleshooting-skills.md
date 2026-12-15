# Troubleshooting skills

> Source: https://academy.claude.com/courses/introduction-to-agent-skills/troubleshooting-skills · 8 min

**By the end, you'll be able to:**

- Use the skills validator to catch structural issues before debugging
- Diagnose and fix common skill triggering and loading problems
- Resolve skill priority conflicts between enterprise, personal, and project skills
- Debug runtime errors including missing dependencies, permissions, and path issues

### Troubleshooting skills

### Video: Troubleshooting skills

<!-- visual at 00:00 skipped: title card -->

When skills don't work, the problem usually falls into one of a few categories. The skill doesn't trigger, doesn't load, has conflicts, or fails at runtime.

<!-- on-screen at 00:09 -->
*(on screen at 00:09: a Claude Code terminal asked to review a pull request)*

```text
❯ /clear
  ⎿  (no content)

❯ Can you review the PR from branch sg-221?

● I'll get the PR details from branch sg-221.

● Bash(gh pr list --head sg-221 --json
      number,title,body,state,url)
  ⎿  Waiting…

✻ Stewing… (esc to interrupt · thinking)
```

<!-- on-screen at 00:11 -->
*(on screen at 00:11: a second command is queued)*

```text
● Bash(gh pr list --head sg-221 --json
      number,title,body,state,url)
  ⎿  Running…

● Bash(git fetch origin sg-221 2>/dev/null && git log
      master..origin/sg-221 --oneline)
  ⎿  Waiting…
```

<!-- on-screen at 00:12 -->
*(on screen at 00:12: a permission prompt)*

```text
Bash command

  gh pr list --head sg-221 --json
  number,title,body,state,url
  List PRs from branch sg-221

Do you want to proceed?
❯ 1. Yes
  2. Yes, and don't ask again for gh pr list commands in
     /Users/[user]/fastapi-project
  3. No

Esc to cancel · Tab to amend · ctrl+e to explain
```

<!-- on-screen at 00:13 -->
*(on screen at 00:13: another window, titled "PR Description Writing")*

```text
Skill: /debugging
Description: Helps debug issues, troubleshoot errors, fix bugs

Skill: /pr-description
Description: Writes pull request descriptions, summarizes changes

Skill: /commit-message
Description: Writes commit messages for your changes
To use a skill, just type the command (e.g., /commit) and I'll
execute it for you.

❯ Write a PR description for my changes

● Skill(pr-description)
  ⎿  Successfully loaded skill

· Churning… (esc to interrupt · thinking)
  ⎿  Tip: Use /mobile to get Claude on your phone
```

<!-- on-screen at 00:15 -->
*(on screen at 00:15: the skill's first command fails)*

```text
● Bash(git diff main...HEAD)
  ⎿  Error: Exit code 128
     fatal: ambiguous argument 'main...HEAD': unknown revision or path
     not in the working tree.
     Use '--' to separate paths from revisions, like this:
     'git <command> [<revision>...] -- [<file>...]'
```

But, good news, most fixes are pretty straightforward. Here's some of them.

<!-- visual at 00:20 skipped: section card "Agent Skills Verifier" -->

First thing we can do is try the AgentSkillsVerifier command.

<!-- diagram from video at 00:24 -->
```text
skills-ref
Reference library for Agent Skills.
Important: This library is intended for demonstration purposes only. It is not meant to be used in production.
Installation
macOS / Linux
Using pip:
  python -m venv .venv
  source .venv/bin/activate
  pip install -e .
Or using uv:
  uv sync
  source .venv/bin/activate
Windows
Using pip (PowerShell):
```

Depending on your operating system, installation steps will differ, but we recommend using uv as it's the easiest way to get it installed fast.

<!-- on-screen at 00:33 -->
*(on screen at 00:33: a "Windows PowerShell" window installing the validator)*

```text
[user]  …\agentskills\skills-ref  main  [clock]  uv sync
Using CPython 3.13.3
Creating virtual environment at: .venv
Resolved 12 packages in 14ms
      Built skills-ref @ file:///C:/Users/[user]/agentskills/skills-ref
Prepared 4 packages in 1.61s
```

Once installed, either navigate to your skill directory or run this command from anywhere.

<!-- diagram from video at 00:36 -->
```text
skills-ref validate C:\Users\[user]\fastapi-project\.claude\skills\
```

<!-- on-screen at 00:39 -->
*(on screen at 00:39: the command completed and run)*

```text
[user]  …\agentskills\skills-ref  main  [clock]  skills-ref validate C:\Users\[user]\fastapi-project\.claude\skills\codebase-onboarding\
Valid skill: C:\Users\[user]\fastapi-project\.claude\skills\codebase-onboarding
```

<!-- visual at 00:40, 00:42 skipped: section card "Skills aren't triggering" -->

Your skill exists, it passes the validator, but Claude isn't using it when expected. Hmm. Well, the cause is almost always the description. Claude uses semantic matching, so your request needs to overlap with the description's meaning.

<!-- diagram from video at 00:53 -->
```markdown
---
name: pr-description
description: Writes pull request descriptions.
---

When writing a PR description:

1. Run `git diff main...HEAD` to see all changes on this branch
2. Write a description following this format:

## What
One sentence explaining what this PR does.

## Why
Brief context on why this change is needed.

## Changes
- Bullet points of specific changes made
- Group related changes together
- Mention any files deleted or renamed

## Testing
How to verify this works. Include specific commands if relevant.

Keep descriptions concise. Focus on what a reviewer needs to know.
```

If there's not enough overlap... No match. Check your description against how you're phrasing requests.

<!-- on-screen at 00:59 -->
*(on screen at 00:59: zoomed in on the top of the pr-description SKILL.md, cut off at the left, while the description is typed)*

```text
ame: pr-description
scription: Writes pull request descriptions. Use when asked to
```

Add trigger phrases users would actually say. Test with variations.

<!-- diagram from video at 01:08 -->
*(on screen at 01:08: the pr-description SKILL.md in the editor, zoomed in and scrolled sideways while the description is typed, so the left part of every line is cut off)*

```text
criptions. Use when asked to create a pull request for a github repository or when

 all changes on this branch
s format:

 does.
```

Help me profile this. Why is this slow? Make this faster. If any failed to trigger, add those keywords to your description.

<!-- visual at 01:15, 01:17 skipped: section card "Skills aren't loading" -->

If your skill doesn't appear when you ask Claude what skills are available, well, check these things.

<!-- diagram from video at 01:23 (the Explorer beside it shows SKILL.md and this-doesnt-work.md in pr-description) -->
```markdown
---
name: pr-description
description: Writes pull request descriptions. Use when asked to create a pull request for a github repository or when a review is needed involving Git.
---

When writing a PR description:

1. Run `git diff main...HEAD` to see all changes on this branch
2. Write a description following this format:

## What
One sentence explaining what this PR does.

## Why
Brief context on why this change is needed.

## Changes
- Bullet points of specific changes made
- Group related changes together
- Mention any files deleted or renamed

## Testing
How to verify this works. Include specific commands if relevant.

Keep descriptions concise. Focus on what a reviewer needs to know.
```

Skills must be in the right location with the right structure.

<!-- on-screen at 01:25 -->
*(on screen at 01:25: zoomed in on the Explorer)*

```text
skills
  accessibility-audit
  codebase-onboarding
  performance-check
  pr-description
    SKILL.md               M
    this-doesnt-work.md    U
  settings.json
.venv
app
frontend
```

The SKILL.md file must be inside of a named directory, not at a skills root.

<!-- on-screen at 01:28 -->
*(on screen at 01:28: the Explorer blurred except the rows performance-check, pr-description, SKILL.md and this-doesnt-work.md, as at 03:14)*

The file name must be exactly SKILL.md, all caps on the skill, lowercase md. Just crossing things off the list here, okay? Just crossing them off. Run claude --debug to see loading errors.

<!-- on-screen at 01:40, 01:42 -->
*(on screen at 01:40: a "Windows PowerShell" window; "claude" is typed on the last line, and " --deb" follows by 01:42)*

```text
[user]  …\agentskills\skills-ref  main  [clock]  cd
[user]  …\agentskills\skills-ref  main  [clock]  cd ~
[user]  ~  [clock]  cd .\fastapi\
[user]  …\fastapi  master  [clock]  ^C
[user]  …\fastapi  master  [clock]  cd ..
[user]  ~  [clock]  cd .\fastapi-project\
[user]  …\fastapi-project  profile-change ✗!?  [clock]  claude --deb
```

<!-- on-screen at 01:45 -->
*(on screen at 01:45: Claude Code started in debug mode; the log file name is left out)*

```text
[user]  …\fastapi-project  profile-change ✗!?  [clock]  claude --debug

Claude Code v2.1.42
Opus 4.6 · Claude Max
~\fastapi-project
Opus 4.6 is here · $50 free extra usage · Try fast mode or use it when you hit a limit /extra-usage to enable

Debug mode enabled
Logging to: C:\Users\[user]\.claude\debug\….txt

❯ Try "how do I log an error?"
  ? for shortcuts                                              In SKILL.md
                                                               Debug mode
```

Look for messages mentioning your skill name. Sometimes this will just solve the problem for you.

<!-- visual at 01:49 skipped: section card "Multiple Skills conflict" -->

If Claude uses the wrong skill or seems confused, your descriptions are probably too similar. Make them distinct.

<!-- diagram from video at 01:56 -->
```yaml
# Too similar - Claude can't distinguish
# Skill 1
description: Helps with data analysis

# Skill 2
description: Analyzes data and generates reports
```

Remember, being as specific as possible doesn't just help with Claude deciding when to use your skill, but not conflicting with other similar sounding skills.

<!-- visual at 02:06 skipped: section card "Priority shadowing" -->

If your personal skill is being ignored, an enterprise or higher priority skill might have the same name.

<!-- diagram from video at 02:15 -->
*(on screen at 02:15: "Enterprise", "Personal", "Project", "Plugins"; highlighted: "Enterprise"; dimmed: "Personal", "Project", "Plugins")*

<!-- diagram from video at 02:17 -->
*(on screen at 02:17: "Enterprise", "Personal", "Project", "Plugins", "managed-settings.json"; "managed-settings.json" in small monospace type to the right of the list, at a height between the "Personal" and "Project" rows (not on the highlighted row); highlighted: "Enterprise"; dimmed: "Personal", "Project", "Plugins")*

So investigate that. If you see an enterprise code review and you also have a personal code review, well, the enterprise one will win every time.

<!-- diagram from video at 02:19, 02:21 -->
*(on screen at 02:19, 02:21: "Enterprise", "Personal", "Project", "Plugins", "~/.claude/skills"; "~/.claude/skills" in small monospace type to the right of the list, at a height between the "Personal" and "Project" rows (the same spot, just below the highlighted row); highlighted: "Personal"; dimmed: "Enterprise", "Project", "Plugins")*

<!-- visual at 02:23 skipped: speaker shot (the priority list cuts away to the speaker) -->

So your solution is to rename your skill to something a little bit more distinct.

<!-- on-screen at 02:27, 02:30 -->
*(on screen at 02:27: a copy of the skill in a folder doc-helper; the name "pr-description" on line 2 is selected at 02:27 and replaced by 02:30)*

```text
 1  ---
 2  name: doc-helper
 3  description: Writes pull request descriptions. Use when create a PR, w…
    pull request.
 4  ---
 5
 6  When writing a PR description:
 7
 8  1. Run `git diff main` to see all changes on this branch
 9  2. Write a description following this format:
10
11  ## What
```

Talk to your admin about the enterprise skill, but you'll have a better chance with number one probably.

<!-- visual at 02:33, 02:35 skipped: section card "Plugin Skills aren't appearing" -->

Install the plugin but can't see its skills? Well, clear the cache.

<!-- diagram from video at 02:38 -->
```text
rm ~/.claude/plug
```

<!-- on-screen at 02:40 -->
*(on screen at 02:40: the command run and confirmed)*

```text
[user]  …\fastapi-project  profile-change ✗!?  [clock]  rm ~/.claude/plugins/cache

Confirm
The item at C:\Users\[user]\.claude\plugins\cache has children and the Recurse parameter was not specified. If you continue, all children will be removed
with the item. Are you sure you want to continue?
[Y] Yes  [A] Yes to All  [N] No  [L] No to All  [S] Suspend  [?] Help (default is "Y"): A

[user]  …\fastapi-project  profile-change ✗!?  [clock]
```

Restart Claude Code and reinstall.

<!-- on-screen at 02:41 -->
*(on screen at 02:41: the screen is cleared and a new command is being typed)*

```text
[user]  …\fastapi-project  profile-change ✗!?  [clock]  cl
```

If skills still don't appear, the plugin structure just might be wrong. This is when the validator tool makes sense.

<!-- diagram from video at 02:46 -->
```text
skills-ref validate C:\Users\[user]\fastapi-project\.claude\skills\
```

<!-- visual at 02:48, 02:51 skipped: section card "Runtime errors" -->

The skill loads but fails during execution. If your skill uses external packages, they must be installed. Add this info to your description.

<!-- on-screen at 02:56 -->
*(on screen at 02:56: zoomed in on an editor line while it is typed, cut off at the left)*

```text
n frontend applications. Requires playwright
```

Scripts need execute permission.

<!-- diagram from video at 02:59, 03:03 -->
*(on screen at 02:59: a "Windows PowerShell" window; the command is typed out by 03:03)*

```text
[user]  …\skills\codebase-onboarding\scripts  profile-change ✗!?  [clock]  chmod +x .\check-setup.py
```

Use forward slashes everywhere, even on Windows.

<!-- visual at 03:03, 03:06 skipped: section card "Quick diagnostic checklist" -->

So here's a quick checklist. Not triggering? Well, improve your description and trigger phrases.

<!-- on-screen at 03:09 -->
*(on screen at 03:09: the zoomed typing from 01:08 again, at "…criptions. Use when asked to create a pull request fo")*

Not loading? Check your path, file name, YAML syntax.

<!-- diagram from video at 03:14 -->
*(on screen at 03:14: the VS Code Explorer with everything but four rows blurred; the open pr-description SKILL.md on the right is blurred too)*

```text
performance-check
pr-description
  SKILL.md               M
  this-doesnt-work.md    U
```

Wrong skill used? Make your descriptions a little bit more distinct.

<!-- diagram from video at 03:17, 03:19 -->
```yaml
# Too similar - Claude can't distinguish
# Skill 1
description: Helps with data analysis

# Skill 2
description: Analyzes data and generates reports
```

Are you being shadowed? Check the priority and rename if needed.

<!-- diagram from video at 03:21 -->
*(on screen at 03:21: "Enterprise", "Personal", "Project", "Plugins"; highlighted: "Enterprise"; dimmed: "Personal", "Project", "Plugins")*

<!-- diagram from video at 03:23 -->
*(on screen at 03:23: "Enterprise", "Personal", "Project", "Plugins", "~/.claude/skills"; "~/.claude/skills" in small monospace type to the right of the list, at a height between the "Personal" and "Project" rows (the same spot, just below the highlighted row); highlighted: "Personal"; dimmed: "Enterprise", "Project", "Plugins")*

Plugins are missing? Clear your cache and reinstall.

<!-- on-screen at 03:26 -->
*(on screen at 03:26: the PowerShell confirm prompt from 02:40 again, before the answer is typed)*

Runtime failure? Check dependencies, permissions, and paths.

<!-- on-screen at 03:30 -->
*(on screen at 03:30: the zoomed typing from 01:08 again, at "…for a github")*

<!-- visual at 03:31 skipped: end card "claude.com/resources/courses" -->

**Summary:** When skills don't work as expected, the problem usually falls into a few predictable categories. This video walks through each one — from skills that don't trigger to priority conflicts to runtime failures — and gives you a systematic troubleshooting approach. You'll also learn about the skills validator tool and how to use claude --debug to diagnose loading issues.

### Key takeaways

- Start with the **skills validator tool** — it catches structural problems before you spend time debugging other things
- If a skill **doesn't trigger** , the cause is almost always the description — add trigger phrases that match how you actually phrase requests
- If a skill **doesn't load** , check that `SKILL.md` is inside a named directory (not at the skills root) and the file name is exactly `SKILL.md`
- If the **wrong skill gets used** , your descriptions are too similar — make them more distinct
- For **runtime errors** , check dependencies, file permissions (`chmod +x`), and path separators (use forward slashes everywhere)

When skills don't work, the problem usually falls into one of a few categories: the skill doesn't trigger, doesn't load, has conflicts, or fails at runtime. The good news is that most fixes are pretty straightforward.

### Use the Skills Validator

The first thing to try is the `claude plugin validate` command. In your shell, run `claude plugin validate ~/.claude/skills` for personal skills or `claude plugin validate .claude/skills` for project skills. It requires Claude Code v2.1.233 or later.

The validator finds `SKILL.md` files whose frontmatter doesn't parse, so you catch that problem before you spend time debugging other things. The video above shows a separate verifier that you install with `uv`.

### Skill Doesn't Trigger

Your skill exists and passes validation, but Claude isn't using it when you expect. The cause is almost always the description.

Claude uses semantic matching, so your request needs to overlap with the description's meaning. If there's not enough overlap, no match. Here's what to do:

- Check your description against how you're actually phrasing requests
- Add trigger phrases users would actually say
- Test with variations like "help me profile this," "why is this slow?", "make this faster"
- If any variation fails to trigger, add those keywords to your description

### Skill Doesn't Load

If your skill doesn't appear when you ask Claude "what skills are available," check these structural requirements:

- The `SKILL.md` file must be inside a named directory, not at the skills root
- The file name must be exactly `SKILL.md` — all caps on "SKILL", lowercase "md"

Run `claude --debug`, then open the newest log in `~/.claude/debug/` to see loading errors. Search it for your skill's directory name. Sometimes this alone will point you straight to the problem. The log doesn't list a file that breaks either requirement above, so check both yourself.

### Wrong Skill Gets Used

If Claude uses the wrong skill or seems confused between skills, your descriptions are probably too similar. Make them distinct. Being as specific as possible doesn't just help Claude decide when to use your skill — it also prevents conflicts with other similar-sounding skills.

### Skill Priority Conflicts

If your personal skill is being ignored, an enterprise or higher-priority skill might have the same name.

![The skill priority hierarchy — Enterprise highlighted above Personal, Project, and Plugins — alongside the managed-settings.json file name](images/75bd17ace918.png)

For example, if there's an enterprise "code-review" skill and you also have a personal "code-review" skill, the enterprise one wins every time. Your options:

1. Rename your skill's directory to something more distinct, because skills with the same directory name conflict. Then update `name` to match. Renaming is usually the easier path.
2. Talk to your admin about the enterprise skill

### Plugin Skills Not Appearing

Installed a plugin but can't see its skills? Run `/plugin` and check that the plugin is listed and enabled under **Installed** , then read the **Errors** tab. If you installed it during this session, run `/reload-plugins`.

If skills still don't appear after that, the plugin structure might be wrong. Skills load from a `skills/` directory at the plugin root, not from inside `.claude-plugin/`. In your shell, run `claude plugin validate` on the plugin's directory to check its manifest and the frontmatter of each skill.

### Runtime Errors

The skill loads but fails during execution. A few common causes:

- **Missing dependencies:** If your skill uses external packages, they must be installed. Add dependency info to your skill description so Claude knows what's needed.
- **Permission issues:** Scripts need execute permission. Run `chmod +x` on any scripts your skill references.
- **Path separators:** Use forward slashes everywhere, even on Windows.

### Quick Troubleshooting Checklist

- **Not triggering?** Improve your description and add trigger phrases.
- **Not loading?** Check your path, file name, and YAML syntax.
- **Wrong skill used?** Make descriptions more distinct from each other.
- **Being shadowed?** Check the priority hierarchy and rename if needed.
- **Plugin skills missing?** Check `/plugin` for errors, then run `/reload-plugins`.
- **Runtime failure?** Check dependencies, permissions, and paths.

### Lesson reflection

- Have you encountered any of these troubleshooting scenarios in your own work? Which fix would have saved you the most time?
- How would you set up a process to validate skills before sharing them with your team?

### Course wrap-up

Congratulations on completing Introduction to Agent Skills! You've learned how to create, configure, share, and troubleshoot skills in Claude Code. As you start building skills for your own workflows, remember that the best skills come from real pain points — start with the instructions you find yourself repeating most often.
