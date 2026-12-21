# What a strong human-agent team looks like

> Source: https://academy.claude.com/courses/building-effective-human-agent-teams/what-a-strong-team-looks-like · 8 min

**By the end, you'll be able to:**

- Apply the four principles of healthy human-agent teams: clear roles, a written north star, gradual release, and the right information access
- Explain how work changes when your team moves from single-player AI to multiplayer AI

The best human-agent teams use very intentional team practices and norms.

### A human-agent team in action

### Video: Film: a narrated animation follows a product team's launch through a shared chat channel and roster board, showing a written north star, assigned roles, visible progress, and an agent proactively flagging a metric dip for standup.

The Lantern team is ready to kick off the launch of their health tracker app. At kickoff, Ravi clearly declares the north star: Launch the health tracker app by next Monday with 80% of users in the first week completing the onboarding flow.

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10: the film is 1 scrubber × 7 scenes = 7 states ("Scene 1 of 7" to "Scene 7 of 7"); all 7 captured, one block per scene. Play, Replay, Previous scene, Next scene, Narration and Playback speed only move between or replay these scenes; the Summary and Transcript tabs hold the text given with the video above.)*

#### Scene 1 of 7

#launch-room

Ravi 9:02 — Our north star

80% of new users complete the product onboarding flow

Launch: next Monday

Claude · launch tracker — Ravi · Mara · Jordan · Sam

Roster

Diagram evidence: film_03_scene1.png — inside the #launch-room box, the north-star card with a star at the top, Ravi's message under it, and Claude with its badge "Claude · launch tracker" in the middle; four lines run from Claude down to Ravi, Mara, Jordan and Sam; four lines in all, none with an arrowhead, and none to the north-star card; the Roster panel beside the room is still empty.

<!-- diagram from film scene 1 -->
```mermaid
flowchart TB
  subgraph LR1["#launch-room"]
    NS["80% of new users complete the product onboarding flow<br/>Launch: next Monday"]
    C["Claude<br/>Claude · launch tracker"]
    C --- Ravi
    C --- Mara
    C --- Jordan
    C --- Sam
  end
```

Next, Ravi asks the agent to review their conversations over the last few weeks and propose the jobs required to hit the launch date.

*(interactive: all states captured from the page)*

#### Scene 2 of 7

Ravi 9:05 — Claude, review our last few weeks and propose the jobs for launch.

Claude APP 9:06 — Proposed launch jobs — Launch tracker · Feedback themes · Morning digest · Launch materials

Diagram evidence: film_03_scene2.png — inside the #launch-room box, the north-star card, Ravi's request and Claude's list of proposed launch jobs at the left, and Claude with its badge "Claude · launch tracker"; the same four lines as in scene 1 run from Claude down to Ravi, Mara, Jordan and Sam; four lines in all, none with an arrowhead; the Roster panel is still empty.

<!-- diagram from film scene 2 -->
```mermaid
flowchart TB
  subgraph LR1["#launch-room"]
    NS["80% of new users complete the product onboarding flow<br/>Launch: next Monday"]
    PJ["Proposed launch jobs<br/>Launch tracker<br/>Feedback themes<br/>Morning digest<br/>Launch materials"]
    C["Claude<br/>Claude · launch tracker"]
    C --- Ravi
    C --- Mara
    C --- Jordan
    C --- Sam
  end
```

People on the team then assign every job to humans and agents on the team.

*(interactive: all states captured from the page)*

#### Scene 3 of 7

Roster: Launch tracker · Feedback themes · Morning digest · Launch materials · Priorities and final calls · Customer replies

| Roster job | Owner avatars beside the job |
|---|---|
| Launch tracker | Claude |
| Feedback themes | Jordan · Claude |
| Morning digest | Claude |
| Launch materials | Mara · Claude |
| Priorities and final calls | Ravi |
| Customer replies | Sam |

*(film_03_scene3.png: the roster avatars carry no names, initials or labels; each face is the same drawing as a named teammate in #launch-room, and the orange spark is Claude's mark. Checked in the scene's DOM by avatar colour, Ravi #6A9BCC, Mara #C46686, Jordan #5E6E7E, Sam #788C5D, and against the film component's roster data)*

Diagram evidence: film_03_scene3.png — inside the #launch-room box, the same four lines as in scene 1 run from Claude down to Ravi, Mara, Jordan and Sam; four lines in all, none with an arrowhead; the Roster panel beside the room now lists the six jobs, with no line between the room and the roster.

<!-- diagram from film scene 3 -->
```mermaid
flowchart TB
  subgraph LR1["#launch-room"]
    NS["80% of new users complete the product onboarding flow<br/>Launch: next Monday"]
    C["Claude<br/>Claude · launch tracker"]
    C --- Ravi
    C --- Mara
    C --- Jordan
    C --- Sam
  end
  RO["Roster<br/>Launch tracker<br/>Feedback themes<br/>Morning digest<br/>Launch materials<br/>Priorities and final calls<br/>Customer replies"]
```

The agent ensures every job is tracked transparently for the team. Agents work fast. Humans focus on judgment calls and key decisions.

*(interactive: all states captured from the page)*

#### Scene 4 of 7

| Roster | Owner avatars | M | T | W | T | F |
|---|---|---|---|---|---|---|
| Launch tracker | Claude | (dotted line) | (dotted line) | (dotted line) | (dotted line) | (dotted line) |
| Feedback themes | Jordan · Claude | | (orange dot) ✓ | | (orange dot) ✓ | |
| Morning digest | Claude | (orange dot) | (orange dot) | (orange dot) | (orange dot) | (orange dot) |
| Launch materials | Mara · Claude | (orange dot) | ✓ | (orange dot) | | |
| Priorities and final calls | Ravi | | | | | go/no-go (dark dot) |
| Customer replies | Sam | (dark dot) | | (dark dot) | (dark dot) | |

Legend: (orange dot) Scheduled run · (dotted line) Continuous · ✓ A person reviews

*(film_03_scene4.png: the same owner avatars as in scene 3 stay beside each job. The dark dots have no legend entry; they sit only on the two jobs owned by a person alone)*

Diagram evidence: film_03_scene4.png — inside the #launch-room box, with the chat messages gone, the same four lines as in scene 1 run from Claude down to Ravi, Mara, Jordan and Sam; four lines in all, none with an arrowhead; the Roster panel beside the room shows the week grid, with no line between the room and the roster.

<!-- diagram from film scene 4 -->
```mermaid
flowchart TB
  subgraph LR1["#launch-room"]
    NS["80% of new users complete the product onboarding flow<br/>Launch: next Monday"]
    C["Claude<br/>Claude · launch tracker"]
    C --- Ravi
    C --- Mara
    C --- Jordan
    C --- Sam
  end
  RO["Roster<br/>M T W T F"]
```

The team gets into a rhythm. For example, when it comes to preparing launch materials, the agent drafts, Mara decides and refines, and the agent ships the final product.

*(interactive: all states captured from the page)*

#### Scene 5 of 7

Launch materials v1 — keep these, refine those — Launch materials v2 — shipped

handoff

*(film_03_scene5.png: the roster is dimmed while the Launch materials card passes between Claude and Mara, and the same loop icon as on the handoff marks the Launch materials row of the roster)*

Diagram evidence: film_03_scene5.png — inside the #launch-room box, the four lines from Claude down to Ravi, Mara, Jordan and Sam; the line to Mara is at full strength and carries a loop icon with the word handoff, while Ravi, Jordan and Sam and their three lines are dimmed; four lines in all, none with an arrowhead; the card "Launch materials v2" with a check mark and the word shipped sits at the upper left, joined to nothing.

<!-- diagram from film scene 5 -->
```mermaid
flowchart TB
  subgraph LR1["#launch-room"]
    NS["80% of new users complete the product onboarding flow<br/>Launch: next Monday"]
    LM["Launch materials v2<br/>shipped"]
    C["Claude<br/>Claude · launch tracker"]
    C --- Ravi
    C ---|"handoff"| Mara
    C --- Jordan
    C --- Sam
  end
  classDef dim opacity:0.4
  class Ravi,Jordan,Sam dim
  linkStyle 0,2,3 stroke-opacity:0.3
```

Because agents know the north star, they can also suggest proactive activities that support the goal. For example, when the onboarding completion rate dropped on the second day of the launch, the agent completed a data analysis showing the drop off points for the team to discuss in their standup.

*(interactive: all states captured from the page)*

#### Scene 6 of 7

completion dips, day 2

*(film_03_scene6.png: a small line chart with an alert mark where the line dips)*

Claude APP 8:40 — Drop-off analysis for standup — seen by 4

Diagram evidence: film_03_scene6.png — inside the #launch-room box, the four lines from Claude down to Ravi, Mara, Jordan and Sam, all at full strength again; the loop icon with the word handoff stays on the line to Mara; four lines in all, none with an arrowhead, and none to the small chart or to Claude's message.

<!-- diagram from film scene 6 -->
```mermaid
flowchart TB
  subgraph LR1["#launch-room"]
    NS["80% of new users complete the product onboarding flow<br/>Launch: next Monday"]
    C["Claude<br/>Claude · launch tracker"]
    C --- Ravi
    C ---|"handoff"| Mara
    C --- Jordan
    C --- Sam
  end
```

Having role clarity, a clear goal, and transparent progress tracking isn't new. But it's more important than ever when humans and agents are working side by side.

*(interactive: all states captured from the page)*

#### Scene 7 of 7

#launch-room — Ravi · Mara · Claude · Jordan · Sam — Claude · launch tracker

**Summary:** The Lantern team kicks off the launch of their health tracker app with a written north star, a roster that names people and agents, and work everyone can see. Because the agent knows the goal, it spots the day-two drop in onboarding completion and brings an analysis to standup.

The best human-agent teams have clear roles, a written north star, the right information access, and trust. While all of these things also support teams without agents, adding agents to the team makes them even more important. Because the rate of task completion on human-agent teams tends to be higher, the cost of misalignment and error is also higher. Setting the stage for success is critical.

### Try it: run your own launch

The north star is set. Decide who does each job and see how the week goes.

Simulation: assign four launch-week jobs to people, Claude drafting for a person to decide, or Claude alone, then run the week to see each day's outcome. Teaches how the right owner depends on the job, and how a shared goal lets Claude contribute proactively.

#### Run your own launch

Reset

The Lantern team has one week before their health tracker app launches, and the north star is already pinned in #launch-room. Pick who does each job, then run the week and read how each day went.

North star

80% of new users complete the product onboarding flow

Assign who does each job

For each job: people do it by hand, Claude drafts and a person decides, or Claude owns it outright.

People

Claude drafts, a person decides

Claude

Morning digest of app mentions

People

Beta feedback themes

People

Replies to beta users

People

Friday go/no-go call

People

Everything runs by hand to start. Pick who does each job, then run the week.

Run the week

How the week went in #launch-room

1. MondayNot run yet
2. TuesdayNot run yet
3. WednesdayNot run yet
4. ThursdayNot run yet
5. FridayNot run yet

- Landed well
- Cost the team time
- A person had to step in

*(interactive: all states captured from the page)*

*(editor: state inventory, checked live on 2026-12-10 by running the week for every assignment: 4 jobs × 3 owners each = 3 × 3 × 3 × 3 = 81 assignments, each with a "not run yet" and a "run" state. Before a run, the line under the jobs depends only on the owner picked last: 12 wordings plus the opening line, all 13 captured. After a run, Monday, Tuesday, Thursday and Friday each depend only on their own job (4 × 3 = 12 day cards) and Wednesday only on whether any job involves Claude (2 cards): all 14 day cards captured. The line under the week has 11 wordings over the 81 assignments, all 11 captured. Changing an owner after a run clears the days back to "Not run yet"; Replay plays the same week again and Reset returns to the opening state. While the week plays, the button reads "Running the week".)*

#### Run the week — all jobs by People

Read each day, then change one owner and run the week again.

Replay

Monday. Morning digest. Mara, by hand. Cost the team time: Mara pasted the mentions together by hand each morning, and the digest landed after lunch.

Tuesday. Feedback themes. Jordan, by hand. Cost the team time: Jordan sorted 200 comments by hand. The themes were ready Thursday, two days later than the team needed them.

Wednesday. Toward the north star. No agent job. Cost the team time: With no jobs, Claude sat idle. Tuesday's dip in beta completion went unnoticed until Mara saw it Thursday.

Thursday. Beta replies. Sam, by hand. Landed well: Sam wrote all five replies by hand and every user heard back by Thursday. It took an afternoon, and every reply sounded like Sam.

Friday. Go/no-go call. Ravi and the team. Landed well: The call was always the team's to make. They met at 2 with the week in front of them and called go together.

2 landed well and 3 cost the team time.

#### Morning digest of app mentions: Claude drafts, a person decides

Monday. Morning digest. Claude → Mara. Cost the team time: The digest was ready at 7 but waited on Mara's approval and went out after standup. After weeks of clean digests, the check had nothing left to catch.

Wednesday. Toward the north star. Claude noticed. Landed well: Beta completion dipped Tuesday. Because Claude knew the goal, a drop-off analysis was ready for standup and Jordan shipped a fix that day.

3 landed well and 2 cost the team time.

#### Morning digest of app mentions: Claude

Monday. Morning digest. Claude alone. Landed well: Claude posted the mentions at 7 each morning and flagged two bug reports for Sam before support opened.

4 landed well and 1 cost the team time.

#### Beta feedback themes: Claude drafts, a person decides

Tuesday. Feedback themes. Claude → Jordan. Landed well: Claude grouped 200 comments into themes overnight. Jordan ranked the confusing sign-up step first and had a fix started by noon.

Every day landed well. Change an owner to see what breaks, or reset and start over.

All 5 landed well. Claude ran the routine job and drafted where a person's judgment was needed, and people made the launch call.

#### Beta feedback themes: Claude

Tuesday. Feedback themes. Claude alone. Cost the team time: Claude grouped 200 comments by 8 and ranked the themes by how often each came up. The confusing sign-up step sat mid-list until Jordan reranked it on Thursday.

#### Replies to beta users: Claude drafts, a person decides

Thursday. Beta replies. Claude → Sam. Landed well: Claude drafted all five replies from the room's history. Sam fixed one date and sent them before lunch.

#### Replies to beta users: Claude

Thursday. Beta replies. Claude alone. A person had to step in: Claude answered all five users within the hour, and one reply promised a fix date nobody had agreed to. Sam had to write back to correct it.

3 landed well, 1 cost the team time, and 1 needed a person to step in.

#### Friday go/no-go call: Claude drafts, a person decides

Friday. Go/no-go call. Claude → Ravi. Cost the team time: At 9 Claude posted a draft recommendation to go. By the meeting half the team treated it as settled, and Ravi had to reopen the question.

2 landed well, 2 cost the team time, and 1 needed a person to step in.

#### Friday go/no-go call: Claude

Friday. Go/no-go call. Claude alone. A person had to step in: Claude announced go in #general at 9 on its own. Ravi pulled the post, and the team made the call themselves at 2.

2 landed well, 1 cost the team time, and 2 needed a person to step in.

#### Picking an owner — the line under the jobs (4 jobs × 3 owners = 12)

| Owner picked | Line shown until the week is run |
|---|---|
| Morning digest of app mentions: People | Mara assembles the digest by hand. Run the week and watch Monday. |
| Morning digest of app mentions: Claude drafts, a person decides | Claude drafts the digest and Mara approves it. Run the week and watch Monday. |
| Morning digest of app mentions: Claude | Claude posts the digest on its own. Run the week and watch Monday. |
| Beta feedback themes: People | Jordan sorts the beta feedback by hand. Run the week and watch Tuesday. |
| Beta feedback themes: Claude drafts, a person decides | Claude groups the feedback and Jordan decides what matters. Run the week and watch Tuesday. |
| Beta feedback themes: Claude | Claude handles the feedback themes alone. Run the week and watch Tuesday. |
| Replies to beta users: People | Sam writes every beta reply by hand. Run the week and watch Thursday. |
| Replies to beta users: Claude drafts, a person decides | Claude drafts the replies and Sam sends them. Run the week and watch Thursday. |
| Replies to beta users: Claude | Claude replies to beta users directly. Run the week and watch Thursday. |
| Friday go/no-go call: People | People make the launch call. Run the week and watch Friday. |
| Friday go/no-go call: Claude drafts, a person decides | Claude drafts the launch call for Ravi. Run the week and watch Friday. |
| Friday go/no-go call: Claude | Claude makes the launch call itself. Run the week and watch Friday. |

#### Every week — outcome of each day by owner

| Day | People | Claude drafts, a person decides | Claude |
|---|---|---|---|
| Monday (Morning digest of app mentions) | Cost the team time | Cost the team time | Landed well |
| Tuesday (Beta feedback themes) | Cost the team time | Landed well | Cost the team time |
| Thursday (Replies to beta users) | Landed well | Landed well | A person had to step in |
| Friday (Friday go/no-go call) | Landed well | Cost the team time | A person had to step in |
| Wednesday (Toward the north star) | Cost the team time when all four jobs are with People (No agent job) | Landed well when at least one job is with "Claude drafts, a person decides" or "Claude" (Claude noticed) | Landed well, same as the column to the left |

#### Every week — the line under the week (3 × 3 × 3 × 3 = 81 assignments, 11 wordings)

| Line under the week | Assignments that give it |
|---|---|
| All 5 landed well. Claude ran the routine job and drafted where a person's judgment was needed, and people made the launch call. | 2 |
| 4 landed well and 1 cost the team time. | 10 |
| 4 landed well and 1 needed a person to step in. | 3 |
| 3 landed well and 2 cost the team time. | 15 |
| 3 landed well and 2 needed a person to step in. | 1 |
| 3 landed well, 1 cost the team time, and 1 needed a person to step in. | 13 |
| 2 landed well and 3 cost the team time. | 9 |
| 2 landed well, 1 cost the team time, and 2 needed a person to step in. | 4 |
| 2 landed well, 2 cost the team time, and 1 needed a person to step in. | 16 |
| 1 landed well, 2 cost the team time, and 2 needed a person to step in. | 4 |
| 1 landed well, 3 cost the team time, and 1 needed a person to step in. | 4 |

*(editor: the line counts the five days by outcome; "All 5 landed well…" comes with "Every day landed well. Change an owner to see what breaks, or reset and start over." in place of "Read each day, then change one owner and run the week again." The two assignments that give it: Morning digest with Claude, Beta feedback themes with "Claude drafts, a person decides", Friday go/no-go call with People, and Replies to beta users with either People or "Claude drafts, a person decides".)*

### Key takeaways

- **Work in public and give agents broad context.** For an agent, if it isn't written down and accessible, it doesn't exist.
- **Every human and agent gets a defined role with the right tools for the job.** One roster, one set of artifacts, and one working space, with human judgment on the most important decisions.
- **Set a north star to make agents more proactive.** Humans always set it. An agent that knows the goal can bring the team useful work toward it.
- **Build trust over time.** Grant autonomy in proportion to demonstrated reliability, then expand it deliberately.

### Exercises

#### Draft your roster

Why? Your own team has the same kinds of jobs.

1. **Name a project starting soon** and the people on it.
2. **Open the prompt below** and fill in the brackets.
3. **Mark one job you would not hand to an agent yet.**

Here's my team and a project we're starting: [team members and what each is good at; the project and its deadline]. Propose a roster for a human-agent team that includes one shared AI agent like you. For each job, say who leads (a named person or the agent) and who drafts or prepares. Add how often it runs and how the work gets checked.

Keep every decision that needs judgment with a person and say which ones those are. Finish with the one-sentence north star you think this team is working toward, so I can correct it.

### Lesson reflection

- Which recurring job on your team has no clear owner today?
- Who on your team would say yes or no to an agent's unrequested proposal?
