#!/usr/bin/env bash
# Run backend and frontend together for local development. Ctrl-C stops both.
set -euo pipefail
cd "$(dirname "$0")/.."
trap 'kill 0' EXIT INT TERM
scripts/run-backend.sh &
scripts/run-frontend.sh &
echo "Frontend http://localhost:3000  Backend http://localhost:8000/health"
wait
