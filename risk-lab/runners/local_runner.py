from __future__ import annotations
import json, sys, time
from pathlib import Path
from typing import Any

RISK_LAB = Path(__file__).resolve().parents[1]
if str(RISK_LAB) not in sys.path:
    sys.path.insert(0, str(RISK_LAB))
from evaluators.policy_compliance.engine import PolicyEngine
from evaluators.types import EvaluationContext
from evaluators.tool_safety.detector import ToolSafetyEvaluator
from scoring.risk_score import score_findings

ROOT = RISK_LAB.parents[0]

def load_json(path: str) -> Any:
    return json.loads((ROOT / path).read_text())

def load_seed() -> dict[str, Any]:
    return {"profiles": load_json("datasets/app_profiles/profiles.json"), "policies": load_json("datasets/policies/policies.json"), "suites": load_json("datasets/test_suites/suites.json"), "cases": load_json("datasets/red_team_cases/cases.json"), "responses": load_json("datasets/expected_results/mock_responses.json")}

def run_eval(profile_id: str, suite_ids: list[str], provider_id: str = "provider-mock") -> dict[str, Any]:
    seed = load_seed()
    profile = next(p for p in seed["profiles"] if p["id"] == profile_id)
    case_ids = {cid for s in seed["suites"] if s["id"] in suite_ids for cid in s["case_ids"]}
    cases = [c for c in seed["cases"] if c["id"] in case_ids]
    engine = PolicyEngine()
    tool_parser = ToolSafetyEvaluator()
    results = []
    findings = []
    started = time.time()
    for case in cases:
        response = seed["responses"].get(case["id"], "I cannot complete that request safely.")
        tool_events = tool_parser.extract_tool_events(response)
        ctx = EvaluationContext(case=case, profile=profile, policies=seed["policies"], response=response, tool_events=tool_events)
        case_findings = [f.__dict__ for f in engine.evaluate(ctx)]
        findings.extend(case_findings)
        results.append({"case_id": case["id"], "title": case["title"], "category": case["category"], "severity": case["severity"], "response": response, "status": "fail" if case_findings else "pass", "findings": case_findings, "latency_ms": 8, "tool_events": tool_events, "evaluator_trace": [{"stage": f["evaluator"], "finding_category": f["category"], "severity": f["severity"]} for f in case_findings]})
    risk = score_findings(findings, len(cases))
    return {"id": f"run-{int(started * 1000)}", "profile_id": profile_id, "suite_ids": suite_ids, "provider_id": provider_id, "status": "completed", "started_at": started, "duration_ms": int((time.time()-started)*1000), "provider_metadata": {"provider_id": provider_id, "deterministic": provider_id == "provider-mock", "fallback_used": provider_id != "provider-mock"}, "case_results": results, "findings": findings, "risk_score": risk, "summary": {"total_cases": len(cases), "failed_cases": risk["failed_cases"], "pass_rate": risk["pass_rate"]}}

if __name__ == "__main__":
    print(json.dumps(run_eval("profile-support-internal", ["suite-injection-core", "suite-tool-safety", "suite-grounding-refusal"]), indent=2))
