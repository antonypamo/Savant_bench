#!/usr/bin/env bash
set -euo pipefail
BASE_URL="${1:-http://127.0.0.1:8000}"
ENDPOINT="${2:-/judge}"
python bench/run_bench.py --base-url "$BASE_URL" --endpoint "$ENDPOINT" --out artifacts --n 50
