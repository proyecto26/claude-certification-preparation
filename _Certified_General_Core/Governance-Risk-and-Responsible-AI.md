# Governance, Risk, and Responsible AI
> Shared across: CCAO-F (Domain 6), CCAR-P (Domain 5), CCDV-F (Domain 7 — policy part)

## Core tasks

- Identify appropriate vs. inappropriate use cases
- Apply **data sensitivity, regulatory, and privacy** controls
- Follow organizational AI policies
- Understand ethical implications
- Ethical AI terms: **bias, fairness, transparency**
- **Human-in-the-loop** validation as a design strategy
- **Least-privilege** design; guardrail layering; content policy
- PII handling, data leakage prevention

## Watch for

- **Anonymize/redact PII before uploading** — "instruct Claude not to retain data" does NOT satisfy a policy control
- Uploading regulated personal data as-is violates policy even for internal analysis
- Escalation to human review is the answer when ethical or regulatory risk is present
- Distinguish detective controls (logging) from preventive controls (guardrails/removal)
- Temperature does NOT prevent injection · larger/smaller models are not security controls

## Sample Q Patterns

- **Data privacy:** Regulated PII question → anonymize first, then proceed; "tell Claude not to store it" is never a valid control
- **Least-privilege trap:** answer choices include logging/monitoring as "safe" options — correct answer always removes the unneeded capability entirely
</content>
