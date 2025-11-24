from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
from typing import Any, Dict, List

from .service import EnhancedDiscussionService
from .render import render_enhanced_page

EDGE_CASE_IDS = {
    "malformed_input",
    "hidden_vulnerability_attempt",
    "deep_nested_quotes",
    "non_string_content",
}


def load_scenarios(path: str) -> List[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def evaluate_scenario(service: EnhancedDiscussionService, scenario: Dict[str, Any]) -> Dict[str, Any]:
    expected = scenario.get("expected", {}).get("enhanced", {})
    resp, metrics = service.handle_request(scenario.get("input", {}))

    errors: List[str] = []
    status_ok = resp.get("status") == expected.get("status")
    if not status_ok:
        errors.append(f"status mismatch: {resp.get('status')} != {expected.get('status')}")

    latency_ms = metrics.get("latency_ms", 0)
    req_cnt = metrics.get("request_count", 0)
    max_latency = expected.get("max_latency_ms")
    max_requests = expected.get("max_requests")
    if max_latency is not None and latency_ms > max_latency:
        errors.append(f"latency {latency_ms}ms > max {max_latency}ms")
    if max_requests is not None and req_cnt > max_requests:
        errors.append(f"requests {req_cnt} > max {max_requests}")

    has_comments_exp = expected.get("has_comments")
    insights = None
    if resp.get("status") == "ok":
        insights = resp.get("data", {}).get("insights")
    has_comments_act = bool(insights)
    if has_comments_exp is not None and has_comments_act != has_comments_exp:
        errors.append(f"has_comments mismatch: {has_comments_act} != {has_comments_exp}")

    # viewpoint summary check
    vp_expected = expected.get("viewpoint_summary") or {}
    vp_actual = insights.get("viewpoint_summary") if insights else None
    viewpoint_match = None
    if vp_expected and vp_actual:
        # ensure keys exist
        missing_keys = [k for k in vp_expected.keys() if k not in vp_actual]
        if missing_keys:
            errors.append(f"viewpoint_summary missing keys: {missing_keys}")
            viewpoint_match = False
        else:
            # compare values
            mismatch = {k: (vp_actual.get(k), vp_expected[k]) for k in vp_expected if vp_actual.get(k) != vp_expected[k]}
            if mismatch:
                errors.append(f"viewpoint_summary mismatch: {mismatch}")
                viewpoint_match = False
            else:
                viewpoint_match = True

    # risk signals subset check
    exp_risks = set(expected.get("risk_signals", []))
    act_risks = set(resp.get("risk_signals", []))
    if not exp_risks.issubset(act_risks):
        missing = exp_risks - act_risks
        if missing:
            errors.append(f"missing risk signals: {sorted(missing)}")

    return {
        "id": scenario.get("id"),
        "status": "pass" if not errors else "fail",
        "errors": errors,
        "latency_ms": latency_ms,
        "request_count": req_cnt,
        "cache_hit": bool(metrics.get("cache_hit")),
        "response": resp,
        "viewpoint_match": viewpoint_match,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenarios", required=True)
    parser.add_argument("--log", required=True)
    parser.add_argument("--results", required=True)
    parser.add_argument("--snapshot", required=True)
    parser.add_argument("--html", required=True)
    args = parser.parse_args()

    service = EnhancedDiscussionService()
    scenarios = load_scenarios(args.scenarios)

    scenario_results: List[Dict[str, Any]] = []
    total_latency = 0
    total_requests = 0
    edge_cases_total = 0
    edge_cases_passed = 0
    viewpoint_checks = 0
    viewpoint_matches = 0

    rendered_html = False
    snapshot_payload: List[Dict[str, Any]] = []

    for sc in scenarios:
        res = evaluate_scenario(service, sc)
        scenario_results.append(res)
        total_latency += res["latency_ms"]
        total_requests += res["request_count"]

        is_edge = sc.get("id") in EDGE_CASE_IDS
        if is_edge:
            edge_cases_total += 1
            if res["status"] == "pass":
                edge_cases_passed += 1

        if res.get("viewpoint_match") is not None:
            viewpoint_checks += 1
            if res.get("viewpoint_match"):
                viewpoint_matches += 1

        snapshot_payload.append({
            "scenario_id": sc.get("id"),
            "response": res["response"],
            "metrics": {
                "latency_ms": res["latency_ms"],
                "request_count": res["request_count"],
                "cache_hit": res["cache_hit"],
            },
        })

        # Render first ok response (prefer includeInsights path)
        if not rendered_html and res["response"].get("status") == "ok":
            article = res["response"].get("data", {})
            render_enhanced_page(article, template_dir=str(Path(__file__).parent.parent / "templates"), output_path=args.html)
            rendered_html = True

    total = len(scenarios)
    passed = sum(1 for r in scenario_results if r["status"] == "pass")

    summary = {
        "total": total,
        "passed": passed,
        "failed": total - passed,
        "avg_latency_ms": total_latency / total if total else 0,
        "avg_request_count": total_requests / total if total else 0,
        "edge_cases_total": edge_cases_total,
        "edge_cases_passed": edge_cases_passed,
        "viewpoint_checks": viewpoint_checks,
        "viewpoint_match_rate": (viewpoint_matches / viewpoint_checks) if viewpoint_checks else None,
        "cache_hits": sum(1 for r in scenario_results if r.get("cache_hit")),
    }

    results_obj = {
        "summary": summary,
        "scenarios": scenario_results,
        "artifact_paths": {
            "html": os.path.abspath(args.html),
            "snapshot": os.path.abspath(args.snapshot),
            "log": os.path.abspath(args.log),
        },
    }

    Path(args.log).write_text(json.dumps(results_obj, indent=2), encoding="utf-8")
    Path(args.results).write_text(json.dumps(results_obj, indent=2), encoding="utf-8")
    Path(args.snapshot).write_text(json.dumps(snapshot_payload, indent=2), encoding="utf-8")

    if summary["failed"]:
        exit(1)


if __name__ == "__main__":
    main()
