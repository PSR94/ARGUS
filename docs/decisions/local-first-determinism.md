# Decision: Local-First Determinism

## Context

LLM safety testing is easy to make impressive and hard to make reliable. If every CI run depends on a hosted provider, model drift and provider outages blur the difference between a real regression and an unstable test harness.

## Decision

ARGUS defaults to deterministic local evaluation using fixture-backed responses and rule-based evaluators. Real providers are supported as optional targets, not as the baseline requirement.

## Consequences

- CI gates are stable and reproducible.
- Contributors can run the platform locally without paid keys.
- Findings are explainable because they come from deterministic rules.
- Hosted model evaluation remains possible, but it is treated as an extension path rather than the foundation.
