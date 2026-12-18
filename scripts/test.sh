#!/usr/bin/env bash
# Run the test suites that exist in this checkout. A missing suite is
# reported, never silently counted as passed.
set -uo pipefail
cd "$(dirname "$0")/.."
fail=0

echo "== Data engineering unit tests =="
(cd data-engineering && python3 -m unittest discover -s tests) || fail=1

if [ -d tests ] && [ -n "$(find tests -name 'test_*.py' -print -quit)" ]; then
  echo "== Backend tests =="
  # shellcheck disable=SC1091
  [ -d .venv ] && source .venv/bin/activate
  python3 -m pytest tests -q || fail=1
else
  echo "== Backend tests: none found in tests/, skipped =="
fi

if [ -f frontend/package.json ]; then
  echo "== Frontend typecheck/build checks =="
  cd frontend
  if node -e "process.exit(require('./package.json').scripts?.typecheck ? 0 : 1)"; then
    npm run typecheck || fail=1
  else
    echo "No typecheck script in frontend/package.json, skipped."
  fi
  cd ..
fi

exit "$fail"
