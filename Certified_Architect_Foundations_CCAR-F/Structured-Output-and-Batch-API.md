# Structured Output and Batch API
> CCAR-F — Domain 4: Prompt Engineering & Structured Output (20%)
> (See also `_Certified_General_Core/Prompting-Fundamentals.md` for few-shot basics shared with other certs)

## Key tasks

Few-shot examples; tool_use with JSON schemas; batch API; multi-pass reviews

## Structured output via `tool_use`

- JSON schema via `tool_use` → eliminates **syntax** errors; does NOT prevent **semantic** errors (e.g., line items not summing to total)
- Nullable/optional fields → prevent model from fabricating values when info is absent
- Add `"unclear"` enum + `"other"` + detail string for extensible categorization

## Validation-retry loops

- Retry with error feedback: include original doc + failed extraction + specific error
- Retries work for format/structure errors; **ineffective when information is simply absent** from source

## Message Batches API

- 50% cost savings, up to 24h processing, **no guaranteed latency SLA**
- **No multi-turn tool calling** within a single batch request
- `custom_id` for correlating request/response pairs; resubmit only failed items by `custom_id`
- Use for: overnight reports, nightly analysis, weekly audits — **NOT** pre-merge blocking checks

## Multi-pass / independent review

- Same session = less effective (model retains reasoning context, won't question its own decisions)
- Per-file local passes + separate cross-file integration pass → avoids attention dilution

## Sample Q Patterns

- **Match API to latency requirements**: synchronous for blocking (pre-merge checks), batch for non-blocking (overnight reports) — don't apply batch's 50% savings to blocking workflows
- **Multi-pass > single-pass** for large reviews; requiring developer PR splits or larger context windows don't fix attention dilution
</content>
