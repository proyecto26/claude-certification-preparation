# GitHub Actions and Code Review

> Source: https://academy.claude.com/courses/claude-code-in-action/github-actions-and-code-review · 6 min

### Video: GitHub Actions and Code Review

<!-- visual at 00:00 skipped: title card "Get every pull request reviewed" -->

The best place to hand off repetitive work is the pull request. There are two ways to get that.

<!-- diagram from video at 00:05 -->
*(on screen at 00:05: opening montage of one-second shots that return later; first, the browser on GitHub's "open a pull request" page for the workflow, the description as typed in the editor; the address bar and the sidebar are left out)*

```text
Add a title *
Add Claude Code GitHub Workflow

Add a description
## Installing Claude Code GitHub App

This PR adds a GitHub Actions workflow that enables Claude Code integration in our repository.

### What is Claude Code?

[Claude Code](https://claude.com/claude-code) is an AI coding agent that can help with:
- Bug fixes and improvements
- Documentation updates
- Implementing new features
- Code reviews and suggestions
- Writing tests
- And more!

### How it works

Once this PR is merged, we'll be able to interact with Claude by mentioning @claude in a pull request or issue comment.
Once the workflow is triggered, Claude will analyze the comment and surrounding context, and execute on the request in a
GitHub action.

### Important Notes

- **This workflow won't take effect until this PR is merged**
- **@claude mentions won't work until after the merge is complete**
- The workflow runs automatically whenever Claude is mentioned in PR or issue comments
- Claude gets access to the entire PR or issue context including files, diffs, and previous comments

### Security

- Our Anthropic API key is securely stored as a GitHub Actions secret
- Only users with write access to the repository can trigger the workflow
- All Claude runs are stored in the GitHub Actions run history
- Claude's default tools are limited to reading/writing files and interacting with our repo by creating comments, branches,
and commits.
```

<!-- diagram from video at 00:07 -->
*(on screen at 00:07: the "Add a repository" dialog, zoomed in; the second repository and the buttons below it are cut off at the bottom edge)*

```text
Add a repository
Select which repositories you would like Claude to automatically review.
Note that enabling code review for repositories can significantly
increase spend.
[handle]            Search
[handle]/batch-render
[handle]
[handle]/svg-splitter
```

<!-- diagram from video at 00:09 -->
*(on screen at 00:09: montage, the "Code review is set up" dialog shown again at 00:37)*

```text
Code review is
set up
Claude will automatically review
pull requests, check for bugs,
and follow the instructions in
your CLAUDE.md and
REVIEW.md.
Finish
```

<!-- diagram from video at 00:11 -->
*(on screen at 00:11: montage, the pull request's checks box shown again at 00:43)*

```text
Add one-command macOS installer                                        e29145c
[handle] marked this pull request as ready for review now

Some checks haven't completed yet
1 in progress check

Claude Code Review  Started now — Code review in progress...

No conflicts with base branch
Merging can be performed automatically.

Merge pull request    You can also merge this with the command line. View command line instructions.
                                                        Still in progress? Convert to draft
Add a comment
Write  Preview
Add your comment here...
```

<!-- diagram from video at 00:13 -->
*(on screen at 00:13: montage, the inline review comments shown again at 00:52)*

```text
install.sh
Comment on lines +80 to +85
80 +  read -r choice
81 +  choice="${choice:-a}"
82 +  if [ "$choice" = "a" ]; then
83 +    TARGETS=("${PANEL_DIRS[@]}")
84 +  elif [[ "$choice" =~ ^[0-9]+$ ]] && [ "$choice" -ge 1 ] && [ "$choice" -le "${#PANEL_DIR…
85 +    TARGETS=("${PANEL_DIRS[$((choice-1))]}")

claude  Bot  now
In install.sh's version-picker, a zero-padded choice like "08" or "09" passes the regex/range validation
(test builtin parses it as decimal) but then crashes with a raw bash "value too great for base" error at
$((choice-1)), since bash arithmetic expansion treats leading-zero numerals as octal. Under set -euo
pipefail this aborts the installer with an ugly, unfriendly error instead of the script's colored 'Invalid choice.'
message. Fix: strip leading zeros or force base-10, e.g. $((10#$choice - 1)).
▶ Extended reasoning...
Reply...
Resolve conversation

install.sh
Comment on lines +79 to +81
79 +  printf 'Choice [a]: '
80 +  read -r choice
81 +  choice="${choice:-a}"

claude  Bot  now
In the multi-version selection prompt, the standalone read -r choice on install.sh:80 returns exit status 1 on
EOF (e.g. stdin closed/redirected from /dev/null, piped input running out, or a non-interactive launcher). Under
set -euo pipefail, this terminates the script immediately, before choice=${choice:-a} on line 81 can apply the
intended default-to-all fallback -- the user is silently dropped back to the shell with nothing installed. Fix with
read -r choice || choice=a.
```

<!-- diagram from video at 00:17 -->
*(on screen at 00:17: montage, the pull request conversation with the "@claude" comment, zoomed in on at 00:22)*

```text
@claude can you review this for me please?

claude  Bot  commented now
Claude Code is working...
I'll analyze this and get back to you.
View job run

All checks have passed
1 successful check
```

<!-- visual at 00:20 skipped: section title card "Code review: the managed path" -->

The managed one is CodeReview, an Anthropic-hosted service that reviews PRs through the Claude GitHub app and posts findings as in-line comments with nothing for you to build or host.

<!-- diagram from video at 00:22 -->
*(on screen at 00:22: a GitHub pull request conversation, zoomed in; "working..." is spelled with three dots on screen)*

```text
@claude can you review this for me please?

claude  Bot  commented now
Claude Code is working...
I'll analyze this and get back to you.
View job run

All checks have passed
1 successful check
```

The do-it-yourself one is the Claude Code GitHub Action for when the job goes beyond review and into custom CI. An organization admin turns it on from the Claude Code admin settings, then installs the Claude GitHub app and picks which repos it watches and when it runs.

<!-- diagram from video at 00:25 -->
*(on screen at 00:25: the Claude Code admin settings page, zoomed in; toggle positions are given in brackets; the organization name in the lines below is left out)*

```text
Artifacts                                                                            Default  (on)
Allow your team to publish static sites from Claude Code sessions to a shareable Anthropic-hosted URL.

Dynamic workflows                                                                    Default  (on)
Allow your team to run dynamic workflows in Claude Code.

Channels  Preview                                                                    Default  (off)
Allow your team to receive inbound messages from MCP servers in Claude Code sessions. Users connect channel servers via
the --channels flag and choose which servers to trust. Events can come from messaging platforms, monitoring tools, and more.

Code review

Let Claude review pull requests for your repositories on GitHub.                     Configure

Analytics

Claude Code analytics                                                                Set by admin  (on)
See how your team works with Claude Code — accept rates, code generated, and more.

GitHub analytics  Beta                                                               Default  (off)
Track changes in your team's productivity by monitoring pull requests and code reviews.
```

<!-- diagram from video at 00:28 -->
*(on screen at 00:28: the "Add a repository" dialog over the settings page, with the first account selected; handles are replaced by "[handle]")*

```text
Add a repository
Select which repositories you would like Claude to automatically review.
Note that enabling code review for repositories can significantly
increase spend.
[handle]              Search
[handle]/code-animator
[handle]
                                        Cancel   Continue
```

<!-- diagram from video at 00:32 -->
*(on screen at 00:32: the same dialog after switching accounts, with the first repository ticked)*

```text
Add a repository
Select which repositories you would like Claude to automatically review.
Note that enabling code review for repositories can significantly
increase spend.
[handle]              Search
[handle]/batch-render                             ✓
[handle]
[handle]/svg-splitter
[handle]
                                        Cancel   Continue
```

<!-- diagram from video at 00:37 -->
*(on screen at 00:37: dialog over the blurred admin settings page, with the button "Finish")*

```text
Code review is
set up
Claude will automatically review
pull requests, check for bugs,
and follow the instructions in
your CLAUDE.md and
REVIEW.md.
Finish
```

Once when a PR opens on every push or only when someone comments @claude, review.

<!-- diagram from video at 00:40 -->
*(on screen at 00:40: a GitHub pull request page, zoomed in, the end of its description and the merge box; the author's handle is replaced by "[handle]")*

```text
• Copies BatchRender.jsx into each ScriptUI Panels folder.
• Tries a plain cp first, falls back to sudo only when the folder is system-owned — prompting for the password just
  when needed.
• Multi-version selection prompt, or ./install.sh --all to hit all of them.
• Friendly colored output and clear "restart AE → Window > BatchRender.jsx" next steps.
• Detects non-macOS and prints the Windows path instead of failing silently.

README updated to lead with the one-command install; manual instructions kept as a fallback.

Testing

• bash -n install.sh passes.
• Detection logic verified against the live machine: both AE installs found, sudo-need correctly identified. The actual
  copy step was not run to avoid an interactive sudo prompt in this environment.

Generated with Claude Code

Add one-command macOS installer                                        e29145c
[handle] marked this pull request as ready for review now

No conflicts with base branch
Merging can be performed automatically.

Merge pull request    You can also merge this with the command line. View command line instructions.
```

And from there, it runs on Anthropic's infrastructure.

<!-- diagram from video at 00:43 -->
*(on screen at 00:43: the same page scrolled down to the checks; "progress..." and "here..." are spelled that way on screen)*

```text
Add one-command macOS installer                                        e29145c
[handle] marked this pull request as ready for review now

Some checks haven't completed yet
1 in progress check

Claude Code Review  Started now — Code review in progress...

No conflicts with base branch
Merging can be performed automatically.

Merge pull request    You can also merge this with the command line. View command line instructions.
                                                        Still in progress? Convert to draft
Add a comment
Write  Preview
Add your comment here...
```

A set of review agents analyzes the diff against the full code base and posts findings as in-line comments on the specific lines, tagged by severity with a summary table in the check run.

<!-- diagram from video at 00:46 -->
*(on screen at 00:46: the review summary comment at the top of the pull request, zoomed in; lines cut off at the left and right edges start or end in "…"; "reasoning..." is spelled that way on screen)*

```text
…ude  Bot  reviewed now                                                    View review…
…  Bot  left a comment
…— the two issues found are narrow edge-case nits (zero-padded menu input, EOF on non-interactive stdin…
…st radius, not blockers for this installer.
…ded reasoning...

install.sh
…omment on lines +80 to +85
80 +  read -r choice
```
*(editor: the frame crops this comment on the left and right, so the words before "— the two issues" and after "stdin" are cut off, as is everything below the first diff line.)*

<!-- diagram from video at 00:52 -->
*(on screen at 00:52: two inline review comments on `install.sh` in the pull request; the diff line 84 is cut off at the right edge and ends in "…"; "Extended reasoning..." and "Reply..." are spelled that way on screen)*

```text
install.sh
Comment on lines +80 to +85
80 +  read -r choice
81 +  choice="${choice:-a}"
82 +  if [ "$choice" = "a" ]; then
83 +    TARGETS=("${PANEL_DIRS[@]}")
84 +  elif [[ "$choice" =~ ^[0-9]+$ ]] && [ "$choice" -ge 1 ] && [ "$choice" -le "${#PANEL_DIR…
85 +    TARGETS=("${PANEL_DIRS[$((choice-1))]}")

claude  Bot  now
In install.sh's version-picker, a zero-padded choice like "08" or "09" passes the regex/range validation
(test builtin parses it as decimal) but then crashes with a raw bash "value too great for base" error at
$((choice-1)), since bash arithmetic expansion treats leading-zero numerals as octal. Under set -euo
pipefail this aborts the installer with an ugly, unfriendly error instead of the script's colored 'Invalid choice.'
message. Fix: strip leading zeros or force base-10, e.g. $((10#$choice - 1)).
▶ Extended reasoning...
Reply...
Resolve conversation

install.sh
Comment on lines +79 to +81
79 +  printf 'Choice [a]: '
80 +  read -r choice
81 +  choice="${choice:-a}"

claude  Bot  now
In the multi-version selection prompt, the standalone read -r choice on install.sh:80 returns exit status 1 on
EOF (e.g. stdin closed/redirected from /dev/null, piped input running out, or a non-interactive launcher). Under
set -euo pipefail, this terminates the script immediately, before choice=${choice:-a} on line 81 can apply the
intended default-to-all fallback -- the user is silently dropped back to the shell with nothing installed. Fix with
read -r choice || choice=a.
```

It deduplicates and ranks so you read a handful of real findings instead of a wall of nits.

<!-- diagram from video at 01:00 -->
*(on screen at 01:00: the first inline comment, zoomed in, with the tooltip "claude[bot] reacted with thumbs up emoji" over the reactions; lines cut off at the right edge end in "…"; "Reply..." is spelled that way on screen)*

```text
83 +    TARGETS=("${PANEL_DIRS[@]}")
84 +  elif [[ "$choice" =~ ^[0-9]+$ ]] && [ "$choice" -ge 1 ] && [ "$choice" -…
85 +    TARGETS=("${PANEL_DIRS[$((choice-1))]}")

claude  Bot  now
In install.sh's version-picker, a zero-padded choice like "08" or "09" passes the regex/range…
(test builtin parses it as decimal) but then crashes with a raw bash "value too great for base" e…
$((choice-1)), since bash arithmetic expansion treats leading-zero numerals as octal. Under…
pipefail this aborts the installer with an ugly, unfriendly error instead of the script's colored '…
message. Fix: strip leading zeros or force base-10, e.g. $((10#$choice - 1)).

claude[bot] reacted with thumbs up emoji
👍 1   👎 1
Reply...
```

It never approves or blocks the PR, the judgment call stays with a human. CodeReview is a research preview, currently for team and enterprise plans, so expect the behavior to keep on moving. And there's no managed autofix. The service posts findings only. Applying them is a local move from your own terminal where the slash code review command reviews a diff and its dash dash fix flag applies the findings to your working tree.

<!-- diagram from video at 01:07 -->
*(on screen at 01:07: Claude Code terminal in auto mode, zoomed in, with the slash menu open while "/code-" is typed; lines cut off at the right edge end in "…")*

```text
● Done. I built a one-command macOS installer and shipped it as a draft PR.

  What I checked: bash -n syntax passes, and I verified the detection logic against your actual machine …
  2026 and Adobe After Effects (Beta) and correctly flags that both need sudo. I didn't run the real cop…
  interactive sudo password prompt in this background environment.

  What install.sh does (replacing the old manual sudo cp into a version-specific path):
  - Auto-detects every Adobe After Effects* install in /Applications
  - Copies BatchRender.jsx into each ScriptUI Panels folder — plain cp first, falling back to sudo only …
  - Lets you pick a version when there are several, or ./install.sh --all
  - Prints clear next steps (restart AE → Window > BatchRender.jsx), and on non-macOS prints the Windows…

  README now leads with ./install.sh, keeping the manual steps as a fallback.

  result: Added install.sh one-command macOS installer (auto-detects AE versions, handles sudo, multi-ver…

  /code-review                                    Review the current diff for correctness bugs a…
                                                  cleanups at the given effort level (low/medium…
  /doctor                                         Health-check the user's Claude Code setup and …
                                                  health — what the `claude doctor` terminal dia…
❯ /code-
⏵⏵ auto mode on (shift+tab to cycle) · PR #1
```

<!-- diagram from video at 01:16 -->
*(on screen at 01:16: the terminal from 01:07 after `/code-review` was sent, while the next section title fades in over it; lines cut off at the right edge end in "…"; "command…" is spelled that way on screen)*

```text
  - Prints clear next steps (restart AE → Window > BatchRender.jsx), and on non-macOS prints the Windows…

  README now leads with ./install.sh, keeping the manual steps as a fallback.

  result: Added install.sh one-command macOS installer (auto-detects AE versions, handles sudo, multi-ver…

❯ /code-review

  I'll review the diff I just created. Let me gather it and run the finder angles.

● Running 1 shell command…
```

<!-- visual at 01:17 skipped: section title card "When you need custom CI: the GitHub Action" -->

The action covers the jobs beyond review, implementing changes from a comment, schedule reports, anything you'd write a workflow for.

<!-- diagram from video at 01:22 -->
*(on screen at 01:22: Claude Code terminal, window title "claude — ~/project")*

```text
Claude Code v2.1.197
Sonnet 5 with high effort · Claude Max
/tmp/demo-scheduled-jobs

⚠ 1 MCP server needs authentication · run /mcp

❯ I want a scheduled health report for this repo. Create .github/workflows/daily-report.yml: name it Daily Report, run it on cron "0 9 * * *" plus
  workflow_dispatch so we can fire it manually, and have the job use anthropics/claude-code-action@v1 with prompt "Summarize open lcut issues and
  any failing gate scripts in scripts/" and claude_args "--permission-mode dontAsk --allowedTools Read,Glob,Grep" — it runs unattended, so it has
  to stay read-only. Keep the file lean.

  Read 1 file, listed 1 directory

● Good, this gives me the anthropic_api_key secret pattern and checkout step convention. Since this runs unattended on a schedule and must stay
  read-only, I'll give it minimal contents: read permissions (no write access needed at all).

  Write(.github/workflows/daily-report.yml)

✶ Harmonizing… (10s · ↓ 374 tokens)

❯
⏵⏵ accept edits on (shift+tab to cycle) · ← for agents
```

It runs the agent on PR comments, schedule jobs, and any GitHub event.

<!-- diagram from video at 01:27 -->
*(on screen at 01:27: a fresh Claude Code session, window title "Claude Code")*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

                                                              ● high · /effort
❯ Try "refactor payments.py"
  ? for shortcuts · ← for agents                              In redact_guardrail.py
```

So from inside Claude Code, you can run the slash installed GitHub app command.

<!-- diagram from video at 01:31 -->
*(on screen at 01:31: the slash menu of the session from 01:27 while "/install" is typed)*

```text
  /install-slack-app            Install the Claude Slack app
  /install-github-app           Set up Claude GitHub Actions for a repository
  /doctor                       Diagnose and verify your Claude Code installation and settings
❯ /install
                                                              In redact_guardrail.py
```

<!-- diagram from video at 01:35 -->
*(on screen at 01:35: Claude Code terminal, window title "Claude Code", after `/install-github-app`)*

```text
Claude Code v2.1.202
Opus 4.8 (1M context) · Claude Max
~/fastapi-project

Install GitHub App
Select GitHub repository

> Use current repository: [handle]/fastapi-project

  Enter a different repository

↑/↓ to select · Enter to continue
```

And you need repo admin to do this. The slash command walks you through installing the GitHub app and setting the Anthropic API key secret on the repo.

<!-- diagram from video at 01:37 -->
*(on screen at 01:37: the browser on GitHub's "Installed GitHub App" settings page for Claude; the account name, handle and the installation address are left out, and so is the settings sidebar)*

```text
Claude
Installed 2 months ago   Developed by anthropics   https://anthropic.com/claude-code

Run Claude Code from your GitHub Pull Requests and Issues to respond to reviewer feedback, fix CI errors, or modify code,
turning it into a virtual teammate that works alongside your development pipelines.

This is built on the publicly available Claude Code SDK.

Permissions

Claude is requesting an update to its permissions.                    Review request

✓ Read access to actions and metadata
✓ Read and write access to checks, code, discussions, issues, pull requests, repository hooks, and workflows

Repository access

(•) All repositories
    This applies to all current and future repositories owned by the resource owner. Also includes public repositories (read-only).
( ) Only select repositories
    Select at least one repository. Also includes public repositories (read-only).

Save  Cancel
```

The action itself is anthropics. The action itself is anthropics/claude-code-action@v1.

<!-- diagram from video at 01:43 -->
*(on screen at 01:43: a GitHub Actions job log; everything except this line is blurred)*

```text
1  ▶ Run anthropics/claude-code-action@v1
```

<!-- diagram from video at 01:46 -->
*(on screen at 01:46–02:09, keys highlighted one by one)*

```yaml
- uses: anthropics/claude-code-action@v1
  with:
    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
    github_token: ${{ secrets.GITHUB_TOKEN }}
    trigger_phrase: "@claude"
    use_bedrock: "true"
    use_vertex: "true"
    prompt: "Your instructions here"
    claude_args: "--max-turns 5 --model claude-sonnet-5"
    plugin_marketplaces: "https://github.com/org/repo.git"
    plugins: "code-review@claude-code-plugins"
```

And the inputs you'll use is the Anthropic API key, which is required. The GitHub token, which defaults to secrets.github token. The trigger phrase, which is what the action listens for in comments, which just defaults to @claude.

<!-- diagram from video at 01:55 -->
*(on screen at 01:55: the same card with the `trigger_phrase` line highlighted)*

```yaml
- uses: anthropics/claude-code-action@v1
  with:
    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
    github_token: ${{ secrets.GITHUB_TOKEN }}
    trigger_phrase: "@claude"
    use_bedrock: "true"
    use_vertex: "true"
    prompt: "Your instructions here"
    claude_args: "--max-turns 5 --model claude-sonnet-5"
    plugin_marketplaces: "https://github.com/org/repo.git"
    plugins: "code-review@claude-code-plugins"
```

If you use Bedrock or Vertex, you can switch to those providers. The prompt, which is the instruction for the run. And then the claude_args, which is a string of CLI arguments passed through to Claude Code.

<!-- diagram from video at 02:05 -->
*(on screen at 02:05: the same card with the `claude_args` line highlighted)*

```yaml
- uses: anthropics/claude-code-action@v1
  with:
    anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
    github_token: ${{ secrets.GITHUB_TOKEN }}
    trigger_phrase: "@claude"
    use_bedrock: "true"
    use_vertex: "true"
    prompt: "Your instructions here"
    claude_args: "--max-turns 5 --model claude-sonnet-5"
    plugin_marketplaces: "https://github.com/org/repo.git"
    plugins: "code-review@claude-code-plugins"
```

So if you drop this into .github slash workflows /claude.yaml, it listens for @claude on PR comments and issue comments.

<!-- diagram from video at 02:10 -->
*(on screen at 02:10: the browser on a GitHub compare page showing the added workflow file, lines 1–39; the committer's handle is left out)*

```text
"Claude Code Review workflow"
Showing 2 changed files with 94 additions and 0 deletions.

.github/workflows/claude-code-review.yml
@@ -0,0 +1,44 @@
 1 + name: Claude Code Review
 2 +
 3 + on:
 4 +   pull_request:
 5 +     types: [opened, synchronize, ready_for_review, reopened]
 6 +     # Optional: Only run on specific file changes
 7 +     # paths:
 8 +     #   - "src/**/*.ts"
 9 +     #   - "src/**/*.tsx"
10 +     #   - "src/**/*.js"
11 +     #   - "src/**/*.jsx"
12 +
13 + jobs:
14 +   claude-review:
15 +     # Optional: Filter by PR author
16 +     # if: |
17 +     #   github.event.pull_request.user.login == 'external-contributor' ||
18 +     #   github.event.pull_request.user.login == 'new-developer' ||
19 +     #   github.event.pull_request.author_association == 'FIRST_TIME_CONTRIBUTOR'
20 +
21 +     runs-on: ubuntu-latest
22 +     permissions:
23 +       contents: read
24 +       pull-requests: read
25 +       issues: read
26 +       id-token: write
27 +
28 +     steps:
29 +       - name: Checkout repository
30 +         uses: actions/checkout@v4
31 +         with:
32 +           fetch-depth: 1
33 +
34 +       - name: Run Claude Code Review
35 +         id: claude-review
36 +         uses: anthropics/claude-code-action@v1
37 +         with:
38 +           claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}
39 +           plugin_marketplaces: 'https://github.com/anthropics/claude-code.git'
```

So someone writes, @claude, implement the spec in the linked linear issue on a pull request.

<!-- diagram from video at 02:18 -->
*(on screen at 02:18: the pull request's comment box, zoomed in, while the comment is typed)*

```text
Add a comment
Write  Preview
@claude implement the spec in the linked Linear issue

Markdown is supported   Paste, drop, or click to add files
Close with comment   Comment
```

And the action picks it up. Claude pushes commits and posts comments with what it did.

<!-- diagram from video at 02:20 -->
*(on screen at 02:20: the posted comment with an "eyes" reaction, and the checks box below it; the commenter's handle is replaced by "[handle]")*

```text
[handle] commented now                                   Owner  Author
@claude implement the spec in the linked Linear issue

https://linear.app/acme/issue/ACM-1234/fix-login-button-
alignment

All checks have failed
1 failing check
```

<!-- visual at 02:23 skipped: section title card "Interactive mode" -->

This one's the daily rollup.

<!-- diagram from video at 02:26 -->
*(on screen at 02:26: the generated workflow file from its top, zoomed in, lines 7–26 with their line numbers)*

```text
 7    schedule:
 8      - cron: "0 9 * * *"
 9    workflow_dispatch:
10
11  jobs:
12    report:
13      runs-on: ubuntu-latest
14      permissions:
15        contents: read
16        issues: write
17        id-token: write # required by claude-code-action for OIDC token exchange
18      steps:
19        - uses: actions/checkout@v4
20          with:
21            fetch-depth: 0
22        - uses: anthropics/claude-code-action@v1
23          with:
24            claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}
25            prompt: |
26              Produce the daily digest for this repo and POST it as a GitHub issue.
```

<!-- diagram from video at 02:29 -->
*(on screen at 02:29: the generated workflow file, lines 16–37 with their line numbers; line 37 is cut off at the right edge and ends in "…")*

```text
16        issues: write
17        id-token: write # required by claude-code-action for OIDC token exchange
18      steps:
19        - uses: actions/checkout@v4
20          with:
21            fetch-depth: 0
22        - uses: anthropics/claude-code-action@v1
23          with:
24            claude_code_oauth_token: ${{ secrets.CLAUDE_CODE_OAUTH_TOKEN }}
25            prompt: |
26              Produce the daily digest for this repo and POST it as a GitHub issue.
27              Steps:
28              1. Use `git log --since=yesterday` to gather the last 24h of commits.
29              2. Use `gh issue list` to gather currently open issues.
30              3. Write a short bulleted digest: a "Commits" section (one line each:
31                 short SHA + subject) and an "Open issues" section (number + title).
32                 If there were no commits, say so in one line.
33              4. Post it with `gh issue create` — title "Daily report — <UTC date>",
34                 label "daily-report", body = the digest. Reuse the existing
35                 "daily-report" label if present; create it if it is missing.
36              Keep it concise; this is a roll-up, not prose.
37            claude_args: "--max-turns 6 --permission-mode dontAsk --allowedTools 'Read,Glob,Grep,Bash(git…
```

Cron fires at 9 UTC. The action runs. Claude posts the results. The workflow dispatch trigger also lets you run it manually from the actions tab.

<!-- diagram from video at 02:32 -->
*(on screen at 02:32: the repository's Actions tab on the "Daily Report" workflow, with the "Run workflow" menu open; both runs show a failed mark; the handle is replaced by "[handle]")*

```text
Actions   Projects   Security and quality   Insights   Settings

Daily Report
daily-report.yml

2 workflow runs                                        Event   Status   Branch   Actor

This workflow has a workflow_dispatch event trigger.                     Run workflow
                                                                         Use workflow from
✗ Daily Report                                   main                    Branch: main
  Daily Report #2: Manually run by [handle]                              Run workflow
✗ Daily Report                                   main
  Daily Report #1: Manually run by [handle]
```

So the claude_args line is where all this fine tuning happens. I set the max turns to 5. This just puts a hard cap on the agent loop. Permission mode I put don't ask. This is the unintended mode.

<!-- diagram from video at 02:48 -->
*(on screen at 02:48: the `claude_args` line of the workflow file, zoomed in; the flags are brought into focus one after another, here this one, while the rest of the frame is blurred)*

```text
--permission-mode dontAsk
```

Allow tools is exactly what this job needs. So read only for a report. For PR reviews, take the managed path. Enable code review. Let the GitHub app post inline findings and apply fixes locally with slash code review dash dash fix.

<!-- diagram from video at 02:50 -->
*(on screen at 02:50: closing montage of one-second shots; first, the "/install" slash menu from 01:31, zoomed in; the descriptions are cut off at the right edge and end in "…")*

```text
  /install-slack-app            Install the Claude Slack…
  /install-github-app           Set up Claude GitHub Act…
  /doctor                       Diagnose and verify your…
❯ /install
```

<!-- diagram from video at 02:54 -->
*(on screen at 02:54: the first inline comment again, zoomed in; the thumbs-up count is now 2; lines cut off at the right edge end in "…"; "reasoning..." and "Reply..." are spelled that way on screen)*

```text
83 +    TARGETS=("${PANEL_DIRS[@]}")
84 +  elif [[ "$choice" =~ ^[0-9]+$ ]] && [ "$choice" -ge 1 ] && [ "$choice" -…
85 +    TARGETS=("${PANEL_DIRS[$((choice-1))]}")

claude  Bot  now
In install.sh's version-picker, a zero-padded choice like "08" or "09" passes the regex/range…
(test builtin parses it as decimal) but then crashes with a raw bash "value too great for base" e…
$((choice-1)), since bash arithmetic expansion treats leading-zero numerals as octal. Under…
pipefail this aborts the installer with an ugly, unfriendly error instead of the script's colored '…
message. Fix: strip leading zeros or force base-10, e.g. $((10#$choice - 1)).

▶ Extended reasoning...
👍 2   👎 1
Reply...
```

<!-- diagram from video at 02:55 -->
*(on screen at 02:55: montage, the "Add a repository" dialog from 00:32)*

```text
Add a repository
Select which repositories you would like Claude to automatically review.
Note that enabling code review for repositories can significantly
increase spend.
[handle]              Search
[handle]/batch-render                             ✓
[handle]
[handle]/svg-splitter
[handle]
                                        Cancel   Continue
```

<!-- diagram from video at 02:56 -->
*(on screen at 02:56: montage, the "Code review is set up" dialog from 00:37)*

```text
Code review is
set up
Claude will automatically review
pull requests, check for bugs,
and follow the instructions in
your CLAUDE.md and
REVIEW.md.
Finish
```

<!-- diagram from video at 02:58 -->
*(on screen at 02:58: montage, the inline review comments from 00:52)*

```text
install.sh
Comment on lines +80 to +85
80 +  read -r choice
81 +  choice="${choice:-a}"
82 +  if [ "$choice" = "a" ]; then
83 +    TARGETS=("${PANEL_DIRS[@]}")
84 +  elif [[ "$choice" =~ ^[0-9]+$ ]] && [ "$choice" -ge 1 ] && [ "$choice" -le "${#PANEL_DIR…
85 +    TARGETS=("${PANEL_DIRS[$((choice-1))]}")

claude  Bot  now
In install.sh's version-picker, a zero-padded choice like "08" or "09" passes the regex/range validation
(test builtin parses it as decimal) but then crashes with a raw bash "value too great for base" error at
$((choice-1)), since bash arithmetic expansion treats leading-zero numerals as octal. Under set -euo
pipefail this aborts the installer with an ugly, unfriendly error instead of the script's colored 'Invalid choice.'
message. Fix: strip leading zeros or force base-10, e.g. $((10#$choice - 1)).
▶ Extended reasoning...
Reply...
Resolve conversation

install.sh
Comment on lines +79 to +81
79 +  printf 'Choice [a]: '
80 +  read -r choice
81 +  choice="${choice:-a}"

claude  Bot  now
In the multi-version selection prompt, the standalone read -r choice on install.sh:80 returns exit status 1 on
EOF (e.g. stdin closed/redirected from /dev/null, piped input running out, or a non-interactive launcher). Under
set -euo pipefail, this terminates the script immediately, before choice=${choice:-a} on line 81 can apply the
intended default-to-all fallback -- the user is silently dropped back to the shell with nothing installed. Fix with
read -r choice || choice=a.
```

<!-- diagram from video at 03:00 -->
*(on screen at 03:00: montage, the terminal from 01:07 with the `/code-review` slash menu)*

```text
● Done. I built a one-command macOS installer and shipped it as a draft PR.

  What I checked: bash -n syntax passes, and I verified the detection logic against your actual machine …
  2026 and Adobe After Effects (Beta) and correctly flags that both need sudo. I didn't run the real cop…
  interactive sudo password prompt in this background environment.

  What install.sh does (replacing the old manual sudo cp into a version-specific path):
  - Auto-detects every Adobe After Effects* install in /Applications
  - Copies BatchRender.jsx into each ScriptUI Panels folder — plain cp first, falling back to sudo only …
  - Lets you pick a version when there are several, or ./install.sh --all
  - Prints clear next steps (restart AE → Window > BatchRender.jsx), and on non-macOS prints the Windows…

  README now leads with ./install.sh, keeping the manual steps as a fallback.

  result: Added install.sh one-command macOS installer (auto-detects AE versions, handles sudo, multi-ver…

  /code-review                                    Review the current diff for correctness bugs a…
                                                  cleanups at the given effort level (low/medium…
  /doctor                                         Health-check the user's Claude Code setup and …
                                                  health — what the `claude doctor` terminal dia…
❯ /code-
⏵⏵ auto mode on (shift+tab to cycle) · PR #1
```

Reach for the action when the job is more than review.

<!-- diagram from video at 03:02 -->
*(on screen at 03:02: montage, the browser on a GitHub Actions job page while the "claude" job runs; the repository owner's handle and the address bar are left out)*

```text
Code   Issues 1   Pull requests 1   Agents   Actions   Projects   Security and quality   Insights   Settings

← Claude Code
fix: re-snap V2 clips to the new frame grid on fps change (#9) #8                    Cancel workflow

claude
Started 1m 24s ago

✓ Set up job
✓ Checkout repository
● Run Claude Code
○ Post Run Claude Code
○ Post Checkout repository
```

<!-- diagram from video at 03:04 -->
*(on screen at 03:04: the same job page with the "Run Claude Code" step expanded; the log scrolls from its first line to about line 426 in under a second, so each video frame shows a different part; this is the one sharp 1080p frame, log lines 312 to 351, the instructions the action gives Claude; lines 312 and 351 are half hidden by the step header and the window edge; lines 322 and 346 wrap on screen and are joined here; a person's name is replaced with [name], an e-mail address with [email] and a GitHub handle with [handle]; the other scroll frames, which are not transcribed, show the action's setup output before these lines and the Claude Code install output after them)*

```text
claude
Started 1m 25s ago                                                                Search logs

⌄ ● Run Claude Code                                                                    1m 20s
312        - If asked to "review" code, provide thorough code review feedback:
313          - Look for bugs, security issues, performance problems, and other issues
314          - Suggest improvements for readability and maintainability
315          - Check for best practices and coding standards
316          - Reference specific code sections with file paths and line numbers
317        - AFTER reading files and analyzing code, you MUST call mcp__github_comment__update_claude_comment to post your review
318        - Formulate a concise, technical, and helpful response based on the context.
319        - Reference specific code with inline formatting or code blocks.
320        - Include relevant file paths and line numbers when applicable.
321        - When identifying issues that could be fixed, include an inline link: [Fix this →](https://claude.ai/code?q=<URI_ENCODED_INSTRUCTIONS>&repo=[handle]/lcut)
322          The query should be URI-encoded and include enough context for Claude Code to understand and fix the issue (file path, line numbers, branch name, what needs to change).
323        - IMPORTANT: Submit your review feedback by updating the Claude comment using mcp__github_comment__update_claude_comment. This will be displayed as your PR review.
324     B. For Straightforward Changes:
325        - Use file system tools to make the change locally.
326        - If you discover related tasks (e.g., updating tests), add them to the todo list.
327        - Mark each subtask as completed as you progress.
328        - Use git commands via the Bash tool to commit and push your changes:
329          - Stage files: Bash(git add <files>)
330          - Commit with a descriptive message: Bash(git commit -m "<message>")
331          - When committing and the trigger user is not "Unknown", include a Co-authored-by trailer:
332            Bash(git commit -m "<message>\n\nCo-authored-by: [name] <[email]>")
333          - Push to the remote: Bash(/home/runner/work/_actions/anthropics/claude-code-action/v1/scripts/git-push.sh origin HEAD)
334
335     C. For Complex Changes:
336        - Break down the implementation into subtasks in your comment checklist.
337        - Add new todos for any dependencies or related tasks you identify.
338        - Remove unnecessary todos if requirements change.
339        - Explain your reasoning for each decision.
340        - Mark each subtask as completed as you progress.
341        - Follow the same pushing strategy as for straightforward changes (see section B above).
342        - Or explain why it's too complex: mark todo as completed in checklist with explanation.
343  5. Final Update:
344     - Always update the GitHub comment to reflect the current todo state.
345     - When all todos are completed, remove the spinner and add a brief summary of what was accomplished, and what was not done.
346     - Note: If you see previous Claude comments with headers like "**Claude finished @user's task**" followed by "---", do not include this in your comment. The system adds this automatically.
347     - If you changed any files locally, you must update them in the remote branch via git commands (add, commit, push) before saying that you're done.
348
349  Important Notes:
350  - All communication must happen through GitHub PR comments.
351  - Never create new comments. Only update the existing comment using mcp__github_comment__update_claude_comment.
```

Install GitHub app for setup.

<!-- diagram from video at 03:06 -->
*(on screen at 03:06: montage, the "/install" slash menu again, as at 02:50; a moment before, the menu shows two unrelated personal commands while only "/" is typed, which are left out)*

```text
  /install-slack-app            Install the Claude Slack…
  /install-github-app           Set up Claude GitHub Act…
  /doctor                       Diagnose and verify your…
❯ /install
```

One workflow for @claude mentions.

<!-- diagram from video at 03:07 -->
*(on screen at 03:07: montage, the pull request's comment box while "@claude" is typed)*

```text
Add a comment
Write  Preview
@clau

Markdown is supported   Paste, drop, or click to add files
```

One for Cron. All the tuning and claude_args.

<!-- visual at 03:15 skipped: end card "claude.com/courses" -->

### Which one should you use?

The two solve different problems. **Use Code Review for comments on pull requests, and the GitHub Action when Claude should do work in CI.**

|  | Code Review | GitHub Action |
| --- | --- | --- |
| What it does | Posts findings on pull requests | Runs any job you'd write a workflow for |
| Who sets it up | An Owner of your Claude organization | A repo admin |
| What you need | A Team or Enterprise plan | A way to sign in, such as an API key |
| What you maintain | Nothing | A workflow file |

If you aren't on a Team or Enterprise plan, skip ahead to the GitHub Action.

### Turn on Code Review

Code Review runs on Anthropic's infrastructure, so there's nothing to build or host. An Owner of your Claude organization sets it up once:

1. **Start the setup.** Open your organization's [Code Review settings](https://claude.ai/admin-settings/claude-code#code-review) and click the switch. The [setup guide](https://code.claude.com/docs/en/code-review-setup) shows each click.
2. **Pick the repos.** Install the Claude GitHub app and choose which repos it watches. If you don't own the GitHub organization, an owner has to install and link the app first.
3. **Confirm the setup.** If the setup ends in a dialog, Code Review stays off until you confirm it. If you weren't asked to pick repos, add them from the Repositories table.
4. **Set the timing.** Each repo starts with a review on every push, which runs the most reviews and costs more. Click Edit on the repo's row to review once when a PR opens, or only when someone comments `@claude review`.

### What Code Review does

A set of review agents checks each diff against your full codebase. They remove duplicates and rank what's left, so you read a handful of real issues. Each one lands as an inline comment with a severity, an explanation, and a suggested fix. The check run sums them up in a table.

**By itself, Code Review only comments, so the decision and the fix stay with you.** It doesn't approve or block a PR, and it doesn't push fixes. Your repo's GitHub branch rules decide what merges.

To check your fix before you push, run `/code-review` in your own terminal. That starts a separate review of your diff, and `--fix` applies that review's findings to your working tree.

### Set up the GitHub Action

When the job goes beyond review, use the action, `anthropics/claude-code-action@v1`. Run `/install-github-app` in Claude Code, which needs admin rights on the repo. It walks you through installing the GitHub app and saving your Anthropic API key as a repo secret. It can also add workflow files on a new branch, which turn on once you create and merge that pull request.

**The `prompt` input decides when Claude runs.** Without one, the action waits for someone to mention `@claude`. With one, Claude runs as soon as the event fires. That event can be a schedule, which you set in the workflow's `on` block.

### Respond to @claude

This workflow has no `prompt`, so it waits for `@claude` in PR and issue comments. **If setup added a `claude.yml`, merge that one and don't add a second.** Otherwise, save this one as `.github/workflows/claude.yml`. The `id-token: write` permission lets the action sign in as the Claude GitHub app:

```yaml
name: Claude Code
on:
  issue_comment:
    types: [created]
  pull_request_review_comment:
    types: [created]
jobs:
  claude:
    if: contains(github.event.comment.body, '@claude')
    runs-on: ubuntu-latest
    permissions:
      contents: write
      pull-requests: write
      issues: write
      id-token: write
      actions: read
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 1
      - uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          claude_args: "--model claude-sonnet-5"
```

Suppose someone comments `@claude implement the spec in the linked GitHub issue` on a pull request. The action picks it up, and Claude pushes commits and comments with what it did.

### Limit what a run can do

No one is at the keyboard during a run, so **give each job only what it needs.** The `claude_args` input passes CLI arguments straight to Claude Code, and three of them set the limits:

- `--max-turns` caps the agent loop, so it can't run forever. A run that goes over the cap fails. So leave room, because even a small `@claude` code change can take more than five turns.
- `--allowedTools` lists the tools Claude can use without asking. For a job with a `prompt`, start with read-only tools. Then add only what the job needs, such as a tool to post its result.
- `--permission-mode dontAsk` denies anything else that needs approval. That includes file edits you haven't listed. So use this mode on a job with a `prompt`, once your tool list is complete. Without it, the action defaults to auto mode, where a safety review can let unlisted tools through.

### Adapt it to your setup

The `@claude` workflow signs in with an API key and acts as the Claude GitHub app. **If your setup differs, start from these inputs:**

| If you want to | Use |
| --- | --- |
| Sign in with a Claude subscription | `claude_code_oauth_token` |
| Store no secret | Workload identity federation, set up through a Claude Console service account |
| Run on Amazon Bedrock | `use_bedrock: "true"` |
| Run on Google Cloud's Agent Platform | `use_vertex: "true"` |
| Run on Microsoft Foundry | `use_foundry: "true"` |
| Act as something other than the app | `github_token` |
| Listen for a different phrase | `trigger_phrase` |

With a subscription, point that input at the `CLAUDE_CODE_OAUTH_TOKEN` secret and remove the API key line. With a cloud provider, you sign in with your cloud account, which takes a few [more setup steps](https://code.claude.com/docs/en/github-actions-cloud-providers). If you change the trigger phrase, change the workflow's `if` line to match.

### Key takeaways

- Turn on Code Review when you want findings on pull requests with nothing to maintain.
- Set up the action when Claude should make changes or run on a schedule.
- Use `claude_args` to limit what each run can do.
