# Computer Use

> Source: https://academy.claude.com/courses/claude-with-amazon-bedrock/computer-use · 3 min

### Video: Computer Use

Let's take a look at the computer use feature inside of Claude. We're going to cover this in three different parts. I'm going to first give you a quick demonstration of computer use and help you understand why it's useful. We'll then take a look at some behind the scenes stuff and understand how computer use works. And then I'll show you how to set up the reference implementation so you can test out computer use on your own. So let's get to it. Let's first go over a quick demonstration of computer use. For this demonstration, I've put together a very small web application. All it does is show a text area that supports the ability to mention a file or some kind of resource using the at symbol. So if I enter test and then at, I can scroll through a bunch of different options and eventually hit enter to select that particular option. Now, at first glance, this thing appears to be working just fine. I can add in as many different mentions as I want. But if we use it a little bit more, we'll start to see a lot of janky behavior. For example, if I add in two mentions and then press the backspace key, I'll see that I suddenly get a pop-up on the top left-hand side of the screen.

So it's clear that this thing doesn't quite work as expected. Now I could spend my time as a software engineer to sit here and figure out all the different cases in which this component fails. Or alternatively, I can delegate this task off to Claude's computer use. Let me show you how we would do that. Now I have already set up a computer use environment in this window. So this is a demo that you and I are going to eventually set up on your computer a little bit later on inside this section. On the right-hand side is a browser that is running inside of a Docker container. So this browser is completely isolated from the rest of my system.

And then on the left-hand side, I have a chat interface where I can give direct instructions to Claude and get Claude to interact with this browser in some particular way. Inside of that chat interface, I'm going to enter in a rather large prompt to Claude. I'm going to tell Claude that it's going to do some QA testing on a React component hosted at some particular address. I then outline some testing process for Claude and then some different test cases to go through. And at the very end, I'm asking Claude to write out a concise report that summarizes the output of all these different tests.

So again, I'm using Claude computer use here to automate some QA testing just to save myself some time. I'm going to take this big prompt, enter it into this chat interface, and then Claude is immediately going to spring into action. Claude is going to follow some of the instructions I listed inside there. So it's going to try to navigate to that site where I hosted this application and then go through each of those different test cases. The first test case will just verify that the autocomplete options appear.

The second test case will verify that pressing enter will insert a mention. And the third will make sure that pressing that backspace key shows the autocomplete options underneath the mention itself and not on the top left hand side. After all the test cases run, we'll see some output in the chat window. So it tells me that the first test and the second test passed, but the third one failed.

So again, this is a sign to me that I probably need to go and investigate this test case myself and figure out how to fix this. Either way, Claude's computer use functionality saved me, the developer, a lot of time in this QA process.

### Lesson notes

Computer use is a powerful feature that lets Claude interact directly with desktop environments, essentially giving it the ability to control a computer like a human would. This opens up entirely new possibilities for automation, testing, and complex workflows that go beyond simple text generation.

![Roadmap of three stages: a demonstration of computer use, how computer use works, and setting up a reference implementation.](images/4b5ec9792d69.png)

### What Computer Use Can Do

Instead of just describing what to do or generating code, Claude can actually perform tasks by:

- Taking screenshots to see what's on screen
- Clicking buttons and links
- Typing text into forms and applications
- Navigating between different applications and browser tabs
- Following multi-step processes that require visual feedback

This makes it particularly valuable for tasks like quality assurance testing, where you need to interact with a user interface and verify that everything works as expected.

### Real-World Example: Automated QA Testing

Here's a practical scenario that shows the power of computer use. Imagine you've built a React component with an autocomplete feature - users can type `@` to mention files or resources. The component seems to work fine at first glance, but you want to thoroughly test it for edge cases.

![Text area headed "What do you want to build?" containing "Test" and a mention chip "@document.pdf" with the cursor after it.](images/c476223dcd1d.png)

Rather than manually testing every scenario yourself, you can set up Claude with computer use to handle the QA process. You provide Claude with specific test cases to run:

1. Verify that typing "Did you read @" displays autocomplete options
2. Test that pressing Enter properly adds a mention to the text area
3. Check that pressing backspace after adding mentions shows the autocomplete list in the correct position

![Claude calls the computer tool with action "key" and text "Return", and "@document.pdf" becomes a mention in the text area.](images/550676db0431.png)

Claude will systematically work through each test case, taking screenshots, interacting with the interface, and documenting what happens. In this example, Claude discovered that while the first two tests passed, the third one failed - the autocomplete dropdown was appearing in the wrong location when users pressed backspace.

![Claude's report: Backspace Autocomplete Positioning fails, with the "document.pdf" list shown at the top of the page.](images/7644029498ff.png)

### How the Testing Process Works

When you give Claude a testing task, it follows a structured approach:

- Opens a browser and navigates to your application
- Executes each test case step by step
- Takes screenshots to verify visual behavior
- Refreshes the page between tests to ensure clean state
- Documents results with specific details about what passed or failed
- Provides a summary report with actionable findings

The key advantage is that Claude can catch issues you might miss during manual testing, and it can run the same tests consistently every time you make changes to your code.

### Setting Up Computer Use

Computer use runs in an isolated environment for security. The typical setup involves:

- A Docker container running a desktop environment
- A browser instance that Claude can control
- A chat interface where you give Claude instructions

The container lowers the risk to your data and system, but some risk remains. Claude sometimes follows instructions it finds in a webpage or image, so keep sensitive data out of the container. Read the [security considerations](https://platform.claude.com/docs/en/agents-and-tools/tool-use/computer-use-tool#security-considerations) before you start.

### Best Practices for Computer Use

When working with computer use, keep these guidelines in mind:

- Be specific about what you want Claude to test or accomplish
- Provide clear success criteria for each task
- Break complex workflows into smaller, manageable steps
- Always run computer use in isolated environments
- Review Claude's findings and verify important results manually

Computer use represents a significant step forward in AI capabilities, moving from generating text about tasks to actually performing them. Whether you're doing QA testing, automating repetitive workflows, or exploring complex applications, it can save substantial time while providing consistent, documented results.
