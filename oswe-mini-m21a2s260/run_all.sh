#!/usr/bin/env bash
set -e
echo "Running baseline tests..."
./Project_A_BaselineDiscussion/run_tests.sh
echo "Running enhanced tests..."
./Project_B_EnhancedDiscussion/run_tests.sh
python - <<'PY'
import json
from pathlib import Path
pre = json.load(open('Project_A_BaselineDiscussion/results/results_pre.json'))
post = json.load(open('Project_B_EnhancedDiscussion/results/results_post.json'))
report = {"baseline": pre, "enhanced": post}
open('compare_report.md','w').write('# Compare Report\n\n'+json.dumps(report, indent=2))
print('Wrote compare_report.md')
PY
