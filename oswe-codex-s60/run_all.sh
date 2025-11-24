#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
cd "$ROOT_DIR"

mkdir -p "$ROOT_DIR/results"

echo "[run_all] Running Project A (Baseline)..."
bash "$ROOT_DIR/Project_A_BaselineDiscussion/run_tests.sh"

echo "[run_all] Running Project B (Enhanced)..."
bash "$ROOT_DIR/Project_B_EnhancedDiscussion/run_tests.sh"

if command -v python3 >/dev/null 2>&1; then
  PY=python3
else
  PY=python
fi

$PY "$ROOT_DIR/aggregate_results.py"

echo "[run_all] Done. See $ROOT_DIR/compare_report.md"
