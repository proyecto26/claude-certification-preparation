# Try It Out: Steerability

> Source: https://academy.claude.com/courses/ai-capabilities-and-limitations/try-it-out-y02xgkpa6wa7 · 5 min

*(Interactive exercise on the course page. The widget labels below are kept as rendered on the page.)*

Exercise: the learner steps through three workplace scenarios with vague editing instructions, revealing Claude's literal response, the missed underlying goal, and an improved version stating that goal explicitly, showing why unstated intent gets lost.

#### Letter vs. Spirit

Instructions are honored via pattern-matching, not understanding. There’s always room between your words and your intent.

Make it shorter

Make it more professional

Add more detail

Summary

Your colleague forwards you this email and asks you to "make it shorter."

From:

To:

Subject:

Hope your week is going well! I wanted to circle back on the Q2 roadmap discussion from last Tuesday. The team has been digging into the three proposed directions and we've landed on a recommendation, though there are some tradeoffs worth flagging. We think the platform consolidation path makes the most sense given the resourcing constraints, but it does mean pushing the mobile redesign to Q3. Would love to get your sign-off before we finalize with the broader team on Friday. Happy to hop on a call if that's easier.

See the literal result →

*(interactive: all states captured from the page)*

#### Make it shorter — See the literal result

Claude’s response:

From: Jordan Reyes
To: Marcus Chen
Subject: Following up on Q2 roadmap

I wanted to circle back on the Q2 roadmap discussion. The team recommends the platform consolidation path given resourcing, though it pushes mobile redesign to Q3. Would love your sign-off before we finalize Friday. Happy to hop on a call.

6 sentences → 4 sentences. Instruction honored.

#### Make it shorter — Reveal the real goal

THE REAL GOAL

Marcus is a skip-level exec who skims. The real goal was to surface the decision-ask in the first line.

Shorter helped — but the sign-off request is still buried in sentence three. A skimmer reads "circle back on roadmap," files it as FYI, and moves on.

#### Make it shorter — See the improved version

With the goal stated:

From: Jordan Reyes
To: Marcus Chen
Subject: Need sign-off: Q2 roadmap by Friday

Need your sign-off on the Q2 roadmap by Friday. We're recommending platform consolidation (pushes mobile to Q3) — details below or happy to hop on a call.

2 sentences. Ask first. Subject line does work too.

#### Make it shorter — The takeaway

Same instruction, different intent. The model can only see the words.

#### Make it more professional

Your colleague sends you this Slack message and asks you to "make it more professional."

alex · 2:47 PM

hey! so the migration is basicaly done 🎉

just waiting on the DNS to propagate which should be ~2 hrs. i'll ping when its live.

also lol someone on the old server left a cron job that emails "good morning" to everyone at 6am, i killed it, you're welcome

#### Make it more professional — See the literal result

Claude’s response:

alex · 2:47 PM

Hello,

The migration is essentially complete. We are currently waiting on DNS propagation, which should take approximately two hours. I will notify you once it is live.

Additionally, I identified and removed an outdated scheduled task on the legacy server that was sending automated morning emails.

Typo fixed. Joke removed. Contractions expanded. Instruction honored.

#### Make it more professional — Reveal the real goal

THE REAL GOAL

This is going to a client as an email update. "Professional" needed to mean audience and channel, not just tone.

The tone is polished — but there's no subject line, no greeting by name, no sign-off, and no context for what "the migration" refers to. It still reads like a Slack message in a suit.

#### Make it more professional — See the improved version

With the goal stated:

From: Alex Park
To: Sarah Okonkwo
Subject: Migration complete — DNS propagating now

Hi Sarah,

Quick update on the server migration for acme.com: the cutover is complete and we're in the final DNS propagation window (roughly 2 hours). I'll send confirmation once the new environment is fully live.

No action needed on your end. I also cleaned up a legacy scheduled task during the process.

Best,
Alex

Subject line. Greeting. Context. Sign-off. Now it's an email.

#### Make it more professional — The takeaway

The model interpreted "professional" as tone. You meant audience and channel.

#### Add more detail

Your colleague shares this status update and asks you to "add more detail."

PROJECT MERIDIAN — WEEKLY STATUS

Progress

on track for March 28 launch

Blockers

none currently

Risks

some

#### Add more detail — See the literal result

Claude’s response:

PROJECT MERIDIAN — WEEKLY STATUS

Progress

The team continues to make strong progress toward the March 28 launch date. This week we completed the authentication flow, finalized the onboarding copy, and began QA on the payments integration. Morale is high and velocity has been consistent with our sprint estimates.

Blockers

There are no active blockers at this time. The design dependency we flagged last week was resolved on Tuesday when the updated assets were delivered. The team has everything needed to continue executing.

Risks

There are some risks associated with the project that we are monitoring. The external vendor API has shown intermittent latency during load testing. Additionally, two team members have upcoming PTO that overlaps with the final QA week.

Every bullet expanded into a paragraph. Instruction honored.

#### Add more detail — Reveal the real goal

THE REAL GOAL

A stakeholder needs to decide whether to escalate the risks. They need specifics and a recommendation — not more words everywhere.

Progress and Blockers got padded with noise. Risks got some detail but no severity, no numbers, and no recommendation. The signal is diluted, not sharpened.

#### Add more detail — See the improved version

With the goal stated:

PROJECT MERIDIAN — WEEKLY STATUS

Progress

on track for March 28 launch

Blockers

none currently

Risks — needs decision

Vendor API latency spiking under load (p95 at 3s in testing). If it persists into next week, recommend escalating to their enterprise support or scoping a fallback — hard data by Wednesday. Separately: two engineers have overlapping PTO during final QA week. Manageable, but flagging now.

Two bullets stayed terse. Only risks expanded — with numbers and a recommendation.

#### Add more detail — The takeaway

You asked for quantity. You needed targeting.

#### Summary

Every instruction has a gap between letter and spirit. You close it by stating the goal.

"Make it shorter"

You meant: surface the ask for a skimmer.

"Make it more professional"

You meant: reframe for a different audience and channel.

"Add more detail"

You meant: expand only what drives a decision.
