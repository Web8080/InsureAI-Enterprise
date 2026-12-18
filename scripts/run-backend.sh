#!/usr/bin/env bash
# Run the FastAPI backend on port 8000 with SQLite fallback unless
# DATABASE_URL is set. Override the ASGI app with BACKEND_APP if needed.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -f .env ] && set -a && . ./.env && set +a
export DATABASE_URL="${DATABASE_URL:-sqlite:///./insureai.db}"
export SEED_DEMO_DATA="${SEED_DEMO_DATA:-true}"
export SEED_PASSWORD="${SEED_PASSWORD:-ChangeMe123!}"
# shellcheck disable=SC1091
[ -d .venv ] && source .venv/bin/activate
cd backend
exec uvicorn "${BACKEND_APP:-app.main:app}" --host 0.0.0.0 --port "${BACKEND_PORT:-8000}" --reload
