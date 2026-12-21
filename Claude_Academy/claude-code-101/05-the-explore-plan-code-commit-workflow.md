# The explore → plan → code → commit workflow

> Source: https://academy.claude.com/courses/claude-code-101/the-explore-plan-code-commit-workflow · 8 min

### Video: The explore → plan → code → commit workflow

Correction: The video says to select approve. No option has that name. The words in brackets, at 1:12 and 1:18, correct what the video says.

If you take one thing away from Claude Code, let it be this workflow. Explore, plan, code, and commit. Without this, most people jump straight to asking Claude to write code, which means more course correcting later on.

<!-- visual at 00:00 skipped: title card "The Explore, Plan, Code and Commit Workflow" -->
<!-- visual at 00:22 skipped: section title card "Explore and Plan" -->

The fastest way to handle step one and two is with plan mode. With plan mode, Claude can't edit files. It just reads files to gather research on how to tackle its implementation. To enter plan mode, hit shift and tab until you see the plan mode under the text input. I need to add WebP conversion to our image upload pipeline. Figure out where in the pipeline it should happen, whether we need new dependencies and how to approach it. And Claude will read relevant files, do some web searches and give you a plan of action. Make sure you review it and determine if it meets your criteria. Otherwise, you can ask it to add on or revise some areas. Perfect. And this right here is the best place to course correct because it's before any code is written. You can also use Explore without being in plan mode by just asking Claude to explore your code base.

<!-- visual at 01:12 skipped: section title card "Code" -->

Now, once the plan looks good, you can select [one of the "Yes" options] to accept the plan and let Claude tackle all the list items it provided.

<!-- diagram from video at 01:16 -->
*(on screen at 01:16: plan-approval prompt in the terminal)*

```
Verification

1. npm install succeeds with sharp
2. Upload a JPEG/PNG/GIF avatar → confirm the saved file in uploads/avatars/ is .webp
3. Confirm avatar_url in the response ends with .webp
4. Fetch the avatar URL → confirm it serves with Content-Type: image/webp
5. Upload a new avatar → confirm old .webp file is deleted
6. Upload a corrupt/invalid file → confirm 422 error, no orphaned files

Claude has written up a plan and is ready to execute. Would you like to proceed?

❯ 1. Yes, clear context (12% used) and auto-accept edits
  2. Yes, auto-accept edits
  3. Yes, manually approve edits
  4. Type here to tell Claude what to change

ctrl-g to edit in VS Code · ~/.claude/plans/merry-moseying-dijkstra.md
```

[The option you pick has Claude ask before each edit, or run in auto mode, or auto-accept file edits if auto mode isn't available to you.] Claude will do its best to troubleshoot your codebase before considering the plan finished, but at times you'll need to course correct.

This is the benefit of working with plan mode, because after the plan is finished, we also have the context of how it got to the results to help it guide its next decision.

<!-- diagram from video at 01:34 -->
*(on screen at 01:34: the same prompt, zoomed out)*

```
- src/index.ts — static serving already handles .webp files
- src/services/userService.ts — avatar_url is just a string, extension-agnostic
- Existing avatars (.jpg, .png) will be cleaned up normally when users upload new ones

Verification

1. npm install succeeds with sharp
2. Upload a JPEG/PNG/GIF avatar → confirm the saved file in uploads/avatars/ is .webp
3. Confirm avatar_url in the response ends with .webp
4. Fetch the avatar URL → confirm it serves with Content-Type: image/webp
5. Upload a new avatar → confirm old .webp file is deleted
6. Upload a corrupt/invalid file → confirm 422 error, no orphaned files

Claude has written up a plan and is ready to execute. Would you like to proceed?

❯ 1. Yes, clear context (12% used) and auto-accept edits
  2. Yes, auto-accept edits
  3. Yes, manually approve edits
  4. Type here to tell Claude what to change

ctrl-g to edit in VS Code · ~/.claude/plans/merry-moseying-dijkstra.md
```

In order for Claude to be confident in its results, it has to be clear on what it deems correct.

<!-- diagram from video at 01:44 -->
*(on screen at 01:44: a new prompt typed into Claude Code with plan mode on)*

```
❯ My app need a dark mode implemented across the entire app. Can you create a toggle switch on
  the header that allows a user to toggle betwee light mode and dark mode? I need you to find
  a good contrast color that works based on my existing light theme.

  ⏸ plan mode on (shift+tab to cycle)                                                    ⧉ In index.ts
```

When writing your plan, make this explicit. Adding tools that will help Claude complete its goals will remove a lot of back and forth. For example, if you're building web UIs, make sure you have the Claude in Chrome extension so that Claude Code can control a tab and test out the UI before deeming it finished. In your project, include a test suite that Claude can continuously validate on. Claude can even write tests for you. Before passing this off to Claude, make sure that the tests are a source of truth for you and your team to avoid any false positives. Quick tip, if you find Claude keeps running into these same issues, ask Claude to save the solution to its CLAUDE.md file.

Now, once you have tested for yourself and are happy with the results, it's time to push your code. A tip before you commit, run a subagent code reviewer to look at your code. Then you get Claude to generate a commit message for you in your style. Rinse and repeat.

If you want to be effective with Claude Code, follow the explore, plan, code, and commit workflow. Exploration will give the relevant context Claude needs for your project. Plan will create a plan of action that Claude will use to determine if they are successful. Code is the back and forth that you and Claude do before settling on the final outcomes of the plan. Commit helps you review and push your code so you can start on your next feature.

<!-- visual at 03:10 skipped: end card "claude.com/courses" -->

**Summary:** If you take one thing away from this course, let it be this workflow: Explore, Plan, Code, and Commit. Without it, most people jump straight to asking Claude to write code — which means more course-correcting later on.

### Explore and Plan

The fastest way to handle these first two steps is with **Plan Mode** . In plan mode, Claude can't edit files. It reads files and runs shell commands to explore, gathering information about how it will tackle the implementation.

To enter plan mode, press `Shift + Tab` until the status bar shows `plan mode on`. Then write a prompt like:

![Claude Code status bar showing plan mode on with shift+tab to cycle](images/9305469e9745.jpg)

I need to add WebP conversion to our image upload pipeline. Figure out where in the pipeline it should happen, whether we need new dependencies, and how to approach it.

Claude will read relevant files, run some web searches, and give you a plan of action. Review it and decide if it meets your criteria. If not, ask it to revise specific areas.

![Claude Code presenting the plan with options to approve, revise areas, or ask questions](images/8c9aa778ca4d.jpg)

This is the best place to course-correct because it's before any code is written. You can also run the explore subagent without being in plan mode if you just want a general summary of your codebase without intending to make changes afterward.

### Code

Once the plan looks good, select one of the "Yes" options to accept it and let Claude work through the list items. The option you pick sets your permission mode. One has Claude ask you before each edit. The other runs in auto mode with a background safety check screening most actions, or auto-accepts file edits if auto mode isn't available to you.

Claude will do its best to troubleshoot before considering the plan "finished," but at times you'll need to step in. This is the benefit of working with Plan Mode — after execution, you also have the context of how you got to the results, which helps guide Claude's next decisions.

A few tips to make the coding phase smoother:

- **Define success criteria.** For Claude to be confident in its results, it needs to be clear on what "correct" looks like. Make this explicit when writing your plan.
- **Add tools.** Tools that help Claude complete its goals remove a lot of back and forth. For example, if you're building web UIs, install the Claude in Chrome extension so Claude Code can control a browser tab and test the UI directly.

![The Claude in Chrome extension page in the Chrome Web Store](images/bf3b9eb343e3.jpg)

- **Include a test suite.** Give Claude a test suite it can continuously validate against. Claude can even write tests for you. Before handing this off, make sure the tests are a reliable source of truth to avoid false positives.

**Quick tip:** If you find Claude keeps running into the same issues, ask it to save the solution to its CLAUDE.md file.

### Commit

Once you've tested the changes yourself and are happy with the results, it's time to push your code. Before you commit, run a **subagent code reviewer** to look at your work. A subagent gets a fresh pair of eyes on the codebase — it doesn't carry the bias the main agent might have from the session.

![A code-reviewer subagent running in Claude Code, reading files and reviewing recent changes](images/71eb4af72cb6.jpg)

Then get Claude to generate a commit message in your style. Rinse and repeat.

### Recap

To be effective with Claude Code, follow the Explore, Plan, Code, and Commit workflow:

- **Explore** gives Claude the relevant context it needs for your project.
- **Plan** creates a plan of action that Claude uses to measure success.
- **Code** is the back and forth between you and Claude before settling on the final outcome.
- **Commit** helps you review and push your code so you can start on your next feature.
