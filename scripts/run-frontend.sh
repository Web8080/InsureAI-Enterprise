#!/usr/bin/env bash
# Run the Next.js frontend on port 3000.
set -euo pipefail
cd "$(dirname "$0")/../frontend"
export NEXT_PUBLIC_API_URL="${NEXT_PUBLIC_API_URL:-http://localhost:8000}"
if [ ! -d node_modules ]; then
  if [ -f package-lock.json ]; then npm ci; else npm install; fi
fi
exec npm run dev -- --port "${FRONTEND_PORT:-3000}"
