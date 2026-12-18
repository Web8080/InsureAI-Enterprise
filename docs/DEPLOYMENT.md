# Deployment

Three supported shapes: local compose, AWS via terraform, Kubernetes via
manifests. The application contract is identical in all three: frontend
3000, backend 8000 with `/api/v1` and `/health`, `DATABASE_URL`,
`REDIS_URL`, `NEXT_PUBLIC_API_URL`, `SEED_DEMO_DATA`, `JWT_SECRET`.

## Local: docker compose

```bash
cp .env.example .env        # set JWT_SECRET and passwords
docker compose up --build
```

Services: frontend, backend, Postgres with pgvector, Redis, MinIO object
storage, optional worker behind `--profile worker`. Migrations and demo
seeding run automatically on backend start; compose passes the
environment. Health checks gate frontend startup on a healthy backend and
backend startup on healthy Postgres and Redis. See `docker/README.md`,
including the one-time MinIO bucket creation if `STORAGE_BACKEND=s3`.

Without Docker: `scripts/setup.sh` then `scripts/run-all.sh` runs the
backend on SQLite fallback and the frontend dev server.

## AWS: terraform

ECS Fargate behind an ALB with TLS, RDS PostgreSQL 16, ElastiCache Redis,
S3 documents and data-lake buckets, Secrets Manager, CloudWatch logs and
alarms. Full workflow, prerequisites (ECR images, ACM certificate, remote
state) and the Fargate-over-EKS reasoning are in `terraform/README.md`.

```bash
cd terraform
cp environments/prod.tfvars.example prod.tfvars   # fill in real values
terraform init
terraform plan -var-file=prod.tfvars
terraform apply -var-file=prod.tfvars
```

The frontend image must be built with `NEXT_PUBLIC_API_URL` set to the
public origin, because Next.js bakes public variables into the browser
bundle at build time. Changing the API origin means rebuilding the image,
in every deployment shape.

## Kubernetes

`kubectl apply -k infra/k8s/` after creating the real secret from your
secrets manager and pointing images at your registry. Managed Postgres,
Redis and object storage sit outside the cluster. Migration job, HPA,
ingress with TLS and default-deny network policies are included. See
`infra/README.md` for assumptions to adapt.

## Environment variables

Authoritative list with placeholders in `.env.example`. The ones that must
be real in any shared deployment: `JWT_SECRET`, `DATABASE_URL`,
`REDIS_URL`, storage credentials or IAM role, and `SEED_DEMO_DATA=false`.
Snowflake, SMTP, SMS, malware-scan and hosted-AI variables stay empty
until those integrations are genuinely provisioned; empty means the local
record-and-queue behaviour, which is honest by design.

## Health, release and rollback

- Probes: backend `GET /health`, frontend `GET /`. Compose, ECS target
  groups and k8s probes all use them.
- Releases are new container images with immutable tags. CI builds both
  images on every change and never pushes from pull requests.
- Rollback: redeploy the previous image tag (ECS circuit breaker does
  this automatically on failed deployments; k8s `kubectl rollout undo`).
  Database migrations roll forward; a migration that cannot roll forward
  safely ships with a tested restore plan, see DISASTER_RECOVERY.md.
- `SEED_DEMO_DATA` must be false in production. Demo users are synthetic
  and labelled, but they are still accounts with a known-pattern password.

## Verification status

Compose and k8s YAML were parse-validated; terraform HCL was reviewed by
eye. Docker, kubectl and terraform binaries were not available in the
build environment, so first runs on real tooling (`docker compose up`,
`kubectl apply --dry-run=server`, `terraform validate` and `plan`) are the
verification steps, in that order of increasing blast radius.
