# Why multiplayer AI matters

> Source: https://academy.claude.com/courses/building-effective-human-agent-teams/why-multiplayer-ai-matters · 7 min

**By the end, you'll be able to:**

- Explain how work changes when your team moves from single-player AI to multiplayer AI
- Identify the specific team norms that help multiplayer agents support your team effectively

Meet the Lantern team, a group about to launch a health tracker app. To date, they've been using AI in single-player mode. See how that impacts their work, especially as the team grows.

### From super suit to shared room

### Video: Film: an eight-scene animated explainer that plays on its own, contrasting a user working privately with an AI assistant against a team sharing one room with Claude. It shows siloed, mismatched answers versus one shared answer everyone reads, refines, and reuses as team knowledge.

Most of us met AI as a chatbot assistant. We chatted one-on-one to create work products. It's a single-player experience.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: the film is 1 scrubber × 8 scenes = 8 states ("Scene 1 of 8" to "Scene 8 of 8"); all 8 captured, one block per scene. Play, Replay, Previous scene, Next scene, Narration and Playback speed only move between or replay these scenes; the Summary and Transcript tabs hold the text given with the video above.)*

#### Scene 1 of 8

Ravi · AI assistant

Ravi 9:02 — Draft my launch update?

AI assistant 9:02 — Here's a first draft.

Diagram evidence: film_01_scene1.png — Ravi at the left and the AI assistant at the right, joined by one straight line with no arrowhead; one line in all; under them the dashed chat box with the two messages, and a stack of document pages that has piled up to the left of the chat box, joined to nothing.

<!-- diagram from film scene 1 -->
```mermaid
flowchart LR
  R["Ravi"] --- A["AI assistant"]
  D["(stack of document pages)"]
```

Using single-player AI is like putting on an “AI super suit” at work. It helps you get more done on the individual tasks you're assigned.

*(interactive: all states captured from the page)*

#### Scene 2 of 8

Single-player AI

You · The AI

*(film_01_scene2.png: Ravi's avatar tops a figure that wears an orange cape; "You" points to the figure and "The AI" to the cape. Two grey figures without capes stand at either side, with the dimmed avatars of Mara and Jordan; the avatars carry no names)*

When everyone on your team is using single-player AI, information can get siloed. Four people ask for similar work and learnings are not shared across the agents.

*(interactive: all states captured from the page)*

#### Scene 3 of 8

Single-player AI

Ravi — Yesterday's meeting? — Summary — 3 action items

Mara — Yesterday's meeting? — Summary — 4 action items

Jordan — Yesterday's meeting? — Summary — Owner: Mara

Sam — Yesterday's meeting? — Summary — Owner: Jordan

Diagram evidence: film_01_scene3.png — under the title Single-player AI, four dashed cards side by side, Ravi, Mara, Jordan and Sam; in each card a speech bubble "Yesterday's meeting?", a person icon joined by one line to a Claude spark icon, and a Summary box whose last line is 3 action items, 4 action items, Owner: Mara or Owner: Jordan; four lines in all, none with an arrowhead, and no line or sign between the cards.

<!-- diagram from film scene 3 -->
```mermaid
flowchart LR
  subgraph R["Ravi"]
    RQ["Yesterday's meeting?"]
    RP["(person icon)"] --- RC["(Claude spark icon)"]
    RS["Summary<br/>3 action items"]
  end
  subgraph M["Mara"]
    MQ["Yesterday's meeting?"]
    MP["(person icon)"] --- MC["(Claude spark icon)"]
    MS["Summary<br/>4 action items"]
  end
  subgraph J["Jordan"]
    JQ["Yesterday's meeting?"]
    JP["(person icon)"] --- JC["(Claude spark icon)"]
    JS["Summary<br/>Owner: Mara"]
  end
  subgraph S["Sam"]
    SQ["Yesterday's meeting?"]
    SP["(person icon)"] --- SC["(Claude spark icon)"]
    SS["Summary<br/>Owner: Jordan"]
  end
  R ~~~ M ~~~ J ~~~ S
```

This is inefficient and everyone is operating off of slightly different information. This is parallel work, not team work.

*(interactive: all states captured from the page)*

#### Scene 4 of 8

Parallel work

Diagram evidence: film_01_scene4.png — four dashed cards side by side, Ravi, Mara, Jordan and Sam; in each card a speech bubble "Yesterday's meeting?", a person icon joined by one line to a Claude spark icon, and a Summary box whose last line is 3 action items, 4 action items, Owner: Mara or Owner: Jordan; a ≠ sign stands between each pair of neighbouring cards, three in all, with no line drawn between the cards.

<!-- diagram from film scene 4 -->
```mermaid
flowchart LR
  subgraph R["Ravi"]
    RQ["Yesterday's meeting?"]
    RP["(person icon)"] --- RC["(Claude spark icon)"]
    RS["Summary<br/>3 action items"]
  end
  subgraph M["Mara"]
    MQ["Yesterday's meeting?"]
    MP["(person icon)"] --- MC["(Claude spark icon)"]
    MS["Summary<br/>4 action items"]
  end
  subgraph J["Jordan"]
    JQ["Yesterday's meeting?"]
    JP["(person icon)"] --- JC["(Claude spark icon)"]
    JS["Summary<br/>Owner: Mara"]
  end
  subgraph S["Sam"]
    SQ["Yesterday's meeting?"]
    SP["(person icon)"] --- SC["(Claude spark icon)"]
    SS["Summary<br/>Owner: Jordan"]
  end
  R ~~~ E1["≠"] ~~~ M ~~~ E2["≠"] ~~~ J ~~~ E3["≠"] ~~~ S
```

Multiplayer AI is different. It's like being on the best team you've ever been on. Humans and agents operate in a shared space together.

*(interactive: all states captured from the page)*

#### Scene 5 of 8

Multiplayer AI

#launch-room — Ravi · Mara · Jordan · Sam · Claude · Claude · notes

Diagram evidence: film_01_scene5.png — under the title Multiplayer AI, the #launch-room box with Claude in the middle and one line each to Ravi, Mara, Jordan, Sam and Claude · notes, and one more line between Claude · notes and Sam; six lines in all, none with an arrowhead.

<!-- diagram from film scene 5 -->
```mermaid
flowchart TB
  T["Multiplayer AI"] ~~~ LR1
  subgraph LR1["#launch-room"]
    C["Claude"]
    C --- Ravi
    C --- Mara
    C --- Jordan
    C --- Sam
    C --- N["Claude · notes"]
    N --- Sam
  end
```

For example, Mara asks once and Claude answers once, then everyone benefits and gets to read the same response, refining it together.

*(interactive: all states captured from the page)*

#### Scene 6 of 8

Mara 9:02 — Yesterday's meeting?

Claude APP 9:03 — Summary of yesterday's meeting

Claude APP 9:03 — Summary v2, owners added — seen by 4 — 1 reply from Sam

Diagram evidence: film_01_scene6.png — inside the #launch-room box, Claude in the middle with one line each to Ravi, Mara, Jordan, Sam and Claude · notes, and one more line between Claude · notes and Sam; six lines in all, none with an arrowhead; the message card sits over the top of the room.

<!-- diagram from film scene 6 -->
```mermaid
flowchart TB
  subgraph LR1["#launch-room"]
    C["Claude"]
    C --- Ravi
    C --- Mara
    C --- Jordan
    C --- Sam
    C --- N["Claude · notes"]
    N --- Sam
  end
```

What the team writes in the room becomes institutional knowledge that the team and the company can build on.

*(interactive: all states captured from the page)*

#### Scene 7 of 8

the company — #launch-room — Lee · new

Ravi 9:20 — Launch plan, draft one

Jordan 9:45 — Decision log started

*(a stack of cards now sits beside Claude)*

Diagram evidence: film_01_scene7.png — a dashed box "the company" around the #launch-room box; the same six lines as in scene 6, plus one line from Claude to Lee · new, who stands inside the room; seven lines in all, none with an arrowhead.

<!-- diagram from film scene 7 -->
```mermaid
flowchart TB
  subgraph CO["the company"]
    subgraph LR1["#launch-room"]
      C["Claude"]
      C --- Ravi
      C --- Mara
      C --- Jordan
      C --- Sam
      C --- N["Claude · notes"]
      N --- Sam
      C --- L["Lee · new"]
    end
  end
```

Multiplayer AI accelerates alignment, and every piece of work an agent completes benefits the entire team's expertise.

*(interactive: all states captured from the page)*

#### Scene 8 of 8

Multiplayer AI keeps the team aligned.

Every agent's work draws on the team's expertise.

Diagram evidence: film_01_scene8.png — the closing card with the two sentences lies over scene 7, which is faded behind it; of the faded scene the labels the company, #launch-room, Mara, Claude · notes and Sam stay in view, and one line, between Claude · notes and Sam, with no arrowhead; the other lines of scene 7 are hidden by the card.

<!-- diagram from film scene 8 -->
```mermaid
flowchart TB
  T["Multiplayer AI keeps the team aligned.<br/>Every agent's work draws on the team's expertise."]
  subgraph CO["the company"]
    subgraph LR1["#launch-room"]
      Mara ~~~ N["Claude · notes"]
      N --- Sam
    end
  end
  T ~~~ CO
  classDef dim opacity:0.4
  class CO dim
```

**Summary:** Multiplayer AI is like being on the best team you've ever been on: humans and agents working in one shared space.

Single-player AI is like putting on a super suit at work: it makes you faster on your own tasks, but information can get siloed easily. When agents and humans on a team work in a shared space together, that dynamic changes.

When someone asks AI to summarize the decisions from the meeting or update the calendar, every human and agent in the shared space can see it.

Over time, this becomes knowledge the team can build on. It allows humans and agents to work proactively in service of a common goal.

### Try it: see the impact of moving from single-player AI to multiplayer AI

Drag the team size and switch how the team uses AI. Watch what gets duplicated.

Simulation: adjust team size, choose private AI use versus agents in a shared channel, and set a time span to see duplicate requests, summary versions, and searchable posts change, showing how shared AI use reduces duplicated work as teams grow.

#### See the impact of siloed work as the team grows

Reset

Team size

Team of 4

People who each need the weekly meeting summary, feedback themes and announcement draft.

How the team uses AI

Private assistants, or agents in the team's shared channel.

Everyone uses AI alone

Agents in the team's shared channel

Time

How long the team keeps working this way.

1 week

4 weeks

12 weeks

#launch-room

Claude

Ravi

Meeting summary

3 action items

Mara

Meeting summary

4 action items

Jordan

Meeting summary

Owner: Mara

Sam

Meeting summary

Owner: ?

Lee

Meeting summary

Ship Friday

Priya

Meeting summary

Ship Monday?

Ode

Meeting summary

2 action items

Jun

Meeting summary

Owner: Sam

Claude · notes

Meeting summary · Claude

36

Duplicate requests so far

4

Versions of the meeting summary

0

Posts a new hire can search

Four people each ask a private assistant for the same three things every week. Drag, switch, and watch what piles up.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10 by stepping the page through every state: Team size slider (8 values, Team of 1 to Team of 8) × How the team uses AI (2) × Time (3) = 48 states. The three counters and the board are captured for all 48: in the tables for the values that change, and by the rule in the last section for the values that stay the same. The line under the counters also depends on which control was touched last: 48 states × 3 controls = 144 cases, which use 7 sentence templates (the team size S, the time T and the count N filled in; the six-row table in the last section holds exactly these 7); all 7 captured in the last section. With the opening line above, shown only before any control is touched, the widget has 8 templates for this line. Reset returns to the initial state above.)*

#### Simulation — team size (Everyone uses AI alone, 4 weeks)

| Team size | Duplicate requests so far | Versions of the meeting summary | Posts a new hire can search |
|---|---|---|---|
| Team of 1 | 0 | 1 | 0 |
| Team of 2 | 12 | 2 | 0 |
| Team of 3 | 24 | 3 | 0 |
| Team of 4 | 36 | 4 | 0 |
| Team of 5 | 48 | 5 | 0 |
| Team of 6 | 60 | 6 | 0 |
| Team of 7 | 72 | 7 | 0 |
| Team of 8 | 84 | 8 | 0 |

Team of 1: A team of one repeats nothing either way. The cost only appears when a second person asks for the same summary.

Team of 2 to 8 (dragging the slider): Each extra person brings one more private assistant and one more version of yesterday's meeting: 2 people, 2 summaries that almost agree.

#### Simulation — time (Everyone uses AI alone)

| Team size | 1 week | 4 weeks | 12 weeks |
|---|---|---|---|
| Team of 1 | 0 | 0 | 0 |
| Team of 2 | 3 | 12 | 36 |
| Team of 3 | 6 | 24 | 72 |
| Team of 4 | 9 | 36 | 108 |
| Team of 5 | 12 | 48 | 144 |
| Team of 6 | 15 | 60 | 180 |
| Team of 7 | 18 | 72 | 216 |
| Team of 8 | 21 | 84 | 252 |

1 week, Team of 4: After 1 week the team has made 9 duplicate requests, and every answer stayed in a private window a new hire cannot search.

12 weeks, Team of 4: After 12 weeks the team has made 108 duplicate requests, and every answer stayed in a private window a new hire cannot search.

4 weeks, Team of 4: After 4 weeks the team has made 36 duplicate requests, and every answer stayed in a private window a new hire cannot search.

#### Simulation — switch to "Agents in the team's shared channel"

*(the board shows one "Meeting summary · Claude" card, "read by 4")*

Mara asked once in #launch-room, the team's agent answered once, and 4 people read and refined the same summary.

| Team size | Duplicate requests so far | Versions of the meeting summary | Posts a new hire can search: 1 week | 4 weeks | 12 weeks |
|---|---|---|---|---|---|
| Team of 1 (read by 1) | 0 | 1 | 4 | 16 | 48 |
| Team of 2 (read by 2) | 0 | 1 | 5 | 20 | 60 |
| Team of 3 (read by 3) | 0 | 1 | 6 | 24 | 72 |
| Team of 4 (read by 4) | 0 | 1 | 7 | 28 | 84 |
| Team of 5 (read by 5) | 0 | 1 | 8 | 32 | 96 |
| Team of 6 (read by 6) | 0 | 1 | 9 | 36 | 108 |
| Team of 7 (read by 7) | 0 | 1 | 10 | 40 | 120 |
| Team of 8 (read by 8) | 0 | 1 | 11 | 44 | 132 |

Dragging the slider (Team of 2 to 8): Each extra person is one more reader of the same summary in #launch-room, and there is still one version to act on.

1 week, Team of 4: After 1 week there are 7 posts in the room. A new hire reads how the launch has gone on day one.

12 weeks, Team of 4: After 12 weeks there are 84 posts in the room. A new hire reads how the launch has gone on day one.

#### Simulation — switch back to "Everyone uses AI alone"

With 4 private assistants, the meeting summary, the feedback themes and the announcement draft each got written 4 times this week.

#### Simulation — the counters and the line under them, every case

*(editor: checked on all 144 cases. Everyone uses AI alone: "Versions of the meeting summary" equals the team size and "Posts a new hire can search" stays 0 at 1 week, 4 weeks and 12 weeks. Agents in the team's shared channel: "Duplicate requests so far" stays 0 and "Versions of the meeting summary" stays 1 at every time; the board card reads "N posts" with the same N as the posts counter and "read by S". In the table, S is the team size, T is "1 week", "4 weeks" or "12 weeks", and N is the duplicate-requests counter (alone) or the posts counter (shared channel) from the tables above.)*

| Control touched last | Everyone uses AI alone | Agents in the team's shared channel |
|---|---|---|
| Team size, Team of 1 | A team of one repeats nothing either way. The cost only appears when a second person asks for the same summary. | A team of one repeats nothing either way. The cost only appears when a second person asks for the same summary. |
| Team size, Team of 2 to 8 | Each extra person brings one more private assistant and one more version of yesterday's meeting: S people, S summaries that almost agree. | Each extra person is one more reader of the same summary in #launch-room, and there is still one version to act on. |
| How the team uses AI, Team of 1 | A team of one repeats nothing either way. The cost only appears when a second person asks for the same summary. | A team of one repeats nothing either way. The cost only appears when a second person asks for the same summary. |
| How the team uses AI, Team of 2 to 8 | With S private assistants, the meeting summary, the feedback themes and the announcement draft each got written S times this week. | Mara asked once in #launch-room, the team's agent answered once, and S people read and refined the same summary. |
| Time, Team of 1 | A team of one repeats nothing either way. The cost only appears when a second person asks for the same summary. | After T there are N posts in the room. A new hire reads how the launch has gone on day one. |
| Time, Team of 2 to 8 | After T the team has made N duplicate requests, and every answer stayed in a private window a new hire cannot search. | After T there are N posts in the room. A new hire reads how the launch has gone on day one. |

### Key takeaways

- **Single-player AI speeds up an individual, but it can also silo information from the team.** Multiplayer AI ensures that humans and agents work side by side with shared context.
- **The faster a team grows,** the greater the impact siloed context can have on agent performance.
- **When agents and humans work together in a shared space,** agents are able to be more proactive and personalized.

### Exercises

#### Find your team's repeats

Why? You just watched repeat answers pile up on a made-up team. Now find yours.

1. **List three questions your team asks most weeks.**
2. **Open the prompt below** and paste the list in.
3. **Keep the answer** for the last lesson.

I lead a team of [number] people and today we each use AI on our own. Here are three questions that come up on our team most weeks: [paste your list].

For each one, ask me who else on the team probably asks it too, then describe what goes wrong when our answers differ. Finally, say what would change if one shared AI agent like you answered it once where everyone could see it. Keep it to a short table.

### Lesson reflection

- Where has single-player AI made you faster in a way the rest of your team never sees?
- If an agent could see your team's shared space today, what would you want it to notice first?
