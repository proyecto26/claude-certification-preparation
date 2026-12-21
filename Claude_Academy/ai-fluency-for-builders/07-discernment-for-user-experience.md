# Discernment for user experience

> Source: https://academy.claude.com/courses/ai-fluency-for-builders/discernment-for-user-experience · 15 min

**By the end, you'll be able to:**

- Apply hierarchy, user flows, accessibility, and feedback patterns when specifying what AI should build
- Critique AI-generated designs using feedback specific enough to act on
- Make intentional tradeoff decisions between speed, polish, and user needs

### Discernment for user experience

### Video: Discernment for user experience

As implementation gets faster, design and user experience become even more important. You don't need to become a designer, but you do need to recognize good experience, spec for it, and iterate towards it. A few principles here to guide you.

One is clarity.

<!-- diagram from video at 00:20 (open-book icon tile; all three statements faded) -->
```mermaid
flowchart TD
  subgraph S["Clarity"]
    s1["Unifying form and function while respecting people's mental models"]
    s2["Users arrive with expectations shaped by other software and the world"]
    s3["Map your interface to concepts they recognize"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s1,s2,s3 faded
```

If users can't tell what your product does, or how to get started, they're gone. Clarity means unifying form and function while respecting people's mental models.

<!-- diagram from video at 00:26 (open-book icon tile; first statement lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph S["Clarity"]
    s1["Unifying form and function while respecting people's mental models"]
    s2["Users arrive with expectations shaped by other software and the world"]
    s3["Map your interface to concepts they recognize"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s2,s3 faded
```

Users arrive with expectations, shaped by other software and by the world.

<!-- diagram from video at 00:31 (open-book icon tile; first two statements lit, the third faded) -->
```mermaid
flowchart TD
  subgraph S["Clarity"]
    s1["Unifying form and function while respecting people's mental models"]
    s2["Users arrive with expectations shaped by other software and the world"]
    s3["Map your interface to concepts they recognize"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s3 faded
```

Keep it simple and map your interface to concepts they recognize.

<!-- diagram from video at 00:35 (open-book icon tile; all three statements lit) -->
```mermaid
flowchart TD
  subgraph S["Clarity"]
    s1["Unifying form and function while respecting people's mental models"]
    s2["Users arrive with expectations shaped by other software and the world"]
    s3["Map your interface to concepts they recognize"]
  end
```

A patient checking wait times expects it to work like every other status checker.

Two is hierarchy and progressive disclosure.

<!-- diagram from video at 00:43 (concentric-shape icon tile; all three statements faded) -->
```mermaid
flowchart TD
  subgraph S["Hierarchy and progressive disclosure"]
    s1["Make it easy to scan and find information that is needed"]
    s2["Use text size and weight to create good headers"]
    s3["Allow people to find the information they need, as they need it"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s1,s2,s3 faded
```

Make it easy for people to scan and find the information that is needed.

<!-- diagram from video at 00:46 (concentric-shape icon tile; first statement lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph S["Hierarchy and progressive disclosure"]
    s1["Make it easy to scan and find information that is needed"]
    s2["Use text size and weight to create good headers"]
    s3["Allow people to find the information they need, as they need it"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s2,s3 faded
```

Don't overwhelm them. Use text size and weight to create good headers.

<!-- diagram from video at 00:50 (concentric-shape icon tile; first two statements lit, the third faded) -->
```mermaid
flowchart TD
  subgraph S["Hierarchy and progressive disclosure"]
    s1["Make it easy to scan and find information that is needed"]
    s2["Use text size and weight to create good headers"]
    s3["Allow people to find the information they need, as they need it"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s3 faded
```

Minify the amount of unneeded elements, and allow people to find the information they need as they need it instead of cramming it all into one space.

<!-- diagram from video at 00:54 (concentric-shape icon tile; all three statements lit) -->
```mermaid
flowchart TD
  subgraph S["Hierarchy and progressive disclosure"]
    s1["Make it easy to scan and find information that is needed"]
    s2["Use text size and weight to create good headers"]
    s3["Allow people to find the information they need, as they need it"]
  end
```

Three, accessibility is a baseline, not a nice to have.

<!-- diagram from video at 01:01 (hand-held board icon tile; all three statements faded) -->
```mermaid
flowchart TD
  subgraph S["Accessibility as a baseline"]
    s1["Screen reader compatibility, color contrast, keyboard navigation"]
    s2["Ask AI for these explicitly"]
    s3["Build test cases to validate"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s1,s2,s3 faded
```

Screen reader compatibility, color contrast, keyboard navigation, you should ask the AI for these explicitly every single time and build test cases to validate.

<!-- diagram from video at 01:06 (hand-held board icon tile; first statement lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph S["Accessibility as a baseline"]
    s1["Screen reader compatibility, color contrast, keyboard navigation"]
    s2["Ask AI for these explicitly"]
    s3["Build test cases to validate"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s2,s3 faded
```

<!-- diagram from video at 01:10 (hand-held board icon tile; first two statements lit, the third faded) -->
```mermaid
flowchart TD
  subgraph S["Accessibility as a baseline"]
    s1["Screen reader compatibility, color contrast, keyboard navigation"]
    s2["Ask AI for these explicitly"]
    s3["Build test cases to validate"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s3 faded
```

<!-- diagram from video at 01:14 (hand-held board icon tile; all three statements lit) -->
```mermaid
flowchart TD
  subgraph S["Accessibility as a baseline"]
    s1["Screen reader compatibility, color contrast, keyboard navigation"]
    s2["Ask AI for these explicitly"]
    s3["Build test cases to validate"]
  end
```

Four, feedback and responsiveness.

<!-- diagram from video at 01:15 (cursor-click icon tile; all three statements faded) -->
```mermaid
flowchart TD
  subgraph S["Feedback and responsiveness"]
    s1["When the user does something, the interface should acknowledge it"]
    s2["Loading states, confirmations, and error messages"]
    s3["Explaining what to do next in simple human language helps build trust"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s1,s2,s3 faded
```

When the user does something, the interface should acknowledge it, not lead the user to question if something might be broken.

<!-- diagram from video at 01:18 (cursor-click icon tile; first statement lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph S["Feedback and responsiveness"]
    s1["When the user does something, the interface should acknowledge it"]
    s2["Loading states, confirmations, and error messages"]
    s3["Explaining what to do next in simple human language helps build trust"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s2,s3 faded
```

Loading states, confirmations, and error messages that explain what to do next, all in simple human language, help build trust.

<!-- diagram from video at 01:24 (cursor-click icon tile; first two statements lit, the third faded) -->
```mermaid
flowchart TD
  subgraph S["Feedback and responsiveness"]
    s1["When the user does something, the interface should acknowledge it"]
    s2["Loading states, confirmations, and error messages"]
    s3["Explaining what to do next in simple human language helps build trust"]
  end
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class s3 faded
```

<!-- diagram from video at 01:28 (cursor-click icon tile; all three statements lit) -->
```mermaid
flowchart TD
  subgraph S["Feedback and responsiveness"]
    s1["When the user does something, the interface should acknowledge it"]
    s2["Loading states, confirmations, and error messages"]
    s3["Explaining what to do next in simple human language helps build trust"]
  end
```

The gap between making it look good and a good experience is enormous. Make it look good is a wish. Put the wait time in the largest text on the page, use a single color to indicate status, and make the refresh time visible so the patient knows how stale the number is, is an actionable, strong Description.

This is Description and Discernment working together. You describe the experience precisely, AI builds it. You evaluate what comes back against what you intended. You describe the gap, repeat.

<!-- diagram from video at 01:50 -->
```mermaid
flowchart TD
  %% Description-Discernment loop: the 4D diagram with only Description and Discernment highlighted
  DEL["Delegation"]
  DES["Description"]
  DIS["Discernment"]
  DIL["Diligence"]
  DEL <--> DIS
  DIS <--> DIL
  DIL <--> DES
  DES <--> DEL
  DEL <--> DIL
  DES <--> DIS
  classDef faded fill:#eeeeee,color:#bbbbbb,stroke:#dddddd
  class DEL,DIL faded
```

One thing you'll notice in the exercises, the critique that you'd give a colleague and the description AI needs are not the same document. This feels cluttered is a fair critique, but it's useless instruction for AI. Part of design literacy is learning how to translate your own taste into something that is executable.

<!-- diagram from video at 02:15 (lower-third over the speaker) -->
```mermaid
flowchart TD
  L["Design literacy<br/>Translating your own taste into something that is executable"]
```

<!-- visual at 02:22 skipped: end card (Anthropic logo, then "Visit anthropic.com/learn") -->

**Summary:** As AI speeds up implementation, design becomes the differentiator. This lesson covers the UX principles that matter most when working with AI, why “make it look good” produces nothing useful, and how to close the gap between a critique you’d give a colleague and a description AI can execute.

*(Interactive explorer on the course page. The widget labels below are kept as rendered on the page.)*

Explorer: a four-tab lab shows a food-delivery app mockup with flawed designs for clarity, hierarchy, accessibility, and feedback, where hovering reveals each flaw and a toggle shows the corrected version.

UX Lab: Apply the four principles

Each tab shows a food delivery screen with common UX problems AI generates by default. Hover over any element to discover what’s wrong — then click Show Fix to see how it should be built.

Clarity

Hierarchy

Accessibility

Feedback

Principle 1 of 4

Clarity

Every element should instantly communicate its purpose. Users shouldn’t have to guess what a button does or what a field means.

Show Fix

No destination label — users can’t tell where “back” goes

Generic title — what screen is this?

Unexplained icon — what does this open?

Burger

No currency symbol — is this dollars?

Fries

4.50

Total

16.50

Vague action — submit what? For how much?

*(interactive: all states captured from the page)*

#### Clarity — Show Fix

↻ Reset

← Back to menu

Order review

Help

Burger

$12.00

Fries

$4.50

Order total

$16.50

Place Order — $16.50

#### Hierarchy (Principle 2 of 4)

Hierarchy

Visual weight should match information priority. The most important thing should look the most important.

Show Fix

Order total: $16.50

Most critical info buried in a flat list — nothing stands out

Arriving by 1:10 PM

Same size as the order number — hard to find fast

Order #1284

123 Main St, Apt 4B

Subtotal $14.00 + Delivery $2.50

#### Hierarchy — Show Fix

$16.50

Arriving by 1:10 PM

Order #1284 · 123 Main St, Apt 4B

Subtotal $14.00 + Delivery $2.50

#### Accessibility (Principle 3 of 4)

Accessibility

About 1 in 5 people has a disability — visual, cognitive, or neurological. AI generates for the median user. Small text, color-only signals, and jargon quietly exclude everyone else.

Show Fix

Order #1284

Color only — no text label. Colorblind users cannot tell if this means confirmed or failed.

Item

9px header text — unreadable for low vision users without screen magnification.

qty

“qty” is an abbreviation — creates friction for users with cognitive disabilities or limited literacy.

Price

Burger · 1 · $12.00

Fries · 1 · $4.50

Total · $16.50

ETA: 35 min · Cancellation per T&C

9px text. “ETA” and “T&C” are jargon — neurodivergent users often need plain language to process confidently.

#### Accessibility — Show Fix

Order #1284

✓ Order confirmed

Item · Quantity · Price

Burger · 1 · $12.00

Fries · 1 · $4.50

Order total · $16.50

Arrives in approximately 35 minutes · Free cancellation — see details

#### Feedback (Principle 4 of 4)

Feedback

When something breaks, users need to know what happened, what to do next, and how to get help. A raw error code answers none of those questions.

Show Fix

← Order Review ⋮

⚠

No explanation — users don’t know if their order went through, failed, or is still pending.

Error 503

“503 Service Unavailable” is a server code. It means nothing to a user trying to order lunch.

#### Feedback — Show Fix

← Back

Order Review

Help

✕

We couldn’t place your order

Our payment system hit a snag. Your cart is saved — try again in a moment.

Try again →

Still having trouble?

Chat with support →

### Key takeaways

- **When implementation is fast, experience is the differentiator.** Design literacy is a core builder skill.
- **“Make it look good” is a wish, not a spec.** Describe experience with the same precision as a function.
- **AI does not get accessibility right by default.** Specify it, then audit what you get back.
- A good **critique** and an actionable **AI description** are different artifacts. Learn to translate between them.

### Exercise

#### The Clinic Wait Time Project, Part 3

Write a design spec for your clinic app — user flows, information hierarchy, interaction patterns — then rebuild it with AI against that spec. Critique the result: where did AI nail it, and where is it technically correct but experientially flat? Run a quick accessibility audit and document what AI missed.

- **Clarity & Mental Model** — Does the output use language and patterns a clinic admin would recognize?
- **Information Hierarchy** — Is the most important information the first thing users see?
- **Accessibility** — Does it pass color contrast, screen reader, and keyboard navigation checks?
- **Feedback & Error Handling** — Does the interface acknowledge user actions and explain what to do when something goes wrong?

### Lesson reflection

- How much of your design spec describes what the interface does versus how it should feel to use?
- After running the accessibility check, did you build with accessibility in mind from the start, or add it at the end?
