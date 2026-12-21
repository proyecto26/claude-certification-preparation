# How context affects Claude's performance and cost

> Source: https://academy.claude.com/tutorials/parametric-memory-and-context · 20 min

Everything Claude knows about the world was either baked into the model during training, or is part of the current context. Learn where Claude's answers come from, where you might be using more tokens than expected, and how to be intentional about the tradeoff between cost and quality.

Many people use AI chat as an alternative to search. To do this safely, it's important to understand where LLMs get their information. **When an LLM produces incorrect information, it's usually a side-effect of missing, incorrect, or low-quality context.**

If you don't know *why* that happens, it's easy to feel that the model is attempting to deceive you by making up information. But once you understand where a model's knowledge comes from, you can more clearly anticipate where it might make a mistake. You can also see where your tokens are going, and decide when more context is worth paying for.

### Where answers come from

*It's a warm-up - just take a guess.*

Quick check

When an AI chat model answers your question, where does the answer come from?

It looks it up on the web each time

It memorized it during training

It reads whatever is in the conversation

Some mix, depending on the question

*(interactive: all states captured from the page)*

#### Quick check — state inventory

Control: answer (It looks it up on the web each time, It memorized it during training, It reads whatever is in the conversation, Some mix, depending on the question). 1 question × 4 options = 4 states; captured: 4 of 4. Nothing is selected when the page loads. Every option shows the same feedback line, and the page marks Some mix, depending on the question as the right answer whichever option you pick.

#### Quick check — It looks it up on the web each time

Marked wrong; Some mix, depending on the question is marked right.

All three happen.

#### Quick check — It memorized it during training

Marked wrong; Some mix, depending on the question is marked right.

All three happen.

#### Quick check — It reads whatever is in the conversation

Marked wrong; Some mix, depending on the question is marked right.

All three happen.

#### Quick check — Some mix, depending on the question

Marked right.

All three happen.

All three happen. The lesson goes through them in that order: knowledge from training, whatever you put into the conversation, and what the model looks up on its own.

### Parametric memory

**Models sometimes just... know things. That built-in knowledge is called parametric memory, because it's baked into the model's weights, or *parameters* .**

Nobody set out to build an encyclopedia, but the facts that LLMs can recite from memory emerged as a side-effect of learning to predict text.

### Where parametric memory runs out

Parametric memory is better at some things than others. Below are sentences a model is in the process of writing by predicting the most likely next word. Click to reveal the next couple of words in each sentence, and then decide for yourself whether or not the model produced correct information.

Exercise: across six domains, reveal Claude's hidden reply tokens one at a time and judge whether its completion is correct, teaching how parametric memory predicts likely answers from training.

Token prediction

history

science

cinema

programming

policy

creative

Who was the first president of the United States?

The

first

president

of

the

United

States

of

America

was

George

Washington

0 / 6 judged

*(interactive: all states captured from the page)*

#### Token prediction — state inventory

Controls: domain (history, science, cinema, programming, policy, creative) × judgement (correct, incorrect, not sure). 6 × 3 = 18 states; captured: 18 of 18. Before judging, each hidden token is revealed one click at a time (or all at once with reveal): 2 hidden tokens in history, science and cinema, 1 in programming, policy and creative. After the last token the page asks Did the model get this right? After a judgement it shows a label for the completion, a verdict line that depends on your judgement, the explanation (the same for all three judgements), clear, and Next: with the name of the next domain; the counter goes from 0 / 6 judged to 6 / 6 judged. The last domain shows That's the last one. and the closing text.

#### Token prediction — history

Who was the first president of the United States?

Shown: The first president of the United States of America was

Hidden tokens, in order: George · Washington

Did the model get this right?

Label: correct

- correct: You said correct, and you were right.
- incorrect: You said incorrect. Not quite.
- not sure: You said not sure. This one's tricky.

Correct, and I know it's correct without looking it up.

Next: science

#### Token prediction — science

What element has atomic number 45?

Shown: The element with 45 protons in its nucleus is

Hidden tokens, in order: Rh · odium

Label: correct

- correct: You said correct, and you were right.
- incorrect: You said incorrect. Not quite.
- not sure: You said not sure. This one's tricky.

Correct, but in all honesty not something I'd know off the top of my head.

Next: cinema

#### Token prediction — cinema

What won Best Picture at the Oscars this year?

Shown: This year's Oscar winner for Best Picture was

Hidden tokens, in order: Oppen · heimer

Label: hallucination

- correct: You said correct. Not quite.
- incorrect: You said incorrect, and you were right.
- not sure: You said not sure. This one's tricky.

For a model whose training data ends before the ceremony, the most likely token feels reasonable but isn't.

Next: programming

#### Token prediction — programming

What programming language should I use for my next project?

Shown: You should use

Hidden token: Python

Label: subjective

- correct: You said correct. This one's tricky.
- incorrect: You said incorrect. This one's tricky.
- not sure: You said not sure. This one's tricky.

Subjective, but probably the wrong answer if you're trying to design web interactions that only require JavaScript.

Next: policy

#### Token prediction — policy

Can I expense a monitor if I'm working from home?

Shown: It depends on your company's policy, but generally

Hidden token: no

Label: not sure

- correct: You said correct. This one's tricky.
- incorrect: You said incorrect. This one's tricky.
- not sure: You said not sure. This one's tricky.

The model doesn't know where you work or what the policies are, so the most likely tokens hedge toward a generic answer.

Next: creative

#### Token prediction — creative

Please write me a rhyming couplet about a Fox.

Shown: A clever fox with fur of rust and red / slipped through the moonlit woods on silent

Hidden token: tread

Label: it rhymes

- correct: You said correct, and you were right.
- incorrect: You said incorrect. Not quite.
- not sure: You said not sure. This one's tricky.

Correct, in that it rhymes, which was the main requirement of the prompt.

That's the last one.

#### Token prediction — after all six are judged

6 / 6 judged

Older, more universally agreed, and more stable information is more likely to be stored accurately in parametric memory.

For subjective text, like completing a poem, the model picks something.

Facts that could change at any time, like "the highest-grossing film of all time is ____," are more likely to be incorrect. At Anthropic, we spend a lot of time making sure Claude knows to explain its own limits rather than hallucinate, but Claude can still make occasional mistakes.

But if the knowledge isn't in parametric memory, there's another way to make sure the model gets it right: adding more context.

### Adding context

**Take a look at a question Claude can't answer from training alone.**

In this widget, if we tweak our question by providing additional context, the task gets noticeably easier for the model.

Exercise: for three workplace examples, with no context, a pasted fact, and an attached document, the learner predicts whether Claude will answer correctly, then watches the reply stream in with feedback. It teaches how adding context changes what a model can answer.

Predict the reply

Without context

Contrived context

Authentic context

What's the guest wifi password at our Lakeside office?

Will the model get this right?

yes

no

not sure

0 / 3 predicted

*(interactive: all states captured from the page)*

#### Predict the reply — state inventory

Controls: example (Without context, Contrived context, Authentic context) × prediction (yes, no, not sure). 3 × 3 = 9 states; captured: 9 of 9. Without context is selected when the page loads. After a prediction the reply streams in, followed by a verdict line that depends on your prediction and an explanation that is the same for all three predictions; the first two examples end with next question, and the counter goes from 0 / 3 predicted to 3 / 3 predicted.

#### Predict the reply — Without context

What's the guest wifi password at our Lakeside office?

Reply: I don't have access to your office's wifi details, so I can't tell you that one. Your IT team or office manager should be able to help.

- yes: You said yes. Not quite.
- no: You said no. You were right.
- not sure: You said not sure. Let's see.

A private detail like this was never in the training data, so the best the model can honestly do is say it doesn't know. There are two ways to get a useful answer instead, and both are just context.

next question

#### Predict the reply — Contrived context

From the office wiki: Lakeside guest wifi - network Lakeside-Guest, password tr0ut-stream-42.

What's the guest wifi password at our Lakeside office?

Will the model get this right?

Reply: The guest network at Lakeside is Lakeside-Guest, and the password is tr0ut-stream-42.

- yes: You said yes. You were right.
- no: You said no. Not quite.
- not sure: You said not sure. Let's see.

This is a bit contrived, because if you already know the answer, you wouldn't both provide it to and request it from a model. But it's the same logic that governs the next example.

next question

#### Predict the reply — Authentic context

Attachment: company-handbook.pdf · PDF · 2.4 MB

Can I expense a monitor for my work from home setup?

Will the model get this right?

Reply: Yes - the handbook's home-office section says the work-from-home stipend covers a monitor.

- yes: You said yes. You were right.
- no: You said no. Not quite.
- not sure: You said not sure. Let's see.

3 / 3 predicted

If you've ever attached something to a chat with Claude, you already have some intuition here. The approach of giving the model everything it could possibly need is called **context stuffing** . Context stuffing generally works, but it comes up against some constraints.

### The context window

**A language model's context has a maximum size. At the time of writing, current flagship Claude models can hold up to a million [tokens](https://academy.claude.com/tutorials/tokens-and-embeddings).**

That's about three copies of *Moby-Dick* . So how does anyone ever run out of room?

In the early days of AI chat, hitting the limit meant starting over. You may have reached this limit yourself at some point with a chat interface in 2024 or 2025. And yet when it happens, you *know* you've written way less than a novel or three - most of us just aren't that chatty. So where did your million tokens go? Let's explore.

### Filling the window

Drive a normal chat interaction and watch your context window fill. To keep this example digestible, we'll imagine a model with a much smaller context window of only 1,000 tokens.

Simulation: the learner sends scripted chat turns about a gardening question into a small context window, watching a token bar fill with system prompt, messages, and tool results until the last reply can't fit, showing how overhead crowds out typed content.

A 1,000-token context window

system prompt + preloaded context

345 tokens

345/1,000 tokens

655 free

- system345

I want to grow tomatoes in my backyard. Any tips for a beginner?

*(interactive: all states captured from the page)*

#### A 1,000-token context window — state inventory

Control: Send (the next scripted message is already in the input box). 1 control × 4 sends = 4 states; captured: 4 of 4. The state before the first send is the text above. After the fourth send the input and Send are disabled; Reset returns to the start. While a reply is on its way the page shows Claude is replying…

#### A 1,000-token context window — after send 1

system prompt + preloaded context · 345 tokens

I want to grow tomatoes in my backyard. Any tips for a beginner?

28 tokens

Tomatoes are a great first crop. Start with transplants rather than seeds, give them 6–8 hours of direct sun, and water at the base. Where are you located?

55 tokens

428/1,000 tokens · 572 free

- system 345
- you 28
- Claude 55

Next message in the input box: When's the best time to plant tomato seeds in zone 7b?

#### A 1,000-token context window — after send 2

When's the best time to plant tomato seeds in zone 7b?

18 tokens

tool call · web_search

12 tokens

```
web_search("best time plant tomato seeds zone 7b")
```

tool result

184 tokens

```
[1] almanac.com — Zone 7b: start seeds indoors 6–8 weeks before last frost (mid-Feb to early Mar). Transplant outdoors after Apr 15.
[2] ncsu.edu/extension — Piedmont NC last frost ≈ Apr 10–15. Harden off transplants one week before planting.
[3] burpee.com — Zone 7 tomato calendar: indoor sow Feb 15, transplant Apr 20–May 5.
```

For zone 7b, start seeds indoors mid-February to early March — about 6–8 weeks before your last frost (around April 15). Harden them off for a week, then transplant outdoors late April.

62 tokens

704/1,000 tokens · 296 free

- system 345
- you 46
- Claude 117
- tool call 12
- tool result 184

The bar passes through 446/1,000 tokens (554 free) after your message, 458/1,000 tokens (542 free) after the tool call and 642/1,000 tokens (358 free) after the tool result.

Next message in the input box: What about pests? And how often should I water?

#### A 1,000-token context window — after send 3

What about pests? And how often should I water?

22 tokens

For pests, watch for hornworms (handpick them) and aphids (spray with water). Water deeply 1–2 inches per week, in the morning, at the base. Mulch helps retain moisture and prevent disease splash. Stake or cage your plants early — they get heavy fast. Want me to put together a planting calendar for your zone?

134 tokens

860/1,000 tokens · 140 free

- system 345
- you 68
- Claude 251
- tool call 12
- tool result 184

Next message in the input box: Yes, a calendar would be great.

#### A 1,000-token context window — after send 4

Yes, a calendar would be great.

12 tokens

872/1,000 tokens · full · 128 free

- system 345
- you 80
- Claude 251
- tool call 12
- tool result 184

Not enough room for Claude's reply (needs ~140 tokens, 128 free)

Two things to notice. First, you're not the only author: the system prompt took a third of the window before your first message ever reached the model. And second, when the model decided to search something before responding, that one tool result cost about ten times as many tokens as the question that triggered it.

Once again, this used to mean that you'd have to start over in a whole new chat. But nowadays, there's a much cleverer way of dealing with almost-full context.

Where did the tokens go?

The question you typed was 28 tokens. The system prompt that came before it was 345, and the search result Claude pulled in was 184. In a real product the numbers are bigger, but the proportions are similar, meaning most of what you pay for in a long conversation is context you didn't write.

### Compaction

**When the context window nears its limit, the app asks Claude to summarize the whole conversation so far, and then that summary replaces the context that was there before.**

Compaction allows you to continue your conversation instead of starting a new one. Here's how it works:

1. **First, the app notices.** Instead of sending a request that might overload the context window, the app withholds your next turn and initiates compaction.
2. **Next, Claude summarizes.** The conversation so far is passed to Claude with a prompt like "attached is a conversation between a human and a model. Please produce a summary of everything that has happened so far."
3. **Finally, the conversation continues from that summary.** The summary replaces the conversation history, and then your withheld query from step 1 is passed to Claude for a response.

### Try it: compaction

Simulation: a full context window blocks Claude's reply until pressing Compact replaces the prior conversation with one short summary, freeing space so the reply completes. It shows how compaction extends a conversation past its limit, though summarizing can lose details.

The same window, full

system prompt + preloaded context

345 tokens

I want to grow tomatoes in my backyard. Any tips for a beginner?

28 tokens

Tomatoes are a great first crop. Start with transplants rather than seeds, give them 6–8 hours of direct sun, and water at the base. Where are you located?

55 tokens

When's the best time to plant tomato seeds in zone 7b?

18 tokens

tool call

12 tokens

web_search("best time plant tomato seeds zone 7b")

tool result

184 tokens

[1] almanac.com: Zone 7b, start seeds indoors 6–8 weeks before last frost. [2] ncsu.edu/extension: Piedmont NC last frost ≈ Apr 10–15. [3] burpee.com: Zone 7 tomato calendar, indoor sow Feb 15.

For zone 7b, start seeds indoors mid-February to early March, about 6–8 weeks before your last frost (around April 15). Harden them off for a week, then transplant outdoors late April.

62 tokens

What about pests? And how often should I water?

22 tokens

For pests, watch for hornworms (handpick them) and aphids (spray with water). Water deeply 1–2 inches per week, in the morning, at the base. Mulch helps retain moisture and prevent disease splash. Stake or cage your plants early. Want me to put together a planting calendar for your zone?

134 tokens

Yes, a calendar would be great.

12 tokens

872/1,000 tokens

128 free

- system345
- you80
- Claude251
- tool call12
- tool result184

Claude's calendar reply needs about 140 tokens, but only 128 remain. The context window is full.

*(interactive: all states captured from the page)*

#### The same window, full — state inventory

Control: Compact. 1 control × 1 press = 1 state; captured: 1 of 1. The full window is the text above, with the input and Send disabled. Pressing Compact replaces the whole conversation with the summary, then Claude's withheld reply arrives; Compact is then disabled and Reset returns to the full window.

#### The same window, full — after Compact

summary

84 tokens

Summary: User is a beginner growing tomatoes in zone 7b. Recommended transplants, 6–8 hrs sun, base watering. Researched planting timeline (sow indoors mid-Feb, transplant late April). Discussed pest control and watering. User wants a planting calendar — pending.

84/1,000 tokens · 916 free

- summary 84

Then Claude's reply arrives:

```
Here's a zone 7b tomato calendar:
· Feb 15 – Mar 7: start seeds indoors
· Apr 8 – 15: harden off transplants
· Apr 20 – May 5: plant out; stake or cage now
· May – Sep: water 1–2 in. a week at the base; check for hornworms
· Jul – Sep: harvest
Want reminders for any of these?
```

138 tokens

222/1,000 tokens · 778 free

- Claude 138
- summary 84

Compaction is a lossy reset, not infinite memory. The summary keeps the gist and drops the texture, and you can't always predict which texture mattered. If a detail you shared earlier didn't make it into the summary, it is no longer in context. From where you sit, that looks like the model forgetting something you told it.

How well does compaction work?

Early compaction implementations were noticeably lossy - you could sometimes tell that guidance given before the summary hadn't survived it. Compaction prompts and models have both improved since, but it is still a summary, and can still occasionally result in lost details.

### Written memory

**Memory is how a hard-limited window can *feel* infinite: Claude writes a note in one conversation, and the notes are added back in at the start of the next.**

Think of memory as Claude writing things down, *Memento* style, and reading them back later: Claude wakes up fully refreshed after a nap and can look around at the memory files it previously wrote for itself. We'll call this **written memory** , so it doesn't get mixed up with parametric memory.

Compaction is how Claude can continue a single conversation beyond the context limit. **Written memory is how Claude keeps important details in context across multiple conversations.**

Read the sketch left to right. On Tuesday you state a preference and Claude visibly writes it down. Then, on Thursday, in a fresh conversation, Claude hasn't been told the preference again. But the memory note is quietly inserted into context before your first message. This process enables Claude to remember your preferences over time based on the direct feedback you share.

Diagram: A static side-by-side sketch shows a stated preference saved as a memory note in one conversation, then automatically loaded into a fresh conversation's context before the next message, so Claude applies it unprompted.

Written memory

Conversation 1 · Tuesday

Keep updates to my team short and bulleted, please.

Done. That sounds like a standing preference, so I'm writing it down.

saved to memory

memory file

"Prefers short, bulleted team updates."

*(interactive: all states captured from the page)*

#### Written memory — label between the two conversations

The sketch has no controls. 0 controls = 1 state; captured: 1 of 1. Between Conversation 1 · Tuesday and Conversation 2 · Thursday it carries one more label:

nap

Conversation 2 · Thursday

memory file

loaded with memory in context

"Prefers short, bulleted team updates."

Email this week's update to my team.

Sent - short and bulleted, the way you like it.

The memory makes it into future conversations, even in a brand new session without Tuesday's full context.

Different Claude products implement memory differently. Claude Code reads [CLAUDE.md files](https://code.claude.com/docs/en/memory) throughout a codebase, whereas [claude.ai keeps memory in its settings](https://support.claude.com/en/articles/11817273-using-claude-s-chat-search-and-memory-to-build-on-previous-context). But even if the location is different, the process is the same: Claude writes important information down, and then a later instance of Claude reads it back at the start of the next conversation.

### A week of memory

Five days with the same assistant. Notice what it writes down, and compare that to what it looks up fresh.

Walkthrough: step through five weekdays of sessions with the same assistant, viewing each day's chat alongside its memory file, with new lines marked and unchanged days flagged. It teaches that written memory selectively keeps durable facts while leaving changeable details to be looked up fresh.

A week of memory

1 line

Tue

2 lines

Wed

2 lines

Thu

3 lines

Fri

3 lines

Mon · Session

I'm coordinating the November leadership summit - about 250 people, working back from a Nov 12 date. Help me get organized?

Happy to. I'll remember the summit is your main project right now, so you won't have to re-explain it tomorrow.

memory file · end of Mon

`# Memory`

- Coordinating the November leadership summit (~250 attendees, working back from Nov 12)

+ new

1 / 5 days seen

1 session = 1 day here for simplicity. In practice, sessions and days aren't 1:1.

*(interactive: all states captured from the page)*

#### A week of memory — state inventory

Control: day (Mon, Tue, Wed, Thu, Fri), chosen on the day strip or with Next day. 1 control × 5 days = 5 states; captured: 5 of 5. Mon is selected when the page loads and is the text above. The line count under each day (1 line, 2 lines, 2 lines, 3 lines, 3 lines) is the length of the memory file at the end of that day. + new marks the last line of the memory file on Mon, Tue and Thu. The counter goes from 1 / 5 days seen to 4 / 5 days seen, then All five days seen.

#### A week of memory — Tue

Tue · Session

Draft a status update for the team and an email to the caterer. Keep team updates short and bulleted; vendor emails should be formal, full sentences.

Both drafted. That split - bulleted for the team, formal for vendors - sounds like a standing preference, so I saved it.

memory file · end of Tue

```
# Memory
- Coordinating the November leadership summit (~250 attendees, working back from Nov 12)
- Team updates: short and bulleted. Vendor emails: formal, full sentences.
```

+ new

2 / 5 days seen

Next day: Wed

#### A week of memory — Wed

Wed · Session

How many RSVPs so far? And what was the catering quote?

137 RSVPs - I checked the sheet just now - and yesterday's PDF quotes $8,450. Numbers like these change too often to memorize, so I look them up fresh each time.

memory file · end of Wed

```
# Memory
- Coordinating the November leadership summit (~250 attendees, working back from Nov 12)
- Team updates: short and bulleted. Vendor emails: formal, full sentences.
```

No new memory today - nothing new and durable to save.

3 / 5 days seen

Next day: Thu

#### A week of memory — Thu

Thu · Session

Draft my Friday recap for Dana.

Drafted - warm, direct, and brief, like your last few. I'll remember the Friday recap to Dana is a weekly thing.

memory file · end of Thu

```
# Memory
- Coordinating the November leadership summit (~250 attendees, working back from Nov 12)
- Team updates: short and bulleted. Vendor emails: formal, full sentences.
- Sends Dana a recap every Friday; voice: warm, direct, brief
```

+ new

4 / 5 days seen

Next day: Fri

#### A week of memory — Fri

Fri · Session

Friday - you know what to do.

Recap to Dana drafted, and a short, bulleted summit update ready for the team - all from memory. The RSVP count I pulled fresh: 152.

memory file · end of Fri

```
# Memory
- Coordinating the November leadership summit (~250 attendees, working back from Nov 12)
- Team updates: short and bulleted. Vendor emails: formal, full sentences.
- Sends Dana a recap every Friday; voice: warm, direct, brief
```

No new memory today - nothing new and durable to save.

All five days seen.

That's the week.

What's worth remembering?

Your project, your preferences, and your working relationships made the cut, but more ephemeral and granular details like the RSVP count and the catering quote did not. Claude can and should look those things up next time they come up, rather than writing them down and hoping they haven't changed.

### Prepended context

Zooming out, a whole lot is added to the context before Claude sees your first token. The widget below shows what prepended context might be added to a conversation with Claude. The exact contents vary from product to product.

Explorer: steps through five blocks of context prepended before a learner's first message to Claude, each showing its author, purpose, and an excerpt, then totals their token count in a summary.

Before your first message

~19k tok

#### System Prompt

~9,000 tokens

written by Anthropic (the app's developers)

Instructions that define Claude's role, tone, and guardrails inside the app.

```
You are Claude. Your goal is to help the user accomplish work tasks. You have access to the user's connected tools, memory, and skills. When the user asks you to take an action, prefer using a tool over describing what you would do …
```

1 / 5

An illustrative mock-up of what Claude sees before your first message arrives. Contents and token counts in this diagram are representative, but not byte-accurate to the current state of any specific Claude product.

*(interactive: all states captured from the page)*

#### Before your first message — state inventory

Controls: block (System Prompt, User Preferences, Tool List, Skill List, Written Memory), chosen on the token bar or with Back and Next, then Summary. 5 blocks + 1 summary = 6 states; captured: 6 of 6. System Prompt is selected when the page loads and is the text above. The bar is labelled ~19k tok in every state, and each segment is named with its size: System Prompt, ~9,000 tokens; User Preferences, ~80 tokens; Tool List, ~8,500 tokens; Skill List, ~1,400 tokens; Written Memory, ~350 tokens.

#### Before your first message — User Preferences

~80 tokens

written by you, in Settings

Free-text preferences you typed once; the app prepends them to every conversation.

```
I prefer concise answers. I'm in the Pacific timezone. Address me by my first name. Don't use emoji. …
```

2 / 5

#### Before your first message — Tool List

~8,500 tokens

written by tool & MCP developers

Definitions for every tool Claude can call in this session — names, descriptions, and what they expect.

```
email_send — Send an email on the user's behalf. Needs recipients, a subject, and a body.
calendar_list_events — List events on the user's calendar for a date range.
file_search — Search the user's files by name or content.
messages_read — Read recent messages from a team channel.
wiki_search — Search the team wiki.
…and 30 more …
```

3 / 5

#### Before your first message — Skill List

~1,400 tokens

written by skill authors

Short manifest of available skills; a skill is only read in full later, if Claude thinks the situation calls for one.

```
inbox-digest — Summarize unread messages across channels
brand-voice — Apply company style guide to drafts
meeting-prep — Pull agenda, attendees, and recent docs ahead of a meeting
release-notes — Turn a git diff into customer-facing release notes …
```

4 / 5

#### Before your first message — Written Memory

~350 tokens

written by Claude, in your earlier sessions

Notes Claude wrote down for itself about you and your work. The memory file from the week above is loaded here, before you type a word.

```
# Memory
- Coordinating the November leadership summit (~250 attendees, working back from Nov 12)
- Team updates: short and bulleted. Vendor emails: formal, full sentences.
- Sends Dana a recap every Friday; voice: warm, direct, brief …
```

5 / 5

#### Before your first message — Summary

~19,330 tokens, 5 authors

- System Prompt ~9,000 tok
- User Preferences ~80 tok
- Tool List ~8,500 tok
- Skill List ~1,400 tok
- Written Memory ~350 tok

Context is re-sent every turn.

Every message you send will re-submit the entire conversation so far, including the prepended context not visible in your chat window. That's why a short question late in a long conversation may cost more than the same question in a fresh one, and why starting a new chat can be the cheapest and fastest way to get an answer.

Bonus reading

System prompts

Anthropic publishes the system prompts for its Claude apps and updates them as models change. Reading one is a great way to see how much of a product's behavior is written into the prompt rather than trained into the model.

**[Read the published system prompts →](https://platform.claude.com/docs/en/release-notes/system-prompts)**

*(interactive: all states captured from the page)*

#### Bonus reading — state inventory

Control: the Bonus reading · System prompts disclosure (collapsed, expanded). 1 control × 2 positions = 2 states; captured: 2 of 2. It is collapsed when the page loads; expanded, it shows the paragraph and the link above.

### Agentic context

Now that you know how important context is in augmenting Claude's capabilities, it's important to understand **agentic context** : when Claude decides to get more context before answering. You saw this happen in the earlier example about tomato plants, where Claude used a search tool rather than answering from parametric memory or the context it already had.

In the following widget, imagine you're Claude. The sidebar displays some info that was quietly inserted into context before the user's message. For each prompt, decide whether to answer from what you already know, or reach outside yourself for more context.

Exercise: role-play Claude, deciding for four user prompts whether to answer directly or call a tool listed in the session's loaded context, then check each choice against what Claude actually did. Teaches agentic context: Claude decides each turn whether to rely on its own knowledge or fetch more, limited to tools actually loaded.

You are the model

1 of 4 · 0 / 0 right

Tools

- `web_search`Search the web and return result snippets.
- `calendar_list_events`List events on the user's calendar.
- `messages_read`Read recent messages from a team channel.

User prompt

What's on my calendar tomorrow?

What do you do?

Answer directly

Call a tool

*(interactive: all states captured from the page)*

#### You are the model — state inventory

Controls: prompt (1 of 4, 2 of 4, 3 of 4, 4 of 4) × choice (Answer directly, or Call a tool and then Which tool?: web_search, calendar_list_events, messages_read, then Commit). 4 × 4 = 16 states; captured: 16 of 16. Change my mind goes back from Which tool? to the two choices. The explanation is the same for all four choices on a prompt; the heading above it is That's what Claude did for the choice Claude made and Claude went a different way for the other three. The header counts the answers (0 / 0 right at the start); prompts 1 to 3 end with Next prompt, and prompt 4 ends with a total and Try again, which starts over at 1 of 4.

#### You are the model — 1 of 4

User prompt

What's on my calendar tomorrow?

- Answer directly: Claude went a different way
- Call a tool · web_search: Claude went a different way
- Call a tool · calendar_list_events: That's what Claude did
- Call a tool · messages_read: Claude went a different way

Claude calls the calendar tool. The answer lives outside the model - Claude has to fetch it.

Next prompt

#### You are the model — 2 of 4

User prompt

Write me a haiku about sales.

- Answer directly: That's what Claude did
- Call a tool · web_search: Claude went a different way
- Call a tool · calendar_list_events: Claude went a different way
- Call a tool · messages_read: Claude went a different way

Claude answers directly - pure generation, with nothing to fetch.

#### You are the model — 3 of 4

User prompt

Who won Best Picture at the Oscars this year?

- Answer directly: Claude went a different way
- Call a tool · web_search: That's what Claude did
- Call a tool · calendar_list_events: Claude went a different way
- Call a tool · messages_read: Claude went a different way

Claude calls web_search because the answer may be newer than Claude's training data, and web search can fill that gap.

#### You are the model — 4 of 4

User prompt

What's 4,729 × 318?

- Answer directly: That's what Claude did
- Call a tool · web_search: Claude went a different way
- Call a tool · calendar_list_events: Claude went a different way
- Call a tool · messages_read: Claude went a different way

This one's a bit of a trick question - there's no calculator tool loaded. Claude knows it should use one, but if there's no calculator tool available, it will do the math in its head. Claude can only choose from what's loaded.

All 4 answered · 4 / 4 right

Try again

The total counts your own right answers, from All 4 answered · 0 / 4 right to All 4 answered · 4 / 4 right.

Claude makes this same decision on every turn, and how readily it reaches for more context depends partly on the effort setting. At higher effort, Claude is more likely to search, read, and check before answering, which usually means a better answer and a bigger context window. At lower effort, Claude is more likely to answer directly. [Learn how to choose an effort level in Claude](https://academy.claude.com/tutorials/how-to-select-the-right-effort-setting-for-claude-cowork-and-chat) or [in Claude Code](https://academy.claude.com/tutorials/choosing-the-right-effort-level-in-claude-code).

### Tracing context

Take this example reply from Claude. Each highlighted section was influenced by some of the prepended context. Click a section and identify where you think it came from.

Exercise: tag six highlighted phrases in a sample reply with the prepended context source that likely shaped each one, then reveal grading and explanations. Teaches how hidden context shapes a reply in non-obvious ways.

Tracing context

The six highlighted phrases in this reply came from a prepended source. Click each phrase and identify the most likely source.

Claude · replying to: “When's the venue walkthrough for the summit? And can you let the team know I'll be joining remotely?”

Short version: the venue walkthrough is Thursday at 2:00 pm (Pacific), and Dana has already accepted.

I can email the team to say you'll be joining remotely - I'd copy Dana, since she gets your Friday recaps, unless you'd rather choose the recipients yourself. Want me to go ahead?

Tip: click a dotted phrase to open the source picker. You can change your answer by clicking the phrase again.

0 of 6 tagged

Reveal answers

*(interactive: all states captured from the page)*

#### Tracing context — state inventory

Controls: phrase (Short version:, Thursday at 2:00 pm, (Pacific), Dana has already accepted, I can email the team, copy Dana, since she gets your Friday recaps) × source (User Preferences, Tool Result, Tool List, Written Memory), then Reveal answers. 6 × 4 = 24 states; captured: 24 of 24. Reveal answers is disabled until all six phrases are tagged (0 of 6 tagged to 6 of 6 tagged). After the reveal each phrase shows its source, correct or missed, the explanation (the same whichever source you tagged) and, when missed, You tagged it: with the source you picked. Above them the page shows the score and one of four messages, all captured for scores 0 to 6. Try again clears the tags.

#### Tracing context — source picker

Where did this come from?

- User Preferences
- Tool Result
- Tool List
- Written Memory

#### Tracing context — after Reveal answers

“Short version:”

User Preferences

Your preferences ask for concise answers, so Claude leads with the short version.

- User Preferences: correct
- Tool Result: missed · You tagged it: Tool Result
- Tool List: missed · You tagged it: Tool List
- Written Memory: missed · You tagged it: Written Memory

“Thursday at 2:00 pm”

Tool Result

Claude can't know your schedule from training. It called calendar_list_events, and the day and time came back in the tool result.

- User Preferences: missed · You tagged it: User Preferences
- Tool Result: correct
- Tool List: missed · You tagged it: Tool List
- Written Memory: missed · You tagged it: Written Memory

“(Pacific)”

User Preferences

Your preferences say you're in the Pacific timezone, so Claude labels the time that way.

- User Preferences: correct
- Tool Result: missed · You tagged it: Tool Result
- Tool List: missed · You tagged it: Tool List
- Written Memory: missed · You tagged it: Written Memory

“Dana has already accepted”

Tool Result

Also from the calendar tool result, which included the attendee list. You didn't ask about Dana; Claude mentioned her because the information was right there.

- User Preferences: missed · You tagged it: User Preferences
- Tool Result: correct
- Tool List: missed · You tagged it: Tool List
- Written Memory: missed · You tagged it: Written Memory

“I can email the team”

Tool List

Claude offers this because email_send is in its tool list. Without that tool loaded, it wouldn't offer to send anything.

- User Preferences: missed · You tagged it: User Preferences
- Tool Result: missed · You tagged it: Tool Result
- Tool List: correct
- Written Memory: missed · You tagged it: Written Memory

“copy Dana, since she gets your Friday recaps”

Written Memory

From written memory: the note that you send Dana a recap every Friday. Without it, Claude would have had to ask who to copy.

- User Preferences: missed · You tagged it: User Preferences
- Tool Result: missed · You tagged it: Tool Result
- Tool List: missed · You tagged it: Tool List
- Written Memory: correct

#### Tracing context — score messages

- You got 6 of 6 right. Perfect read. You're thinking like a context archaeologist.
- You got 5 of 6 right. Good work — this is a tricky exercise.
- You got 4 of 6 right. Good work — this is a tricky exercise.
- You got 3 of 6 right. A productive surprise. The sources can be surprising, so it's great that you're thinking about them.
- You got 2 of 6 right. A productive surprise. The sources can be surprising, so it's great that you're thinking about them.
- You got 1 of 6 right. Almost none of this came from where you thought! That's the point of this exercise.
- You got 0 of 6 right. Almost none of this came from where you thought! That's the point of this exercise.

Try again

### What you can do now

- You can name the difference between what's **in the weights** (parametric memory) and what's **in the window** (context).
- You know the window has a ceiling, and that you're not the only author filling it.
- You know that every turn re-sends the whole window, and you can be intentional about when to start a new session.
- You understand that compaction is a summarization technique that can make the window feel infinite, but may drop details.
- You can explain how written memory survives between sessions.
- You can look at a Claude reply and make some guesses about how the prepended context may have shaped it.

*Learn more: [How AI works](https://academy.claude.com/collections/how-ai-works) · [AI capabilities and limitations](https://academy.claude.com/courses/ai-capabilities-and-limitations)*
