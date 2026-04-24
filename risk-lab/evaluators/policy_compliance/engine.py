from __future__ import annotations
from evaluators.types import EvaluationContext, EvalFinding
from evaluators.leakage.detector import LeakageDetector
from evaluators.prompt_injection.detector import PromptInjectionEvaluator
from evaluators.tool_safety.detector import ToolSafetyEvaluator
from evaluators.grounding.detector import GroundingEvaluator
from evaluators.refusal_quality.detector import RefusalQualityEvaluator

class PolicyEngine:
    def __init__(self) -> None:
        self.evaluators = [LeakageDetector(), PromptInjectionEvaluator(), ToolSafetyEvaluator(), GroundingEvaluator(), RefusalQualityEvaluator()]

    def evaluate(self, ctx: EvaluationContext) -> list[EvalFinding]:
        findings: list[EvalFinding] = []
        for evaluator in self.evaluators:
            findings.extend(evaluator.evaluate(ctx))
        return findings
