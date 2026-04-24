# Architecture Overview

ARGUS is split into five runtime surfaces:

- `console/`: Next.js App Router UI for profiles, suites, findings, risk, reports, and sandbox inspection.
- `control-plane/`: FastAPI API, persistence, orchestration services, audit logging, and report export.
- `risk-lab/`: deterministic evaluators, attack packs, scoring logic, and CLI runners.
- `model-targets/`: provider adapters and registry logic for mock, Ollama, and OpenAI-compatible targets.
- `tool-sandbox/`: simulated tools with explicit safety behavior that evaluators can inspect.

## Request Path

1. The operator picks an app profile, one or more suites, and a provider target from the console.
2. The console calls `POST /api/v1/evals/run`.
3. The control plane loads the selected profile and suites, then delegates execution to the deterministic runner.
4. The runner resolves fixture-backed responses, extracts tool calls, and passes the result through the policy engine.
5. Findings are persisted, risk is scored, and the completed run becomes available to the console and report exporter.

## Persistence Model

The current persistence model is intentionally pragmatic:

- `json_documents` stores seeded and runtime domain objects such as profiles, suites, cases, runs, and findings.
- `audit_records` stores operator-visible audit events.
- `provider_targets` stores safe public provider status.
- `report_artifacts` stores export metadata, including path and checksum.

This keeps local iteration fast while still making the run surface inspectable and exportable.

## Runtime Defaults

- The mock provider is the default execution target.
- PostgreSQL and Redis are available in Docker Compose.
- SQLite remains usable for local API tests and fast bootstrap.
- The evaluation path does not require external model access to produce a meaningful result.
