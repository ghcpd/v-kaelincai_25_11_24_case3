import json
import time
from pathlib import Path
import os
from src.discussion_api import get_news_enhanced


def run_enhanced_scenarios():
    scenarios = json.load(open(Path(__file__).parent.parent.parent / 'test_scenarios.json'))['scenarios']
    results = {"results":[]}
    request_count = 0
    for s in scenarios:
        if s['id'] != 'legacy_normal':
            req = s['request']
            request_count += 1
            start = time.time()
            resp = get_news_enhanced(req.get('postId',''), str(req.get('userId','u')), req.get('includeInsights', False), req.get('simulateLatencyMs', 0), s.get('payload'))
            latency = (time.time()-start)
            ok = resp.get('status') == 'ok'
            # Treat expected invalid/malformed inputs as valid error handling
            if s['id'] == 'malformed_input' and resp.get('status') == 'error' and resp.get('errorCode') == 'invalid_request':
                ok = True
            # Validate sanitization for hidden_vulnerability
            sanitized = True
            if s['id'] == 'hidden_vulnerability':
                # ensure script tags removed
                comments = resp.get('insights',{}).get('comments',[])
                # our API may not include the malicious payload; ensure no '<script>' in any comment text
                for c in comments:
                    if '<script>' in c.get('text',''):
                        sanitized = False
            results['results'].append({"scenario": s['id'], "pass": ok and sanitized, "latency": latency, "response": resp})
    results['meta'] = {"request_count": request_count}
    out_results = Path(__file__).parent.parent / 'results' / 'results_post.json'
    os.makedirs(out_results.parent, exist_ok=True)
    json.dump(results, open(out_results, 'w'), indent=2)
    # Copy template to results
    from shutil import copy
    tpl = Path(__file__).parent.parent / 'templates' / 'enhanced_page.html'
    if tpl.exists():
        copy(tpl, Path(__file__).parent.parent / 'results' / 'enhanced_page.html')
    print('Wrote', out_results)

if __name__ == '__main__':
    run_enhanced_scenarios()
