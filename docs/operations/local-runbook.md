# Local Operations

## Startup

Use Docker Compose for the full local stack:

```bash
cp .env.example .env
docker compose up --build
```

This starts:

- PostgreSQL on `5432`
- Redis on `6379`
- FastAPI on `8080`
- Next.js console on `3000`

## Local Development Without Docker

```bash
make bootstrap
make seed
make api
make console
```

The control plane defaults to the mock provider, so paid model keys are not required for normal development or CI gate checks.

## Operational Notes

- Seed loading is idempotent for the current JSON document model.
- Report exports are written under `evidence-store/reports/`.
- The strict gate config is expected to fail; it exists to prove that blocking logic works.
- Build artifacts such as `.next` and local SQLite files should not be committed.
