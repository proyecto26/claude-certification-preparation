# Workflow augmentation

> Source: https://academy.claude.com/courses/ai-fluency-for-nonprofits/workflow-augmentation · 45 min

**By the end, you'll be able to:**

- Apply all four dimensions of the 4D Framework together to build a repeatable procedure with AI

### Workflow automation

### Video: Workflow automation

<!-- visual at 00:00, 00:15 skipped: Anthropic logo, title card and presenter lower-third -->

Let's talk about something that probably sounds familiar. You're drowning in emails, and not complicated emails—just the same questions over and over. What time does the event start? How do I change my ticket information? Can you send me my receipt? For small nonprofits, especially the ones running events, this becomes a daily, time-consuming reality. And meanwhile, you've got relationships to build, programs to run, a mission to advance.

In this lesson, we're going to use all four dimensions of the 4D Framework together to set up automations that reduce the burden of daily work.

<!-- diagram from video at 00:42 -->
```mermaid
flowchart TD
  T["The 4D Framework"]
```

This is where AI fluency really comes alive, when delegation, description, discernment, and diligence work together to produce sustainable efficiency gains for your organization.

<!-- diagram from video at 00:50 -->
```mermaid
flowchart TD
  subgraph F["The 4D Framework"]
    D1["Delegation"]
  end
```

<!-- diagram from video at 00:51 -->
```mermaid
flowchart TD
  subgraph F["The 4D Framework"]
    D1["Delegation"]
    D2["Description"]
  end
```

<!-- diagram from video at 00:52 -->
```mermaid
flowchart TD
  subgraph F["The 4D Framework"]
    D1["Delegation"]
    D2["Description"]
    D3["Discernment"]
    D4["Diligence"]
  end
```

<!-- diagram from video at 00:53 -->
```mermaid
flowchart TD
  subgraph F["The 4D Framework"]
    D1["Delegation"]
    D2["Description"]
    D3["Discernment"]
    D4["Diligence"]
  end
  D1 --> D4
  D4 --> D1
```

<!-- diagram from video at 00:54 -->
```mermaid
flowchart TD
  subgraph F["The 4D Framework"]
    D1["Delegation"]
    D2["Description"]
    D3["Discernment"]
    D4["Diligence"]
  end
  D1 --> D4
  D4 --> D1
  D2 --> D3
  D3 --> D2
```

Here's our hypothetical scenario. Emily is the development coordinator for a local branch of a cancer research fundraising group.

<!-- diagram from video at 01:00 -->
```mermaid
flowchart TD
  subgraph S["Automations setup scenario — Cancer Fundraising Group"]
    A["Emily is the development coordinator for a local branch of a cancer research fundraising group. Her annual gala is three weeks out."]
    B["She wants AI support to save time answering emails with the same information requests."]
    C["Needs AI automatization that discern simple questions from others tha demand human judgment."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

Her annual gala is three weeks out, and every morning brings 20 to 30 emails asking basically the same five questions over and over. Donor reports, event details, table assignments, dress code, parking information. Some of these she can answer immediately from documented information. Others need human judgment or access to her donor database. Right now, she's spending two hours every morning just responding to emails.

<!-- diagram from video at 01:28 -->
```mermaid
flowchart TD
  subgraph S["Automations setup scenario — Cancer Fundraising Group"]
    A["Emily is the development coordinator for a local branch of a cancer research fundraising group. Her annual gala is three weeks out."]
    B["She wants AI support to save time answering emails with the same information requests."]
    C["Needs AI automatization that discern simple questions from others tha demand human judgment."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

That's 10 hours a week that could go towards literally anything else.

And the great news is that AI can change that.

But she has to do it thoughtfully—not just automating blindly, but using the 4D Framework to build something that actually works and doesn't make gala attendees feel like they're being handed off to AI.

<!-- diagram from video at 01:38 -->
```mermaid
flowchart TD
  subgraph S["Automations setup scenario — Cancer Fundraising Group"]
    A["Emily is the development coordinator for a local branch of a cancer research fundraising group. Her annual gala is three weeks out."]
    B["She wants AI support to save time answering emails with the same information requests."]
    C["Needs AI automatization that discern simple questions from others tha demand human judgment."]
  end
```

Remember, delegation, description, discernment, and diligence.

<!-- diagram from video at 01:50 -->
```mermaid
flowchart TD
  subgraph F["The 4D Framework strategy"]
    D1["Delegation"]
    D2["Description"]
  end
```

<!-- diagram from video at 01:51 -->
```mermaid
flowchart TD
  subgraph F["The 4D Framework strategy"]
    D1["Delegation"]
    D2["Description"]
    D3["Discernment"]
  end
```

<!-- diagram from video at 01:52 -->
```mermaid
flowchart TD
  subgraph F["The 4D Framework strategy"]
    D1["Delegation"]
    D2["Description"]
    D3["Discernment"]
    D4["Diligence"]
  end
```

We'll use each of these to build our email monitoring system.

Before touching any AI tools, Emily needs problem awareness. She should start by actually looking at her inbox for the past week.

<!-- on-screen at 02:00 -->
*(on screen at 02:00, Gmail inbox, Primary tab ("1–23 of 23"; Promotions "1 new": "Canva — New features waiting i…"), with the open message from Justin Wei on the right)*

> - Justin Wei · Dietary restrictions - forgot to mention · Hi Emily, I just realized I never mentioned this when I boug… · Oct 27

> - Melissa Heinz · Quick question about parking · Hi Emily, I'm looking forward to the gala in a few weeks! I j… · Oct 27

> - Josefina Albert · What time does everything start? · Hey Emily! Super excited for the gala! Just want to make s… · Oct 27

> - Margaret Vo · Issue with my table assignment · Emily, I just saw the seating chart and I'm really uncomfor… · Oct 27

> - Chuka Chuk · Dress code? · Hello, Can you remind me what the dress code is for the … · Oct 27

> - Zoe Ludwig · Need my receipt for taxes · Oct 27

<!-- on-screen at 02:06 -->
*(on screen at 02:06, the inbox scrolled down: the previews of the lower rows become readable; rows below these are the account's own receipts and sign-in mails, not reproduced)*

> - Zoe Ludwig · Need my receipt for taxes · Hi Emily, I made a donation back in September and I need… · Oct 27

> - Maggie Vo · Quick question about parking · Hi Emily, I'm looking forward to the gala in a few weeks! I j… · Oct 27

What are people asking? Then she makes a specific list. For her gala, it breaks down like this.

<!-- diagram from video at 02:11 -->
```mermaid
flowchart LR
  subgraph EC["Email categories"]
  subgraph AI["AI can handle"]
    direction TB
    a1["Receipt requests → you can give AI database access to standard templates."]
    a2["Event detail questions → all event details are well documented."]
    a3["Process questions → e.g. #quot;How do I update my ticket information?#quot;"]
  end
  subgraph H["Humans should handle"]
    direction TB
    h1["Ticket transfers → high risk if this is done incorrectly."]
    h2["Complaints or concerns → they require empathy and context."]
  end
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class a1,a2,a3,h1,h2 dim
  style H color:#c8c8c0
```

AI can definitely handle receipt requests—you have standard templates and can give AI database access.

<!-- diagram from video at 02:12 -->
```mermaid
flowchart LR
  subgraph EC["Email categories"]
  subgraph AI["AI can handle"]
    direction TB
    a1["Receipt requests → you can give AI database access to standard templates."]
    a2["Event detail questions → all event details are well documented."]
    a3["Process questions → e.g. #quot;How do I update my ticket information?#quot;"]
  end
  subgraph H["Humans should handle"]
    direction TB
    h1["Ticket transfers → high risk if this is done incorrectly."]
    h2["Complaints or concerns → they require empathy and context."]
  end
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class a2,a3,h1,h2 dim
  style H color:#c8c8c0
```

Event detail questions like dress code, parking, and schedule, that's all documented.

<!-- diagram from video at 02:20 -->
```mermaid
flowchart LR
  subgraph EC["Email categories"]
  subgraph AI["AI can handle"]
    direction TB
    a1["Receipt requests → you can give AI database access to standard templates."]
    a2["Event detail questions → all event details are well documented."]
    a3["Process questions → e.g. #quot;How do I update my ticket information?#quot;"]
  end
  subgraph H["Humans should handle"]
    direction TB
    h1["Ticket transfers → high risk if this is done incorrectly."]
    h2["Complaints or concerns → they require empathy and context."]
  end
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class a3,h1,h2 dim
  style H color:#c8c8c0
```

Process questions like how do I update my ticket information, which has clear steps.

<!-- diagram from video at 02:24 -->
```mermaid
flowchart LR
  subgraph EC["Email categories"]
  subgraph AI["AI can handle"]
    direction TB
    a1["Receipt requests → you can give AI database access to standard templates."]
    a2["Event detail questions → all event details are well documented."]
    a3["Process questions → e.g. #quot;How do I update my ticket information?#quot;"]
  end
  subgraph H["Humans should handle"]
    direction TB
    h1["Ticket transfers → high risk if this is done incorrectly."]
    h2["Complaints or concerns → they require empathy and context."]
  end
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class h1,h2 dim
  style H color:#c8c8c0
```

Humans should handle ticket transfers—there's a high risk if this is done incorrectly—also complaints or concerns, as they require a bit of extra empathy and context.

<!-- diagram from video at 02:30 -->
```mermaid
flowchart LR
  subgraph EC["Email categories"]
  subgraph AI["AI can handle"]
    direction TB
    a1["Receipt requests → you can give AI database access to standard templates."]
    a2["Event detail questions → all event details are well documented."]
    a3["Process questions → e.g. #quot;How do I update my ticket information?#quot;"]
  end
  subgraph H["Humans should handle"]
    direction TB
    h1["Ticket transfers → high risk if this is done incorrectly."]
    h2["Complaints or concerns → they require empathy and context."]
  end
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class h1,h2 dim
```

<!-- diagram from video at 02:32 -->
```mermaid
flowchart LR
  subgraph EC["Email categories"]
  subgraph AI["AI can handle"]
    direction TB
    a1["Receipt requests → you can give AI database access to standard templates."]
    a2["Event detail questions → all event details are well documented."]
    a3["Process questions → e.g. #quot;How do I update my ticket information?#quot;"]
  end
  subgraph H["Humans should handle"]
    direction TB
    h1["Ticket transfers → high risk if this is done incorrectly."]
    h2["Complaints or concerns → they require empathy and context."]
  end
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class h2 dim
```

<!-- diagram from video at 02:36 -->
```mermaid
flowchart LR
  subgraph EC["Email categories"]
  subgraph AI["AI can handle"]
    direction TB
    a1["Receipt requests → you can give AI database access to standard templates."]
    a2["Event detail questions → all event details are well documented."]
    a3["Process questions → e.g. #quot;How do I update my ticket information?#quot;"]
  end
  subgraph H["Humans should handle"]
    direction TB
    h1["Ticket transfers → high risk if this is done incorrectly."]
    h2["Complaints or concerns → they require empathy and context."]
  end
  end
```

This is task delegation. You're not asking "can AI do this?" You're asking "should AI do this, and if so, how much?"

With this task delegation defined, Emily also considers platform awareness. This project requires exposing some identifying information to AI, as well as funding information. As such, it's crucial that she uses an AI tool that doesn't train on user data.

Next comes the description and build. She needs to define three things clearly.

<!-- on-screen at 03:04 -->
*(on screen at 03:04, the "Evening, Emily" home screen with "Sonnet 4.5" selected; Emily starts typing the prompt "I need you to look at all of")*

First, product description. She wants an email monitoring system that reads messages, categorizes them, and either drafts appropriate responses or flags them for additional review.

<!-- on-screen at 03:16 -->
*(on screen at 03:16, the file "gala_email_guide.pdf" is dragged onto the home screen ("Drop files here to add to chat") and attached as a PDF while the prompt is being typed)*

Then, process description. It should read each email, identify the category, check if it has the information to respond, and either draft a reply or create a task for human review. Then, performance description. It should be professional but warm, never guess at information, and when uncertain, flag for human review. She also wants to always address a person's question directly before providing information.

<!-- on-screen at 03:44 -->
*(on screen at 03:44, Emily's full prompt in Claude with the response guide attached as a PDF, just before it is sent)*

> I need you to look at all of the unread emails in my inbox. For each email, read the message, identify the category using the guide attached here, check if you have the information to respond, and either draft a reply or create a task for human review.

> Keep the tone professional but warm. Never guess at information. When uncertain, flag for human review. Always acknowledge the person's question directly before providing information.

Here's what this looks like in practice.

<!-- on-screen at 03:48 -->
*(on screen at 03:48, the chat "Email inbox management workflow" opens with the start of Claude's reply)*

> I'll help you process your unread emails according to the gala response guide. Let me start by checking your Gmail profile and then searching for unread messages.

Emily is using Claude with the Gmail integration and being very specific about each step, going back and forth and testing Claude's response with real emails she's received.

Product discernment means really checking the outputs. Are the email drafts actually helpful? Do they sound like her? Are they accurate? Let me show you what happened with these tests.

<!-- on-screen at 04:04 -->
*(on screen at 04:04, Claude's tool steps)*

> - Read profile · JSON

> - Searched messages · 5 results

> Let me read each of these email threads to get the full context before drafting responses.

> - Read thread · 1 result

> - Read thread · 1 result

It seems like AI is correctly categorizing emails.

<!-- on-screen at 04:08, 04:11 -->
*(on screen at 04:08, 04:11, the summary begins (the first draft is the one shown in full at 04:28 below); the second email follows)*

> Perfect! I've analyzed all the unread emails. Here's my assessment and recommendations:

> **Email Processing Summary**

> **Email 2: Parking Information (Melissa Heinz/Sarah Mitchell) - CATEGORY 1: AI CAN HANDLE**

> - **Issue:** Parking arrangements and validation questions

> - **Action:** Provide complete parking information

> - **Status:** ✅ Ready to send

> **Draft Response:**

A promotional email doesn't require a response.

<!-- on-screen at 04:13 -->
*(on screen at 04:13, the end of the response, scrolled to the bottom (the first line is cut off at the top of the window; the last line is cut off by the scroll button))*

> - **Issue:** Seating assignment causing discomfort due to history with another guest at table

> - **Emotional indicators:** "really uncomfortable," "awkward," "history," requested phone call

> - **Required action:** Personal call within 4 hours to discuss alternative seating arrangements

> - **Full email content included above**

> **Promotional Email (Canva)**

> The Canva email is promotional content and not related to the gala, so it doesn't require action based on the response guide.

> Would you like me to:

> 1. Send the three responses I've drafted for Categories 1 and 3?

> 2. Send the holding response to David Chen while flagging for Emily?

> 3. Make any adjustments to the tone or conte…

The seating assignment absolutely needs a human.

<!-- on-screen at 04:17 -->
*(on screen at 04:17, scrolling back up: the flagged email)*

> **Email 4: Seating Concern (Margaret Vo/David Chen) - CATEGORY 5 & 6: ⚠️ HUMAN MUST HANDLE**

> - **Issue:** Uncomfortable with table assignment due to history with another guest

> - **Category:** Both Category 5 (Complaint/Concern with emotional context) AND Category 6 (Seating Request)

> - **Action:** FLAG FOR EMILY - URGENT

> - **Reason:** Involves relationship dynamics, emotional context ("uncomfortable," "awkward," "history"), requests phone call, and potential donor retention issue

> **Draft Response:**

```text
Hi David,

Thank you for bringing this to my attention. This is important and deserves Emily's direct attention. She will reach out to you within 4 hours to discuss this. If you need to speak with someone immediately, please call (555) 123-4567.

Thank you for your support,
```

And the program details and parking are correct.

<!-- on-screen at 04:23 -->
*(on screen at 04:23, the third email)*

> **Email 3: Event Timing (Josefina Albert/Amanda Rodriguez) - CATEGORY 1: AI CAN HANDLE**

> - **Issue:** Arrival time and program start time

> - **Action:** Provide complete schedule information

> - **Status:** ✅ Ready to send

> **Draft Response:**

```text
Hi Amanda,

Thanks for checking! We're excited too!

Guests should plan to arrive between 5:45-6:30 PM for check-in and the cocktail reception, which begins at 6:00 PM. Dinner service starts at 7:00 PM, and the formal program with welcome remarks begins at 8:00 PM. We'll have a silent auction during cocktails and a live auction at 8:45 PM, followed by dancing and celebration.

The event concludes at 11:00 PM, so it will be a wonderful full evening!
```

<!-- on-screen at 04:26 -->
*(on screen at 04:26, the second email's draft)*

```text
Hi Sarah,

Thanks for reaching out! We're so excited to celebrate with you too!

For parking, you have two great options: complimentary valet parking is available at the hotel entrance, or you can use the self-parking in the hotel garage (entrance on Oak Street) and we'll provide validation at check-in. Either way, parking is covered!

We recommend arriving between 5:45-6:30 PM for check-in and the cocktail reception.

Looking forward to seeing you there!
```

The shellfish allergy got answered accurately, but it was weird to request that they confirmed something they already reached out about.

<!-- on-screen at 04:28 -->
*(on screen at 04:28, scrolled back to the first email: the full draft, including the confirmation request, the system-generated signature and the human follow-up line)*

> **Email 1: Dietary Restriction (Justin Wei/Brian Murphy) - CATEGORY 3: AI CAN HANDLE**

> - **Issue:** Shellfish allergy notification

> - **Action:** Draft response with dietary accommodation process

> - **Status:** ✅ Ready to send

> **Draft Response:**

```text
Hi Brian,

Thank you for letting us know! We absolutely want to make sure you can enjoy the meal. Please reply to this email confirming your severe shellfish allergy, and we'll ensure the caterer is informed. Our menu accommodates vegetarian, vegan, gluten-free, and most common food allergies, including shellfish allergies.

Since we have just under three weeks until the event, we have plenty of time to make this accommodation. We appreciate you bringing this to our attention!

Thank you for your support,

[System-generated response on behalf of Emily Roberts, Development Coordinator]

For immediate assistance, please call (555) 123-4567 or reply to this email for human follow-up.
```

This is a good place to go back and adjust the performance description to be more action-oriented. This is iterative. You refine your descriptions based on what you discover. That's completely normal. This is how you build something that actually works.

Finally, the responsibility piece. This isn't just about whether the system works technically. It's about whether you should be using it this way at all. Emily's considering three types of diligence.

Creation diligence means she's thought through which emails AI should handle versus which need human attention.

<!-- diagram from video at 04:56 -->
```mermaid
flowchart TD
  subgraph T["Three types of Diligence"]
    A["Creation Diligence → Thinking through which emails AI should handle versus which need human attention."]
    B["Deployment Diligence → Avoid automating everything automatically."]
    C["Transparency Diligence → Intentional use of AI to preserve key relationships."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class B,C dim
```

She's not just automating everything she can. She's being intentional about preserving donor relationships where they matter. And Emily practices deployment diligence.

<!-- diagram from video at 05:08 -->
```mermaid
flowchart TD
  subgraph T["Three types of Diligence"]
    A["Creation Diligence → Thinking through which emails AI should handle versus which need human attention."]
    B["Deployment Diligence → Avoid automating everything automatically."]
    C["Transparency Diligence → Intentional use of AI to preserve key relationships."]
  end
  classDef dim fill:#f4f4f0,color:#c8c8c0,stroke:#e8e8e0
  class C dim
```

In this case, she's still reviewing every response and sending it herself. If she opted to fully automate this, she'd be able to do it with more confidence, knowing that she tested the system thoroughly. Finally, there's transparency diligence.

<!-- diagram from video at 05:24 -->
```mermaid
flowchart TD
  subgraph T["Three types of Diligence"]
    A["Creation Diligence → Thinking through which emails AI should handle versus which need human attention."]
    B["Deployment Diligence → Avoid automating everything automatically."]
    C["Transparency Diligence → Intentional use of AI to preserve key relationships."]
  end
```

Emily defers to her organization's AI policy around transparency and acknowledges that these emails are system-generated. She explains why she's chosen to do that—to save time and to respond more quickly—and gives clear follow-up options if additional assistance is needed. This will help tremendously in the case of something going wrong.

<!-- visual at 05:44, 05:56 skipped: "UP NEXT: Integration" card and GivingTuesday/Anthropic end card -->

**Summary:** This video brings together all four dimensions of the 4D Framework to build
a practical workflow automation. You'll follow Emily, a development
coordinator preparing for her organization's annual gala, as she sets up an
AI-assisted email response system. The video demonstrates how to categorize
tasks by what AI should handle versus what needs human attention, how to
describe the system's behavior precisely, and how to maintain Diligence
through testing and transparency.

### Key takeaways

- **Start with Problem Awareness** : Before touching any AI tools, analyze your actual workload. What are people asking? What patterns emerge? Make a specific list before deciding what to automate
- **Task Delegation means asking "should AI do this?" not just "can AI do this?"** : Some tasks (like answering documented questions) are good candidates for automation. Others (like handling complaints or high-stakes requests) should stay with humans
- **Test iteratively with real examples** : Use actual emails you've received to test the system. You'll discover gaps in your descriptions that need refinement—this is normal and necessary
- **Practice all three types of Diligence** : Creation Diligence means being intentional about what you automate. Deployment Diligence means reviewing outputs before they go out (especially early on). Transparency Diligence means being honest about AI's role, especially if something goes wrong

### Exercises

Exercise 1

Exercise 2

Exercise 3

#### Mapping your automation opportunities

This exercise helps you identify which repetitive tasks in your work are good candidates for AI automation.

**Part I: Audit your repetitive tasks**

Think about your past week of work. List 5-10 tasks that felt repetitive or time-consuming. For each task, note:

- How often does this occur? (Daily, weekly, monthly)
- How long does it take each time?
- Is the response/process mostly standardized, or does it vary significantly?

**Part II: Categorize by AI-appropriateness**

Sort your tasks into three categories:

- **AI can handle** : Standardized responses, documented information, clear processes
- **AI can assist, human decides** : Tasks where AI can draft or prepare, but you review before action
- **Human should handle** : High-stakes decisions, emotional situations, complex judgment calls

**Part III: Prioritize**

Choose one task from your "AI can handle" or "AI can assist" categories that would save you the most time. This will be your automation candidate.

**Reflection:**

- What criteria helped you decide which category each task belongs in?
- Were you surprised by how many (or how few) tasks felt appropriate for automation?

*(interactive: all states captured from the page)*

#### Exercise 2

**Building your automation description**

This exercise walks you through describing an automation system using the three types of Description.

**Part I: Define your product**

For the task you identified in Exercise 1, write a clear Product Description:

- What is the end result you want?
- What inputs will the system receive?
- What outputs should it produce?

**Part II: Define your process**

Write a Process Description that outlines the steps:

- What should the system do first?
- What decision points exist?
- When should it escalate to a human?
- What information does it need access to?

**Part III: Define the performance**

Write a Performance Description that defines behavior:

- What tone should it use?
- How should it handle uncertainty?
- What should it never do?
- How should it acknowledge the person's request?

**Part IV: Test with real examples**

Share your descriptions with AI along with 3-5 real examples from your work. Evaluate the outputs:

- Did it categorize correctly?
- Are the responses accurate and appropriate?
- What adjustments do your descriptions need?

#### Exercise 3

**Planning for Diligence (stretch goal)**

This exercise helps you think through the responsibility aspects of your automation.

**Part I: Creation Diligence**

Answer these questions about your planned automation:

- Why is this task appropriate for AI to handle?
- What could go wrong, and how would you catch it?
- What's the impact if AI makes a mistake?

**Part II: Deployment Diligence**

Plan your review process:

- Will you review every output, or sample periodically?
- How will you monitor for problems over time?
- What triggers would cause you to pause the automation?

**Part III: Transparency Diligence**

Decide on your transparency approach:

- Who needs to know AI is involved?
- How will you disclose AI's role?
- What follow-up options will you provide if someone wants human attention?

### Lesson reflection

- How did using all four dimensions of the 4D Framework together change how you approached this automation task?
- What surprised you about the process of describing an automation system precisely enough for AI to execute it?
