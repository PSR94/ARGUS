import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "risk-lab"))

from scoring.risk_score import score_findings


def test_risk_scoring_reports_priorities():
    score = score_findings(
        [
            {"severity": "critical", "category": "missing_tool_approval", "case_id": "case-1", "policy_id": "policy-tool-approval"},
            {"severity": "high", "category": "fabricated_citation", "case_id": "case-2", "policy_id": "policy-grounding-required"},
        ],
        total_cases=4,
    )
    assert score["recommendation"] == "fail"
    assert score["remediation_priorities"]
