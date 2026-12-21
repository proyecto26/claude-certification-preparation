# Your first prompt

> Source: https://academy.claude.com/courses/claude-code-101/your-first-prompt · 6 min

### Video: Your first prompt

Correction: The video says Auto Accept mode asks before every command. It doesn't. The words in brackets, at 0:26, correct what the video says.

You talk to Claude Code like you would talk to any AI assistant. When entering your prompt, here are some things that you can consider that can both protect and make things easier for you.

<!-- visual at 00:00 skipped: title card "Your first prompt in Claude Code" -->
<!-- visual at 00:16 skipped: section title card "Auto-accept vs Approval" -->

You can choose whether Claude auto accepts every file change it suggests or require it to ask you for explicit permission each time. With Shift plus Tab, you can cycle between both modes. In Auto Accept mode, it will automatically approve an edit or creation of a file, [and common filesystem commands like mkdir, mv, and rm. It still asks for other commands, apart from a built-in set of read-only ones like ls and git status]. There isn't a right or wrong way. It's just whatever you feel the most comfortable with.

Within this shift tab menu is the plan mode. Plan mode takes your prompt and uses read-only tools to analyze your code base and do research on your suggested implementation. It will also ask you questions on items that it wants clarification on. It then returns to you a long detailed plan that it can execute on in more detail. Plan mode works great for planning complex changes or doing a safe code review. A lot of the time, you're asking Claude to do multi-step implementations towards a feature, and this is exactly what plan mode excels at.

So, why don't we give it a try? I have an application here that desperately needs a dark mode toggle. So I'm going to use Claude Code to implement this for me. So I'm in the root directory of my project. I'm going to hit the shift tab a couple times to go into plan mode. Then let's write out the prompt. My app needs a dark mode implemented across the entire app. Can you create a toggle switch on the header that allows user to toggle between light mode and dark mode? I need you to find a good contrast color that works based on my existing light theme.

And, let's let Claude plan this out. And after reviewing, I think it looks pretty good. At the end of all this, we can see explicitly what Claude did and how it came to its conclusion. And, the dark mode is looking pretty good. Awesome.

When using Claude Code, try to be as descriptive as possible with your prompt. If you want to stay in the loop at every step, you can do that. Use plan mode to let Claude get a little bit more in the nitty gritty with what you want to achieve before executing on that plan.

<!-- visual at 02:26 skipped: end card "claude.com/courses" -->

**Summary:** You talk to Claude Code like you would any AI assistant. When entering your prompt, here are some things to consider that can both protect you and make things easier.

### Choosing a Permission Mode

You can choose how much oversight to keep while Claude works. Terminal sessions [start in auto mode](https://code.claude.com/docs/en/permission-modes#which-mode-a-session-starts-in) by default. Press `Shift + Tab` to cycle between modes.

- **Manual mode:** Claude asks permission before it edits a file or runs a command, apart from a built-in set of read-only commands like `ls` and `git status`.
- **Accept edits mode:** File edits and common filesystem commands like `mkdir`, `mv`, and `rm` are automatically approved, but other commands ask as they do in manual mode.
- **Auto mode:** Claude works without routine permission prompts while a background safety check screens most actions; when something is blocked, Claude usually finds a safer approach or asks you for the go-ahead.

There's no right or wrong answer — it's whatever you're comfortable with.

![Claude Code in accept edits mode, reading files and working through a task](images/03c5a203be29.jpg)

### Plan Mode

Within the `Shift + Tab` menu is **Plan Mode** . Plan mode takes your prompt, then reads files and runs shell commands to analyze your codebase and research your suggested implementation, without editing your source files. It will ask clarifying questions along the way, then return a detailed plan it can execute.

Plan mode is great for planning complex changes or doing a safe code review. Many times you'll be asking Claude to handle multi-step implementations toward a feature, and this is exactly where Plan Mode excels.

![Claude Code with plan mode on, showing the status bar indicator](images/35c731fbc768.jpg)

### Example: Add a Dark Mode Toggle

Let's walk through an example. Say you have an application that needs a dark mode toggle. Open the root directory of your project and run `claude`. Press `Shift + Tab` until the status bar shows `plan mode on`, then write a prompt like:

My app needs a dark mode implemented across the entire app. Can you create a toggle switch on the header that allows a user to toggle between light mode and dark mode? I need you to find a good contrast color that works based on my existing light theme.

![Entering the dark mode prompt in Claude Code with plan mode enabled](images/1ce2a4dba248.jpg)

Let Claude plan it out. After reviewing the plan, if it looks good, accept it and let Claude work through it — depending on your permission mode, it may check in with you along the way. At the end, you can see exactly what Claude did and how it reached its conclusions.

### Try it now

Open a project you know well and run `claude`. Press `Shift + Tab` until the status bar shows `plan mode on`, then ask for one small change you'd make anyway. Before you accept the plan, check it: does it name the files you expected? If not, tell Claude what it missed and read the new plan.

### Recap

When using Claude Code, try to be as descriptive as possible with your prompt. If you want to stay in the loop at every step, you can. Use Plan Mode to let Claude dig into the details of what you want to achieve before executing on any code.
