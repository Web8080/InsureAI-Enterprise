# Docker

`docker-compose.yml` at the repo root runs the full local stack:

| Service | Image / build | Port | Notes |
|---|---|---|---|
| frontend | build `./frontend` | 3000 | Next.js, `NEXT_PUBLIC_API_URL` baked at build time and passed at runtime |
| backend | build `./backend` | 8000 | FastAPI, API under `/api/v1`, health at `/health` |
| postgres | `pgvector/pgvector:pg16` | 5432 | PostgreSQL 16 with pgvector for embeddings, healthchecked, named volume |
| redis | `redis:7-alpine` | 6379 | Cache and queues, AOF persistence, healthchecked |
| minio | `minio/minio` | 9000, console 9001 | S3-compatible document storage for local development |
| worker | build `./backend`, profile `worker` | none | Optional, runs `python -m app.worker`, off by default |

## Run

```bash
cp .env.example .env   # then set JWT_SECRET and passwords
docker compose up --build
docker compose --profile worker up   # only once app.worker exists
docker compose down                  # stop, keep volumes
docker compose down -v               # stop and delete local data
```

Migrations and demo seeding run automatically on backend start (the backend
image entrypoint owns that; compose only passes `DATABASE_URL`,
`SEED_DEMO_DATA` and `SEED_PASSWORD`). Seed users use `example.test`
addresses and the `SEED_PASSWORD` value, default `ChangeMe123!` for local
development only.

## Object storage

Default `STORAGE_BACKEND=local` writes documents to the `backend_uploads`
volume, so the stack works with no bucket setup. To use MinIO instead, set
`STORAGE_BACKEND=s3`, start the stack, then create the bucket once, either
in the console at http://localhost:9001 or with the MinIO client:

```bash
mc alias set local http://localhost:9000 "$MINIO_ROOT_USER" "$MINIO_ROOT_PASSWORD"
mc mb local/insureai-documents
```

In AWS the same S3 settings point at the terraform documents bucket with
IAM-role credentials and no static keys. See `docs/DEPLOYMENT.md`.

## Warnings

- Every default password and `JWT_SECRET` in compose is a development
  placeholder. A real deployment injects secrets from a secrets manager.
- `NEXT_PUBLIC_API_URL` is a build-time value for the browser bundle. If
  the API origin changes, rebuild the frontend image.
- This compose file was YAML-validated in the build environment, where
  Docker itself was not installed, so first `docker compose up` on a
  Docker host is the container-level verification step.
