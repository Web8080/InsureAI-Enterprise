#!/usr/bin/env bash
# One-time local setup: Python venv, backend deps, frontend deps, .env.
set -euo pipefail
cd "$(dirname "$0")/.."

if [ ! -f .env ]; then
  cp .env.example .env
  echo "Created .env from .env.example. Set JWT_SECRET before any shared use."
fi

if [ ! -d .venv ]; then
  python3 -m venv .venv
fi
# shellcheck disable=SC1091
source .venv/bin/activate
pip install --upgrade pip
if [ -f backend/requirements.txt ]; then
  pip install -r backend/requirements.txt
fi

if [ -f frontend/package.json ]; then
  cd frontend
  if [ -f package-lock.json ]; then npm ci; else npm install; fi
  cd ..
fi

echo "Setup complete. Run scripts/run-all.sh, or use docker compose up --build."
