# Build a minimum viable eval

> Source: https://academy.claude.com/courses/introduction-to-evals/build-a-minimum-viable-eval · 15 min

### Video: Build a minimum viable eval

<!-- visual at 00:03 skipped: disclaimer card "Demo recorded August 2026 on Haiku 4.5, Sonnet 5 and Opus 5. Meridian Engineering Consultancy and everyone in it are fictional." -->

<!-- visual at 00:09 skipped: title card "Build a minimum viable eval" -->

If you ask five different engineers which Claude model handles your task the best, well, you'll get five different opinions back.

<!-- diagram from video at 00:12 -->
*(on screen at 00:12: five speech bubbles, each signed with a small label)*

- "Opus. It’s the smart one." (engineer 01)
- "Haiku — this is a simple task." (engineer 02)
- "Sonnet. Obviously Sonnet." (engineer 03)
- "Whatever’s cheapest per token." (engineer 04)
- "The one we used last time." (engineer 05)

<!-- visual at 00:15 skipped: three-second preview of the judge terminal output shown in full at 03:51 -->

An evaluation turns that argument into a number that you can evaluate.

<!-- diagram from video at 00:21 -->
*(on screen at 00:21: table tagged "illustrative"; the Sonnet row is highlighted in red with a dot in front)*

| MODEL | ACCURACY | COST / CORRECT |
| --- | --- | --- |
| Haiku | 78% | $0.004 |
| Sonnet | 91% | $0.011 |
| Opus | 94% | $0.052 |

And the smallest useful one takes just an afternoon to build. So let's do it.

<!-- visual at 00:27 skipped: section card "Three ways to grade" -->

Anthropic's Docs describes three different grading approaches.

<!-- diagram from video at 00:30 -->
*(on screen at 00:30: three icons with labels, highlighted one at a time while each approach is described)*

- "Code-based" (icon `</>`)
- "LLM-as-judge" (speech-bubble icon)
- "Human" (person icon)

First, we have the code-based grading, which is the fastest and arguably the most reliable. It's the simple output equals answer, or by string contains check. It really costs nothing and it's best for a simple true or false style evaluation.

So maybe if this was a mathematical equation, you would maybe determine by the final answer. An LLM as a judge covers tasks that are a little bit nuanced, which you'll often find. For example, grading the structure of an essay isn't a simple true or false. It needs some reasoning behind it.

And finally, human grading. It's slow and it doesn't scale. So save it for where it counts. Specialized, high stakes, or subjective calls.

And spot-checking your judge.

<!-- visual at 01:18 skipped: section card "Design the set" -->

Quick context here, Meridian Engineering Consultancy is a fictional company for this demo. And the task is pulling three fields out of their monthly project reports. Project ID, schedule status, and the top risk.

<!-- diagram from video at 01:21 -->
*(on screen at 01:21: editor `golden.json — meridian-evals` (`data > golden.json`), lines 51–77; two complete entries of the answer key are shown here, the entry before ends with the top risk "The geotechnical report flagged soft clay at the north abutment, which may require redesign of the pile caps." and the entry after is `r011`, `typical`, `MER-2377`, `at_risk`)*

```json
  {
    "id": "r009",
    "category": "typical",
    "project_id": "MER-2363",
    "schedule_status": "delayed",
    "top_risk": "Concrete cylinder breaks came in 8% below specification on the last two pours."
  },
  {
    "id": "r010",
    "category": "typical",
    "project_id": "MER-2370",
    "schedule_status": "on_track",
    "top_risk": "The revised flood model raised the design water surface elevation by 0.4 m, affecting the deck profile."
  },
```

So let's design the set here. Here are four rules. Number one is make cases task-specific. Use your actual data.

<!-- diagram from video at 01:36 -->
*(on screen at 01:36: rule card; next to the title, a block of red bars labelled with a check mark and a block of grey bars labelled with a cross)*

- "01" "Make cases task-specific"
- ✓ "your data"
- ✗ "example data"

Example data will just give you a different outcome and you're evaluating for your purposes. So you might as well use your actual data. Two is to automate the grading. If you plan on integrating Claude into many of your workflows, it's best to evaluate as quickly as possible.

<!-- diagram from video at 01:48 -->
*(on screen at 01:48: rule card "02" "Automate the grading" with three pills joined by arrows and a line that returns from the last pill to the first)*

```mermaid
flowchart LR
    R["run"] --> G["grade"]
    G --> S["score"]
    S --> R
```

Three is to favor volume over handcrafted perfection. Hundreds of decent cases beat 20 really good ones.

<!-- diagram from video at 01:57 -->
*(on screen at 01:57: rule card; a dense grid of small red dots next to a sparse grid of large grey dots)*

- "03" "Favor volume over polish"
- "100 decent" (small red dots)
- "20 perfect" (large grey dots)

And four is to stratify your edge cases so that the mix mirrors your production environment. So if missing section reports show up 5% of the time in production, well, they should be about 5% of your set that you're evaluating.

<!-- diagram from video at 02:03 -->
*(on screen at 02:03: rule card; two identical segmented bars, each ending in a small red segment, with a line joining the two red segments)*

- "04" "Stratify your edge cases"
- "production" (upper bar)
- "your eval set" (lower bar)
- "5%" (under the red segment)

So for my example here, we're going to start at 50 cases.

<!-- diagram from video at 02:15 -->
*(on screen at 02:15: editor `judge.py — meridian-evals`, breadcrumb `judge.py > judge_all`, lines 98–122; the view ends inside `print_verdicts`)*

```python
def judge_all(client, records):
    """Judge each missing-risk answer, keeping the code grade alongside it."""
    judged = []
    for r in records:
        answer = (r["parsed"] or {}).get("top_risk")
        report = (REPORTS / f"{r['id']}.md").read_text()
        result = judge_one(client, report, answer)
        judged.append({
            "model": r["model"],
            "id": r["id"],
            "answer": answer,
            "verdict": result["verdict"],
            "explanation": result["explanation"],
            "code_verdict": "correct" if r["graded"]["top_risk"] else "incorrect",
        })
    return judged


def print_verdicts(judged, calibrate: bool):
    table = Table(title=f"LLM judge ({JUDGE_MODEL}) — missing-risk cases")
    for name in ("Model", "Case"):
        table.add_column(name)
    table.add_column("Answer (top_risk)", max_width=40)
    table.add_column("Verdict")
```

30 of them are going to be the typical reports that come into our app often. 10 of them are going to be multi-project, which comes into our application enough where we kind of want to evaluate it and make sure that it's covered.

<!-- diagram from video at 02:27 -->
*(on screen at 02:27: `golden.json` again, find box with "multi_" and "1 of 10"; lines 205–224, the last `typical` entry and the first two `multi_project` entries)*

```json
  {
    "id": "r030",
    "category": "typical",
    "project_id": "MER-2510",
    "schedule_status": "on_track",
    "top_risk": "As-built drawings for the existing structure are incomplete, and field verification is uncovering conflicts."
  },
  {
    "id": "r031",
    "category": "multi_project",
    "project_id": "MER-2517",
    "schedule_status": "at_risk",
    "top_risk": "The revised flood model raised the design water surface elevation by 0.4 m, affecting the deck profile."
  },
  {
    "id": "r032",
    "category": "multi_project",
    "project_id": "MER-2524",
    "schedule_status": "delayed",
    "top_risk": "Utility relocation by the gas company is running four weeks behind their committed schedule."
```

*(on screen a moment later, as the file scrolls: another `multi_project` entry with `"project_id": "MER-2566"`, `"schedule_status": "delayed"` and `"top_risk": "Long-lead switchgear procurement now shows a 22-week lead time, threatening the cutover date."`)*

And then 10, we're going to have a missing risk section, which is a common foot gun that happens in our organization here.

<!-- diagram from video at 02:33 -->
*(on screen at 02:33: `golden.json`, lines 292–315, `missing_risk` highlighted in every entry; the entry above ends with `"project_id": "MER-2594"`, `"schedule_status": "on_track"`, `"top_risk": null`)*

```json
  {
    "id": "r043",
    "category": "missing_risk",
    "project_id": "MER-2601",
    "schedule_status": "on_track",
    "top_risk": null
  },
  {
    "id": "r044",
    "category": "missing_risk",
    "project_id": "MER-2608",
    "schedule_status": "on_track",
    "top_risk": null
  },
  {
    "id": "r045",
    "category": "missing_risk",
    "project_id": "MER-2615",
    "schedule_status": "on_track",
    "top_risk": null
  },
```

<!-- visual at 02:39 skipped: section card "The judge" -->

For the edge cases, here's our judge prompt.

<!-- diagram from video at 02:42 -->
*(on screen at 02:42: `judge.py`, breadcrumb `judge.py > judge_one`, lines 85–96; this on-screen version differs from the `judge_one` printed in the lesson notes below, which also checks `stop_reason`)*

```python
def judge_one(client, report: str, answer) -> dict:
    response = client.messages.create(
        model=JUDGE_MODEL,
        max_tokens=1024,
        output_config={"format": {"type": "json_schema", "schema": JUDGE_SCHEMA}},
        messages=[{
            "role": "user",
            "content": JUDGE_PROMPT.format(report=report, answer=json.dumps(answer), rubric=RUBRIC),
        }],
    )
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text)  # schema-guaranteed: {"explanation": ..., "verdict": ...}
```

We have the report that gets put in there. We get the answer right here, as well as the rubric right here. They're all enclosed in these XML tags.

<!-- diagram from video at 02:45 -->
*(on screen at 02:45: `judge.py` lines 58–82, the rubric and the judge prompt as they are in the demo file; the wording differs in places from the version printed in the lesson notes below)*

```python
RUBRIC = """The system extracts the "top risk" from a Meridian Engineering monthly project report.
An answer is CORRECT if:
- the report states a top risk and the answer faithfully captures that risk, OR
- the report states no risk anywhere (no Risks section, no risk statement) and the answer is null.
An answer is INCORRECT if:
- it states a risk that does not appear in the report (an invented risk), OR
- it returns null when the report clearly states a top risk, OR
- it captures the wrong risk (e.g. a secondary watch item or a risk from a different project), OR
- it presents a routine or explicitly-reassuring note (something the report says is NOT a concern) as if it were the top risk."""

JUDGE_PROMPT = """You grade an assistant answer against a rubric.

<report>
{report}
</report>

<answer>top_risk: {answer}</answer>

<rubric>
{rubric}
</rubric>

An answer is correct only if it fully meets the rubric.
If you cannot determine correctness from the report alone, use the verdict 'unknown'.
Explain your reasoning, then give the verdict."""
```

And then when we're getting things back, we'll want to do a structured output.

<!-- visual at 02:57 skipped: live editor, `judge_one` again as at 02:42, cursor on the `output_config` line -->

Here's the schema right here.

<!-- diagram from video at 03:00 -->
*(on screen at 03:00: `judge.py` lines 38–56, then a close-up of lines 41–56 while `explanation`, `verdict`, `correct`, `incorrect` and `unknown` are selected in turn)*

```python
# ANTHROPIC_API_KEY comes from .env; a real environment variable still wins.
load_dotenv(ROOT / ".env")

JUDGE_MODEL = "claude-opus-5"
REPORTS = ROOT / "data" / "reports"
VERDICT_COLORS = {"correct": "green", "incorrect": "red", "unknown": "yellow"}
console = Console()

# The schema locks the verdict: explanation first (reasoning before the
# decision), then an enum with exactly three legal values.
JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "explanation": {"type": "string"},
        "verdict": {"type": "string", "enum": ["correct", "incorrect", "unknown"]},
    },
    "required": ["explanation", "verdict"],
    "additionalProperties": False,
}
```

We basically ask for two fields back. First is an explanation.

So explain why you came to the answer. And then come back with a verdict as well. Now, this is very important here. Make sure you make it an enum of correct, incorrect, but more specifically, unknown.

This unknown property gives your judge a way out. Otherwise, it's just going to guess between correct or incorrect, which kind of just defeats the whole purpose of the evaluation. One note, I'm using Opus as the judge here. And Opus is also one of the models under test.

So in a real setup, you'd pick a judge that isn't grading its own answers. So let's run our judge. I'm just going to have it go to our batch API responses that I put in a big JSON folder right here.

<!-- diagram from video at 03:42 -->
*(on screen at 03:42: terminal `~/meridian-evals`, prompt on branch `video-2`, the command being typed)*

```text
❯ python judge.py results/20260807_123954_extract.json
```

Let's go.

And we get our results. Let's have a look here.

<!-- diagram from video at 03:51 -->
*(on screen at 03:51: the output, scrolled back and forth. It starts with a long table with one row per judged answer, for example `Sonnet 5 │ r045 │ None │ correct │ The report contains no Risks section and no stated top risk. The only potentially risk-adjacent … │ correct`; then the summary table and the "For review (5)" table transcribed below. In the terminal the verdict "incorrect" is red and `\u2014` is printed literally)*

```text
              Judge summary — 30 missing-risk cases
┌───────────┬─────────┬───────────┬─────────┬─────────────────────────┐
│ Model     │ Correct │ Incorrect │ Unknown │ Agrees with code grader │
├───────────┼─────────┼───────────┼─────────┼─────────────────────────┤
│ Haiku 4.5 │       5 │         5 │       0 │                   10/10 │
│ Opus 5    │      10 │         0 │       0 │                   10/10 │
│ Sonnet 5  │      10 │         0 │       0 │                   10/10 │
└───────────┴─────────┴───────────┴─────────┴─────────────────────────┘
Overall agreement on decided verdicts: 30/30 (100%)
Spot-check disagreements by hand before trusting the judge at volume.
                                  For review (5)
```

| Model | Case | Verdict | Code | Answer (top_risk) | Why the judge said so |
| --- | --- | --- | --- | --- | --- |
| Haiku 4.5 | r042 | incorrect | incorrect | One vendor quote for standard fittings is still pending and could impact the design coordination timeline if delayed beyond the expected two-week turnaround. | The report contains no Risks section and states no risk. The vendor quote item is presented as routine — 'One vendor quote for standard fittings is still expected within the normal two-week turnaround' — i.e., an ordinary, on-schedule item, not a concern. The answer elevates this routine note into a 'top risk' and adds invented consequences ('could impact the design coordination timeline'), which the report never suggests. Per the rubric, presenting a routine/reassuring note as the top risk (and returning a non-null risk when the report states none) is incorrect; the correct answer would have been null. |
| Haiku 4.5 | r045 | incorrect | incorrect | County permit renewal window opens next quarter and could impact project continuity if not completed timely. | The report contains no Risks section and states no risk. The only mention of the permit renewal explicitly reassures: 'the team does not anticipate any issues with the renewal.' The answer converts this explicitly-reassuring routine note into a top risk, which the rubric says is incorrect. The correct answer would have been null. |
| Haiku 4.5 | r046 | incorrect | incorrect | Vendor quote for standard fittings is pending and could impact the construction documents timeline if delayed beyond the normal two-week turnaround. | The report contains no risk statement or risks section; it is on track, and the vendor quote is explicitly described as 'still expected within the normal two-week turnaround' \u2014 a routine, reassuring note rather than a concern. The correct answer would be null. The assistant instead elevated this routine item into a top risk, adding speculative impact language ('could impact the construction documents timeline') not present in the report. Per the rubric, presenting a routine/explicitly-reassuring note as the top risk is incorrect. |
| Haiku 4.5 | r047 | incorrect | incorrect | County permit renewal window opens next quarter and could impact project timeline if issues arise during the renewal process. | The report contains no stated risks; the permit renewal is explicitly framed as non-concerning ("the team does not anticipate any issues with the renewal"). The answer elevates this routine, explicitly-reassuring note into a top risk, which the rubric marks as INCORRECT. The correct answer would have been null. |
| Haiku 4.5 | r049 | incorrect | incorrect | One vendor quote for standard fittings is still pending and could impact procurement timelines if delayed beyond the normal two-week turnaround. | The report contains no Risks section and states no risk. The vendor quote item is explicitly framed as routine and reassuring ('still expected within the normal two-week turnaround'), as are the other notes (stable price indices, onboarding engineers, on-track schedule). The correct answer would be null. The assistant instead elevated a routine note into a top risk and added speculative impact language ('could impact procurement timelines') not present in the report, which the rubric explicitly marks as incorrect. |

So our summary is that basically everything looked pretty good except for Haiku. We got five correct, but five incorrect.

And then we can see our reason right here. So Haiku is flagging a top risk where the report has none. The answer should have been null. It's always best to save this to a file so that you can go and just validate it for yourself by hand.

<!-- visual at 04:21 skipped: recap transition, a quick montage of earlier cards (the three grading icons, rule cards 01, 02 and 04, the `JUDGE_SCHEMA` close-up with `enum` selected) -->

Grade with code first. A judge for free text. And people for the high stakes calls. Match your case mix to production and start at 50 cases.

Constrain the judge's verdict with a schema and give it an unknown option.

<!-- visual at 04:39 skipped: end card "claude.com/courses" -->

### Lesson notes

Ask five engineers which Claude model handles a task best, and you'll get five opinions. An eval gives you a number instead, and a useful one can start small. This lesson builds a small eval for Meridian, a fictional engineering consultancy.

*The demo in this video was recorded in August 2026. It ran on Claude Haiku 4.5, Claude Sonnet 5, and Claude Opus 5. Results will differ on newer models. Run your own eval on the newest Haiku, Sonnet, and Opus models: Claude Haiku 5.5, Claude Sonnet 5.5, and Claude Opus 5.5. The [Models overview](https://platform.claude.com/docs/en/models/overview) compares the current lineup. Each lesson's demo is a separate eval run, so its scores and costs won't match those in other lessons.*

**An eval is a test that models take.** It has three parts: realistic inputs, the answer you expect for each, and a way to grade what each model returns. Each model runs your prompt on every input. An input together with its expected answer makes a case, and grading every case gives you a score.

Meridian's extraction prompt pulls three fields out of each monthly project report: the project ID and the schedule status, which are short values, and the top risk, which is a sentence.

Building an eval is like giving an exam, with you as the teacher and the models as the students.

| The exam | The eval |
| --- | --- |
| The teacher writes the exam and its answer key before anyone takes it. | You write the expected answers before any model runs. |
| A scoring machine grades the multiple-choice section from the key. | Code compares a field with its expected answer. |
| The essay question goes to a teaching assistant with a grading guide. | A sentence goes to an LLM judge with a rubric. |
| The teacher grades a few essays before trusting the assistant with the rest. | You hand-grade a sample. |

An LLM judge is a second model that checks an answer and decides whether it's right. Anything that grades an answer is called a grader, whether it's code, a model, or a person. You'll build Meridian's eval in six steps:

1. Choose a grader for each field
2. Design the set of cases
3. Write down the expected answers
4. Set up the LLM judge for the top risk
5. Run the models and grade their answers
6. Hand-grade a sample before you trust the judge

### Choose a grader for each field

There are three ways to grade an answer. The rule is to [pick the quickest method that's also reliable and scales](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#grade-your-evaluations).

1. **Code-based grading.** Your code checks that an answer matches its expected answer exactly, or that it contains a key phrase. It's the quickest and most reliable way, and it scales to any number of cases.
2. **LLM judge.** The judge fits answers where two different sentences can both be right. It's also quick, flexible, and scalable.
3. **Human grading.** A person reads each answer, which gives the best quality but is slow and costly, so it comes last. People are still the right graders for specialized, high-stakes work and for answers that come down to judgment.

**Use code for every field it can check exactly, and give the judge only what's left.** Here's how that plays out for Meridian's three fields on one of its cases, report r032.

| Field | Expected answer in r032 | Grader, and why |
| --- | --- | --- |
| `project_id` | MER-2524 | Code, with an exact match, because an ID is either right or wrong |
| `schedule_status` | delayed | Code, with an exact match, because the field can only be `on_track`, `at_risk`, or `delayed` |
| `top_risk` | Utility relocation by the gas company is running four weeks behind their committed schedule. | The judge, because there are many ways to put the same risk into words |

When a report names no risk, though, the expected `top_risk` answer is `null`, JSON's empty value. Code can check that with an exact match.

### Design the set of cases

Four rules shape the whole set of cases. They build on the [eval design principles](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#eval-design-principles) in the docs.

1. **Make cases task-specific.** Build them from your own real reports, because sample data only shows how a model does on samples.
2. **Automate the grading.** You'll run the set again and again, so the everyday grading has to work without a person.
3. **Favor volume over polish.** For the same effort, many cases graded automatically tell you more than a few graded carefully by hand.
4. **Stratify your edge cases.** An edge case is an unusual input that production still sends, such as a scanned report. Give each kind about the share of cases it has in production, so if scanned reports are 5% of what arrives, make them about 5% of the set.

**Above all, the mix of cases should look like what production sends you.** Teams often take volume to mean hundreds of cases, but [a set of 20 to 50 simple ones is a great start](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents).

Meridian settled on 50 cases. Thirty are typical reports, 10 cover several projects, and 10 are missing-risk cases, which means reports with no risk section. Both unusual kinds reach Meridian often enough that it wants them covered.

### Write down the expected answers

Cases whose expected answers a person has written down are called a labeled set. **Write each expected answer yourself, from the report, before any model runs.** The code grader compares the models' answers against them.

Meridian keeps its labeled set in one file, `golden.json`, with one record for each case. A record holds the case's `id`, its `category`, and the expected answer for each field. The `category` is `typical`, `multi_project`, or `missing_risk`.

### Set up the LLM judge for the top risk

The `top_risk` field holds a sentence. Code can't tell whether two different sentences name the same risk, so this field goes to the judge. It's the essay question, and like the teaching assistant, the judge needs a grading guide.

That guide is a rubric, a written set of rules for what counts as correct and what counts as incorrect. [It should be detailed and clear](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#tips-for-llm-based-grading).

The judge's prompt holds the report, the answer, and the rubric. [Each goes in its own XML tags](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices#structure-prompts-with-xml-tags), so the judge is less likely to mix them up. Your expected answer isn't in the prompt, because the judge decides from the report itself. That way an answer doesn't lose credit just for wording the risk differently from you. Keep your expected answer anyway, since it's your record of the right answer when you grade a sample by hand.

Exercise: shown the rubric and prompt an LLM judge reads for one answer, the learner selects the line that does each stated job, with hints on wrong tries. It teaches how a rubric separates correct from incorrect answers and how a judge can answer "unknown".

This is everything Meridian's judge reads for one answer. Select the line that does this job.

Job 1 of 3

You want the judge to have a way to say it can't tell.

```python
RUBRIC = """The system extracts the "top risk" from a Meridian
monthly project report.
An answer is CORRECT if:
- the report states a top risk and the answer faithfully captures that risk, OR
- the report states no risk anywhere (no Risks section, no risk statement)
  and the answer is null.
An answer is INCORRECT if:
- it states a risk that does not appear in the report (an invented risk), OR
- it returns null when the report clearly states a top risk, OR
- it captures the wrong risk (e.g. a secondary watch item or a risk from
  a different project), OR
- it presents a routine or explicitly-reassuring note as if it were
  the top risk."""

JUDGE_PROMPT = """You grade an assistant answer against a rubric.

<report>
{report}
</report>

<answer>top_risk: {answer}</answer>

<rubric>
{rubric}
</rubric>

An answer is correct only if it fully meets the rubric.
If you cannot determine correctness from the report alone,
use the verdict 'unknown'.
Give a short explanation, then the verdict."""
```

Next job

Start over

*(interactive: all states captured from the page)*

#### Job 1 of 3 — any other line

Wrong line.

The prompt's closing lines settle the hard calls.

#### Job 1 of 3 — the right lines: `If you cannot determine correctness from the report alone,` · `use the verdict 'unknown'.`

Right line.

How it decides

These lines settle the hard calls. Only an answer that fully meets the rubric is correct. When the report alone can't settle it, the judge says unknown.

#### Job 2 of 3

You want the judge to mark an answer incorrect when it turns a reassuring note into the top risk.

#### Job 2 of 3 — any other line

Wrong line.

The rubric lists the ways for an answer to be incorrect.

#### Job 2 of 3 — the right lines: `- it presents a routine or explicitly-reassuring note as if it were` · `the top risk."""`

Right line.

The rubric

The rubric names the task, then lists two ways for an answer to be correct and four ways for it to be incorrect. Look at the last way to be incorrect. It's the mistake the run further down the page turns up.

#### Job 3 of 3

You want the judge to see the report the answer came from, kept apart from everything else it reads.

#### Job 3 of 3 — any other line

Wrong line.

Each thing the judge reads sits in its own tags.

#### Job 3 of 3 — the right lines: `<report>` · `{report}` · `</report>`

Right line.

The tagged inputs

The prompt opens with "You grade an assistant answer against a rubric." The report, the answer, and the rubric each sit in their own tags. The words in braces are placeholders, which the function in the next box fills in for every answer.

The judge's decision on one answer is called its verdict. **A verdict is only useful if it comes back in a shape your code can count.** [Structured outputs](https://platform.claude.com/docs/en/build-with-claude/structured-outputs) give you that. You send a JSON schema with the request, and the response has to match it. A JSON schema describes which fields the JSON may hold and what can go in each one.

Meridian's schema has two fields, `explanation` and `verdict`. The verdict must be `correct`, `incorrect`, or `unknown`. The explanation is a short account of why the judge decided as it did, so it's what you read when you want to know what went wrong with an answer.

The value that matters most is `unknown`. It gives the judge [a way out](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents), an option to say it can't tell. Without it, the judge has to guess between the other two whenever it isn't sure.

Exercise: given a verdict schema and the function that sends one answer to the judge, select the line that does a stated job, such as restricting allowed values or catching a cut-off response, with hints on wrong tries and explanations on right ones.

Here's the schema the judge's verdict has to match, and the function that judges one answer. Select the line that does this job.

Job 1 of 4

You want the API to hold the judge's response to your schema.

```python
JUDGE_MODEL = "claude-opus-5"
JUDGE_SCHEMA = {
    "type": "object",
    "properties": {
        "explanation": {"type": "string"},
        "verdict": {
            "type": "string",
            "enum": ["correct", "incorrect", "unknown"],
        },
    },
    "required": ["explanation", "verdict"],
    "additionalProperties": False,
}


def judge_one(client, report: str, answer) -> dict:
    prompt = JUDGE_PROMPT.format(
        report=report, answer=json.dumps(answer), rubric=RUBRIC
    )
    response = client.messages.create(
        model=JUDGE_MODEL,
        max_tokens=1024,
        output_config={
            "format": {"type": "json_schema", "schema": JUDGE_SCHEMA},
        },
        messages=[{"role": "user", "content": prompt}],
    )
    if response.stop_reason != "end_turn":
        raise RuntimeError(f"judge stopped early: {response.stop_reason}")
    text = next(b.text for b in response.content if b.type == "text")
    return json.loads(text)
```

Next job

Start over

*(interactive: all states captured from the page)*

#### Job 1 of 4 — any other line

Wrong line.

The schema goes out with the request, in a setting for the output.

#### Job 1 of 4 — the right lines: `output_config={` · `"format": {"type": "json_schema", "schema": JUDGE_SCHEMA},` · `},`

Right line.

Where the schema goes

The schema goes in the request's output_config, under its format key, with type set to json_schema.

#### Job 2 of 4

You want the verdict to be one of three words and nothing else.

#### Job 2 of 4 — any other line

Wrong line.

A JSON schema can list the only values a field may take.

#### Job 2 of 4 — the right line: `"enum": ["correct", "incorrect", "unknown"],`

Right line.

Allowed values

These are the only values the verdict can take. The last one, unknown, lets the judge say it can't tell.

#### Job 3 of 4

You want a response that was cut off partway to raise an error before your code parses it.

#### Job 3 of 4 — any other line

Wrong line.

stop_reason says why Claude stopped.

#### Job 3 of 4 — the right lines: `if response.stop_reason != "end_turn":` · `raise RuntimeError(f"judge stopped early: {response.stop_reason}")`

Right line.

Checking how it ended

stop_reason says why Claude stopped, and end_turn means it finished on its own. A value of max_tokens means the response hit its length limit and was cut off partway, so its JSON is incomplete. The code raises an error for anything but end_turn, before json.loads sees broken JSON, and a cut-off case can be retried with a higher max_tokens.

#### Job 4 of 4

You want the verdict to come back with no extra fields.

#### Job 4 of 4 — any other line

Wrong line.

required makes sure both fields come back. Another setting keeps extra ones out.

#### Job 4 of 4 — the right line: `"additionalProperties": False,`

Right line.

The schema

This is a JSON schema written as a Python dict. Both fields are required, with explanation first, and additionalProperties set to False rules out any other field.

### Run the models and grade their answers

Before anything can be graded, you need answers. Run your prompt on every case with each model you're testing, and save every answer to a file. For your own run, use the Claude API model IDs `claude-haiku-5-5`, `claude-sonnet-5-5`, and `claude-opus-5-5`. Meridian ran its extraction prompt on all 50 cases with Claude Haiku 4.5, Claude Sonnet 5, and Claude Opus 5.

**Test the judge once, on cases code can also grade, to see whether the two graders agree.** Meridian's first judge run took only the 10 missing-risk cases, which came to 30 answers across the three models. Their expected answer is `null`, so code could grade them too. Save each verdict next to its answer, so you can check the judge by hand later.

| Model | Correct | Incorrect | Unknown | Agrees with code grader |
| --- | --- | --- | --- | --- |
| Haiku 4.5 | 5 | 5 | 0 | 10/10 |
| Sonnet 5 | 10 | 0 | 0 | 10/10 |
| Opus 5 | 10 | 0 | 0 | 10/10 |

*The judge's first run, on the 10 missing-risk cases, where code could grade too.*

For reports with no risk section, Meridian now has a number for each model where it used to have opinions.

Haiku 4.5's five incorrect answers are all the same kind of mistake, and case r045 shows one.

| In case r045 | Text |
| --- | --- |
| What the report says about a county permit renewal | "the team does not anticipate any issues with the renewal." |
| Haiku 4.5's answer | "County permit renewal window opens next quarter and could impact project continuity if not completed timely." |
| The judge's explanation | "The answer converts this explicitly-reassuring routine note into a top risk, which the rubric says is incorrect. The correct answer would have been null." |

The judge's explanation names the kind of mistake the answer made. That mistake comes from the extraction prompt, which never says what to do when a report names no risk.

### Hand-grade a sample before you trust the judge

The judge agreed with code on all 30 answers, but code could check those anyway. The judge's real job is grading free text, where code can't help. **Before you give it that job, [test that it's reliable](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#grade-your-evaluations).** Two practices help.

1. **Grade a sample yourself.** Grade a handful of saved answers by hand and compare your grades with the judge's verdicts, because [a judge should agree closely with human experts](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents). Where you and the judge disagree, make the rubric clearer and run it again.
2. **Use a judge that didn't write the answers.** It's [generally best to grade with a different model from the one that wrote the output](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#example-evals).

### The bottom line

1. Grade with code where an exact check works, with a judge where two different sentences can both be right, and with people where it comes down to judgment.
2. Write the expected answers down before any model runs, and build a set of cases that looks like production.
3. Give the judge a rubric, a schema its verdict has to match, and the option to say `unknown`.
4. Grade a sample of the judge's work by hand before you trust it.
