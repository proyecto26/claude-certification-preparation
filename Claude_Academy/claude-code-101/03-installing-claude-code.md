# Installing Claude Code

> Source: https://academy.claude.com/courses/claude-code-101/installing-claude-code · 6 min

### Video: Installing Claude Code

Correction: The video's list of plans leaves out Ultra and Team. The words in brackets, at 0:42, correct what the video says.

Claude Code is simple to install whether you want to use it in your terminal, the web, or your IDE.

If you're on macOS, Linux, or WSL, use this curl command to install it in one go.

<!-- diagram from video at 00:16 -->
*(on screen at 00:16: claude.com Claude Code product page in Chrome, the install command in the hero box)*

```
https://claude.com/product/claude-code?reason=no_org_access

Claude   Meet Claude ⌄   Platform ⌄   Solutions ⌄   Pricing ⌄   Resources ⌄   Login   Contact sales   Try Claude

Product / Claude Code                                                                    Explore here ⌄

◇ Doodling...

Built for > hackers

Work with Claude directly in your codebase. Build, debug, and ship from your terminal,
IDE, Slack, or the web. Describe what you need, and Claude handles the rest.

Get Claude Code ⌄   curl -fsSL https://claude.ai/install.sh | bash

Or read the documentation
```

<!-- diagram from video at 00:21 -->
*(on screen at 00:21: macOS terminal, the install script just started)*

```
❯ curl -fsSL https://claude.ai/install.sh | bash
Setting up Claude Code...
```

<!-- diagram from video at 00:23 -->
*(on screen at 00:23: same terminal, the download line added)*

```
❯ curl -fsSL https://claude.ai/install.sh | bash
Setting up Claude Code...

Installing Claude Code native build latest...
```

<!-- diagram from video at 00:24 -->
*(on screen at 00:24: the same terminal when the install finishes)*

```
❯ curl -fsSL https://claude.ai/install.sh | bash
Setting up Claude Code...

✓ Claude Code successfully installed!

  Version: 2.1.72

  Location: ~/.local/bin/claude


  Next: Run claude --help to get started

✅ Installation complete!
```

If you prefer to use Homebrew, you can also use brew install to install it, but note that this doesn't have auto-update capabilities. For Windows, there's also a couple ways. In PowerShell, use the Invoke-RestMethod command.

<!-- diagram from video at 00:27 -->
*(on screen at 00:27: install docs snippet)*

```
Windows PowerShell:

irm https://claude.ai/install.ps1 | iex

Windows CMD:
```

*(editor: the Windows CMD command under its label is blurred and unreadable on screen at 00:27; it comes into focus at 00:32, below.)*

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: Windows PowerShell running the install command, over the install docs tabs "Native Install (Recommended)", "Homebrew", "WinGet")*

```
Windows PowerShell
Copyright (C) Microsoft Corporation. All rights reserved.

Install the latest PowerShell for new features and improvements! https://aka.ms/PSWindows

[user]  ~  13:14  irm https://claude.ai/install.ps1 | iex
Setting up Claude Code...
```

If you're on CMD, you can also use this curl command.

<!-- diagram from video at 00:32 -->
*(on screen at 00:32: install docs, the Windows CMD snippet)*

```
Windows CMD:

curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.c

Windows requires Git for Windows. Install it first if you don't have it.
```

*(editor: the command is clipped at the right edge of the code box, after "install.c"; "Install it first if you don't have it." is dimmed on screen.)*

We also have a winget command as well if you'd prefer, but just like Homebrew, it won't auto-update.

Now go to your project directory and run Claude.

<!-- diagram from video at 00:40 -->
*(on screen at 00:40: Windows PowerShell, changing into the project and typing claude)*

```
❯ cd sample-project
  ~/sample-project                                                      01:22:50 PM
  cl
```

*(editor: "cl" is the command being typed when the frame was taken; the prompt line also shows folder and clock icons.)*

You will go through some initial instructions like choosing your color theme and signing in with your Claude account, which could be the Pro, Max, [Ultra, Team,] or Enterprise. Or you can use an API key.

<!-- diagram from video at 00:42 -->
*(on screen at 00:42: first run, theme picker)*

```
Let's get started.

Choose the text style that looks best with your terminal
To change this later, run /theme

❯ 1. Dark mode ✔
  2. Light mode
  3. Dark mode (colorblind-friendly)
  4. Light mode (colorblind-friendly)
  5. Dark mode (ANSI colors only)
  6. Light mode (ANSI colors only)

 1  function greet() {
 2 -  console.log("Hello, World!");
 2 +  console.log("Hello, Claude!");
 3  }

 Syntax theme: Monokai Extended (ctrl+t to disable)
```

If your organization has a Claude Enterprise account, be sure to select that option.

<!-- diagram from video at 00:48 -->
*(on screen at 00:48: first run, login method picker)*

```
Welcome to Claude Code v2.1.70

 Claude Code can be used with your Claude subscription or billed based on API usage through your
 Console account.

 Select login method:

 ❯ 1. Claude account with subscription · Pro, Max, Team, or Enterprise

   2. Anthropic Console account · API usage billing

   3. 3rd-party platform · Amazon Bedrock, Microsoft Foundry, or Vertex AI
```

<!-- diagram from video at 00:54 -->
*(on screen at 00:54: first run, sign-in)*

```
Welcome to Claude Code v2.1.70

 ✶ Opening browser to sign in…
```

Whatever directory you decide to run Claude in, it will have access to that directory and all of its subfolders.

<!-- visual at 01:03 skipped: section title card "Visual Studio Code" -->

In Visual Studio Code, open up your extensions panel and search for Claude Code.

<!-- diagram from video at 01:06 -->
*(on screen at 01:06: VS Code with the Claude Code sidebar and panel open)*

```
CLAUDE CODE
+ New Session
Local        Web
Search sessions...
Today
Can we create a simple te...   1m
HEAD · 51 KB

CLAUDE CODE   Past Conversations ⌄
Claude Code
Use Claude Code in the terminal to configure MCP servers. They'll work here, too!
⌘ Esc to focus or unfocus Claude
```

You will see the extension by Anthropic. Make sure it has the blue check and hit Install.

<!-- diagram from video at 01:09 -->
*(on screen at 01:09: VS Code extension page for Claude Code for VS Code (main panel and the selected Installed entry))*

```
EXTENSIONS
Search Extensions in Marketplace
INSTALLED                                                   109
Claude Code for VS C...   75ms
Claude Code for VS Code: Harnes...
Anthropic

Claude Code for VS Code
Anthropic  anthropic.com | 6,145,859
★★★★☆ (613)
Claude Code for VS Code: Harness the power of Claude Code without leaving your IDE
Disable ⌄   Uninstall ⌄   Auto Update

DETAILS   FEATURES

Claude Code for VS Code

Unleash Claude's raw power directly in your terminal. Search million-line codebases instantly.
Turn hours-long workflows into a single command. Your tools. Your workflow. Your codebase, evolving
at thought speed.

• Powerful intelligence: Use the latest Claude models using your Pro, Max, Team, or Enterprise
  subscription, or pay-as-you-go pricing
• Works alongside you: Claude autonomously explores your codebase, reads and writes code, and
  runs Terminal commands with your permission.
```

After installation, you might need to restart VS Code.

<!-- diagram from video at 01:14 -->
*(on screen at 01:14: VS Code after the restart, empty editor with shortcuts, Claude Code panel still open)*

```
Open Chat          ^ ⌘ I
Show All Commands  ⇧ ⌘ P
Toggle Terminal    ^ ⌥ T
```

After that, you can open up the Command Palette with Control or Command and Shift and P and search "Claude Code: Open in New Tab". You can also click on the Claude logo if you see it when a file is open.

<!-- diagram from video at 01:28 -->
*(on screen at 01:28: VS Code Claude Code panel, a prompt sent from index.ts)*

```
CLAUDE CODE   Can you verify that all types a... ⌄

Can you verify that all types are functional in this file?
index.ts

✱ Working...

Queue another message...
```

You can also opt out of the UI and just use the terminal experience directly in your settings file.

<!-- visual at 01:32 skipped: section title card "JetBrains" -->

For JetBrains IDEs, you can install the Claude Code plugin from the JetBrains Marketplace.

<!-- diagram from video at 01:38 -->
*(on screen at 01:38: JetBrains Settings › Plugins, Marketplace search "claude code")*

```
Plugins          Marketplace   Installed
claude code
Search Results (102)                         Sort By: Relevance ⌄
Claude Code GUI            114.5K  4.66  MossX                Install
Claude Code [Beta]         2.2M  2.74  0.1.14-beta  Anthropic PBC   ☑
Claude Code Assistant      8.3K  abcde.work                   Install
Claude Code with GUI       5.5K  yhk1038                      Install
Claude Code Plus           5.9K  3.04  eriol touwa            Install
Claude Code Pro            3.5K  3.24  moonk                  Install
Claude Code Usage          871  Dmitry Polushkin              Install

Code Tools   Productivity   AI
Claude Code [Beta]
Anthropic PBC   Plugin homepage ↗
Disable ⌄   0.1.14-beta
Overview   What's New   Reviews   Additional Info

IMPORTANT: This plugin requires Claude Code to be installed separately. For more information, see claude.com/claude-code.

Integrate Claude Code with your favorite development environment. Features include:
• Diff viewing: Open file diffs in the IDE diff viewer for reviewing and modifying proposed changes
• Selection context: The current selection in the IDE is automatically shared with Claude Code
• File reference shortcuts: Use Cmd+Option+K (Mac) or Ctrl+Alt+K (Linux/Windows) to insert file references (e.g., @File#L1-99)
• Diagnostics sharing: Squiggly errors and warnings are shared with Claude Code in real-time
```

Once you install, restart your IDE. And when you reopen, you'll see the Claude logo. This will open up a pane where you can see the terminal experience. And this will work alongside you.

<!-- diagram from video at 01:45 -->
*(on screen at 01:45: JetBrains IDE, Claude Code tab in the Terminal pane)*

```
Terminal   Claude Code ×

• Claude has context of ⧉ open files and ⧉ selected lines

• Review Claude Code's changes +11 -22 in the comfort of your IDE

• Cmd+Esc for Quick Launch

• Cmd+Option+K to reference files or lines in your input

Press Enter to continue
```

<!-- visual at 01:50 skipped: section title card "Desktop" -->

On Claude Desktop, you can also run Claude Code. After you installed Claude Desktop and signed in, you will see a toggle at the top that says Code.

<!-- diagram from video at 01:55 -->
*(on screen at 01:55: Claude desktop app, Chat tab, with the Chat / Cowork / Code toggle at the top)*

```
Chat   Cowork   Code

✳ Back at it, Lewis

How can I help you today?
+                                              Sonnet 4.6 ⌄

Write   Learn   </> Code   Life stuff   Claude's choice
```

<!-- diagram from video at 02:02 -->
*(on screen at 02:02: Claude desktop app, Code tab)*

```
Chat   Cowork   Code

Find a small todo in the codebase and do it
+   </> Auto accept edits ⌄                     Opus 4.6 ⌄
Select folder                                   Local ⌄
```

The look and feel is similar to Claude Chat side of things, but allows you to work in a specific folder, change permissions, and even work in a cloud environment.

<!-- diagram from video at 02:04 -->
*(on screen at 02:04: Claude desktop app, Code tab, Select folder menu)*

```
Recent
elebumm/timelinecreator
/Users/[user]/timelinecreator
elebumm/fastapi-project
/Users/[user]/fastapi-project
videoeditor
/Users/[user]/projects/videoeditor
videoagent
/Users/[user]/Documents/videoagent
elebumm/pythonvideo
/Users/[user]/pythonvideo
Choose a different folder
```

*(editor: the dimmed Code tab and composer behind the menu are the same as at 02:02.)*

<!-- diagram from video at 02:10 -->
*(on screen at 02:10: Claude desktop app, Code tab, a session in ~/sample-project)*

```
Chat   Cowork   Code

Brainstorm new application features ⌄                                    ▷ Preview ⌄

                                      What are some features we can add to this application?

  · Synthesizing...

Reply...
+   Ask permissions ⌄                                              Opus 4.6 ⌄
~/sample-project
```

<!-- visual at 02:14 skipped: section title card "Web" -->

On the web, you can access Claude Code by going to claude.ai/code. This works very similar to the desktop app. However, you're restricted to GitHub repositories only.

<!-- diagram from video at 02:22 -->
*(on screen at 02:22: claude.ai/code in Chrome, repository and environment pickers with starter tasks)*

```
https://claude.ai/code

CodingWithLewis/AISocial... ⌄   Default ⌄

Write a CLAUDE.md
Create or update my CLAUDE.md file

Explain this codebase
Get a quick overview of the project

Review recent changes
Understand what changed lately
```

<!-- visual at 02:27 skipped: section title card "Which one should I use?" -->

If you want to constantly keep up to date with everything, the terminal is the best bet.

<!-- diagram from video at 02:30 -->
*(on screen at 02:30: terminal session of Claude Code v2.1.72, a prompt being typed; the account e-mail and the remote-control session link on screen are left out)*

```
✱ Claude Code

❯ claude
── Claude Code v2.1.72 ──
Welcome back Lewis!                  Tips for getting started
                                     Run /init to create a CLAUDE.md file w…
Opus 4.6 · Claude Max                Recent activity
~/sample-project                     No recent activity

/remote-control is active. Code in CLI or at

❯ I need to add webp conversion to our image upload pipeline. Figure out where in the pipeline
  it should happen, wh
                                                                        In index.ts
```

Features ship there the fastest. For the most part, you'll have extremely similar experiences with the IDE integrations if you'd like Claude Code to feel more intertwined with your favorite code editor.

<!-- diagram from video at 02:35 -->
*(on screen at 02:35: the VS Code Claude Code panel answering the 01:28 prompt; text cut off at the panel edge ends in "…")*

```
CLAUDE CODE   Can you verify that all types a... ⌄

Can you verify that all types are functional in this file?
index.ts

● Thinking ⌄
● Read index.ts
● Now let me check for type diagnostics using the LSP.
● LSP
  IN   {
         "operation": "documentS…
         "filePath": "/Users/[user]…
  OUT  No LSP server available f…

✱ Spelunking...

Queue another message...
```

*(on screen at 02:35, one second later: the panel has scrolled to four "LSP" tool calls)*

```
● LSP
  IN   {
         "operation": "documentS…
         "filePath": "/Users/[user]…
  OUT  No LSP server available f…
● LSP
  IN   {
         "operation": "hover",
         "filePath": "/Users/[user]…
  OUT  No LSP server available f…
● LSP
  IN   {
         "operation": "hover",
         "filePath": "/Users/[user]…
  OUT  No LSP server available f…
● LSP
  IN   {
         "operation": "hover",
         "filePath": "/Users/[user]…
  OUT  No LSP server available f…

✱ Spelunking...

Queue another message...
```

Desktop is great for letting Claude run in the background while you run other tasks.

<!-- diagram from video at 02:46 -->
*(on screen at 02:46: the 02:10 desktop session, now exploring the sample project; the status line reads "Ruminating..." first, then "Finagling...")*

```
Chat   Cowork   Code

Brainstorm new application features ⌄                                    ▷ Preview ⌄

                                      What are some features we can add to this application?

Let me take a look at the project first.
⌄ Explore the sample project
  Task  Explore the sample project
  Excellent! I now have a comprehensive understanding of the project. Let me provide you with a detailed
  summary:

✱ Finagling...

Reply...
+   Ask permissions ⌄                                              Opus 4.6 ⌄
~/sample-project
```

Claude Code on the web is a great option if you want to remotely work on a project through a GitHub repository or have multiple sessions work in parallel.

<!-- diagram from video at 02:49 -->
*(on screen at 02:49: the 02:22 claude.ai/code screen again, with the preview thumbnails beside each starter task)*

```
Write a CLAUDE.md                          # Claude
Create or update my CLAUDE.md file         Thoughtful AI
                                           Answers flow
                                           Learning

Explain this codebase                      src/
Get a quick overview of the project        ├ index.ts
                                           ├ utils/
                                           └ ...

Review recent changes                      git log
Understand what changed lately             3 commits
```

*(on screen at 02:49, two seconds later: a dialog opens over the page and the pointer moves to "Cancel")*

```
Install Claude GitHub app                                        ✕

The Claude GitHub app must be installed in
CodingWithLewis/AISocialMediaAgent to use Claude Code.

✕ GitHub app is not installed

[Check status]                          [Cancel]  [Install app ↗]
```

However you want to use Claude Code, it's up to you.

<!-- visual at 03:00 skipped: end card "claude.com/courses" -->

**Summary:** Claude Code is simple to install whether you want to use it in your terminal, on the web, or in your IDE.

You need a Pro, Max, Ultra, Team, or Enterprise plan, a Claude Console account, or access through a supported cloud provider such as Amazon Bedrock. The free plan doesn't include Claude Code.

### Terminal

On **macOS, Linux, or WSL** , run this in your terminal:

curl -fsSL https://claude.ai/install.sh | bash

If you prefer Homebrew, run `brew install --cask claude-code`, but note that this method doesn't auto-update by default.

On **Windows** , run this in PowerShell, where your prompt starts with `PS`:

irm https://claude.ai/install.ps1 | iex

In CMD, run this instead:

curl -fsSL https://claude.ai/install.cmd -o install.cmd && install.cmd && del install.cmd

You can also run `winget install Anthropic.ClaudeCode`, though like Homebrew, it won't auto-update by default.

![Terminal showing Claude Code successfully installed via curl](images/1d77aec52405.jpg)

After installation, you should be able to run the `claude` command. If not, open a new terminal window, and if that doesn't help, look up the error in [Troubleshoot installation and login](https://code.claude.com/docs/en/troubleshoot-install). Navigate to your project directory and run:

claude

You'll go through some initial setup steps like choosing your color theme and signing in with your Claude account (Pro, Max, Ultra, Team, or Enterprise) or using an API key. If your organization has a Claude Enterprise account, be sure to select that option.

![Claude Code login method selection: subscription, API, or third-party platform](images/600079678676.jpg)

Whatever directory you run `claude` in, it will have access to that directory and all of its subfolders.

### Visual Studio Code

Open your Extensions panel and search for "Claude Code." Look for the extension by Anthropic with the blue verification check. Hit install.

After installation, you may need to restart VS Code. Once it's running, open the command palette with `Ctrl/Cmd + Shift + P` and search for "Claude Code Open in New Tab." You can also click the Claude logo if it's visible in your sidebar.

![Claude Code extension page in VS Code marketplace](images/1a09d51136d3.jpg)

The VS Code extension provides a very similar experience to the terminal. You can also opt out of the UI and use the terminal experience directly in your settings.

### JetBrains

The plugin runs the `claude` command, so install Claude Code in your terminal first. Then install the [Claude Code plugin](https://plugins.jetbrains.com/plugin/27310-claude-code-beta-) from the JetBrains Marketplace and restart your IDE. When you reopen it, you'll see the Claude logo. Clicking it opens a pane with the terminal experience that works alongside your editor.

![Claude Code plugin in the JetBrains Marketplace](images/a7656728ab6c.jpg)

### Desktop

If your organization manages your computer, the Claude desktop app may already be installed. If it isn't, ask your IT team how to get it. On your own computer, [download the desktop app](https://claude.ai/claude-code/desktop-download?utm_source=claude_code&utm_medium=academy) for macOS, Windows, or Linux (beta). The desktop app includes Claude Code, so you don't need the terminal install above to use it. The Code tab needs a paid plan: Pro, Max, Ultra, Team, or Enterprise.

After installing and signing into Claude Desktop, open the "Code" tab at the top of the sidebar. The look and feel is similar to the chat side of things, but it lets you work in a specific folder, change permissions, and even work in a cloud environment.

![Claude Desktop Code view showing recent project folders](images/c90ed7e7f396.jpg)

### Web

On the web, access Claude Code by going to `claude.ai/code`, or by clicking the "Code" label in the sidebar of the chat app. This works similarly to the desktop app, but you're restricted to GitHub repositories.

![Claude Code on the web at claude.ai/code with repository selection](images/3c3609161934.jpg)

### Which One Should I Use?

If you want to stay on the cutting edge, the **terminal** is your best bet — features ship there first. The IDE integrations offer a nearly identical experience if you prefer Claude Code to feel more intertwined with your code editor.

**Desktop** is great for letting Claude run in the background while you handle other tasks.

**Claude Code on the web** is a solid option if you want to remotely work on projects through a GitHub repository.

However you want to use Claude Code is up to you.
