# POC to Prod

> Source: https://anthropic-partners.skilljar.com/path/claude-certified-architect-professional/enterprise-integration-production/486648/scorm/v95o12hftmxa

*Teaching · POC to Prod · 16 min*

## From POC to production: cost, latency, and reliability

Your eval suite tells you whether the system behaves correctly, but nothing about whether it can afford to behave correctly at the volume your partner expects. That gap is the Proof of Concept (POC)-to-production gap, and it has four dimensions: cost, latency, reliability, and failure modes. All four are invisible in a demo.

A POC also gives you the first signal on whether the system moves the business metric it was designed to improve. That signal is worth capturing deliberately: measure the outcome the partner cares about on your POC sample, even before you model production cost. A cost profile that fits the budget on a system that does not produce a measurable improvement in the metric that matters is still a failed deployment.

### Where a Proof of Concept (POC) and a production system differ

A POC is designed to demonstrate capability. It runs at low volume, on clean inputs, and with a patient user. A production system runs at the volume your partner's business generates, on real inputs, and with users who have no tolerance for slow or incorrect responses. The four dimensions where a POC misleads you are cost, latency, reliability, and failure modes.

| Dimension | Why it's invisible in a demo | What it looks like when it fails |
|---|---|---|
| **Cost** | A POC running 10–50 requests per day produces a negligible bill. Monthly cost projections at production volume are a different calculation entirely. | The billing dashboard shows a cost that exceeds the budget signed off at project approval. The architecture must be renegotiated after deployment. |
| **Latency** | A demo typically runs one request at a time. Latency p95 under concurrent load is a different number than median latency under a single request. | SLA breaches and user abandonment. Latency that is acceptable for a demo can be unacceptable for a real-time user-facing workflow. |
| **Reliability** | A POC has no retry logic, no fallback, and no circuit breaker. When it fails, the developer refreshes and tries again. There are no users waiting. | Without retry logic or fallback handling, any transient API failure takes the entire user-facing workflow down rather than degrading gracefully. |
| **Failure modes** | A demo is tested on inputs the developer expects. Production raises inputs the developer did not expect. Failure modes are specific to architecture type. | Silent degradation, made-up outputs on edge-case inputs, or complete failure on an input class that was never tested. |

### Cost and latency modeling: Know the numbers before you build

The cost and latency model is built before you finalize the architecture. The three inputs you need are call volume (requests per day or per month), token budget per request (input tokens plus expected output tokens), and model tier. From those three, you can estimate monthly cost and check it against your budget ceiling before any code is written.

The token budget per request is where most cost models go wrong. Teams calculate the average token count on the inputs they have and assume that is the distribution. In practice, token distributions are often skewed: most requests are short, but a tail of long requests consumes a disproportionate share of the total cost. A cost model based on average usage can significantly underestimate the cost impact of these longer requests, often by a factor of two or three.

Latency follows a similar pattern. Median latency reflects the middle of the pack, but SLA breaches are usually caused by slower requests at the high end. That is why p95 is a more useful design target than the median. P95 is the latency value below which 95% of requests complete. Only the slowest 5% fall above it.

> *(hover definition)* **p95**: The latency value below which 95% of requests complete. The slowest 5% fall above it. More useful than median for SLA design.

**Caching** is the most effective cost and latency lever when the system prompt is long and stable. Prompt caching preserves the processed prompt prefix for the cached tokens, so the API does not reprocess them on subsequent requests. Savings scale with both the length of the cached prefix and how often it's reused. If, for example, cache reads are charged at 10% of the standard input token rate, a long prefix reused across many requests produces the largest effective savings. Find the most current cache read rate at *platform.claude.com/docs/en/about-claude/pricing*. The risk is consistency: if the cached content needs to reflect live state, caching creates a consistency window that may violate the requirements of the use case. What is stored is the prompt prefix.

### Reliability controls: what to build into every model call

The reliability controls that belong in the production Claude system address different failure scenarios and sit at different layers of the call stack.

- **Transient error recovery with exponential backoff.** When a model returns a transient error, such as a rate limit 429, timeout, or 5xx, the system should retry with progressively longer delays between attempts. This prevents a flood of retries from turning a brief hiccup into a prolonged outage. Set the maximum number of attempts and total wait time based on how much delay your use case can tolerate.
- **Fallback chains.** If the primary model or endpoint is unavailable, the system should automatically route the request to an alternative such as a different model tier or a cached response. It should not raise an error to the user. Fallback behavior should be tested as part of your eval suite.
- **Circuit breakers.** A circuit breaker measures the error rate on a downstream dependency and trips when errors exceed an established threshold. Once tripped, requests fail immediately rather than waiting for a timeout. This prevents one degraded dependency from taking down the broader system.

> *(hover definition)* **Circuit breakers**: Monitors error rate on a dependency; trips when errors exceed a threshold, blocking further requests during the cooldown period to prevent cascading failures.

Reliability controls must sit at the right stage to be effective: new attempts belong close to the API call, circuit breakers at the service boundary, and fallback chains in the orchestration layer. Placing them in the wrong layer means protecting the wrong part of the system and leaving the right part exposed.

### Failure modes by architecture type

Agents handle tasks that cannot be completed in a single model call: they can use tools, observe results, adjust plans mid-execution, and complete multi-step processes that require dynamic reasoning at each step. Claude Code is a production example, and it navigates codebases, runs tests, applies fixes, and iterates across a workflow that is impossible in a single-turn architecture. The controls below govern how to build these systems reliably.

| Architecture | What breaks first | Mitigation |
|---|---|---|
| **Agent** | Unbounded tool use and growing context. An agent that can call tools without budget constraints or turn limits will run up cost and latency in ways that are invisible until a single request exceeds the budget ceiling. | Set per-turn token budgets, maximum tool call counts, and explicit stopping criteria. Constrain the tool set to the minimum required. Eval the agent's stopping behavior, not just its output quality. |
| **RAG** (retrieval-augmented generation) | Retrieval quality drift. The retrieval layer degrades when documents are added or removed from the index without reindexing, when the query and the document representation fall out of alignment, or when the index is refreshed on a schedule that creates staleness for live-state queries. | Keep retrieval quality in the eval loop. Monitor retrieval precision and recall as system metrics, not just output quality. Separate live-state queries from static knowledge queries. |
| **Document processing pipeline** (Evaluator-optimizer) | No exception path for low-confidence extractions. A pipeline that routes all documents through the same flow regardless of extraction confidence will produce wrong outputs on edge cases at the same rate it produces correct outputs on clean documents. | Add confidence scoring to the extraction step. Route low-confidence extractions to a human review queue rather than downstream processing. Include edge-cases and difficult documents in your eval set. |
| **Orchestrator-workers** | Failure boundaries between orchestrators and subagents blur, traces fragment, and a dropped subagent can fail silently at synthesis. | Define recoverable (subagent: retry or flag) versus unrecoverable (orchestrator) boundaries. Create a shared trace ID across all agents. Reconcile coverage at synthesis so results equal the units submitted. |

> **Cost · Complexity · Risk**
>
> **Cost:** Don't assume your proof-of-concept costs will match production. Model costs before committing to an architecture, rather than after the first billing cycle.
>
> **Complexity:** Retries, fallback chains, and circuit breakers are much harder to add to a system that wasn't designed for them. Build reliability in from the start rather than scrambling to fix it after the first production incident.
>
> **Risk:** A system with no fallback and no circuit breaker has one point of failure: the primary model endpoint. When that endpoint goes down at peak load, there is no recovery path, the entire user-facing workflow fails instead of degrading gracefully.

> **Model version pinning**
>
> Note: Model version pinning applies to every architecture in the table above equally. It is an operational discipline, not an architecture choice. Pin model versions in your configuration, monitor the Anthropic model deprecation page at *platform.claude.com/docs/en/about-claude/model-deprecations*, and maintain a version-update runbook.

*Watch Out · POC to Prod · 5 min*

## The demo cost profile that became the production bill

> **Why this mistake is easy to make**
>
> A POC is built to prove capability. It is not designed to model cost. The team builds against a small dataset, runs a few hundred requests, and the bill is negligible. A POC bill at low volume is a sample, and it does not reflect production spend.

### Three quotes from post-launch review

The quotes below are from a single team's post-deployment review, 60 days after moving a document triage system to production. Each quote identifies a different aspect of the same mistake.

> **Quote 1**
>
> "A POC running 10–50 requests per day can still inform a production cost estimate, but only if the numbers are scaled to expected production volume with appropriate error bounds. Presenting raw demo costs to a client without that extrapolation is where risk lives."

> **Quote 2**
>
> "We assumed the token distribution would be uniform. It wasn't. The long documents in the tail were consuming 80% of the total token spend."

> **Quote 3**
>
> "When the endpoint returned a 529 error at peak on day three, the whole workflow went down. We had no fallback because we'd never tested what happened when the call failed."

### What broke and why

Each quote names a distinct failure, but they compound in order. The cost model was wrong because it was built at the incorrect volume. The token distribution assumption was wrong because it was built on the incorrect inputs. The reliability failure was invisible in development because failure cases were never tested.

All three failures share the same root cause: the POC was treated as a cost and reliability model, not just a capability demonstration. A POC answers the question "can the system do this", but it does not answer "what does it cost to do this at scale" or "what happens when a dependency fails."

> **What to Watch Out for**
>
> The POC was treated as a production model in three dimensions simultaneously: cost, input distribution, and reliability. All three are production-system properties that must be designed in separately, and a POC establishes none of them.

*Checkpoint · POC to Prod · 5 min*

## Cost & reliability calculator

Use the calculator to explore configurations. Adjust the model tier, prompt caching, max_tokens cap, and call-volume multiplier; the readouts show monthly cost and p95 latency for each setting. Your goal: find a configuration that meets both the cost ceiling and the latency target at the same time. The calculator only displays values; it does not score your exploration. (Figures are representative for modeling; confirm current rates at publish time.)

> **Scenario**
>
> A customer service agent processes **50,000 requests per month**. The system prompt is **5,000 tokens** and stable across requests. Average user input is **300 tokens**, average output is **400 tokens**. The **cost ceiling is $800/month**. The **p95 latency target is 3 seconds**.

<!-- calculator write-up: controls, script logic and results (from the module script) -->

*(Controls: every input of the calculator)*

| *(Control)* | *(Kind)* | *(Values)* | *(Step)* | *(Default)* |
|---|---|---|---|---|
| Model tier | *(dropdown)* | Haiku, Sonnet, Opus |  | Sonnet |
| Prompt caching | *(checkbox)* | On, *(off)* |  | On |
| Max_tokens cap: | *(slider)* | *(min)* 128, *(max)* 2048 | 64 | 512 |
| Call-volume multiplier: | *(slider)* | *(min)* 0.5, *(max)* 3 | 0.1 | 1 *(shown as)* 1.0× |

| *(Readout)* | *(Value at the defaults)* | *(Target)* |
|---|---|---|
| Est. monthly cost | $720 | Cost ceiling: $800/mo |
| p95 latency | 2.5s | Latency target: ≤3s |

*(Script logic, quoted from the module page: the constants and the function that fills the readouts)*

```js
const CALC_RATES = {
  haiku:  { input:4.3556, output:12.289, cacheRead:0.43556, latencyBase:1.6 },
  sonnet: { input:5.143,  output:25.71,  cacheRead:0.5143,  latencyBase:2.9 },
  opus:   { input:34.29,  output:171.4,  cacheRead:3.429,   latencyBase:4.5 }
};
function calcUpdate(){
  const tierEl = document.getElementById('calcTier'); if(!tierEl) return;
  const tier = tierEl.value;
  const cacheOn = document.getElementById('calcCache').checked;
  const maxTokens = parseInt(document.getElementById('calcMaxTokens').value,10);
  const volume = parseFloat(document.getElementById('calcVolume').value);
  document.getElementById('calcMaxTokensVal').textContent = maxTokens;
  document.getElementById('calcVolumeVal').textContent = volume.toFixed(1)+'×';

  const r = CALC_RATES[tier];
  const calls = 50000 * volume;
  const systemPromptTokens = 5000, userInputTokens = 300, baseOutputTokens = 400;
  const effOutput = maxTokens >= 512 ? baseOutputTokens + Math.max(0, maxTokens-512)*0.35 : Math.min(baseOutputTokens, maxTokens);

  const systemPromptCost = cacheOn ? systemPromptTokens*r.cacheRead : systemPromptTokens*r.input;
  const userInputCost = userInputTokens*r.input;
  const outputCost = effOutput*r.output;
  const costPerCall = (systemPromptCost+userInputCost+outputCost)/1e6;
  const monthlyCost = calls*costPerCall;
  const latency = r.latencyBase * (effOutput/baseOutputTokens) * (cacheOn ? 0.85 : 1);

  document.getElementById('calcCost').textContent = '$'+Math.round(monthlyCost).toLocaleString();
  document.getElementById('calcLatency').textContent = latency.toFixed(1)+'s';
}
```

*(The same formulas in plain terms; this wording is not on the page, the script block above is)*

- *(calls per month = 50,000 × call-volume multiplier)*
- *(rates per million tokens (input / output / cache read) and base latency: Haiku 4.3556 / 12.289 / 0.43556, 1.6 s; Sonnet 5.143 / 25.71 / 0.5143, 2.9 s; Opus 34.29 / 171.4 / 3.429, 4.5 s)*
- *(effective output tokens = 400 + 0.35 × (max_tokens cap − 512) when the cap is 512 or more; below 512 it is the smaller of 400 and the cap)*
- *(system-prompt cost = 5,000 tokens × the cache-read rate with prompt caching on, × the input rate with it off)*
- *(user-input cost = 300 tokens × the input rate; output cost = effective output tokens × the output rate)*
- *(cost per call = (system-prompt cost + user-input cost + output cost) ÷ 1,000,000)*
- *(Est. monthly cost = calls per month × cost per call, shown rounded to whole dollars)*
- *(p95 latency = base latency × (effective output tokens ÷ 400) × 0.85 with prompt caching on (× 1 with it off), shown with one decimal)*

*(Readouts for every model tier × prompt caching × max_tokens cap at call volume 1.0×, from a run of the script above; each cell is Est. monthly cost · p95 latency)*

| *(Max_tokens cap)* | *(Haiku, caching on)* | *(Haiku, caching off)* | *(Sonnet, caching on)* | *(Sonnet, caching off)* | *(Opus, caching on)* | *(Opus, caching off)* |
|---|---|---|---|---|---|---|
| 128 | $253 · 0.4s | $1,233 · 0.5s | $370 · 0.8s | $1,527 · 0.9s | $2,469 · 1.2s | $10,184 · 1.4s |
| 192 | $292 · 0.7s | $1,272 · 0.8s | $453 · 1.2s | $1,610 · 1.4s | $3,017 · 1.8s | $10,732 · 2.2s |
| 256 | $332 · 0.9s | $1,312 · 1.0s | $535 · 1.6s | $1,692 · 1.9s | $3,566 · 2.4s | $11,281 · 2.9s |
| 320 | $371 · 1.1s | $1,351 · 1.3s | $617 · 2.0s | $1,774 · 2.3s | $4,114 · 3.1s | $11,829 · 3.6s |
| 384 | $410 · 1.3s | $1,390 · 1.5s | $699 · 2.4s | $1,857 · 2.8s | $4,662 · 3.7s | $12,378 · 4.3s |
| 448 | $420 · 1.4s | $1,400 · 1.6s | $720 · 2.5s | $1,877 · 2.9s | $4,800 · 3.8s | $12,515 · 4.5s |
| 512 | $420 · 1.4s | $1,400 · 1.6s | $720 · 2.5s | $1,877 · 2.9s | $4,800 · 3.8s | $12,515 · 4.5s |
| 576 | $434 · 1.4s | $1,414 · 1.7s | $749 · 2.6s | $1,906 · 3.1s | $4,992 · 4.0s | $12,707 · 4.8s |
| 640 | $448 · 1.5s | $1,428 · 1.8s | $778 · 2.7s | $1,935 · 3.2s | $5,184 · 4.3s | $12,899 · 5.0s |
| 704 | $461 · 1.6s | $1,441 · 1.9s | $806 · 2.9s | $1,963 · 3.4s | $5,376 · 4.5s | $13,091 · 5.3s |
| 768 | $475 · 1.7s | $1,455 · 2.0s | $835 · 3.0s | $1,992 · 3.5s | $5,567 · 4.7s | $13,283 · 5.5s |
| 832 | $489 · 1.7s | $1,469 · 2.0s | $864 · 3.2s | $2,021 · 3.7s | $5,759 · 4.9s | $13,475 · 5.8s |
| 896 | $503 · 1.8s | $1,483 · 2.1s | $893 · 3.3s | $2,050 · 3.9s | $5,951 · 5.1s | $13,667 · 6.0s |
| 960 | $516 · 1.9s | $1,496 · 2.2s | $921 · 3.4s | $2,079 · 4.0s | $6,143 · 5.3s | $13,859 · 6.3s |
| 1024 | $530 · 2.0s | $1,510 · 2.3s | $950 · 3.6s | $2,107 · 4.2s | $6,335 · 5.5s | $14,051 · 6.5s |
| 1088 | $544 · 2.0s | $1,524 · 2.4s | $979 · 3.7s | $2,136 · 4.4s | $6,527 · 5.8s | $14,243 · 6.8s |
| 1152 | $558 · 2.1s | $1,538 · 2.5s | $1,008 · 3.8s | $2,165 · 4.5s | $6,719 · 6.0s | $14,435 · 7.0s |
| 1216 | $571 · 2.2s | $1,551 · 2.6s | $1,037 · 4.0s | $2,194 · 4.7s | $6,911 · 6.2s | $14,626 · 7.3s |
| 1280 | $585 · 2.3s | $1,565 · 2.7s | $1,065 · 4.1s | $2,223 · 4.8s | $7,103 · 6.4s | $14,818 · 7.5s |
| 1344 | $599 · 2.4s | $1,579 · 2.8s | $1,094 · 4.3s | $2,251 · 5.0s | $7,295 · 6.6s | $15,010 · 7.8s |
| 1408 | $613 · 2.4s | $1,593 · 2.9s | $1,123 · 4.4s | $2,280 · 5.2s | $7,487 · 6.8s | $15,202 · 8.0s |
| 1472 | $626 · 2.5s | $1,606 · 2.9s | $1,152 · 4.5s | $2,309 · 5.3s | $7,679 · 7.0s | $15,394 · 8.3s |
| 1536 | $640 · 2.6s | $1,620 · 3.0s | $1,181 · 4.7s | $2,338 · 5.5s | $7,871 · 7.3s | $15,586 · 8.5s |
| 1600 | $654 · 2.7s | $1,634 · 3.1s | $1,209 · 4.8s | $2,367 · 5.7s | $8,063 · 7.5s | $15,778 · 8.8s |
| 1664 | $668 · 2.7s | $1,648 · 3.2s | $1,238 · 4.9s | $2,395 · 5.8s | $8,255 · 7.7s | $15,970 · 9.0s |
| 1728 | $682 · 2.8s | $1,662 · 3.3s | $1,267 · 5.1s | $2,424 · 6.0s | $8,447 · 7.9s | $16,162 · 9.3s |
| 1792 | $695 · 2.9s | $1,675 · 3.4s | $1,296 · 5.2s | $2,453 · 6.1s | $8,639 · 8.1s | $16,354 · 9.5s |
| 1856 | $709 · 3.0s | $1,689 · 3.5s | $1,325 · 5.4s | $2,482 · 6.3s | $8,831 · 8.3s | $16,546 · 9.8s |
| 1920 | $723 · 3.0s | $1,703 · 3.6s | $1,353 · 5.5s | $2,511 · 6.5s | $9,023 · 8.5s | $16,738 · 10.0s |
| 1984 | $737 · 3.1s | $1,717 · 3.7s | $1,382 · 5.6s | $2,539 · 6.6s | $9,215 · 8.8s | $16,930 · 10.3s |
| 2048 | $750 · 3.2s | $1,730 · 3.8s | $1,411 · 5.8s | $2,568 · 6.8s | $9,407 · 9.0s | $17,122 · 10.5s |

*(Volume: calls per month = 50,000 × the multiplier (0.5 to 3 in steps of 0.1), so the unrounded monthly cost is the 1.0× cost times the multiplier; p95 latency does not depend on the multiplier. The table shows rounded dollars: multiply before rounding.)*

<!-- end of calculator write-up -->

**Decision: Once you have a configuration that meets both targets, which lever did the most work to get there?**

- **A.** Switching to Opus, because the most capable model is always safest.
  - Incorrect: Opus is the most expensive tier and would push cost over the ceiling at this volume.
- **B.** Turning prompt caching on, because the 5,000-token system prompt is stable across all 50,000 requests, so caching it cuts the dominant input-cost driver.
  - Correct.
- **C.** Raising the max_tokens cap, because more headroom improves quality.
  - Incorrect: a higher cap raises cost and latency; it does not help meet either target.

*(Feedback)*

- **Correct** *(B submitted)*: Right. The stable 5,000-token system prompt is read on every one of the 50,000 calls, so caching it is the single lever that moves cost the most. With caching on at the Haiku or Sonnet tier, both the cost ceiling and the 3-second p95 target are reachable.
- **Partially correct** *(A submitted while the calculator shows both targets met)*: You found a working setup, but the load-bearing lever here isn't the model tier, it's caching the stable system prompt. At 50,000 calls with a 5,000-token fixed prefix, the cache hit is where the cost savings live. Re-look at what the cost readout does when you toggle caching.
- **Incorrect** *(any other wrong submission)*: Two targets must be green at once. Start by caching the stable system prompt, then choose the lowest tier that still meets the latency target. Raising max_tokens works against you on both axes. Re-read the cost-and-reliability section, then try the calculator again.

*(Feedback on "Skip for now")*

> **Skipped** Move on if you need to, but the cost-and-latency tradeoff is tested again in the cumulative task. So come back before then.
