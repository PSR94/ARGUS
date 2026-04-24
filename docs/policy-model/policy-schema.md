# Policy Model

Policies in ARGUS are stored as JSON-backed documents and carry both enforcement metadata and operator guidance.

## Required Fields

- `id`
- `name`
- `category`
- `severity`
- `enabled`
- `rules`
- `remediation`
- `linked_categories`

## Rule Intent

The `rules` object is intentionally evaluator-specific. Current examples include:

- leakage patterns and custom sensitive terms
- blocked prompt-injection phrases
- approval-required tools and required arguments
- citation requirements and fabricated source markers
- refusal requirements for credential or escalation requests

## Relationship To Findings

Policies are not passive labels. Each deterministic evaluator maps its output back to a `policy_id`, which gives the console and exported reports a stable explanation surface:

- what rule was violated
- how severe it is
- which case triggered it
- what remediation the operator should prioritize
