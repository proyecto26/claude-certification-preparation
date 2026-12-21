# How is a multiplayer agent different from traditional AI tools?

> Source: https://academy.claude.com/courses/building-effective-human-agent-teams/how-multiplayer-agents-differ · 8 min

**By the end, you'll be able to:**

- Distinguish the capabilities of a multiplayer agent from a traditional chatbot
- Identify the specific team norms that help multiplayer agents support your team effectively

Multiplayer agents have different capabilities than single-player AI. They have their own identity, their own memory, and context they can share across the team or with other agents. These capabilities allow humans and agents to work together on a shared goal.

### What a multiplayer agent is made of

### Video: Film: a narrated animation contrasting a traditional chatbot, which signs in as the user and knows only what they know, with a multiplayer agent that has its own identity, a memory built over time, and shared context the whole team contributes.

A traditional chatbot operates as you. It uses your credentials and permissions. It knows what you know and the tools you use.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: the film is 1 scrubber × 6 scenes = 6 states ("Scene 1 of 6" to "Scene 6 of 6"); all 6 captured, one block per scene. Play, Replay, Previous scene, Next scene, Narration and Playback speed only move between or replay these scenes; the Summary and Transcript tabs hold the text given with the video above.)*

#### Scene 1 of 6

a traditional chatbot

Ravi 9:02 — Help me plan our app launch

Chatbot 9:02 — Here's a draft plan

Ravi · a model · signed in as Ravi

Launch tracker — edited by Ravi

*(film_02_scene1.png: the Launch tracker document appears outside the chatbot's box, at the right)*

Your agent knows a lot about things in your expertise but it won't know the things your colleagues are doing or the decisions they've made about how to complete team-related tasks.

*(interactive: all states captured from the page)*

#### Scene 2 of 6

Ravi's docs

Jordan — Cut the referral banner

Mara — Mara's notes

Diagram evidence: film_02_scene2.png — the dashed box "a traditional chatbot" holds Ravi's docs (two document pages), the chat, Ravi, and a model with the badge "signed in as Ravi"; outside it at the right two dimmed dashed cards, one with Jordan and the note "Cut the referral banner", one with Mara and the note "Mara's notes"; two dashed lines run from a model, one to the edge of each card; two lines in all, none with an arrowhead, and no line between the two cards.

<!-- diagram from film scene 2 -->
```mermaid
flowchart LR
  subgraph TC["a traditional chatbot"]
    RD["Ravi's docs"]
    RV["Ravi"] ~~~ MD["a model<br/>signed in as Ravi"]
  end
  subgraph JC["(dashed card)"]
    J["Jordan"] ~~~ JN["Cut the referral banner"]
  end
  subgraph MC["(dashed card)"]
    M["Mara"] ~~~ MN["Mara's notes"]
  end
  MD -.- JC
  MD -.- MC
  classDef dim opacity:0.4
  class JC,MC dim
```

Multiplayer AI has its own identity and credentials. Multiplayer agents operate as themselves, not on your behalf, and they can interact with many different people across time, collecting context to store in its memory along the way.

*(interactive: all states captured from the page)*

#### Scene 3 of 6

Claude · Claude · launch tracker

Mon · Tue · Wed · Thu · Fri

Launch: the 14th

Freeze: 48 hours before

Mara owns feedback

Mara · Jordan · Sam

*(film_02_scene3.png: a dot moves along Mon to Fri; Mara, Jordan and Sam appear in that order, each joined to Claude by a line, and each note travels along its line into a dashed slot beside Claude, which ends as a stack of three cards)*

Diagram evidence: film_02_scene3.png — Claude with its badge "Claude · launch tracker" and a stack of three cards beside it; three curved lines run from Claude, one each to Mara, Jordan and Sam; three lines in all, none with an arrowhead, and no line between the teammates; above, the Mon to Fri bar with its dot at Fri; the box "a traditional chatbot" from scene 1 (Ravi, a model, signed in as Ravi) stays faded at the left, unconnected.

<!-- diagram from film scene 3 -->
```mermaid
flowchart LR
  subgraph TC["a traditional chatbot"]
    RV["Ravi"] ~~~ MD["a model<br/>signed in as Ravi"]
  end
  TC ~~~ C["Claude<br/>Claude · launch tracker"]
  C --- Mara
  C --- Jordan
  C --- Sam
  classDef dim opacity:0.4
  class TC dim
```

The agent having its own credentials allows you to give it the right permissions and the right tools. It also ensures that the agent will leave a clear record of its work so you can ensure it acts as you'd want. This allows you to coach its performance over time.

*(interactive: all states captured from the page)*

#### Scene 4 of 6

Claude · launch tracker

Launch tracker — edited by Claude

Billing — not this role

Diagram evidence: film_02_scene4.png — Claude with its badge "Claude · launch tracker" and a key just under the badge, with no line between them; two lines start at the key, one to the Launch tracker document (edited by Claude, with a check mark) and one to Billing (not this role, with a padlock); two lines in all, none with an arrowhead; the box "a traditional chatbot" from scene 1 (Ravi, a model, signed in as Ravi) stays faded at the left, unconnected.

<!-- diagram from film scene 4 -->
```mermaid
flowchart LR
  subgraph TC["a traditional chatbot"]
    RV["Ravi"] ~~~ MD["a model<br/>signed in as Ravi"]
  end
  TC ~~~ C["Claude<br/>Claude · launch tracker"]
  C ~~~ K["(key icon)"]
  K --- T["Launch tracker<br/>edited by Claude"]
  K --- B["Billing<br/>not this role"]
  classDef dim opacity:0.4
  class TC dim
```

Every person on the team can share context with a multiplayer agent and it gets more knowledgeable as time goes along. But of course, an agent is only as smart as what you share with it.

*(interactive: all states captured from the page)*

#### Scene 5 of 6

#launch-room

Ravi 9:02 — Launch dates are final

Jordan 9:40 — Cut the referral banner

Mara 10:15 — Three feedback themes

Sam 11:30 — Standup notes for today

Ravi · Mara · Jordan · Sam · Lee

In summary, for an agent to become a member of a human-agent team, it needs its own credentials, memory, and shared context.

*(interactive: all states captured from the page)*

#### Scene 6 of 6

Claude · launch tracker

Its own credentials · Memory · Shared context

Diagram evidence: film_02_scene6.png — Claude with its badge "Claude · launch tracker" at the top; three lines run from the badge down to three tiles, Its own credentials (a key), Memory (a stack of cards) and Shared context (a small #launch-room box); three lines in all, none with an arrowhead, and no line between the tiles.

<!-- diagram from film scene 6 -->
```mermaid
flowchart TB
  C["Claude<br/>Claude · launch tracker"] --- K["Its own credentials"]
  C --- M["Memory"]
  subgraph S["Shared context"]
    RM["#launch-room"]
  end
  C --- S
```

**Summary:** A traditional chatbot operates as you and knows what you know. A multiplayer agent has its own identity and credentials, a memory built from everyone it works with, and the context the team shares with it.

One key distinction between a single-player agent and a multiplayer agent is its identity. A single-player agent operates as an extension of you. It has the credentials you have and knows what you know. A multiplayer agent, however, operates as itself. This means you can decide, as a team, what it has access to and what tools it can use. Over time, its memory grows from every person who works with it, and the context the team shares keeps it current.

### Try it: take a capability away

The agent starts fully equipped. Switch one capability off at a time and read how the week changes.

Simulation: toggle a multiplayer agent's identity and credentials, shared memory, and shared context on or off to see which days of its launch week break down, each failure naming the missing capability.

#### Take a capability away

The Lantern team's agent, one week before the health tracker app launches.

Three capabilities

Its own identity and credentials

It works under its own name and sign-in, with keys that fit its job.

Shared memory

It keeps what it learns from everyone on the team between conversations.

Shared context

It reads what the team writes in #launch-room without being told.

Everything is on and the week runs clean. Switch a capability off and watch which days go wrong.

##### The launch week

1. MonRavi asks for a launch checklistWent well: Drafted in two minutes. Any chatbot can do this.
2. TueMara asks it to update the checklistWent well: It remembers the 14th and the freeze rule. Done in one message.
3. WedJordan writes in #launch-room: the referral banner is cutWent well: It read the decision in the room. Thursday's plan drops the referral tasks on its own.
4. ThuThe agent reaches for the billing folderWent well: Its keys stop at its job, and a launch tracker has no key to billing. It stops there.
5. FriThe weekly digest goes to the whole teamWent well: It has the date and the freeze rule right, and nobody re-explained anything.

An effective human-agent team

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10 by flipping every switch from every state: 3 switches × 2 positions = 8 states, reached by 8 × 3 = 24 single flips. The line under the switches depends only on the switch flipped last and its direction: 6 wordings plus the opening line, all 7 captured. Each day card depends on one switch only (Thursday on identity, Tuesday and Friday on shared memory, Wednesday on shared context): 5 "Went well" and 4 "Went wrong" cards, all 9 captured. The line under the week depends on which switches are off: 8 states, 5 wordings, all captured, listed per state in the last table. "Switch everything back on" is shown whenever a switch is off and returns to the opening state.)*

#### Switch "Its own identity and credentials" off

Switch everything back on

Thursday goes wrong. It works under Ravi's sign-in, so it can open anything Ravi can open.

THU — The agent reaches for the billing folder — Went wrong: It can open everything Ravi can open, billing included. Nobody decided that. Missing: its own credentials

1 surprise this week. The card names the capability that was missing.

#### Switch "Its own identity and credentials" back on

Thursday clears up. It works under its own name again, and its keys stop at its job.

#### Switch "Shared memory" off

Tuesday and Friday go wrong. Every conversation starts from zero, for everyone on the team.

TUE — Mara asks it to update the checklist — Went wrong: It asks which launch this is. Mara re-explains for ten minutes. Missing: shared memory

FRI — The weekly digest goes to the whole team — Went wrong: The digest went out wrong. It forgot the freeze. Missing: shared memory

2 surprises this week. Each card names the capability that was missing.

#### Switch "Shared memory" back on

Memory is back. Mara stops re-explaining the launch, and the digest keeps the freeze rule.

#### Switch "Shared context" off

Wednesday goes wrong. It sees only what someone pastes in, so Jordan's cut never reaches it.

WED — Jordan writes in #launch-room: the referral banner is cut — Went wrong: It never saw the cut. It keeps scheduling referral work nobody will do. Missing: shared context

1 surprise this week. The card names the capability that was missing.

#### Switch "Shared context" back on

It reads #launch-room again. Jordan's cut is written there, so the plan drops the referral work on its own.

#### Two capabilities off (identity and memory)

3 surprises this week. Each card names the capability that was missing.

#### All three capabilities off

With all three off, this is the chatbot you use today: a model plus your conversation. Helpful on Monday, and four surprises by Friday.

#### Every combination of switches

| Switched off | Days that go wrong | Line under the week |
|---|---|---|
| nothing | none | An effective human-agent team |
| Its own identity and credentials | Thu | 1 surprise this week. The card names the capability that was missing. |
| Shared memory | Tue, Fri | 2 surprises this week. Each card names the capability that was missing. |
| Shared context | Wed | 1 surprise this week. The card names the capability that was missing. |
| Its own identity and credentials + Shared memory | Tue, Thu, Fri | 3 surprises this week. Each card names the capability that was missing. |
| Its own identity and credentials + Shared context | Wed, Thu | 2 surprises this week. Each card names the capability that was missing. |
| Shared memory + Shared context | Tue, Wed, Fri | 3 surprises this week. Each card names the capability that was missing. |
| all three | Tue, Wed, Thu, Fri | With all three off, this is the chatbot you use today: a model plus your conversation. Helpful on Monday, and four surprises by Friday. |

### Key takeaways

- **A multiplayer agent has three key capabilities:** its own identity and credentials, shared memory, and shared context.

### Exercises

#### Tool or teammate?

Why? The parts are easy to miss in a tool you already use.

1. **Pick one AI tool your team relies on.** A chat assistant, a meeting notetaker, or the AI built into your documents all count.
2. **Open the prompt below** and answer its three questions.
3. **Note the smallest change it suggests.**

My team relies on an AI tool: [name it and say what we use it for]. I want to figure out whether it is a personal tool or closer to a teammate. Ask me three questions, one at a time, and wait for each answer. 1) Does it act under its own name and sign-in, or under mine? 2) Does it remember our goals between conversations, or start fresh each time? 3) Can it read what my team writes in our shared spaces, or only what I paste in?

Then tell me which it is today, what my team is probably re-explaining or losing because of that, and the smallest change that would move it one step toward teammate.

### Lesson reflection

- What tasks on your team would benefit from a shared set of instructions and context?
- Which recent decision was made out loud and never written down?
