# Stand behind what you build

> Source: https://academy.claude.com/courses/ai-fluency-for-builders/stand-behind-what-you-build · 15 min

**By the end, you'll be able to:**

- Articulate what you own when you ship something AI helped build
- Identify the technical realities that surface at ship time and build feedback loops that catch them
- Make the call: ship it, fix it, or stop it

### Diligence & sharing your work

### Video: Diligence & sharing your work

Throughout this course, you've delegated, described, and discerned. You have a clinic app that works. It's almost time to ship it.

In the 4D Framework, Diligence means taking responsibility for what you build with AI.

<!-- diagram from video at 00:15 (4D pills beside the speaker; all four lit) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
```

<!-- diagram from video at 00:18 (4D pills; Diligence lit, the other three faded; lower-third on the left) -->
```mermaid
flowchart TD
  A["Delegation"]
  B["Description"]
  C["Discernment"]
  D["Diligence"]
  classDef faded opacity:0.4
  class A,B,C faded
```

*(on screen at 00:18, lower-third)* "Diligence" / "Taking responsibility for what you build, and making sure your AI use is transparent, ethical, and accountable"

Essentially, making sure your use of AI is transparent, ethical, and accountable. This includes being transparent about your AI use and disclosing it, taking ownership of the outputs that AI creates, verifying work before you ship, considering the impact of what you built on others, and honoring policies, privacy, and professional standards that govern AI use in your organization or industry.

<!-- diagram from video at 00:25 (Diligence icon beside the list; all five boxes faded) -->
```mermaid
flowchart TD
  subgraph D["Diligence is"]
    A["Being transparent about your AI use"]
    B["Taking ownership of AI outputs"]
    C["Verifying work before shipping"]
    E["Considering the impact of what you built on others"]
    F["Honoring policies, privacy, and professional standards"]
  end
  classDef faded opacity:0.4
  class A,B,C,E,F faded
```

<!-- diagram from video at 00:26 (Diligence icon beside the list; first box lit, the rest faded) -->
```mermaid
flowchart TD
  subgraph D["Diligence is"]
    A["Being transparent about your AI use"]
    B["Taking ownership of AI outputs"]
    C["Verifying work before shipping"]
    E["Considering the impact of what you built on others"]
    F["Honoring policies, privacy, and professional standards"]
  end
  classDef faded opacity:0.4
  class B,C,E,F faded
```

<!-- diagram from video at 00:28 (Diligence icon beside the list; first 2 boxes lit, the rest faded) -->
```mermaid
flowchart TD
  subgraph D["Diligence is"]
    A["Being transparent about your AI use"]
    B["Taking ownership of AI outputs"]
    C["Verifying work before shipping"]
    E["Considering the impact of what you built on others"]
    F["Honoring policies, privacy, and professional standards"]
  end
  classDef faded opacity:0.4
  class C,E,F faded
```

<!-- diagram from video at 00:31 (Diligence icon beside the list; first 3 boxes lit, the rest faded) -->
```mermaid
flowchart TD
  subgraph D["Diligence is"]
    A["Being transparent about your AI use"]
    B["Taking ownership of AI outputs"]
    C["Verifying work before shipping"]
    E["Considering the impact of what you built on others"]
    F["Honoring policies, privacy, and professional standards"]
  end
  classDef faded opacity:0.4
  class E,F faded
```

<!-- diagram from video at 00:33 (Diligence icon beside the list; first 4 boxes lit, the rest faded) -->
```mermaid
flowchart TD
  subgraph D["Diligence is"]
    A["Being transparent about your AI use"]
    B["Taking ownership of AI outputs"]
    C["Verifying work before shipping"]
    E["Considering the impact of what you built on others"]
    F["Honoring policies, privacy, and professional standards"]
  end
  classDef faded opacity:0.4
  class F faded
```

<!-- diagram from video at 00:35 (Diligence icon beside the list; all five boxes lit) -->
```mermaid
flowchart TD
  subgraph D["Diligence is"]
    A["Being transparent about your AI use"]
    B["Taking ownership of AI outputs"]
    C["Verifying work before shipping"]
    E["Considering the impact of what you built on others"]
    F["Honoring policies, privacy, and professional standards"]
  end
```

Rather than tell you what to value, I'm going to show you what Diligence looks like in my day-to-day as an engineer.

<!-- visual at 00:47 skipped: section card "The core problem" -->

With AI, you can end up being the owner of code you didn't write. Diligence is how you catch up to your own code. Understand it, stress it, test it, and put the systems in place that catch what you miss. For me, that comes down to three habits.

<!-- diagram from video at 01:03, 01:18 (Habits of Diligence; Verification highlighted, the same frame at both times) -->
```mermaid
flowchart TD
  subgraph H["Habits of Diligence"]
    A["Verification<br/>Seek out edge cases & assumptions"]
    B["Transparency<br/>Tell people AI wrote it"]
    C["Understanding<br/>Consciously understand how the code works"]
  end
  classDef faded opacity:0.4
  class B,C faded
```

When you're writing code yourself, it becomes apparent as you go that there are things you hadn't thought of. Some edge case, some decision you hadn't realized needed to be made. With AI, sometimes those end up getting decided without ever being surfaced to you. So I try to recreate that step on purpose, get those questions out in the open where I can actually weigh in.

<!-- diagram from video at 01:22 (Claude chat UI: the end of an earlier reply, scrolled so its top line is partly cut off) -->
*(on screen at 01:22: Claude chat UI, project "apps / Hearth", model "Opus 4.8", effort "High")*

> The share dialog follows the existing pattern in the project surface. The copy-link button gets `cursor-pointer` and an `aria-label`, the expiry dropdown is keyboard-navigable, and the "shared with N people" badge updates optimistically when you add a collaborator and rolls back if the request fails. I used semantic color tokens throughout (`bg-bg-100`, `text-text-000`, `border-border-300`) so it resolves correctly in both light and dark mode — I checked both.

> **What I deliberately left out**

> I did not build the audit log for share events yet — you mentioned that was a possible follow-up, but it wasn't in the original scope and it touches the analytics pipeline, so I wanted to confirm the shape with you first. I also stubbed but didn't implement per-share permission levels (view vs. comment vs. edit); right now every share grant is read-only. Adding write grants would mean a migration on the shares table, so I'd rather do that as its own change.

> **Verification**

> I ran the dev server, uploaded a test file, generated a share link, and confirmed it opened correctly in an incognito session and 404'd after I revoked it. Typecheck and lint are clean. I captured a short screen recording of the upload → share → revoke flow and can publish it to a `gs-frontend` URL for the PR body if you'd like.

> **Suggested next steps**

> 1. Decide whether share links should be org-scoped by default or invite-only — right now it's invite-only, which is the safer default but a bit more friction.

> 2. Confirm the 7-day token expiry; some teams will want "never expires," which I'd gate behind a setting rather than make the default.

> 3. Let me know if you want the audit log and per-share permission levels — both are clean follow-ups.

> Want me to open the PR, or would you rather review the diff first?

When an edge case pops into my head, I'll just say to the model, like, "Can you double check that users can't view other users' files?"

<!-- visual at 01:29 skipped: live product UI (the question is sent and Claude's reply streams in); its full text is already reproduced in the chat blocks of this section -->

After Claude builds something substantial, I ask directly, "What assumptions and trade-offs did you make?" What security risks should I be aware of?

<!-- diagram from video at 01:37 (same chat: the user's question and Claude's reply; the next question is being typed) -->
*(on screen at 01:37: user message)*

> can you double check that users can't view other users' files?

*(on screen at 01:37: Claude's reply)*

> Good call — I dug into the access paths specifically looking for cross-user leaks. Here's what I found:

> **Solid:**

> - The list endpoint in documents/route.ts filters on `session.user_id` and `org_id` in the query itself, so the DB never returns rows the caller doesn't own.

> - The single-document read resolves the share token *before* loading the document, and falls back to a 404 (not 403) for anyone without ownership or a valid grant.

> **One gap I caught:** the `[id]/share` revoke handler checked the token but *not* that the caller owns the underlying document — so a user holding any valid share link could revoke *other* people's shares on that same doc. Not a read leak, but still a privilege issue. I've added an `owner_id === session.user_id` check at the top of that handler and a test for it.

> I also re-ran the three access tests plus the new one — all green. Want me to add a fuzz test that hammers random user/doc combinations?

That ensures that you're looped in on the important decisions.

When Claude writes most of a pull request, I make sure to say so in the Description, not as a disclaimer, as information.

<!-- diagram from video at 01:40 (Habits of Diligence; Transparency highlighted) -->
```mermaid
flowchart TD
  subgraph H["Habits of Diligence"]
    A["Verification<br/>Seek out edge cases & assumptions"]
    B["Transparency<br/>Tell people AI wrote it"]
    C["Understanding<br/>Consciously understand how the code works"]
  end
  classDef faded opacity:0.4
  class A,C faded
```

This is relevant because AI makes a different shape of mistake than humans do. Deprecated APIs used confidently, code that's locally clean but inconsistent with the codebase, invented behavior for cases you never specified.

<!-- diagram from video at 01:49 ("Deprecated APIs used confidently" lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph M["Common AI mistakes"]
    A["Deprecated APIs used confidently"]
    B["Code that's locally clean but inconsistent with the codebase"]
    C["Invented behavior for cases you never specified"]
  end
  classDef faded opacity:0.4
  class B,C faded
```

<!-- diagram from video at 01:52 (second item lit too, the third faded) -->
```mermaid
flowchart TD
  subgraph M["Common AI mistakes"]
    A["Deprecated APIs used confidently"]
    B["Code that's locally clean but inconsistent with the codebase"]
    C["Invented behavior for cases you never specified"]
  end
  classDef faded opacity:0.4
  class C faded
```

<!-- diagram from video at 01:56 (all three items lit) -->
```mermaid
flowchart TD
  subgraph M["Common AI mistakes"]
    A["Deprecated APIs used confidently"]
    B["Code that's locally clean but inconsistent with the codebase"]
    C["Invented behavior for cases you never specified"]
  end
```

A reviewer who knows that can better tailor their review.

It's easy to feel out of your depth when AI does the building.

<!-- diagram from video at 02:01 (Habits of Diligence; Understanding highlighted) -->
```mermaid
flowchart TD
  subgraph H["Habits of Diligence"]
    A["Verification<br/>Seek out edge cases & assumptions"]
    B["Transparency<br/>Tell people AI wrote it"]
    C["Understanding<br/>Consciously understand how the code works"]
  end
  classDef faded opacity:0.4
  class A,B faded
```

You can end up with working code you don't understand, which wasn't really possible before. But it's not that you can't understand it, it's just a separate step now, and AI can help with that too. Claude is more than happy to sit with you and patiently explain.

<!-- diagram from video at 02:13 (same chat: the second question and Claude's reply) -->
*(on screen at 02:13: user message)*

> what assumptions and tradeoffs did you make? what security risks should I be aware of?

*(on screen at 02:13: Claude's reply)*

> Good question — worth being explicit since some of these are load-bearing.

> **Assumptions I made:**

> - **Org-level isolation is the trust boundary.** I assumed a user should never see another org's documents, full stop, and that within an org, sharing is opt-in. If you actually want org-wide default visibility, the filtering is stricter than you need.

> - **Read-only shares are sufficient for v1.** I stubbed permission levels but didn't build them, so every grant is view-only.

> - **7-day expiry is a sane default.** Picked for safety, not because you specified it.

> **Tradeoffs:**

> - **404 instead of 403** for unauthorized reads — better security (doesn't confirm existence), slightly worse debuggability.

> - **Zustand over Context** for share state — faster, but one more store to reason about.

> - **Allow-list for MIME types** — safer than a deny-list, but legitimate file types will occasionally get rejected until you add them.

> **Risks to watch:**

> - Share tokens live in URLs, so they leak via browser history, referrer headers, and Slack link unfurls. Hashing-at-rest helps storage, not transit.

> - No rate limiting on token validation yet — brute-forcing is impractical at 32 bytes, but I'd still add a limiter.

> - The blob store URLs aren't signed; if one leaks, it's accessible. Worth gating behind the same token check.

> Want me to address any of these now?

<!-- diagram from video at 02:20 (same chat: a third question and Claude's reply streaming in) -->
*(on screen at 02:20: user message)*

> and how'd you come up with that code?

*(on screen at 02:20: Claude's reply)*

> Mostly by reading what was already there rather than inventing patterns. A few concrete things shaped it:

> - **The `/web-api/` prefix** came straight from the repo conventions — route handlers under `/api/` get intercepted by the load balancer and 404 in deployed environments, so I followed the documented pattern rather than discovering that the hard way.

> - **The access-control shape** (filter in the query, resolve token before loading, 404 over 403) I patterned off the existing projects endpoints, which already do owner/org scoping. I tried to match the surrounding code rather than introduce a second style.

> - **Zustand, CDS components, semantic tokens** — those are all defaults the codebase pushes you toward, so I leaned on existing primitives instead of building new ones.

> - **The revoke-handler gap** I only caught because you asked me to double-check cross-user access — re-reading each handler in isolation surfaced the missing ownership check.

> So: less "from scratch," more "extend the patterns already proven here." Anything you'd want me to reconsider?

It takes a bit of time, but that's what puts you back in the loop.

Here's the thing, the engineering best practices that existed before AI still apply after, maybe even more so, because now you're shipping faster, and you understand a smaller fraction of what you shipped.

<!-- diagram from video at 02:22 (text overlay beside the speaker) -->
```mermaid
flowchart TD
  L["Engineering best practices still apply with AI"]
```

Tests are still the easiest way to make sure you don't break something while moving this fast.

<!-- diagram from video at 02:32 ("Tests" lit, the other two faded) -->
```mermaid
flowchart TD
  subgraph E["Engineering best practices"]
    A["Tests"]
    B["Observability"]
    C["Feature flags"]
  end
  classDef faded opacity:0.4
  class B,C faded
```

A solid test suite pins down the behavior you care about, so you can keep iterating without fear.

Observability hasn't gone anywhere either.

<!-- diagram from video at 02:43 ("Tests" and "Observability" lit, "Feature flags" faded) -->
```mermaid
flowchart TD
  subgraph E["Engineering best practices"]
    A["Tests"]
    B["Observability"]
    C["Feature flags"]
  end
  classDef faded opacity:0.4
  class C faded
```

Some things only show up when real users have it: so you want logs, error tracking, dashboards. You find out from your own data, not from a user email. And feature flags remain useful for when something does slip through.

<!-- diagram from video at 02:51 (all three items lit) -->
```mermaid
flowchart TD
  subgraph E["Engineering best practices"]
    A["Tests"]
    B["Observability"]
    C["Feature flags"]
  end
```

Having these safety nets in place is what lets you move fast safely.

Verification, transparency, understanding.

<!-- diagram from video at 03:01 (Habits of Diligence; all three lit) -->
```mermaid
flowchart TD
  subgraph H["Habits of Diligence"]
    A["Verification<br/>Seek out edge cases & assumptions"]
    B["Transparency<br/>Tell people AI wrote it"]
    C["Understanding<br/>Consciously understand how the code works"]
  end
```

Tests on one end, observability on the other. None of this is new to engineering. AI is just a new tool under your belt to get there.

<!-- visual at 03:10 skipped: end card (Anthropic logo, then "Visit anthropic.com/learn") -->

**Summary:** Diligence in the builder model is full ownership: you’re responsible for the product from whether it should exist to whether it’s serving users after launch. This lesson covers what it means to ship, the technical realities AI won’t warn you about, why tests become your safety net the moment something is live, and how logs, error tracking, and feature flags catch what slips through.

### Key takeaways

- **You own the outcome, not the output.** “AI wrote it” explains nothing and excuses nothing.
- **Shipping has its own technical vocabulary** (migrations, versioning, rate limits, feature flags) that AI will not surface unless you ask.
- **Tests make post-launch iteration safe.** The test-first habit is why you can keep changing things confidently.
- **Prototype freely, ship selectively.** Cheap code creates value only when paired with honest evaluation.
- **Access is a design decision.** Check who your assumptions exclude before you call something shipped.

### Exercise

#### Ship the Clinic app

Shipping is where diligence becomes real — before you deploy, answer each of these honestly.

Once you’ve worked through these, deploy your app or host it as a prototype, share it with three real users, and make one iteration based on what you learn, with tests that verify the change.

- **Understanding** — Can you explain what your code does, not just what it should do?
- **Testing** — Do your acceptance tests still pass? Have you tested edge cases — closed clinic, missing data, zero wait time?
- **Access** — Who does your build not serve well?
- **Responsibility** — Could this output be misread or misused? Have you been transparent about AI’s role?
- **Feedback loop** — How will you know if it’s working after it ships?

### Lesson reflection

- How has your thinking about AI integration changed from the beginning of this course?
- What’s one thing you’ll do differently in your work with AI based on what you’ve learned?
