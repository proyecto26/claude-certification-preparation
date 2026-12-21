# Evals in production: CI, batch, and drift

> Source: https://academy.claude.com/courses/introduction-to-evals/evals-in-production · 10 min

### Video: Evals in production: CI, batch, and drift

<!-- visual at 00:03 skipped: disclaimer card "Demo recorded August 2026 on Haiku 4.5, Sonnet 5 and Opus 5. Meridian Engineering Consultancy and everyone in it are fictional." -->

<!-- visual at 00:09 skipped: title card "Evals in production: CI, batch, and drift" -->

Evaluations can save you time and money in more places than just your bill.

<!-- visual at 00:12 skipped: preview of two later screens, the batch terminal of 00:57 and the pull-request comment of 01:30 -->

An evaluation that blocks a bad merge and catches drift is infrastructure.

<!-- diagram from video at 00:18 -->
*(on screen at 00:18: dark line chart tagged "illustrative": a blue line of nightly points inside a shaded band around a dashed baseline, then a steep drop marked with red points; the cursor opens a tooltip on the first red point)*

- "⚠ 2σ alert — night 27"
- Tooltip: "Night 27" · "sampled accuracy 94.2%" · "baseline 99.3% ± 2σ" · "⚠ 2-sigma alert"

<!-- visual at 00:21 skipped: section card "Gate the merge" -->

Any pull request that touches a prompt file triggers the evaluation and the score gates the merge.

<!-- diagram from video at 00:24 -->
*(on screen at 00:24: card "The score gates the merge" with a small flow; the "EVAL" box has a dashed outline)*

```mermaid
flowchart LR
    P["PR touches prompts/"] --> E["EVAL<br/>threshold 0.88"]
    E --> M["✓ merge"]
    E --> B["✗ blocked"]
```

Here's the workflow that runs on every pull request.

<!-- diagram from video at 00:33 -->
*(on screen at 00:33: editor tab `eval.yml` (`.github > workflows > eval.yml`), scrolled from line 1 to line 50 while the steps are explained. This on-screen file is longer than the workflow printed in the lesson notes below: it has comments, a one-line `gh pr comment` and an `echo` in the last step)*

```yaml
# Gate the merge: every PR runs the smoke eval and the score gates the merge.
#
# No `paths:` filter on purpose. Scoping it to prompts/** looks tidier and
# skips the run that matters most: a PR reverting a bad prompt change has an
# empty net diff against the base, so the filter matches nothing, no run is
# queued, and the fix lands ungated.
name: Prompt eval

on:
  pull_request:

jobs:
  eval:
    name: Evaluate prompts
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pull-requests: write
    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip

      - run: pip install -r requirements.txt

      - name: Run the smoke suite
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        # Failed cases are a result, not a broken step: eval.py exits 0 and
        # ci/report.py does the grading below. A non-zero exit here means a
        # real error (bad config, no API key), and fails the job.
        run: python eval.py --suite smoke --output ci-results.json

      - name: Score the run
        id: eval
        run: python ci/report.py ci-results.json

      - name: Post the results on the PR
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: gh pr comment ${{ github.event.pull_request.number }} --body-file comment.md

      - name: Gate the merge
        if: steps.eval.outputs.passed != 'true'
        run: |
          echo "Scored ${{ steps.eval.outputs.score }}% — below the ${{ steps.eval.outputs.threshold }}% threshold."
          exit 1
```

Any eval framework that runs in CI does the same job and will drive it from the CLI. The way it works is that on a pull request, we will run our evaluation script. It will then score the results and put them in a JSON file here.

It will post the results as a GitHub comment. And then depending on if it passed or failed, it will gate the merge.

<!-- visual at 00:55 skipped: section card "Run at scale" -->

For running things at scale, make sure you're using the batch API.

<!-- diagram from video at 00:57 -->
*(on screen at 00:57: terminal `~/meridian-evals`, branch `video-4`; the cursor moves along the three pricing lines; caption "Prices as of August 2026 · claude.com/pricing")*

```text
❯ python batch_run.py --resume msgbatch_01NwLVdmNCTzQ4JSBuRTjTAr
ANTHROPIC_API_KEY is set and takes precedence over the SDK's profile / federation auto-discovery; unset ANTHROPIC_API_KEY to use the auto-discovered credential.
Batch ended: 150 succeeded, 0 errored.
                    Meridian eval — Batch API (msgbatch_01NwLVdmNCTzQ4JSBuRTjTAr)
┌───────────┬─────────┬───────────────┬──────────────┬─────────┬───────────┬─────────┬────────────────┐
│ Model     │ Typical │ Multi-project │ Missing-risk │ Overall │ Truncated │    Cost │ Cost / correct │
├───────────┼─────────┼───────────────┼──────────────┼─────────┼───────────┼─────────┼────────────────┤
│ Haiku 4.5 │     97% │          100% │         100% │     98% │         0 │ $0.0468 │        $0.0010 │
│ Opus 5    │    100% │          100% │         100% │    100% │         0 │ $0.3432 │        $0.0069 │
│ Sonnet 5  │    100% │          100% │         100% │    100% │         0 │ $0.1301 │        $0.0026 │
└───────────┴─────────┴───────────────┴──────────────┴─────────┴───────────┴─────────┴────────────────┘
Accuracy floor: 90% — decision rule: cheapest model that clears it.

Batch API pricing — half price on both input and output:
  claude-haiku-4-5: sync $0.0468  →  batch $0.0234
  claude-opus-5: sync $0.3432  →  batch $0.1716
  claude-sonnet-5: sync $0.1301  →  batch $0.0650
```

You get half the price of both the input and the output tokens. And nothing about your evaluation requires another person to get an immediate response. So just doing this saves you on a lot of dollars while just maybe having to wait just a little bit longer.

<!-- visual at 01:16 skipped: section card "Let’s watch the loop" -->

An engineer at Meridian engineer and consultancy, our fictional company, edits the extraction prompt and opens a pull request.

<!-- diagram from video at 01:18 -->
*(on screen at 01:18: GitHub pull request, "Files changed" view of `prompts/extract_v2.txt`; the pull request removes the no-risk instructions (red lines) and puts back the old last line (green line); the long removed line runs off the right edge after "and no")*

```diff
@@ -7,11 +7,7 @@ Return a JSON object with exactly these fields:
 - "schedule_status": one of "on_track", "at_risk", "delayed"
 - "top_risk": the top risk for the period, as a single sentence
 
-If the report does not state the top risk, output top_risk: null.
-Do not infer. Quote the sentence that establishes the top risk
-inside <source>...</source> tags before emitting JSON.
-
-Return the <source> tags (or <source>none</source> when no risk is stated), then the JSON object, and no
+Return only the JSON object, no other text.
 
 Report:
 
```

So our smoke evaluation runs and fails at 80% against our 88% threshold.

<!-- diagram from video at 01:30 -->
*(on screen at 01:30: the pull request's conversation: under the commit "Simplify extraction prompt" a comment by `github-actions` (Bot); the account that opened the pull request is not transcribed)*

- "Prompt eval — 80% (8/10 cases passed)"
- "❌ Below the 88% threshold — this prompt change breaks cases the suite covers."
- "Prompt: `prompts/extract_v2.txt` · 10 stratified smoke cases on Haiku 4.5"

| Case | Why it failed |
| --- | --- |
| r041 (missing_risk) | top_risk: expected null, got an invented risk |
| r042 (missing_risk) | top_risk: expected null, got an invented risk |

So the red X blocks the merge and the PR comment shows which case is broke. Hmm. Making the eval a required check is what turns that red X into a real block.

<!-- diagram from video at 01:33 -->
*(on screen at 01:33: the same pull request page (title "Simplify extraction prompt", state "Open"), scrolled to the merge box under the comment; the merge button is greyed out)*

- "All checks have failed" · "1 failing check"
- "❌ Prompt eval / Evaluate prompts (pull_request)" · "Failing after 1m" · "Required"
- "Merge pull request" (disabled) · "You can also merge this with the command line. View command line instructions."

If we add one clarifying line in the prompt, let's go ahead and push and see if that works.

<!-- diagram from video at 01:45 -->
*(on screen at 01:45: editor `extract_v2.txt — meridian-evals` (`prompts > extract_v2.txt`), the prompt with the no-risk instructions back in place, lines 1–19)*

```text
You are extracting structured data from a Meridian Engineering monthly project report.

If the report covers multiple projects, extract from the primary engagement (the first project presented).

Return a JSON object with exactly these fields:
- "project_id": the project identifier (e.g. "MER-1234")
- "schedule_status": one of "on_track", "at_risk", "delayed"
- "top_risk": the top risk for the period, as a single sentence

If the report does not state the top risk, output top_risk: null.
Do not infer. Quote the sentence that establishes the top risk
inside <source>...</source> tags before emitting JSON.

Return the <source> tags (or <source>none</source> when no risk is stated), then the JSON object, and no other text.

Report:

{{report}}
```

The suite passes and the merge on blocks.

<!-- diagram from video at 01:48 -->
*(on screen at 01:48: the pull request again after the push: a new `github-actions` comment, the merge box with a green "Merge pull request" button, and after the click the confirm form)*

- "Prompt eval — 100% (10/10 cases passed)"
- "✅ Clears the 88% threshold."
- "Prompt: `prompts/extract_v2.txt` · 10 stratified smoke cases on Haiku 4.5"
- "All checks have passed" · "1 successful check"
- "✓ Prompt eval / Evaluate prompts (pull_request)" · "Successful in 1m"
- "No conflicts with base branch" · "Merging can be performed automatically."
- "Merge pull request" (green button) · "You can also merge this with the command line. View command line instructions."
- "Commit message" "Merge pull request #2" · "Extended description" "Simplify extraction prompt"

So a quick 10-minute fix, and that bad prompt, well, it never reached a customer.

<!-- visual at 01:55 skipped: section card "Catch drift" -->

The offline suite has a blind spot here. It only contains the world as of the day that you built it. Production drifts. A new client starts submitting reports in a new format that your suite has never seen, and your continuous integration stays green while your accuracy slowly falls.

<!-- diagram from video at 01:58 -->
*(on screen at 01:58: card with two rows of squares: five grey squares in the first row; four grey squares and one empty red-outlined square in the second row)*

- "Your suite is frozen. Production moves."
- "YOUR EVAL SET · BUILT IN MARCH" (first row)
- "PRODUCTION · TODAY" (second row)
- "✓ CI green" "while accuracy falls"

The fix here is called continuous sampling.

<!-- diagram from video at 02:18 -->
*(on screen at 02:18: card "Sample production nightly"; four pills appear one below the other while they are named, then a line from the last pill back up to the first, labelled "back into the suite")*

```mermaid
flowchart TD
    T["1–5% of live traffic"] --> J["re-grade with an LLM judge"]
    J --> A["alert at −2σ from baseline"]
    A --> F["failure becomes a case"]
    F -->|"back into the suite"| T
```

Take 1-5% of the live traffic, regrade it nightly with an LLM judge, and alert when the score drops more than two standard deviations below the trailing baseline. And then you close the loop here.

Every sample's failure becomes a case in the offline set. And so production finds the blind spots here, and the suite will eventually absorb them.

<!-- visual at 02:37 skipped: recap transition, a quick montage of earlier screens (the failing and the passing pull request, the merge form, the batch pricing lines, the sampling loop) -->

Gate merges in your GitHub repositories with the full suite on-prompt changes and a smoked subset everywhere else.

Bash the big runs at half the price, sample production nightly, alert on the two Sigma drops, and feed failures back into the suite.

<!-- visual at 02:54 skipped: end card "claude.com/courses" -->

### Lesson notes

An eval still has work to do after launch. On every pull request, it catches a prompt change that breaks cases before a customer gets a wrong answer. It also grades live traffic to catch drift, a slow drop in accuracy that comes as real inputs change.

*The demo in this video was recorded in August 2026. It ran on Claude Haiku 4.5, Claude Sonnet 5, and Claude Opus 5. Results will differ on newer models: the current Haiku is Claude Haiku 5.5, and Sonnet and Opus have 5.5 versions too. Each lesson's demo is a separate eval run, so its scores and costs won't match those in other lessons.*

**Your eval still runs after launch, because two things keep changing.** Your team will edit the prompt, and an edit can break answers that were right. Real inputs change too, until they stop looking like the ones you tested. So the eval runs on every edit before it ships, and on live traffic after.

This lesson follows Meridian, a fictional engineering consultancy whose prompt reads each monthly project report and returns three fields: the project ID, the schedule status, and the top risk. Meridian's eval has 50 cases. Each case is a report plus the answer you expect for it, and all 50 together make up the full suite.

These four steps keep Meridian's eval working after launch:

1. Run a few cases on every pull request.
2. Keep a pull request from merging until it passes.
3. Run the full suite as one batch.
4. Grade a sample of live traffic every night.

### Run a few cases on every pull request

**Add a workflow to CI, short for continuous integration, and have it run on each pull request.** The workflow runs a smoke eval, which takes few enough of the full suite's cases to finish while you wait. Its score passes or fails a check on the pull request. Meridian picks 10 of its 50 cases to cover every kind of report, and in the August 2026 demo they ran on Claude Haiku 4.5 in about a minute.

The threshold is the lowest passing score, and Meridian's is 88%, so nine of the ten cases have to succeed. The workflow does four tasks, in this order:

1. Run the eval script and save what it returns as JSON.
2. Score those results against the threshold.
3. Comment on the pull request with the results.
4. Fail the check if the score is below the threshold.

Meridian uses GitHub Actions for this, but any CI system able to run your eval script can do the same four tasks. The file itself is in the box below.

Exercise: given a CI workflow file line by line, the learner selects which line performs each stated job, with hints on wrong picks and explanations once right. It teaches how a workflow file's parts map to tasks like triggering, running, scoring, and gating an eval.

This is Meridian's workflow file. Select the line that does this job.

Job 1 of 6

You want to run only the ten smoke cases and save the results.

```yaml
name: Prompt eval

on:
  pull_request:

jobs:
  eval:
    name: Evaluate prompts
    runs-on: ubuntu-latest
    permissions:
      contents: read
      pull-requests: write
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
          cache: pip
      - run: pip install -r requirements.txt

      - name: Run the smoke suite
        env:
          ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}
        run: python eval.py --suite smoke --output ci-results.json

      - name: Score the run
        id: eval
        run: python ci/report.py ci-results.json

      - name: Post the results on the PR
        env:
          GH_TOKEN: ${{ secrets.GITHUB_TOKEN }}
        run: >
          gh pr comment ${{ github.event.pull_request.number }}
          --body-file comment.md

      - name: Gate the merge
        if: steps.eval.outputs.passed != 'true'
        run: exit 1
```

Next job

Start over

*(interactive: all states captured from the page)*

#### Job 1 of 6 — any other line

Wrong line.

The eval script takes the suite's name as a flag.

#### Job 1 of 6 — the right lines: `- name: Run the smoke suite` · `env:` · `ANTHROPIC_API_KEY: ${{ secrets.ANTHROPIC_API_KEY }}` · `run: python eval.py --suite smoke --output ci-results.json`

Right line.

Run the smoke suite

The step "Run the smoke suite" picks the ten cases with --suite smoke, saves results to ci-results.json, and reads the API key from the repository's secrets. A failed case is just a result, not a fault, so the script finishes cleanly anyway. An error here points to a real problem, like a missing key.

#### Job 2 of 6

You want a score below the threshold to fail the check.

#### Job 2 of 6 — any other line

Wrong line.

A step that exits with an error fails its job.

#### Job 2 of 6 — the right lines: `- name: Gate the merge` · `if: steps.eval.outputs.passed != 'true'` · `run: exit 1`

Right line.

Gate the merge

The step "Gate the merge" is skipped unless the scoring step reported a fail. Its exit 1 fails the job, and a failed job shows up as a failed check.

#### Job 3 of 6

You want every pull request to start the workflow.

#### Job 3 of 6 — any other line

Wrong line.

A workflow's on: key says what starts it.

#### Job 3 of 6 — the right lines: `on:` · `pull_request:`

Right line.

Run on every pull request

Nothing sits under pull_request:, so every pull request starts the workflow. Leave it that way once the check is required, because a workflow skipped by a path filter leaves its check pending, blocking the merge.

#### Job 4 of 6

You want the workflow to be allowed to comment on the pull request.

#### Job 4 of 6 — any other line

Wrong line.

The file grants what the job may do under permissions.

#### Job 4 of 6 — the right line: `pull-requests: write`

Right line.

Post the results

The step "Post the results on the PR" uses the gh command to add comment.md to the pull request as a comment. That only works because the file grants pull-requests: write under permissions.

#### Job 5 of 6

You want the machine to have everything the eval depends on before the eval runs.

#### Job 5 of 6 — any other line

Wrong line.

The eval's dependencies are listed in requirements.txt.

#### Job 5 of 6 — the right line: `- run: pip install -r requirements.txt`

Right line.

The job and its set-up

The workflow has one job, which runs on a fresh Linux machine. That job gets a copy of the code, sets up Python, and adds everything the eval depends on.

#### Job 6 of 6

You want the results scored against the threshold.

#### Job 6 of 6 — any other line

Wrong line.

The threshold is in ci/report.py.

#### Job 6 of 6 — the right lines: `- name: Score the run` · `id: eval` · `run: python ci/report.py ci-results.json`

Right line.

Score the run

The 88% threshold is in ci/report.py, not this file. The step "Score the run" runs it to score the results, write comment.md, and report whether the run passed, and the final step reads that through this step's id.

### Keep a pull request from merging until it passes

**Turn on a branch protection rule that makes the smoke eval a [required check](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches#require-status-checks-before-merging), one that must pass before a pull request can merge.** The rule belongs to the branch, not the workflow file, and without it a red X is just a warning.

At Meridian, an engineer opens a pull request called "Simplify extraction prompt" that drops two rules. One told Claude to return `null` when a report gives no top risk, and the other had Claude quote the line the risk comes from before answering.

The run scores 80%, below the 88% threshold. Both failures are missing-risk cases, reports that have no risk section, so each should have come back `null`, but Claude named a risk anyway.

![A github-actions comment on the pull request: Prompt eval at 80%, 8 of 10 cases passed, below the 88% threshold, with the two failing missing-risk cases listed](images/cc87d057f262.png)

*The smoke eval scores 80% and falls short of the 88% threshold, because in two missing-risk cases Claude named a risk the report never gives.*

The red check keeps the merge button grey, and its comment shows the engineer which cases broke: r041 and r042. Once the prompt is fixed and pushed, the check goes green and the merge can go ahead, so no customer ever saw the broken prompt.

![The same pull request after the fix: Prompt eval at 100%, all checks have passed, and the merge button is enabled](images/fa95b27cd7b5.png)

*After the fix every case passes at 100%, so the merge is no longer blocked.*

### Run the full suite as one batch

**Run the full suite [whenever you change the prompt or the model](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents), and send it through the [Batch API](https://platform.claude.com/docs/en/build-with-claude/batch-processing).** The August 2026 demo compared Haiku 4.5, Claude Sonnet 5, and Claude Opus 5, so its batch held 150 requests, all 50 cases for each. The Batch API runs them all for [half the usual price for input and output tokens](https://platform.claude.com/docs/en/about-claude/pricing#batch-processing), and you collect the answers later, [usually within the hour](https://platform.claude.com/docs/en/build-with-claude/batch-processing#message-batches-api).

| Model | Standard price | Batch API price |
| --- | --- | --- |
| Haiku 4.5 | $0.0468 | $0.0234 |
| Sonnet 5 | $0.1301 | $0.0650 |
| Opus 5 | $0.3432 | $0.1716 |

*Standard and Batch API prices for one pass through Meridian's 50 cases on each model, as of August 2026. [Today's prices](https://claude.com/pricing).*

[Batch the requests no one waits on, and use standard ones where someone does](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence#batch-work-that-can-wait). Only the smoke eval, which a merge waits on, stays on `client.messages.create(...)`.

The eval script needs two changes.

**Label each request with a `custom_id`.** [Results can arrive in any order](https://platform.claude.com/docs/en/build-with-claude/batch-processing#best-practices-for-effective-batching), so you match them by this label, and it has to be unique in the batch. Each case goes to every model you compare, so join the case ID to the model, as in `r041_claude-haiku-5-5` for a run on Claude Haiku 5.5, the current Haiku.

```python
batch = client.messages.batches.create(
    requests=[
        {
            "custom_id": f"{case['id']}_{model}",
            "params": {
                "model": model,
                "max_tokens": 1024,
                "messages": [{"role": "user", "content": case["prompt"]}],
            },
        }
        for model in MODELS
        for case in CASES
    ]
)
```

If you run this on Claude Haiku 5.5, leave room for thinking. [Thinking tokens count toward `max_tokens`](https://platform.claude.com/docs/en/models/haiku-5-5/migration-guide), so a small `max_tokens` can stop a request after a `thinking` block and before any text.

**Read `request_counts` before you score.** It counts how many requests ended each way, which shows when a run came back short. [A batch not done within 24 hours expires](https://platform.claude.com/docs/en/build-with-claude/batch-processing#batch-limitations), and [an expired request costs nothing but has no answer](https://platform.claude.com/docs/en/build-with-claude/batch-processing#retrieving-batch-results).

```python
batch = client.messages.batches.retrieve(batch.id)
print(batch.request_counts)

answers = {}
for result in client.messages.batches.results(batch.id):
    if result.result.type == "succeeded":
        answers[result.custom_id] = result.result.message
```

### Grade a sample of live traffic every night

**Grade a small sample of live traffic, the real requests your app handles, every night.** The full suite only knows the reports you had when you built it, so if a new client starts sending reports in a format none of your cases covers, your CI stays green as the answers get worse. That slow loss of accuracy is drift.

Here's how:

1. **Sample.** Pick out between 1 and 5% of live traffic.
2. **Grade the sample with an [LLM judge](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests#grade-your-evaluations).** That's a second model that scores each answer against a rubric of written rules, using only the report, Claude's answer, and the rubric, so it doesn't need expected answers, which live traffic lacks. Still, [read a few answers yourself now and then](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#how-evals-fit-with-other-methods-for-a-holistic-understanding-of-agents), because a judge needs checking by a person too.
3. **Alert only on a real drop.** That's a night's score more than two standard deviations below the trailing baseline, the average of recent nights. Two standard deviations is a bigger change than a normal night brings.
4. **Make a case of each answer the judge marks incorrect.** Write its expected answer, then add the case to the full suite, because [cases from real failures](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents#collect-tasks-for-the-initial-eval-dataset) keep the suite close to real use.

Live traffic shows you what the full suite misses, and each failure you add narrows that gap. Treat the 1 to 5% and the two standard deviations as starting points to tune for your own traffic.

### The bottom line

1. Have a smoke eval run on each pull request, and let its score pass or fail the check.
2. Make that check required, so a low score really does stop the merge.
3. Run the full suite as a batch, which costs half as much, because no one is waiting for it.
4. Grade a nightly sample of live traffic, alert when the score drops further than usual, and turn every failure into a new case in the full suite.
