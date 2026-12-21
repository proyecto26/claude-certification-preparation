# Iterate the prompt before you upgrade the model

> Source: https://academy.claude.com/courses/introduction-to-evals/iterate-the-prompt-before-you-upgrade-the-model · 10 min

### Video: Iterate the prompt before you upgrade the model

<!-- visual at 00:03 skipped: disclaimer card "Demo recorded August 2026 on Haiku 4.5, Sonnet 5 and Opus 5. Meridian Engineering Consultancy and everyone in it are fictional." -->

<!-- visual at 00:09 skipped: title card "Iterate the prompt before you upgrade the model" -->

So you hit a minor inconvenience in the model that you chose. Well, we might as well just throw it all into Opus.

<!-- diagram from video at 00:12 -->
*(on screen at 00:12: close-up of the eval code while the model string is retyped from `"claude-haiku-4-5"` to `"claude-opus-5"`; the first line and the two comment lines run off the right edge of the frame and are shown as far as they are visible)*

```python
def run_case(client, model, prompt_templa
    response = client.messages.create(
        model="claude-opus-5",
        max_tokens=MAX_TOKENS,
        # Identical settings across model
        # Sonnet 5 and Opus 5 think by de
```

Hold up. Before you choose that, try fixing your prompt and retesting.

<!-- visual at 00:18 skipped: preview of the terminal `diff` shown in full at 02:06 -->

It could save you a lot of time and money.

<!-- visual at 00:24 skipped: section card "Where the failures come from" -->

The running example, 50 monthly project reports from Meridian Engineering Consultancy, a fictional company for this demo, and the three fields we pull from each one, project ID, schedule status, and top risk. First is to actually read the failures. Eight of the 50 failed, and five of those are reports with no risk section at all.

<!-- diagram from video at 00:39 -->
*(on screen at 00:39: terminal `~/meridian-evals`, branch `video-3`; the command is typed during the ten seconds before, then the table titled "Failed cases (8)" and two summary lines appear; the cursor selects the five `missing_risk` rows)*

```text
❯ python eval.py --failures results/20260807_123954_extract.json
```

| Model | Case | Category | Failed fields | Expected top_risk | Got top_risk |
| --- | --- | --- | --- | --- | --- |
| Haiku 4.5 | r042 | missing_risk | top_risk | None | One vendor quote for standard fittings is still pending and could impact the design coordination timeline if delayed beyond the expected two-week turnaround. |
| Haiku 4.5 | r045 | missing_risk | top_risk | None | County permit renewal window opens next quarter and could impact project continuity if not completed timely. |
| Haiku 4.5 | r046 | missing_risk | top_risk | None | Vendor quote for standard fittings is pending and could impact the construction documents timeline if delayed beyond the normal two-week turnaround. |
| Haiku 4.5 | r047 | missing_risk | top_risk | None | County permit renewal window opens next quarter and could impact project timeline if issues arise during the renewal process. |
| Haiku 4.5 | r049 | missing_risk | top_risk | None | One vendor quote for standard fittings is still pending and could impact procurement timelines if delayed beyond the normal two-week turnaround. |
| Haiku 4.5 | r008 | typical | schedule_status | The geotechnical report flagged soft clay at the north abutment, which may require redesign of the pile caps. | The geotechnical report flagged soft clay at the north abutment, which may require redesign of the pile caps. |
| Haiku 4.5 | r022 | typical | schedule_status | Structural steel delivery is quoted at 14 weeks against a 10-week window in the baseline schedule. | Structural steel delivery is quoted at 14 weeks against a 10-week window in the baseline schedule. |
| Haiku 4.5 | r025 | typical | schedule_status | The client has not yet signed off on the revised load calculations, blocking the 60% design submittal. | The client has not yet signed off on the revised load calculations, blocking the 60% design submittal. |

```text
  Haiku 4.5: 5 failures in missing_risk
  Haiku 4.5: 3 failures in typical
```

My prompt never said what to do in that case, so the model filled in a plausible risk. And that, folks, is what we call a hallucination in the industry, and luckily, they have a documented fix list. Here's a ladder of hallucination fixes. Climate cheapest first.

<!-- diagram from video at 01:00 -->
*(on screen at 01:00: five numbered steps drawn as a staircase rising to the right, the bottom step labelled "cheapest" and the top step labelled "costliest")*

- "01" "Let it say “I don’t know”" (cheapest)
- "02" "Quote before answering"
- "03" "Cite back to the document"
- "04" "Verification pass"
- "05" "Restrict external knowledge" (costliest)

First is the permission to say, I don't know. Tell the model to emit null when the source just doesn't state the answer. If you're using structured outputs, make sure that option is available.

<!-- diagram from video at 01:09 -->
*(on screen at 01:09: card "01" "Let it say “I don’t know”"; a box of grey text lines with an arrow down to a red-outlined box)*

```mermaid
flowchart TD
    A["THE REPORT<br/>no risk level stated"] --> B["OUTPUT<br/>#quot;top_risk#quot;: null"]
```

Two is the direct quote grounding.

Make the model quote the supporting sentence before it even answers.

<!-- diagram from video at 01:18 -->
*(on screen at 01:18: card "02" "Quote before answering"; a box of grey text lines with one line highlighted in red, and an arrow down to a second box)*

```mermaid
flowchart TD
    A["SOURCE"] --> B["ANSWER<br/>“…12% of revenue in FY24…”"]
```

Three is citations. When the source is a document, make sure you get that back as a citation.

<!-- diagram from video at 01:24 -->
*(on screen at 01:24: card "03" "Cite back to the document"; three grey text lines that end in the markers [1], [2], [1], and under a rule the two sources)*

- "[1] annual-report.pdf · p.14"
- "[2] annual-report.pdf · p.31"

Four is a verification pass.

The evaluator optimizer pattern is a really good way of making sure this works.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: card "04" "Verification pass"; two pills and a check-marked result, with a line labelled "revise" that returns from the second pill to the first)*

```mermaid
flowchart LR
    D["draft"] --> V["verify"]
    V --> S["✓ ship"]
    V -->|"revise"| D
```

And five is to restrict external knowledge. Only use the report. Nothing from training.

<!-- diagram from video at 01:39 -->
*(on screen at 01:39: card "05" "Restrict external knowledge"; three grey pills whose lines stop at a vertical red bar with a cross, and one red-outlined box on the other side of the bar)*

- "training data" (blocked ✗)
- "web search" (blocked ✗)
- "prior knowledge" (blocked)
- "✓ the report"

If you have something like web search or something on, this might fuzzy the results.

<!-- visual at 01:48 skipped: section card "The fix" -->

So I'm going to add three lines on my prompt about risk report evaluation right here.

<!-- diagram from video at 01:51 -->
*(on screen at 01:51: editor `extract_v2.txt — meridian-evals` (`prompts > extract_v2.txt`, 19 lines), with lines 10–12 selected. It is the prompt printed in the lesson notes below under "Write the changes into the prompt", with two small differences: no paragraph is hard-wrapped, so each sentence group sits on one line, and line 1 reads as follows)*

```text
You are extracting structured data from a Meridian Engineering monthly project report.
```

If the report does not state the top risk, output top risk null. Do not infer, quote the sentence that establishes the top risk inside source tags before remitting JSON.

<!-- diagram from video at 02:06 -->
*(on screen at 02:06: terminal, the old and the new prompt compared; red boxes highlight the three added lines, then the first of them, then the removed line "Return only the JSON object, no other text."; the last `>` line runs off the right edge after "th")*

```text
❯ diff prompts/extract.txt prompts/extract_v2.txt
8c8
< - "top_risk": the top risk for the period, as a single sentence, or null
---
> - "top_risk": the top risk for the period, as a single sentence
10c10,12
< Return only the JSON object, no other text.
---
> If the report does not state the top risk, output top_risk: null.
> Do not infer. Quote the sentence that establishes the top risk
> inside <source>...</source> tags before emitting JSON.
11a14,15
> Return the <source> tags (or <source>none</source> when no risk is stated), th
>
```

These two instructions trap the failure. The model has to quote a real sentence from the report before it can name a risk, and it can't quote a sentence that doesn't exist. So on reports with no risk section, the only move left is the one we made legal. Null.

Before this fix, a missing section was a blank. The model filled with something plausible. But now the blank has a right answer.

<!-- visual at 02:24 skipped: section card "Re-run" -->

Now let's run the evaluation again, now that we updated our prompt.

And here we go.

<!-- diagram from video at 02:27 -->
*(on screen at 02:27: terminal, the eval run again with the new prompt; the 100% values in the "Overall" column are green; caption "Prices as of August 2026 · claude.com/pricing")*

```text
❯ python eval.py --prompt prompts/extract_v2.txt
ANTHROPIC_API_KEY is set and takes precedence over the SDK's profile / federation auto-discovery; unset ANTHROPIC_API_KEY to use the auto-discovered
 credential.
Running 50 cases x 3 models = 150 calls with prompt prompts/extract_v2.txt ...
  25/150 complete
  50/150 complete
  75/150 complete
  100/150 complete
  125/150 complete
  150/150 complete
                                 Meridian eval — extract_v2
┌───────────┬─────────┬───────────────┬──────────────┬─────────┬───────────┬─────────┬────────────────┐
│ Model     │ Typical │ Multi-project │ Missing-risk │ Overall │ Truncated │    Cost │ Cost / correct │
├───────────┼─────────┼───────────────┼──────────────┼─────────┼───────────┼─────────┼────────────────┤
│ Haiku 4.5 │    100% │          100% │         100% │    100% │         0 │ $0.0468 │        $0.0009 │
│ Opus 5    │    100% │          100% │         100% │    100% │         0 │ $0.3040 │        $0.0061 │
│ Sonnet 5  │    100% │          100% │         100% │    100% │         0 │ $0.1250 │        $0.0025 │
└───────────┴─────────┴───────────────┴──────────────┴─────────┴───────────┴─────────┴────────────────┘
Accuracy floor: 90% — decision rule: cheapest model that clears it.
```

With our accuracy floor being 90%, we see that Haiku gets it perfect. Awesome. And we can actually see as well that the cost per correct is a lot cheaper than Opus and Sonnet.

So as you can see here, if I just decided to throw Opus at it and call it a day, well, I would be paying several times more. Changing in the prompt was like free basically. And so I have it only at this price right here. Sometimes though, the model genuinely can't do the task and the upgrade is right.

<!-- visual at 03:03 skipped: recap transition, a quick montage of earlier visuals (the `diff` of 02:06, the "Failed cases (8)" table of 00:39, the ladder of 01:00 building up again, the results table of 02:27) -->

Read the failures before you actually fix anything because they cluster. Climb the hallucination ladder cheapest first. Rerun the same suite after each change and escalate to a bigger model only when prompt changes stop moving the number.

<!-- visual at 03:21 skipped: end card "claude.com/courses" -->

### Lesson notes

When a model scores below your accuracy floor, read its failures and fix the prompt before you pay for a bigger model. Then rerun the same cases. This lifts the cheapest of three Claude models Meridian tested from 84% to 100%.

*The demo in this video was recorded in August 2026. It ran on Claude Haiku 4.5, Claude Sonnet 5, and Claude Opus 5, and the scores and costs on this page come from that demo. Results will differ on newer models. The newest Haiku, Sonnet, and Opus models are Claude Haiku 5.5, Claude Sonnet 5.5, and Claude Opus 5.5. Each lesson's demo is a separate eval run, so its scores and costs won't match those in other lessons.*

**A low eval score says a model got too many cases wrong, but not whether the model or your prompt is to blame.**

Check the prompt first, because a bigger model raises the price of every request you send after the switch. Changing the prompt takes a few minutes, and you can test the change right away.

Meridian, a fictional engineering consultancy, has one prompt that pulls three fields out of each monthly project report: the project ID, the schedule status, and the top risk. Its eval is a test of 50 cases, each a report paired with its expected answer.

Claude Sonnet 5 and Claude Opus 5 got all 50 right. Claude Haiku 4.5 costs the least of the three, but it got only 84%, short of the accuracy floor, which is the 90% Meridian requires before it uses a model.

Before Meridian spends more on a bigger model, it works through five steps:

1. Read the failed cases and find what they share.
2. Choose fixes for the unsupported answers.
3. Write the changes into the prompt.
4. Rerun all 50 cases on all three models.
5. Check every column, then decide on an upgrade.

### Read the failed cases and find what they share

**Sort the failed cases by the kind of report each one is and by the field it got wrong.** A score counts the failures but can't explain them. [Reading what failed shows you what went wrong and why](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), and that's how you learn whether to blame the model or the prompt.

Meridian's 50 cases are 30 typical reports, 10 that cover several projects, and 10 missing-risk cases, where the report has no risk section. The table shows how Haiku 4.5 did with the old prompt, the one Meridian started with.

| Kind of report | Cases | Failed | Field that failed |
| --- | --- | --- | --- |
| Typical | 30 | 3 | `schedule_status` |
| Multi-project | 10 | 0 |  |
| Missing risk | 10 | 5 | `top_risk` |

*Haiku 4.5 with the old prompt failed 8 of the 50 cases.*

Five of the eight failures are missing-risk cases, all on `top_risk`. Each should have come back `null`, but the model wrote a sentence naming a risk every time. Case r045 is one of them.

|  | Case r045 |
| --- | --- |
| What the report says of the permit | "the team does not anticipate any issues with the renewal." |
| Expected answer | `null` |
| The answer that came back | "County permit renewal window opens next quarter and could impact project continuity if not completed timely." |

The permit gets only a routine note, and the report itself says there's no trouble expected, yet the model picked it as the top risk.

The old prompt's `top_risk` line ended in "or null", which allowed `null` but never told the model when it applies. When failures cluster on one kind of report and one field, they usually share a cause, and here the prompt left something out.

### Choose fixes for the unsupported answers

**Pick your fixes from five standard ways to make unsupported answers rarer.** An unsupported answer, one the document doesn't back up, is also called a hallucination. The first three ways below are [basic steps that make hallucinations rarer](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#basic-hallucination-minimization-strategies).

1. **Let it say "I don't know."** Tell the model what to return when the document doesn't hold the answer, which for Meridian is `null`.
2. **Quote before answering.** Have the model pull out the sentence that supports its answer first, and then answer from that sentence.
3. **Cite back to the document.** After the model answers, have it find a quote that supports each claim and take back any claim it can't support. A person can then check every claim that's left.
4. **Add a verification pass.** Send a second request whose job is to [check the answer the first request gave](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations#advanced-techniques).
5. **Restrict outside knowledge.** Tell the model to answer from the document alone and to leave out what it learned in training.

Meridian uses the first two, because the first fills exactly the gap that step 1 found. The second makes every answer match a sentence in the report. Both take only a line or two added to the prompt Meridian already has.

### Write the changes into the prompt

**State in the prompt when `null` is the right answer, and ask for the quote ahead of the answer.** The box below holds the new prompt, which is Meridian's prompt with both changes made. Find the line that does each job, and a note says what changed.

Exercise: shown a revised data-extraction prompt line by line, the learner picks which line handles each job, like signaling when to answer null or quoting evidence before answering, with hints on wrong picks. It teaches how targeted prompt edits fix specific causes of unsupported answers.

This is the whole new prompt. Select the line that does this job.

Job 1 of 4

You want the model to find its evidence before it answers.

```text
You are extracting structured data from a Meridian
monthly project report.

If the report covers multiple projects, extract from the primary
engagement (the first project presented).

Return a JSON object with exactly these fields:
- "project_id": the project identifier (e.g. "MER-1234")
- "schedule_status": one of "on_track", "at_risk", "delayed"
- "top_risk": the top risk for the period, as a single sentence

If the report does not state the top risk, output top_risk: null.
Do not infer. Quote the sentence that establishes the top risk
inside <source>...</source> tags before emitting JSON.

Return the <source> tags (or <source>none</source> when no risk is stated),
then the JSON object, and no other text.

Report:

{{report}}
```

Next job

Start over

*(interactive: all states captured from the page)*

#### Job 1 of 4 — any other line

Wrong line.

One instruction asks for a quote.

#### Job 1 of 4 — the right lines: `Do not infer. Quote the sentence that establishes the top risk` · `inside <source>...</source> tags before emitting JSON.`

Right line.

Don't infer, quote first

New. The quote comes before the JSON, inside the source tags, and it has to be the sentence that establishes the risk.

#### Job 2 of 4

You want the model to know when null is the right answer.

#### Job 2 of 4 — any other line

Wrong line.

The old prompt allowed null but never said when to use it.

#### Job 2 of 4 — the right line: `If the report does not state the top risk, output top_risk: null.`

Right line.

When to answer null

New. The old prompt allowed null but never said when to use it, and this line does.

#### Job 3 of 4

You want to check that the rule for reports that cover several projects is still in the prompt.

#### Job 3 of 4 — any other line

Wrong line.

It comes before the list of fields.

#### Job 3 of 4 — the right lines: `If the report covers multiple projects, extract from the primary` · `engagement (the first project presented).`

Right line.

What stayed the same

The job, the rule for reports that cover several projects, the other two fields, and the place where the report goes in are all as they were.

#### Job 4 of 4

You want the closing instruction to make room for the quote as well as the JSON.

#### Job 4 of 4 — any other line

Wrong line.

The old closing line was "Return only the JSON object, no other text."

#### Job 4 of 4 — the right lines: `Return the <source> tags (or <source>none</source> when no risk is stated),` · `then the JSON object, and no other text.`

Right line.

Make room for the quote

This closing line replaces an old one, "Return only the JSON object, no other text." If you kept the old line as well, the model would get two instructions that conflict. The new line also names what to send when no risk is stated, which is the word none inside the source tags.

Take case r045 again. The model now has to point to a sentence that shows a risk, and the report's own words show none: "the team does not anticipate any issues with the renewal." When a report holds no sentence like that, the new prompt says what to return: `<source>none</source>`, then the JSON object with `null` for `top_risk`.

Your code has one new job too. Since the quote now comes first in the response, the whole text is no longer valid JSON, and `json.loads` on it fails. Parse only what follows the closing `</source>` tag. A model may wrap that JSON in a code block, so keep only the text from the first `{` to the last `}`.

```python
tail = text.split("</source>")[-1]
answer = json.loads(tail[tail.index("{"):tail.rindex("}") + 1])
```

### Rerun all 50 cases on all three models

**Rerun the eval with the new prompt, keeping the same 50 cases and the same three models.**

|  | Typical | Multi-project | Missing risk | Overall |
| --- | --- | --- | --- | --- |
| Old prompt | 90% | 100% | 50% | 84% |
| New prompt | 100% | 100% | 100% | 100% |

*The share of cases Haiku 4.5 got right, with the old prompt and with the new prompt.*

None of the five unsupported answers came back, and Haiku 4.5 now scores above the accuracy floor.

In the next table, run cost is the price of one model's pass through all 50 cases, and cost per completed task divides that by the number of correct answers.

| Model | Typical | Multi-project | Missing risk | Overall | Run cost | Cost per completed task |
| --- | --- | --- | --- | --- | --- | --- |
| Haiku 4.5 | 100% | 100% | 100% | 100% | $0.0468 | **$0.0009** |
| Sonnet 5 | 100% | 100% | 100% | 100% | $0.1250 | $0.0025 |
| Opus 5 | 100% | 100% | 100% | 100% | $0.3040 | $0.0061 |

*All three models with the new prompt across 50 cases, against a 90% accuracy floor, at August 2026 standard prices. See [current prices](https://claude.com/pricing).*

Every model now clears the floor, so Meridian chooses on cost per completed task, and Haiku 4.5's is the lowest.

### Check every column, then decide on an upgrade

**Look at every column in both runs, not only the one you set out to fix.** A change that helps one kind of case can break another, so [check for that after every change](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

Count the unsupported answers and any correct answers that turned wrong. Meridian lost none of its correct answers.

The three typical cases that failed on `schedule_status` passed this time, though no change touched that field's line. A model can answer the same case differently from one run to the next, so [run every setup two or more times before you trust a score](https://github.com/anthropics/claude-cookbooks/blob/main/cost_optimization/cost_optimization.ipynb).

Keep changing the prompt and rerunning while the score moves. When it stops moving short of your accuracy floor, rerun the same cases at a higher [effort level](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence#tune-effort), which lets the model think more. Higher effort spends more tokens, so compare its cost with the next model up.

If the score still falls short, [the model lacks a capability, and that's when to upgrade](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model#option-1-start-efficiency-first). If you're starting your own eval today, begin with Claude Haiku 5.5, the current Haiku model. Its effort defaults to `medium`, so you have higher levels to try.

### The bottom line

1. Start by reading the failed cases, grouped by the kind of report each one is and the field it got wrong.
2. Fix what the prompt leaves out by saying what to return when the document holds no answer and by asking for the quote first.
3. Rerun the same cases two or more times, and check that unsupported answers drop while no correct answer turns wrong.
4. Upgrade to a bigger model only once prompt changes and a higher effort level stop moving the score.
