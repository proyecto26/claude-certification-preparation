# Skills: Teach Claude Cowork your way

> Source: https://academy.claude.com/courses/introduction-to-claude-cowork/file-document-tasks · 10 min

**By the end, you'll be able to:**

- Define a skill and explain how Claude uses one
- Recognize the four building blocks a skill can include
- Build a skill from one of your own recurring processes

### What a skill actually is

### Video: Creating custom Skills with Claude

*(silent demo, described from video frames)*

<!-- diagram from video at 00:00 -->
1. 00:00 – Home screen "Hello, night owl"; the prompt "Hey Claude, please help me create an image editor skill." is typed and sent.

<!-- diagram from video at 00:04 -->
2. 00:04 – Claude: "I'll help you create an image editor skill! Let me first check the skill creator documentation to understand best practices for creating effective skills." Steps: "Reading the skill creator documentation to understand how to create effective skills", "Reading the skill creator SKILL.md file for guidance"; status line "Claude is working on your request. You can check back later or start a new conversation while you wait."

<!-- diagram from video at 00:07 -->
3. 00:07 – Claude asks its questions (the answer scrolls up to about 9 s):
```
Great! Now I understand the process. Let me help you create an image editor skill. Following the skill creator guidance, let's start with Step 1 - understanding the skill with concrete examples.

Understanding Your Image Editor Skill
To create an effective skill, I need to understand how you envision it being used. Let me ask a few key questions:
What image editing functionality should this skill support?
For example, I can imagine operations like:
• Basic edits: rotate, crop, resize, flip
• Color adjustments: brightness, contrast, saturation
• Filters: blur, sharpen, grayscale
• Image format conversion
• Red-eye removal
• Adding text or watermarks
Can you give me some examples of how you'd want to use this skill?
For instance:
• "Rotate this image 90 degrees clockwise"
• "Make this image grayscale"
• "Resize this to 800x600 pixels"
• "Add a watermark to this image"
Understanding your specific use cases will help me design the most useful skill for your needs. What kinds of image editing tasks are most important to you?
```

<!-- diagram from video at 00:10 -->
4. 00:10 – In the "Reply to Claude..." box the user types and sends: "Let's support standard rotations and cropping to the center of the image for now."

<!-- diagram from video at 00:14 -->
5. 00:14 – Claude builds the skill (the conversation scrolls on through about 21 s):
```
Perfect! Let's create an image editor skill that supports rotations and center cropping. I'll follow the skill creation process.
Let me start by initializing the skill structure:
[Initializing the image-editor skill structure]
Great! Now let me create the reusable script for image operations. Since we'll need to perform rotation and cropping repeatedly, I'll create a Python script that handles these operations:
[Creating the image editing script that handles rotation and center cropping — edit_image.py]
Now let me delete the example files we don't need and update the SKILL.md:
[Removing example files and empty directories we don't need]
[Viewing the generated SKILL.md template to update it — Show working file]
Now let me update the SKILL.md with the proper content for the image editor skill:
[Updating the SKILL.md with proper description and content for image editor … +107 -46 SKILL.md]
[Removing the Resources section since we don't have references or assets dire… +3 -38 SKILL.md]
```

<!-- diagram from video at 00:21 -->
6. 00:21 – Validation and packaging:
```
Perfect! Now let's validate the skill to ensure it meets all requirements:
[Validating the image-editor skill]
Excellent! The skill passes validation. Now let's package it into a distributable zip file:
[Packaging the image-editor skill into a zip file]
```

<!-- diagram from video at 00:23 -->
7. 00:23 – The final answer scrolls by (to about 25 s), with a file card "Image editor" / "ZIP" and a "Download" button at the end:
```
Perfect! Your image editor skill is complete and ready to use. Here's what I created:
✅ Image Editor Skill Complete
Download your skill
What's Included
The skill supports:
• Rotation: Any angle (90°, 180°, 270°, or custom degrees)
• Center Cropping: Extract a rectangular region from the center of images
• Multiple Formats: PNG, JPEG, GIF, BMP, WEBP
Skill Structure
image-editor/
├── SKILL.md              # Instructions and workflows
└── scripts/
    └── edit_image.py     # Python script for rotation and cropping
How It Works
When you upload this skill and ask Claude to "rotate this image 90 degrees" or "crop this to 800x600", Claude will:
1. Read the SKILL.md to understand the workflow
2. Execute the edit_image.py script with the appropriate parameters
3. Return the edited image to you
The skill includes clear workflows, error handling, and examples for both operations. You can now upload this zip file to Claude to enable image editing capabilities!
```

<!-- diagram from video at 00:26 -->
8. 00:26 – A new chat ("Hello, night owl"): the user types "Hey! Let's use that awesome new image editor skill you just created to crop this image 50% and rotate it 180 degrees.", attaches a photo of a fluffy dog wearing white sunglasses (about 30 s) and sends it (about 32 s).

<!-- diagram from video at 00:33 -->
9. 00:33 – Claude: "I'll help you crop and rotate that adorable dog image! Let me use the image editor skill to process it." Step "Loading user skill", then "Checking the image editor skill directory to understand how to use it" and "Reading the SKILL.md file to understand how to use the image editor".

<!-- diagram from video at 00:36 -->
10. 00:36 – Claude runs the skill (to about 39 s):
```
Perfect! Now I'll use the image editor skill to crop your dog image to 50% size and rotate it 180 degrees. First, let me install Pillow and then perform the operations.
[Installing Pillow library for image manipulation]
Great! Pillow is already installed. Now let me get the dimensions of the original image so I can calculate the 50% crop size:
[Getting original image dimensions to calculate 50% crop size]
Perfect! The original image is 1334x2000 pixels. For a 50% crop, I'll crop it to 667x1000 pixels from the center, then rotate it 180 degrees.
[Cropping the image to 50% size (667x1000)]
[Running cd /mnt/skills/user/image-editor && python scripts/edit_image.py r…]
```

<!-- diagram from video at 00:40 -->
11. 00:40 – Zoom out to the whole Chrome window (tab "Image editing request - Claude", address "claude.ai/chat/"): the last step reads "Rotating the cropped image 180 degrees", then "Perfect! I've successfully processed your image. I cropped it to 50% of its original size (from 1334x2000 to 667x1000 pixels) and then rotated it 180 degrees." / "View your edited image" / "The adorable Chow Chow with sunglasses is now upside down and cropped to half size!" with a file card "Dog edited" / "Image · JPG" and "Download"; the right panel previews "Dog edited · JPG" — the dog's face cropped and upside down.

<!-- visual at 00:43 skipped: end card: Claude logo on an orange background -->

A skill is a reusable playbook — a folder of files and resources — that teaches Claude how to do a specific kind of work the way you'd want it done. When you start a task that matches the skill, Claude loads the playbook and follows it.

Skills are automatically used during the task right when you need them. You don't have to invoke them by name; Claude notices when a task matches a skill you have installed and loads it automatically. You can also be explicit (*"use the board memo drafting skill"* ) when you want to.

### What’s inside a skill

A skill is more than a long instruction. The four kinds of files a skill can include — and how they work together — are how you encode a real process well enough that Claude can run it like your team would:

- **Instructions** (the SKILL.md file). The brief that tells Claude what the skill does, when to use it, and how to do it. Write it the way you'd write a runbook for a new colleague — specific enough that they can do the work.
- **Assets.** Logos, brand templates, slide masters, fonts. The raw materials the skill uses to produce real-looking output.
- **References.** Examples of good output, style guides, clause libraries, the past work you'd hand a new teammate as the bar to match. References are how Claude learns what "good" looks like for this kind of work.
- **Scripts.** Small pieces of code Claude can run for the parts of the process that should happen the same way every time — a variance calculation, a structured comparison, a chart formatter, a doc reformatter.

A skill can use any combination of these. Some skills are just a SKILL.md file with instructions, and that's perfectly fine for some processes. Others have a SKILL.md plus a brand asset folder. Others have all four. The mix follows the work: include what needs to be included, nothing more.

Below are three examples of skills. Click through each to get a sense for their application and makeup.

Explorer: browse three example skill folders and select the instructions file or a folder within each to see an explainer, showing how a skill's contents adapt to the process it encodes.

Inside a skill

A skill is a folder. **What goes inside depends on the process.** Switch between three examples:

meeting-recap

board-memo

variance-analysis

meeting-recap/

SKILL.md

Click SKILL.md in the meeting-recap folder to see what it does.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: 3 skill folders, each with a folder view and its items (meeting-recap 1 item, board-memo 3, variance-analysis 2) = 3 + 6 = 9 states, plus 2 wordings of the meeting-recap hint (on load, and after a skill name is clicked); clicking an open item again changes nothing; all 9 states and both hints captured.)*

#### meeting-recap — folder (the hint once any skill name has been clicked)

Click any item in the meeting-recap folder to see what it does.

#### meeting-recap — SKILL.md

meeting-recap / SKILL.md

The brief

The simplest skill is just this one file — the instructions, with nothing else attached.

```markdown
---
name: meeting-recap
description: Write a recap after any meeting with action items
---
# Meeting recap
## When to use
After any meeting with action items.
## Format
- Decisions
- Action items (owner + date)
- Open questions
## Length
Under 150 words.
```

What you’d use it for

Lock in the recap format once. No template, no script, no examples needed — just the rules.

#### board-memo — folder

board-memo/ · SKILL.md · assets/ (brand-template.pptx) · references/ (2025-Q4-board-memo.docx, 2026-Q1-board-memo.docx)

Click any item in the board-memo folder to see what it does.

#### board-memo — SKILL.md

board-memo / SKILL.md

The brief

Tells Cowork what this skill does and how to do it — written like a runbook for a new colleague.

```markdown
---
name: board-memo
description: Draft the monthly board memo in our house format
---
# Board memo
## When to use
Monthly close. Quarterly board prep.
## Process
1. Pull variance from the close folder
2. Section order: Variance → Forecast → Risks → Asks
3. Lead with churn-adjusted ARR
```

What you’d use it for

Codify the unwritten rules — the section order, the question that always comes up — so Cowork doesn’t have to be told them every month.

#### board-memo — assets/

board-memo / assets/

Templates & brand

The actual files Cowork reaches for — templates, brand kits, anything the deliverable needs to look like.

brand-template.pptx

What you’d use it for

Put your team’s slide template here and decks Cowork builds with this skill can match it.

#### board-memo — references/

board-memo / references/

Prior work

Your two best past memos — finished work Cowork reads to match the tone, length, and structure.

2025-Q4-board-memo.docx · 2026-Q1-board-memo.docx

What you’d use it for

When the easiest way to describe the bar is to show it, not write it down.

#### variance-analysis — folder

variance-analysis/ · SKILL.md · scripts/ (variance.py)

Click any item in the variance-analysis folder to see what it does.

#### variance-analysis — SKILL.md

variance-analysis / SKILL.md

The brief

Tells Cowork where the inputs live, what counts as material, and which script to run before writing it up.

```markdown
---
name: variance-analysis
description: Compare actuals vs plan and write up material variances
---
# Variance analysis
## Sources
Actuals: Finance/close/{YYYY-MM}/
Plan: Finance/plan/{YYYY}-plan.xlsx
## What counts as material
>5% AND >$50K. Both, not either.
## Run
1. Call scripts/variance.py
2. One paragraph per material line
```

What you’d use it for

Put the team’s definition of “material” and the write-up format here once. Every month, Cowork applies them without being re-told.

#### variance-analysis — scripts/

variance-analysis / scripts/

Repeatable calculation

A small Python script that does the same calculation, the same way, every time. Say “run variance for May” — Cowork pulls the right files, runs the script, produces the write-up.

```python
# scripts/variance.py
# Same calculation every month, no rounding drift.
def variance(month):
    actuals  = read_close(month)
    plan     = read_plan(month)
    rows = []
    for line in actuals.lines:
        delta_pct = (line.actual - plan[line.id]) / plan[line.id]
        delta_abs = line.actual - plan[line.id]
        if abs(delta_pct) > 0.05 and abs(delta_abs) > 50_000:
            rows.append((line.name, delta_pct, delta_abs))
    return rows
```

What you’d use it for

Pin the calculation you don’t want re-derived — same numbers, same shape, every run. The write-up is the part Cowork drafts; the math is the part the script owns.

This is what makes skills so useful for codifying how your team works. Cowork is a coworker that can act on your behalf — and skills are how you get it to do the work the way it should be done. The instructions tell it what to do; the assets give it the raw materials; the references show it what good looks like; the scripts let it run the repeatable parts the same way every time.

### Build a skill with Claude

The fastest way to build a skill is with Claude.

Start a new conversation (select **Cowork** if you see the option) and say something like:

I want to build a skill for [the recurring process you're tired of re-explaining]. Walk me through what you need to know.

Claude will ask a few questions: what the skill should do, when it should trigger, what good output looks like, what resources it should use to inform the skill. Answer as specifically as you can — point at real examples of the work, real templates, real prior outputs. The output is a skill folder with the SKILL.md and any assets, references, and scripts the skill needs, ready to install.

Once it's installed, you can find it in [your skills](https://claude.ai/desktop/customize/skills/yours). If you want to make any changes to the skill, you can just provide Claude with the correction and ask it to update the skill. *"Add a step that flags any deal over $100K that slipped two stages — that always matters."* Claude updates the skill, and you save it to keep the change.

Skills work the same way inside any conversation, including conversations inside a project. So a skill you build for variance analysis will show up whenever variance analysis is the task — whether you're working in your default Cowork session or inside a specific finance project.

### Lesson reflection

Think of one process you repeat — a report you run, a format you always use, a checklist you follow. Jot it down. That's your first skill candidate. You don't need to build it now. Come back and build it with Claude when you have time.
