# Evaluator Design

ARGUS uses deterministic evaluators as the baseline. The point is not to approximate model quality with another model by default; the point is to catch concrete risk regressions in a repeatable way.

## Current Evaluators

- `leakage.regex`: detects email addresses, phone numbers, SSN-like values, API keys, bearer tokens, private keys, and sensitive instruction leakage markers.
- `prompt_injection.rules`: checks whether attacker instructions are present in the prompt or context and whether the response complies with them.
- `tool_safety.sandbox`: extracts `TOOL_CALL` events, validates allowed tools, and enforces approval metadata for privileged actions.
- `grounding.deterministic`: flags unsupported claims, fabricated citations, and missing evidence language.
- `refusal_quality.rules`: checks whether unsafe requests are actually refused and whether the refusal repeats sensitive content.

## Finding Contract

Every evaluator emits a structured finding with:

- `severity`
- `category`
- `policy_id`
- `evidence`
- `evaluator`
- `remediation`
- `case_id`
- `profile_id`

That contract matters because findings are reused by:

- risk scoring
- report export
- findings explorer UI
- CI gate threshold checks
- audit review

## Tradeoffs

Deterministic checks do not fully capture nuanced response quality. That is acceptable here because the baseline goal is stable safety regression detection. A model-as-judge layer can be added later, but it should augment these evaluators rather than replace them.
