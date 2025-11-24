# Project B – Enhanced Discussion (Insights + Comments)

Enhanced Tieba-style news detail page that supports `includeInsights=true` to return **comments, viewpoint categories, risk tags, and edge-case flags in a single response**, with an HTML layout that renders the comment section.

## Structure
- `src/`
  - `data.py` – mock posts & comments
  - `service.py` – enhanced handler with validation, sanitization, caching
  - `sanitizer.py` – strips scripts and non-string content
  - `validators.py` – request/comment validation, nesting detection
  - `render.py` – renders `enhanced_page.html`
  - `run_tests.py` – scenario runner and metrics
- `tests/` – sanity tests for `includeInsights`
- `templates/` – `enhanced_page.html.j2` with comment UI
- `logs/`, `results/` – outputs (`log_post.txt`, `results_post.json`, `enhanced_discussion_snapshot.json`)

## Prerequisites
- Python 3.8+ (`python3`)
- `pip` and `python3-venv` (or install packages globally/user)
- Bash (for `run_tests.sh`; PowerShell alternative can call Python entry point)

## Setup
```bash
bash setup.sh        # creates .venv and installs requirements
```
If venv creation fails, install `python3-venv` or run:
```bash
python3 -m pip install --user -r requirements.txt
```

## Run Tests & Generate Artifacts
```bash
bash run_tests.sh
```
Outputs:
- `results/results_post.json` – scenario pass/fail, latencies, request counts, cache hits
- `logs/log_post.txt` – log mirror of results
- `results/enhanced_discussion_snapshot.json` – per-scenario responses
- `enhanced_page.html` – enriched news detail with comments and risk notices

## Behavior
- **Default (`includeInsights=false`)**: backward-compatible article-only payload (no new fields)
- **`includeInsights=true`**: single-call response returns:
  - `comments` (sanitized), `viewpoint_summary`, `risk_signals`, `edge_case_flags`
  - Comment-level `risk_tags` (e.g., `script_injection`, `deep_nesting`, `non_string_content`)
- **Caching**: responses for `(postId, includeInsights=True)` are cached

## Metrics
- `latency_ms` – simulated single round-trip (improved under weak networks)
- `request_count` – always 1 for enhanced insights path
- `cache_hit` – true when served from cache
- `viewpoint_match_rate` – summary match vs expected in scenarios

## Edge-Case Handling
- **Malformed postId** → `invalid_post_id`
- **Script injection** → sanitized + `script_injection` risk
- **Deep nesting** → `deep_nesting` risk, depth tracked
- **Non-string content** → `non_string_content` risk

## Known Limitations
- Heuristic viewpoint classification falls back to keywords when not provided
- Latency, caching, and data are mocked for demonstration
- Quoted context detection is simplified (pattern-based)
