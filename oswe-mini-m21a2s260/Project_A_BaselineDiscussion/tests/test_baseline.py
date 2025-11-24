import json
from pathlib import Path
import time
import os
from src.discussion_api import get_news_baseline


def test_baseline_scenarios():
    scenarios = json.load(open(Path(__file__).parent.parent.parent / 'test_scenarios.json'))['scenarios']
    results = {"results":[]}
    for s in scenarios:
        if s['id'] == 'legacy_normal':
            req = s['request']
            start = time.time()
            resp = get_news_baseline(req['postId'], req['userId'], req.get('includeInsights', False))
            latency = (time.time()-start)
            ok = resp.get('status') == 'ok' and 'article' in resp
            results['results'].append({"scenario": s['id'], "pass": ok, "latency": latency, "response": resp})
    out_results = Path(__file__).parent.parent / 'results' / 'results_pre.json'
    os.makedirs(out_results.parent, exist_ok=True)
    json.dump(results, open(out_results, 'w'), indent=2)
    # Save a simple snapshot page
    snapshot = Path(__file__).parent.parent / 'templates' / 'baseline_page.html'
    if snapshot.exists():
        out_page = Path(__file__).parent.parent / 'results' / 'baseline_page.html'
        import shutil
        shutil.copy(snapshot, out_page)
    print('Wrote', out_results)
