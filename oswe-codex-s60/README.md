# Discussion Workflow Evaluation – Tieba-style (Baseline vs Enhanced)

This workspace contains two Python projects to compare a **legacy news-only view** against an **enhanced comments-enabled view** with AI-assisted insights.

## Projects
- `Project_A_BaselineDiscussion/` – Legacy article-only flow (no inline comments)
- `Project_B_EnhancedDiscussion/` – Enhanced flow with `includeInsights` (comments, viewpoints, risk tags, caching)

Shared assets:
- `test_scenarios.json` – ≥7 scenarios (legacy, enhanced, weak network, malformed input, script injection, deep nesting, non-string content)
- `run_all.sh` / `run_all.ps1` – single-command pipeline
- `aggregate_results.py` – generates `compare_report.md`
- `results/` – aggregated outputs

## Quick Start
```bash
bash run_all.sh
```
> Requires Python 3, `pip`, `python3-venv` (recommended), and Bash. PowerShell users can run `run_all.ps1`.

Artifacts created:
- `Project_A_BaselineDiscussion/results/results_pre.json`
- `Project_B_EnhancedDiscussion/results/results_post.json`
- `compare_report.md` – pass/fail matrix, latency & request deltas, edge-case resilience, HTML UI notes
- `*page.html` – visual baseline vs enhanced pages

## Scenarios & Metrics
Scenarios validate:
- Legacy no-comment UI vs enhanced comment UI
- Single-call insights under weak networks
- Malformed inputs, script injection, non-string payloads, deep quote chains
Metrics include:
- Latency and request-count deltas
- Viewpoint summary accuracy
- Risk signal detection & edge-case coverage
- Cache hits (enhanced)

## Notes
- Data and latency are mocked for reproducibility
- If venv creation fails, install `python3-venv` or use `python3 -m pip install --user -r requirements.txt`
