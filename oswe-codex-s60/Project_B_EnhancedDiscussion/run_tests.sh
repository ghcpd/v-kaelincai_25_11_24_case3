#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$ROOT_DIR"

if command -v python3 >/dev/null 2>&1; then
  PY_BIN=python3
elif command -v python >/dev/null 2>&1; then
  PY_BIN=python
else
  echo "[run_tests] python not found" >&2
  exit 1
fi

USE_VENV=1
if [ ! -d .venv ]; then
  echo "[run_tests] Creating venv..."
  if ! $PY_BIN -m venv .venv 2>/tmp/venv.err; then
    echo "[run_tests] venv creation failed, falling back to system python"
    USE_VENV=0
  fi
fi

if [ $USE_VENV -eq 1 ] && [ -f .venv/bin/activate ]; then
  # shellcheck disable=SC1091
  source .venv/bin/activate
  PIP_CMD=pip
else
  PIP_CMD="$PY_BIN -m pip"
fi

$PIP_CMD install --upgrade pip >/dev/null
$PIP_CMD install -r requirements.txt >/dev/null

LOG_DIR="$ROOT_DIR/logs"
RESULTS_DIR="$ROOT_DIR/results"
mkdir -p "$LOG_DIR" "$RESULTS_DIR"

if command -v python3 >/dev/null 2>&1; then
  PY=python3
else
  PY=python
fi

$PY -m src.run_tests \
  --scenarios "$(cd "$ROOT_DIR/.." && pwd)/test_scenarios.json" \
  --log "$LOG_DIR/log_post.txt" \
  --results "$RESULTS_DIR/results_post.json" \
  --snapshot "$RESULTS_DIR/enhanced_discussion_snapshot.json" \
  --html "$ROOT_DIR/enhanced_page.html"

echo "[run_tests] Completed. Results in $RESULTS_DIR, HTML at enhanced_page.html"
