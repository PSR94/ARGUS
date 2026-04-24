# Eval Flow

The README carries the high-level Mermaid diagrams. This note anchors the same flow in prose so the docs remain useful outside the rendered README.

## Execution Sequence

1. Select profile, suites, and provider target.
2. Resolve test cases from seeded suites.
3. Generate or load a provider response.
4. Extract tool-call events from the response.
5. Run deterministic evaluators.
6. Persist findings and run metadata.
7. Compute risk score and recommendation.
8. Export report data when requested.

## Data Produced

- case-level status
- finding list
- evaluator trace summary
- tool events
- provider metadata
- aggregate risk score
