# API Endpoints

The control plane exposes the following groups under `/api/v1`.

## Health

- `GET /health`: liveness check
- `GET /health/dependencies`: database and runtime dependency status

## Configuration

- `GET /config/public`: safe public runtime configuration for the console
- `GET /providers`: provider status without exposing secret values

## Core Domain

- `GET /app-profiles`
- `POST /app-profiles`
- `GET /app-profiles/{id}`
- `GET /test-suites`
- `POST /test-suites`
- `GET /test-suites/{id}`
- `POST /test-suites/{id}/cases`
- `GET /policies`
- `POST /policies`
- `GET /policies/{id}`

## Evaluation

- `POST /evals/run`: start a deterministic or provider-backed evaluation run
- `GET /evals`: list completed runs
- `GET /evals/{id}`: fetch a specific run
- `GET /evals/{id}/findings`: findings scoped to a run
- `GET /findings`: all persisted findings

## Reports And Audit

- `GET /reports/{id}`: retrieve run payload for reporting
- `POST /reports/{id}/export`: export Markdown or JSON
- `GET /audit`: operator-facing audit feed

## Supporting Data

- `GET /attack-packs`: attack pack catalog exposed from `risk-lab`
- `GET /tool-sandbox/tools`: sample tool behavior for the sandbox page
- `GET /tool-sandbox/scenarios`: canned sandbox scenarios
