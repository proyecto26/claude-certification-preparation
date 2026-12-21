# Setting up Claude Cowork

> Source: https://academy.claude.com/courses/introduction-to-claude-cowork/getting-set-up · 20 min

**By the end, you'll be able to:**

- Give Claude a place to work: a folder on your computer in the desktop app, or a project
- Connect the apps where your work lives
- Recognize what Claude asks before doing — and what it doesn't — so you can hand off work with confidence

### Get set up

You can use Cowork in the Claude desktop app, on the web, or in the Claude mobile app. This lesson uses the desktop app, because that is where Claude can work directly with files on your computer. If you don't have it yet, install it from [claude.com/download](https://claude.com/download), open it, and sign in; you'll need a paid Claude plan. The Help Center's [Get started with Claude Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork) article walks through setup step by step.

### Pointing Claude at a folder

From the message box, add a folder on your computer. This is the single most important setup choice you'll make for each new task, because the folder is where the work lives. Claude reads every file inside (Word docs, Excel files, PDFs, PowerPoints, whatever's there) and saves finished outputs back to the same location.

Choose a folder that's scoped to one project or stream of work. Claude doesn't need access to your entire documents folder, just the one that includes the files it needs for the task. See the interactive below for an example.

Exercise: the learner clicks through nested folders in a simulated file tree to choose where Claude Cowork should work for a sample writing task, seeing how many files and what content comes into scope at each level. It teaches picking the smallest folder that still holds everything the task needs.

You’re about to ask Cowork to write the **Q3 competitive memo** . Pick the folder it should work in.

Add folder for Cowork

Your computer

~ (Home)

24,782

Desktop

1,203

Downloads

3,800

Documents

8,910

Personal

2,400

Work

6,400

Clients

4,100

Q3 Competitive Review

12

target

Click a folder to see what comes into scope.

Pick the smallest folder that holds what the task needs.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 10 folders can be selected (8 shown on load, plus Northwind and Acme once Clients is opened), one at a time, so 11 states with nothing selected; a selection cannot be cleared; opening or closing ~ (Home), Documents, Work and Clients only shows or hides rows of the tree; all 10 selections captured.)*

#### Add folder for Cowork — note under the tree (every state)

Pick the smallest folder that holds what the task needs. You can always add another folder later if you need to give Cowork access to something outside it.

#### ~ (Home)

IN SCOPE: ~ (Home) · 24,782 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: tax-return-2024.pdf · IMG_4012.HEIC · Personal/mortgage/

That’s your entire home folder. Cowork now has read and write access to all 24,000 files in it — including Personal/ and every other client. Anything it saves could land anywhere in there.

#### Desktop

IN SCOPE: Desktop · 1,203 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: meeting-notes.txt · screenshot-jan-12.png · random-pdf.pdf

Your desktop catch-all. The competitive review materials don’t live here.

#### Downloads

IN SCOPE: Downloads · 3,800 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: installer.dmg · invoice (3).pdf · Screenshot 2026-…

Wrong neighborhood — the competitive review materials aren’t in Downloads at all.

#### Documents

IN SCOPE: Documents · 8,910 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: Personal/ · Work/ · Archive/old-resumes/

The materials are somewhere under here — but so are your personal docs. Keep narrowing.

#### Personal

IN SCOPE: Personal · 2,400 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: mortgage/ · medical/ · family-photos/

Nothing here is work. And you probably don’t want Cowork with write access to it.

#### Work

IN SCOPE: Work · 6,400 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: Clients/ · Q3 Competitive Review/ · 2025 planning/

Closer — the folder you want is right here. But selecting Work gives Cowork write access to every client folder too.

#### Clients

IN SCOPE: Clients · 4,100 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: Northwind/ · Acme/ · Globex/

That’s client work — not where the competitive review lives. Back up one level.

#### Northwind *(editor: a subfolder shown when Clients is opened, which lists Northwind 340 and Acme 89 above Q3 Competitive Review)*

IN SCOPE: Northwind · 340 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: SOW-v3.docx · kickoff-notes.md · rates-2026.xlsx

That’s one client’s deliverables — not where the competitive review lives. Back up.

#### Acme *(editor: a subfolder shown when Clients is opened, which lists Northwind 340 and Acme 89 above Q3 Competitive Review)*

IN SCOPE: Acme · 89 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: contract.pdf · roadmap.docx · kickoff-notes.md

That’s one client’s deliverables — not where the competitive review lives. Back up.

#### Q3 Competitive Review

IN SCOPE: Q3 Competitive Review✓ · 12 files Cowork can read and write

SAMPLE OF WHAT’S NOW IN SCOPE: analyst-call-1.pdf · gartner-snapshot.pdf · Q2-memo.docx

Exactly what the task needs. Cowork reads the analyst PDFs and last quarter’s memo, writes the new one here, and can’t touch anything else.

**The folder is where Cowork has read AND write access.** It can open your files, edit them, create new ones, and organize them. That's what makes a working folder different from attaching files to a message: Claude doesn't only read what's there, it saves finished work back to the same place.

**Pick a real folder with the right context.** Cowork works best when the folder has the context for what you're doing — the source materials, the relevant documents, the templates.

**Cloud-based files behave differently.** What a cloud connector lets Claude do varies. Some are read-and-search only. Others can also act on files: [Google Drive](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors) can create files and share, move, or trash the ones it created, and [M365](https://support.claude.com/en/articles/15183774-connect-to-microsoft-365) can create and update files when its write tools are on for your account. To confirm what your connectors can do, check each connector's description when you enable it. Your working folder is where Claude edits your files directly, so that's where documents get built and revised. When the files live on your computer, start the task from the desktop app, and keep the computer awake and the app open so Claude can reach them.

### Adding connectors

Connectors are how Claude reaches into the apps where your work already happens — your email, your calendar, your team messaging tool, your CRM, your cloud storage. You [set them up](https://claude.ai/desktop/customize/connectors) once and then you can toggle off/on the connectors you need for each task from the **+** menu in the message box.

Connectors most people set up first:

- **Email and calendar** (Outlook via M365 or Gmail) — for pulling context out of meetings, drafting follow-ups, finding past threads
- **Messaging** (Slack or Teams via M365) — for searching channel history and synthesizing what your team has said
- **Cloud storage** (SharePoint or OneDrive via Microsoft 365, Google Drive, Box) — for accessing documents that don't live on your local machine
- **CRM and project tools** — Notion, HubSpot, Salesforce, Asana, Linear, and others, depending on what your team uses and where your real data lives

Once a connector is on, you reference it naturally in your prompts. "Check what the team said in Slack about the launch" or "find the customer follow-up email from last quarter" — Claude knows where to look.

Try this interactive below to see the power of connecting Claude to your work.

Exercise: the learner toggles connectors like Gmail, Calendar, Slack, and Drive on or off and watches a panel show what Claude Cowork can reach and draft, teaching that the connectors switched on shape what gets done automatically versus manually.

Connectors

Try it

#### Toggle the connectors Cowork can reach for this task.

Each task only uses the connectors that are switched on. Flip them and watch what changes — both the reach and the kind of work Cowork can actually do.

+ menu

Connectors for this task

All on

All off

0

Gmail

Read mail, draft replies, find past threads

Google Calendar

See meetings, create or update events, pull context from invites

Slack

Search channels, summarize threads, send messages

Google Drive

Search documents, pull data, create and share files

What Cowork can reach

0

Cowork can still reason, but can’t access any of your tools.

Flip a connector and Cowork can pull from that source for this task.

Worked example

“Draft a Monday status update

from

this week’s Slack threads

,

the meetings on your calendar

,

open email threads

, and

the planning doc in Drive

.”

With nothing connected, Cowork can still reason about what you upload or paste in — but it can’t see any of these sources.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 4 connector switches × on/off = 16 states, plus 5 counter lines (0 to 4 of 4 on); All on and All off give the all-on and all-off states; all 16 states and all 5 counter lines captured.)*

#### Connectors for this task — counter

0 of 4 on

1 of 4 on

2 of 4 on

3 of 4 on

4 of 4 on

*(editor: the counter line for 0, 1, 2, 3 and 4 connectors switched on)*

#### All off (initial state)

WHAT COWORK CAN REACH: 0 — Nothing connected yet.

Cowork can still reason, but can’t access any of your tools.

Flip a connector and Cowork can pull from that source for this task.

WORKED EXAMPLE

“Draft a Monday status update from this week’s Slack threads, the meetings on your calendar, open email threads, and the planning doc in Drive.”

With nothing connected, Cowork can still reason about what you upload or paste in — but it can’t see any of these sources.

REACH: NONE

#### Google Drive on

WHAT COWORK CAN REACH: 1 — One tool connected.

Google Drive

Cowork can open and search Google Drive. It won’t read mail, calendar, or Slack until those are on.

WORKED EXAMPLE

“Draft a Monday status update from the planning doc in Drive, this week’s Slack threads, the meetings on your calendar, open email threads.”

Cowork will draft what it can reach and ask about the 3 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Slack on

WHAT COWORK CAN REACH: 1 — One tool connected.

Slack

Cowork can search Slack channels and summarize threads. Mail, calendar, and files stay out of reach.

WORKED EXAMPLE

“Draft a Monday status update from this week’s Slack threads, the meetings on your calendar, open email threads, the planning doc in Drive.”

Cowork will draft what it can reach and ask about the 3 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Slack + Google Drive on

WHAT COWORK CAN REACH: 2 — 2 tools connected.

Slack

Google Drive

Cowork can summarize Slack threads and open documents and folders. Other sources stay out of reach.

WORKED EXAMPLE

“Draft a Monday status update from this week’s Slack threads and the planning doc in Drive, the meetings on your calendar, open email threads.”

Cowork will draft what it can reach and ask about the 2 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Google Calendar on

WHAT COWORK CAN REACH: 1 — One tool connected.

Google Calendar

Cowork can see what’s on your calendar and pull context from invites. Mail, Slack, and files stay out of reach.

WORKED EXAMPLE

“Draft a Monday status update from the meetings on your calendar, this week’s Slack threads, open email threads, the planning doc in Drive.”

Cowork will draft what it can reach and ask about the 3 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Google Calendar + Google Drive on

WHAT COWORK CAN REACH: 2 — 2 tools connected.

Google Calendar

Google Drive

Cowork can see your meetings and open documents and folders. Other sources stay out of reach.

WORKED EXAMPLE

“Draft a Monday status update from the meetings on your calendar and the planning doc in Drive, this week’s Slack threads, open email threads.”

Cowork will draft what it can reach and ask about the 2 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Google Calendar + Slack on

WHAT COWORK CAN REACH: 2 — 2 tools connected.

Google Calendar

Slack

Cowork can see your meetings and summarize Slack threads. Other sources stay out of reach.

WORKED EXAMPLE

“Draft a Monday status update from this week’s Slack threads and the meetings on your calendar, open email threads, the planning doc in Drive.”

Cowork will draft what it can reach and ask about the 2 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Google Calendar + Slack + Google Drive on

WHAT COWORK CAN REACH: 3 — 3 tools connected.

Google Calendar

Slack

Google Drive

Cowork can see your meetings, summarize Slack threads, and open documents and folders. Other sources stay out of reach.

WORKED EXAMPLE

“Draft a Monday status update from this week’s Slack threads, the meetings on your calendar, and the planning doc in Drive, open email threads.”

Cowork will draft what it can reach and ask about the 1 source it can’t see — you’ll fill those in.

REACH: BROAD

#### Gmail on

WHAT COWORK CAN REACH: 1 — One tool connected.

Gmail

Cowork can read your mail and draft replies. It won’t see your calendar, Slack, or files — those stay out of reach until you toggle them on.

WORKED EXAMPLE

“Draft a Monday status update from open email threads, this week’s Slack threads, the meetings on your calendar, the planning doc in Drive.”

Cowork will draft what it can reach and ask about the 3 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Gmail + Google Drive on

WHAT COWORK CAN REACH: 2 — 2 tools connected.

Gmail

Google Drive

Cowork sees the documents and the email context around them. Good for "draft a follow-up using last week’s brief."

WORKED EXAMPLE

“Draft a Monday status update from open email threads and the planning doc in Drive, this week’s Slack threads, the meetings on your calendar.”

Cowork will draft what it can reach and ask about the 2 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Gmail + Slack on

WHAT COWORK CAN REACH: 2 — 2 tools connected.

Gmail

Slack

Cowork sees what people emailed and what they said in Slack. Good for "summarize the conversation about the launch."

WORKED EXAMPLE

“Draft a Monday status update from this week’s Slack threads and open email threads, the meetings on your calendar, the planning doc in Drive.”

Cowork will draft what it can reach and ask about the 2 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Gmail + Slack + Google Drive on

WHAT COWORK CAN REACH: 3 — 3 tools connected.

Gmail

Slack

Google Drive

Cowork can read your mail, summarize Slack threads, and open documents and folders. Other sources stay out of reach.

WORKED EXAMPLE

“Draft a Monday status update from this week’s Slack threads, open email threads, and the planning doc in Drive, the meetings on your calendar.”

Cowork will draft what it can reach and ask about the 1 source it can’t see — you’ll fill those in.

REACH: BROAD

#### Gmail + Google Calendar on

WHAT COWORK CAN REACH: 2 — 2 tools connected.

Gmail

Google Calendar

Cowork sees what’s in your inbox and what’s on your calendar. Good for "draft a follow-up to yesterday’s meeting" or "what’s on for tomorrow."

WORKED EXAMPLE

“Draft a Monday status update from the meetings on your calendar and open email threads, this week’s Slack threads, the planning doc in Drive.”

Cowork will draft what it can reach and ask about the 2 sources it can’t see — you’ll fill those in.

REACH: FOCUSED

#### Gmail + Google Calendar + Google Drive on

WHAT COWORK CAN REACH: 3 — 3 tools connected.

Gmail

Google Calendar

Google Drive

Cowork can read your mail, see your meetings, and open documents and folders. Other sources stay out of reach.

WORKED EXAMPLE

“Draft a Monday status update from the meetings on your calendar, open email threads, and the planning doc in Drive, this week’s Slack threads.”

Cowork will draft what it can reach and ask about the 1 source it can’t see — you’ll fill those in.

REACH: BROAD

#### Gmail + Google Calendar + Slack on

WHAT COWORK CAN REACH: 3 — 3 tools connected.

Gmail

Google Calendar

Slack

Cowork sees the conversations and what was scheduled. Good for "summarize the week" — but it can’t open documents.

WORKED EXAMPLE

“Draft a Monday status update from this week’s Slack threads, the meetings on your calendar, and open email threads, the planning doc in Drive.”

Cowork will draft what it can reach and ask about the 1 source it can’t see — you’ll fill those in.

REACH: BROAD

#### Gmail + Google Calendar + Slack + Google Drive on

WHAT COWORK CAN REACH: 4 — Every tool connected.

Gmail

Google Calendar

Slack

Google Drive

Full reach. Cowork can pull context from every connected tool — powerful, but assess how much you trust a connector before turning it on.

WORKED EXAMPLE

“Draft a Monday status update from this week’s Slack threads, the meetings on your calendar, open email threads, and the planning doc in Drive.”

Cowork has everything it needs. It can pull all four sources without you uploading or pasting anything.

REACH: BROAD

#### All on / All off

*(editor: the All on button gives the same panel as all four connectors on; All off gives the initial state above)*

A note for tools that don't have a connector: for internal dashboards, vendor portals, or web apps behind a login, **Claude in Chrome** is the bridge. It's a browser extension that lets Claude read and interact with pages directly. We'll cover it in Module 3 — for now, just know that "no connector" doesn't mean that the data is out of reach. (Note that Claude in Chrome may not be available on some enterprise plans.)

### The permissions model

When you pick a folder, you're automatically authorizing Claude to read and write in it. When it comes to the tasks inside that folder, Cowork has two permission modes. In the default — “Ask before acting” — Claude pauses for your okay before each action that touches the outside world: sending an email, posting a message, sharing a file. In “Act without asking,” it doesn't pause for those, so only switch to it for tools and tasks you trust. One thing is constant in both modes: Claude always asks before permanently deleting a file, and that prompt can't be skipped.

Diagram: Shows Claude Cowork's two permission modes, "Ask before acting" and "Act without asking," plus the always-on deletion safeguard and added controls over connectors and web access.

Permissions

The mode selector

#### Cowork uses a mode selector for approvals.

Pick how Claude should handle approvals each task. A few guardrails apply regardless of the mode you choose.

Ask before acting

Claude pauses so you can approve each action.

Best for

New tools, unfamiliar files, or anything you want to watch closely.

Act without asking

Claude works without pausing for approval. Faster, but riskier.

Best for

When you’re actively supervising and working with trusted files and sites.

In both modes

Cowork always asks before permanently deleting files. No exceptions.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: a static diagram with 0 controls = 1 state; captured.)*

#### The mode selector (permissions diagram)

*(editor: checked live: the permissions diagram has no buttons or hidden states)*

You also control

- **Connectors and MCPs** — which ones Claude can reach, and how often each one asks for permission.
- **Web access** — your org’s admin can turn web search off, and you can limit which sites Claude in Chrome can visit.

Assess how much you trust a connector or website before extending access beyond Claude’s default settings.

The point of all of this: you can hand Claude a substantial piece of work, knowing it won't take an action that surprises you. That's what "delegating, not just chatting" actually feels like — and it only works because the permissions model is doing real work in the background.

### Try it now

The best way to understand this is to do it. Delegate one small task before you move on — both to confirm your setup works and to feel what Cowork is like.

**Step 1 — Pick a folder with real work in it.** Point Claude at an actual project: a client account, a deliverable you're in the middle of, a folder you'd be working in this week anyway. If you'd rather not point Claude at the live folder just yet, copy the contents into a new folder and use that. Just make sure to use real material, not toy files. Cowork is only as useful as the context it has, and the goal here is to feel that.

**Step 2 — Connect one app.** Start with the one where most of your work context lives. For many users, email and cloud storage (e.g. Google Drive, Box, M365) are the highest-value first connectors.

**Step 3 — Ask Claude to summarize the contents of the folder.** Something like:

Take a look at everything in this folder and write me a brief on what you've learned — what's in the folder, how the documents relate to one another, any surprising insights, or other information you think would be pertinent to share.

**Step 4 — Read the brief and check it against your own knowledge.** What did Claude catch that you might have missed? What did it miss or get wrong? What surprised you?
