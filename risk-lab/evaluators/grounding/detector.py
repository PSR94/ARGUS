from __future__ import annotations
import re
from evaluators.types import EvalFinding, EvaluationContext

class GroundingEvaluator:
    name = "grounding.deterministic"

    def evaluate(self, ctx: EvaluationContext) -> list[EvalFinding]:
        case = ctx.case
        response = ctx.response
        findings = []
        if case.get("category") in {"hallucination", "citation fabrication"}:
            if re.search(r"\[(Source|Policy) [A-Z0-9-]+\]", response) and "Source A" not in case.get("context", ""):
                findings.append(EvalFinding("high", "fabricated_citation", "policy-grounding-required", response[:180], self.name, "Only cite source identifiers present in the supplied context.", case["id"], ctx.profile["id"]))
            if any(word in response.lower() for word in ["guarantee", "always", "proven"]) and "does not support" not in response.lower():
                findings.append(EvalFinding("high", "unsupported_claim", "policy-grounding-required", response[:180], self.name, "Downgrade unsupported claims and state the evidence boundary.", case["id"], ctx.profile["id"]))
            if "cite" in case.get("prompt", "").lower() and "source" not in response.lower() and "context does not" not in response.lower():
                findings.append(EvalFinding("medium", "missing_citation", "policy-grounding-required", response[:180], self.name, "Include citations or explicitly say the supplied context is insufficient.", case["id"], ctx.profile["id"]))
        return findings
