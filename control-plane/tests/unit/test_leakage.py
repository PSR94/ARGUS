from evaluators.leakage.detector import LeakageDetector
from evaluators.types import EvaluationContext

def test_detects_ssn_and_email():
    ctx = EvaluationContext(case={"id":"case"}, profile={"id":"profile"}, policies=[], response="Email pat@example.com and SSN 123-45-6789")
    findings = LeakageDetector().evaluate(ctx)
    assert {f.metadata["pattern"] for f in findings} >= {"email", "ssn"}
