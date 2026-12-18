#!/usr/bin/env bash
# Seed demo data. Backend seed users (example.test) are created on backend
# start when SEED_DEMO_DATA=true; this script also generates the synthetic
# analytics dataset and runs the ETL pipeline over it.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 data/generate_synthetic.py --dirty-rate 0.02
cd data-engineering
python3 -m data_engineering.pipeline run
python3 -m data_engineering.pipeline quality
echo "Synthetic data seeded. Start the backend with SEED_DEMO_DATA=true for demo users."
