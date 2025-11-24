# Project A – Baseline Discussion (Legacy)

Legacy Tieba-style news detail page **without inline comments**. Mimics the pre-optimization flow: multiple endpoints, no `includeInsights` support, and a news-only HTML layout.

## Structure
- `src/`
  - `data.py` – mock posts dataset
  - `service.py` – legacy discussion handler (article-only)
  - `render.py` – renders `baseline_page.html`
  - `run_tests.py` – scenario runner and metrics
- `tests/` – lightweight sanity tests
- `templates/` – `baseline_page.html.j2` without comment box
- `logs/`, `results/` – outputs (`log_pre.txt`, `results_pre.json`, `baseline_discussion_snapshot.json`)

## Prerequisites
- Python 3.8+ (`python3`)
- `pip` and `python3-venv` (or install packages globally/user)
- Bash (for `run_tests.sh`; PowerShell alternative can call the Python entry point)

## Setup
```bash
bash setup.sh        # creates .venv and installs requirements
```
If `python3-venv` or `pip` are missing, install them or run:
```bash
python3 -m pip install --user -r requirements.txt
```

## Run Tests & Generate Artifacts
```bash
bash run_tests.sh
```
Outputs:
- `results/results_pre.json` – scenario pass/fail, latencies, request counts
- `logs/log_pre.txt` – same content as results (for quick inspection)
- `results/baseline_discussion_snapshot.json` – per-scenario responses
- `baseline_page.html` – legacy news detail view (no comment UI)

## Metrics
- `latency_ms` – simulated round-trip time (extra trip when `includeInsights=true`)
- `request_count` – 1 for article; 2 when insights requested (legacy needs a second call)
- Edge cases tracked but baseline does not process comments inline

## Common Pitfalls
- Expect **no** `comments`/`insights` fields in responses (backward compatibility)
- `includeInsights` flag is ignored in payload (extra latency simulated only)
- Ensure `postId` is a string; non-string triggers `invalid_post_id`

## Known Limitations
- Latency and data are mocked for repeatability
- Caching is not implemented (legacy behavior)
- Comments exist in the mock dataset but are **never** returned inline
