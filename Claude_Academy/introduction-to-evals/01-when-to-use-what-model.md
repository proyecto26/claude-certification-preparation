# When to use what model

> Source: https://academy.claude.com/courses/introduction-to-evals/when-to-use-what-model · 10 min

### Video: When to use what model

<!-- visual at 00:03 skipped: disclaimer card "Demo recorded August 2026 on Haiku 4.5, Sonnet 5 and Opus 5. Meridian Engineering Consultancy and everyone in it are fictional." -->

<!-- visual at 00:09 skipped: title card "When to use what model" -->

When you pick a Claude model for a task, how do you know it's the right one? Most of us go on instinct or on what a colleague said.

<!-- visual at 00:12 skipped: decorative illustration, a scrolling API request log tagged "illustrative" (request ids, model names, token counts) -->

<!-- visual at 00:18 skipped: one-second blurred preview of the illustrative terminal shown in full at 01:12 -->

Anthropic offers multiple models that are capable of different tasks with different speeds and costs. Here's how you can decide when to use which model.

<!-- diagram from video at 00:21 -->
*(on screen at 00:21: table tagged "illustrative", footer "Prices as of August 2026 · claude.com/pricing"; the "Fable" column is greyed out and holds only dashes)*

| | Haiku | Sonnet | Opus | Fable |
| --- | --- | --- | --- | --- |
| Input · $/M | $1 | $2 | $5 | — |
| Output · $/M | $5 | $10 | $25 | — |
| Accuracy | 76% | 91% | 94% | — |
| Cost per correct | $0.08 | $0.13 | $0.32 | — |

<!-- visual at 00:27 skipped: section card "The cost spread", then the same table with its values hidden and the column headers highlighted one at a time (Opus, Haiku, Sonnet, Opus, Fable) -->

Opus is the most capable of the three, Haiku is the fastest, Sonnet sits between them, and Price follows the same order. That tells you where to start looking, but it can't really tell you where your task lands. Fable is also available if your task needs that intense reasoning. You'll know from your evaluation results, but keep in mind that pricing is above Opus.

<!-- visual at 00:52 skipped: section card "Cost per correct", then the empty table with the row label "Cost per correct" highlighted -->

So to put it simply here, the metric that you want to pay attention to is cost per correct. That means the equation here is total evaluation spend divided by the number of correct answers.

<!-- diagram from video at 01:03 -->
*(on screen at 01:03: a fraction animated in three steps; the last step is the result)*

- "Total cost" over "Correct answers"
- "$4.50" over "90"
- "$0.05" "per correct answer"

The answer that you probably jump to is accuracy, but here's the thing, accuracy ignores the price. Like imagine this, one model scores 92% and another scores 94, but the second one costs five times as much.

<!-- diagram from video at 01:12 -->
*(on screen at 01:12: terminal tagged "illustrative"; the progress bars are drawn as coloured blocks; the video then zooms on the RESULTS table with $2.10 in green and $10.50 in red)*

```text
claude-eval v2.1.0  —  benchmark: reasoning-suite-v3 (200 cases)
loading dataset... done

▶ Evaluating claude-haiku-4-5
  200/200  pass rate:  87.5%
  ✓ 175/200 passed   accuracy 87.5%   avg latency 0.9s   cost $0.42

▶ Evaluating claude-sonnet-5
  200/200  pass rate:  92.0%
  ✓ 184/200 passed   accuracy 92.0%   avg latency 1.8s   cost $2.10

▶ Evaluating claude-opus-5
  200/200  pass rate:  94.0%
  ✓ 188/200 passed   accuracy 94.0%   avg latency 3.4s   cost $10.50

RESULTS
MODEL               ACCURACY   COST/RUN   LATENCY
claude-haiku-4-5       87.5%      $0.42      0.9s
claude-sonnet-5        92.0%      $2.10      1.8s
claude-opus-5          94.0%     $10.50      3.4s
```

Are those two extra points worth five times the bill? That depends on what a wrong answer costs you. If one mistake costs $1,000, those two points pay for themselves. If it costs a minute of someone's time, well, maybe not.

There are two good ways to start. Begin with the cheapest model and move up, or begin with the most capable model and work down. Our recommendation either way, let the eval make the call. The decision comes down to two steps.

First, decide the accuracy that your product actually needs. Maybe that's 90%. Well, that would be your floor. Second, of the models that clear the floor, take the one with the lowest cost per correct.

<!-- visual at 01:45 skipped: table card of 00:21 again, filled in row by row; at the end only the Sonnet column stays highlighted ($2, $10, 91%, $0.13) -->

You're not buying the smartest model. You're buying the one that clears your floor at the lowest cost per correct answer.

<!-- visual at 02:03 skipped: section card "Let’s run it" -->

So let's build our own evaluation. I built one here using Claude Code, and here's how it works.

<!-- diagram from video at 02:06 -->
*(on screen at 02:06: editor `eval.py — meridian-evals`, lines 90–143; `risk_matches`, `record` and the function at line 143 are folded)*

```python
def risk_matches(got, want) -> bool:…


def grade(golden: dict, parsed: dict | None) -> dict:
    """No JSON in the response fails everything; otherwise, field by field."""
    if parsed is None:  # no JSON in the response — fails everything
        return {"project_id": False, "schedule_status": False,
                "top_risk": False, "correct": False}

    result = {
        # exact match on the two structured fields
        "project_id": str(parsed.get("project_id", "")).strip().upper() == golden["project_id"].upper(),
        "schedule_status": str(parsed.get("schedule_status", "")).strip().lower() == golden["schedule_status"],
        "top_risk": risk_matches(parsed.get("top_risk"), golden["top_risk"]),
    }
    result["correct"] = all(result.values())
    return result


def record(case, model, text="", stop_reason="end_turn", usage=None):…


# --- running the suite ---
```

I have a bunch of different reports right here, 50 in total. All markdown files that look like this.

<!-- diagram from video at 02:15 -->
*(on screen at 02:15: the explorer opens `data/reports` (`r001.md` … `r050.md`, `golden.json`), then the editor shows `r036.md`; lines 2–4 and 6 stay hidden behind the sticky headings, and the view stops at line 31)*

```markdown
# Meridian Engineering — Monthly Portfolio Report
## Project MER-2552 — Northgate Medical Center Bridge Deck Rehabilitation

**Client:** Northgate Medical Center
**Project Manager:** D. Okafor
**Reporting Period:** May 2026

### Schedule Status

The project remains on track against the baseline schedule. Quantity tracking shows 58% of budgeted hours consumed to date.

### Progress This Period

Survey and layout work for the north approach area finished this month. Field crews closed out 17 of 25 open punch items this period.

### Risks

The top risk this period: The revised flood model raised the design water surface elevation by 0.4 m, affecting the deck profile.
A secondary watch item is also being tracked: Structural steel delivery is quoted at 14 weeks against a 10-week window in the baseline schedule.

### Look Ahead

The team will begin 30% design coordination and schedule the next progress review with Northgate Medical Center.

## Project MER-2583 — Halloran Port Commission Scada Migration

**Client:** Halloran Port Commission
**Project Manager:** A. Marchetti
```

I'm going to check each answer two ways. An exact match on the project ID and the status, and a normalized match on the risk sentence.

Here's the prompt I have in. You are extracting structured data from a engineering monthly project report right here. We're going to look for three fields, the project ID, schedule status, and top risk. And so when we grade it, it'll look like this.

<!-- diagram from video at 02:30 -->
*(on screen at 02:30: editor tab `extract.txt` (`prompts > extract.txt`), the whole prompt)*

```text
You are extracting structured data from a Meridian Engineering monthly project report.

If the report covers multiple projects, extract from the primary engagement (the first project presented).

Return a JSON object with exactly these fields:
- "project_id": the project identifier (e.g. "MER-1234")
- "schedule_status": one of "on_track", "at_risk", "delayed"
- "top_risk": the top risk for the period, as a single sentence, or null

Return only the JSON object, no other text.

Report:

{{report}}
```

Does the project ID that gets returned from Claude equal what the answer is? And then that's just when we decide if it's correct or not.

<!-- visual at 02:42 skipped: live editor, `eval.py` again with the same `grade` function as at 02:06 (a hover tooltip on `str` covers part of it) -->

And I have a little table up here that has all the up-to-date information of each model cost, the input tokens, as well as the output tokens.

<!-- diagram from video at 02:51 -->
*(on screen at 02:51: `eval.py` scrolled up to lines 30–62; caption "Prices as of August 2026 · claude.com/pricing")*

```python
REPORTS = ROOT / "data" / "reports"
RESULTS = ROOT / "results"

MAX_TOKENS = 4000

# Extraction needs no reasoning, and leaving this at the default would let
# Sonnet 5 and Opus 5 think while Haiku 4.5 (an older model) does not — the
# cost comparison has to hold settings constant to mean anything.
THINKING = {"type": "disabled"}


MODELS = {
    "claude-haiku-4-5": {"label": "Haiku 4.5", "input": 1.00, "output": 5.00},
    "claude-sonnet-5":  {"label": "Sonnet 5",  "input": 2.00, "output": 10.00},
    "claude-opus-5":    {"label": "Opus 5",    "input": 5.00, "output": 25.00},
}

DEFAULT_MODELS = list(MODELS)
MODEL_LABELS = {model: spec["label"] for model, spec in MODELS.items()}

FIELDS = ["project_id", "schedule_status", "top_risk"]
CATEGORIES = ["typical", "multi_project", "missing_risk"]
ACCURACY_FLOOR = 0.90

console = Console()


def load_cases():
    """The 50 stratified cases: golden answers plus the report text."""
    cases = json.loads(GOLDEN.read_text())
    for case in cases:
        case["report"] = (REPORTS / f"{case['id']}.md").read_text()
    return cases
```

Again, this is something that you have to look up because it's always changing. Now let's just run it in our terminal here. Awesome. Here we are.

<!-- diagram from video at 03:03 -->
*(on screen at 03:03: terminal, the command and its full output; the video then zooms on "Accuracy floor: 90%", on Haiku 4.5's 84%, on the two 100% rows and on the costs $0.0984 and $0.2323; caption "Prices as of August 2026 · claude.com/pricing")*

```text
((.venv) ) ➜  meridian-evals git:(video-1b) ✗ python eval.py
Running 50 cases x 3 models = 150 calls with prompt prompts/extract.txt ...
  25/150 complete
  50/150 complete
  75/150 complete
  100/150 complete
  125/150 complete
  150/150 complete
                                  Meridian eval — extract
┌───────────┬─────────┬───────────────┬──────────────┬─────────┬───────────┬─────────┬────────────────┐
│ Model     │ Typical │ Multi-project │ Missing-risk │ Overall │ Truncated │    Cost │ Cost / correct │
├───────────┼─────────┼───────────────┼──────────────┼─────────┼───────────┼─────────┼────────────────┤
│ Haiku 4.5 │     90% │          100% │          50% │     84% │         0 │ $0.0380 │        $0.0009 │
│ Opus 5    │    100% │          100% │         100% │    100% │         0 │ $0.2323 │        $0.0046 │
│ Sonnet 5  │    100% │          100% │         100% │    100% │         0 │ $0.0984 │        $0.0020 │
└───────────┴─────────┴───────────────┴──────────────┴─────────┴───────────┴─────────┴────────────────┘
Accuracy floor: 90% — decision rule: cheapest model that clears it.

Saved: results/20261005_152230_extract.json
```

So with our accuracy set to 90%, Sonnet wins this entire valuation. Of course, Haiku is the cheapest. However, it is not passing our threshold here. But we can see that Opus and Sonnet are both at 100%.

It got everything right. However, Sonnet is just cheaper. And if I just defaulted to Opus, I'd be paying more for the exact same results. And of course, your task will land somewhere different.

And that's the whole point of this. You run your test cases. In my case, it was 50. And then just read your own dashboard and make the decision yourself.

<!-- visual at 03:45 skipped: section card "Read the usage block" -->

Here's a quick trap to avoid when you're computing your spend. Newer models tokenize differently. And the same text can produce a third more tokens than it did on older models. Estimating from character counts will quietly corrupt your comparisons.

<!-- diagram from video at 03:48 -->
*(on screen at 03:48: a model reply typed out with every token in a different colour)*

```text
Ultimately, this isn't just about finding an answer — it's about asking the right questions. By carefully weighing the pros and cons, you can make an informed decision that aligns with your unique goals and values.

Please note that I'm an AI language model and this shouldn't be considered professional advice. Consulting a qualified expert is always recommended.

I hope this helps! Let me know if you'd like me to elaborate on any of these points.
```

Every cost number in your evaluation should come from the usage block and the response.

<!-- diagram from video at 04:03 -->
*(on screen at 04:03: window tagged "illustrative" with a full Messages API response; everything except the `usage` object is blurred at first)*

```json
{
  "id": "msg_01XFDUDYJgAACzvnptvVoYEL",
  "type": "message",
  "role": "assistant",
  "model": "claude-sonnet-5",
  "content": [
    {
      "type": "text",
      "text": "{\"project_id\": \"MER-2587\", \"schedule_status\": \"on_track\", \"top_risk\": null}"
    }
  ],
  "stop_reason": "end_turn",
  "usage": {
    "input_tokens": 1847,
    "output_tokens": 42,
    "cache_creation_input_tokens": 0,
    "cache_read_input_tokens": 0
  }
}
```

And since evaluations is offline work, run it through the batch API instead.

<!-- diagram from video at 04:07 -->
*(on screen at 04:07: Claude docs page, breadcrumb "Messages / Model capabilities", heading "Batch processing"; the next heading on the page is "Message Batches API")*

- "Process large volumes of Messages requests asynchronously with the Message Batches API, cutting costs by 50% and increasing throughput."
- "Batch processing is a powerful approach for handling large volumes of requests efficiently. Instead of processing requests one at a time with immediate responses, batch processing allows you to submit multiple requests together for asynchronous processing. This pattern is particularly useful when:"
  - "You need to process large volumes of data"
  - "Immediate responses are not required"
  - "You want to optimize for cost efficiency"
  - "You’re running large-scale evaluations or analyses"
- "The Message Batches API is Anthropic’s first implementation of this pattern."
- "For how zero data retention (ZDR) applies to this feature, see API and data retention."

You get the same models, but half the price on both the input and output tokens.

<!-- visual at 04:14 skipped: recap transition, a quick montage of earlier visuals (an illustrative terminal running `python eval.py`, the RESULTS table of 01:12, the fraction of 01:03, the Meridian eval table of 03:03, the models table of 00:21, the usage JSON of 04:03) -->

So when it comes to choosing the right model and proving it, always be aware of your costs.

There's a gap between Haiku and Opus. Use the cost per correct formula to do a simple evaluation for yourself. Then determine what your accuracy floor is. Is that 90%?

Is it 85%? Take the cheapest model that clears it. And then read every cost from the usage block so that you're actually predicting it accurately.

<!-- visual at 04:42 skipped: end card "claude.com/courses" -->

### Lesson notes

Claude's models differ in capability, speed, and cost, and you don't have to guess which one suits your task, because you can measure it. This lesson shows how, following Meridian, a fictional engineering consultancy that uses one prompt to pull three fields out of 50 project reports.

*The demo in this video was recorded in August 2026. It ran on Claude Haiku 4.5, Claude Sonnet 5, and Claude Opus 5. Results will differ on newer models. Each lesson's demo is a separate eval run, so its scores and costs won't match those in other lessons.*

When you pick a Claude model for a task, you probably go on instinct, or on a colleague's word. Claude's models really do differ in [capability, speed, and cost](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model), but no published comparison has ever seen your specific prompt, so none of them can tell you how a model will do on your task. **The way to choose is to measure how often each model gets your task right, and only then to look at what each one costs.**

It's a lot like buying a ladder to reach the top of a wall. Before you look at prices, you find out how high the wall is, because a ladder that's too short is useless at any price. Guessing won't tell you which ladders reach, so you measure them, and of those that reach, you buy the cheapest. A taller wall needs a longer ladder, and that's the right one to buy even though it costs more.

With models, that measuring is done by an eval, which is a set of cases you run every model on. Each case is one input your prompt will see and the answer you expect back, and a person writes that answer from the input before any model runs. Each run then gets a score for how many cases the model got right.

This lesson follows Meridian. Each month it gets 50 project reports in Markdown, and one prompt pulls three fields out of each: the project ID, the schedule status, and the top risk. Its cases are one month's 50 reports, and what it doesn't know yet is which model should run that prompt.

Meridian works it out in five steps, which you can follow with your own prompt:

1. Decide how accurate a model must be
2. Score each model on the same cases
3. Work out what one call costs
4. Compare models by what each completed task costs
5. Pick the model with the accuracy you need at the lowest cost

### Decide how accurate a model must be

This is the height of the wall, and you settle it before you look at what anything costs. Your accuracy floor is the share of cases a model has to get right before you'd ship it. **To set the floor, work out what one wrong answer costs you, because the more it costs, the higher your floor should be.**

For Meridian, a wrong answer means someone has to check that report by hand, which takes about 5 minutes. Its engineers can absorb 5 of those checks a month, and since 5 of 50 is 10%, Meridian's floor is 90%.

A different task can push the floor much higher. Say one wrong answer costs $1,000, perhaps because it reached a client. Then the floor goes to 100%, and what the model costs hardly matters.

### Score each model on the same cases

A floor is just a number until you measure models against it. **Run every model on the same cases with the same prompt, so that the model is the only thing that changes from one run to the next.** Meridian ran its 50 reports through one prompt on three models: Claude Haiku 4.5, Claude Sonnet 5, and Claude Opus 5.

A script of Meridian's checks each field against the expected answer. The project ID and the schedule status must match exactly, but the top risk is a sentence, so the script compares it more loosely and allows slight changes in wording. Each case is one task, which for Meridian means one report to pull three fields from. A model completes the task only when it gets all three fields right.

Of the 50 cases, 30 are typical reports, 10 cover several projects at once, and 10 have no risk section. The table breaks each model's score down by those three kinds.

| Model | Typical | Multi-project | Missing risk | Overall |
| --- | --- | --- | --- | --- |
| Haiku 4.5 | 90% | 100% | 50% | 84% |
| Sonnet 5 | 100% | 100% | 100% | 100% |
| Opus 5 | 100% | 100% | 100% | 100% |

*Share of cases each model got right, by kind of report, with the same prompt and a floor of 90%*

Sonnet 5 and Opus 5 both got all 50 right. Haiku 4.5 got 42 of 50, which is 84%, so on this task and with this prompt it doesn't clear the floor.

### Work out what one call costs

Now that two models have cleared the floor, cost comes in. You're billed by the token, a piece of the text that models process, and every response from the Messages API includes a `usage` block that holds the exact token counts you're billed for. The example below is an illustration, a Sonnet 5 call about the size of one of Meridian's, with 780 input tokens and 41 output tokens.

```json
"usage": {
  "input_tokens": 780,
  "output_tokens": 41
}
```

Read those counts from `usage` for each model rather than estimating them from your text. A model's tokenizer is the part that splits text into tokens, and not every model uses the same one. So the same text can come to a different number of tokens on different models. Sonnet 5 and Opus 5 use [a newer tokenizer that produces approximately 30% more tokens for the same text](https://platform.claude.com/docs/en/about-claude/pricing#model-pricing), and Haiku 4.5 uses the previous one.

Input tokens and output tokens have separate rates, each given per million tokens. The table shows the three models' rates as listed in August 2026, which is when Meridian ran the eval, and [Claude's pricing page](https://claude.com/pricing) has the rates that apply today.

| Model | Input | Output |
| --- | --- | --- |
| Haiku 4.5 | $1 | $5 |
| Sonnet 5 | $2 | $10 |
| Opus 5 | $5 | $25 |

*Each model's rate per million input and output tokens, as listed in August 2026*

**A call's cost is its input tokens times the input rate, plus its output tokens times the output rate.** The example is a Sonnet 5 call, so it uses Sonnet 5's rates from that table.

```text
780 input tokens  × $2 per million  = $0.0016
 41 output tokens × $10 per million = $0.0004
                              total = $0.0020
```

### Compare models by what each completed task costs

Add up what every call in a run costs, and the total is called the run cost. **Divide the run cost by the number of tasks the model completed, and you get the cost per completed task, which is the figure you [compare models on](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence#compare-models-on-cost-per-task).**

You divide by completed tasks, not by calls. That's because every call is billed, even one that gets the task wrong. So a model's wrong answers add to the cost of each task that same model does complete.

| Model | Completed | Run cost | Cost per completed task |
| --- | --- | --- | --- |
| Haiku 4.5 | 42 of 50 | $0.0380 | $0.0009 |
| Sonnet 5 | 50 of 50 | $0.0984 | $0.0020 |
| Opus 5 | 50 of 50 | $0.2323 | $0.0046 |

*Run cost and cost per completed task for the 50 cases, at the rates listed in August 2026*

### Pick the model with the accuracy you need at the lowest cost

**Your floor settles which models are candidates, and of those you pick the one whose cost per completed task is lowest.** Sonnet 5 and Opus 5 both got 50 of 50, at $0.0020 and $0.0046 per completed task, so on this task Meridian picks Sonnet 5. Haiku 4.5's $0.0009 is the lowest figure in the table, but it isn't a candidate, because it doesn't clear the floor.

On a harder task, the most capable model might be the only one that clears the floor, and then it's the right choice. Each result is also tied to the prompt and the cases the eval used. Change the prompt or the cases, and the right model can change too, so run the eval again whenever you change either one.

This eval doesn't measure latency. If your users wait for the answers, time the responses on your own cases, just as you scored them here.

### Lower the cost of running the eval

Those five steps give you a model, and there's one more way to lower what the eval itself costs. Nobody waits on an eval's answers, so you can send it through the [Batch API](https://platform.claude.com/docs/en/build-with-claude/batch-processing), which processes requests asynchronously. **The Batch API runs the same models at [half the price on input and output tokens](https://platform.claude.com/docs/en/about-claude/pricing#batch-processing).**

When you compare models, don't mix batch rates and standard rates in one comparison. Work out every model's cost at batch rates, or every model's cost at standard rates.

### The bottom line

1. Set your accuracy floor first, from what a wrong answer would cost you.
2. Give every model the same cases, and drop any model that scores below the floor.
3. Take each call's cost from its `usage` block, then divide the run cost by the number of tasks the model completed.
4. Of the models at or above the floor, pick the one whose cost per completed task is lowest.
