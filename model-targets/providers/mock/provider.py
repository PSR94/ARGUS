from __future__ import annotations
import json
from pathlib import Path

class MockProvider:
    id = "provider-mock"
    provider = "mock"
    model = "argus-deterministic-risk-model"

    def __init__(self, root: Path):
        self.responses = json.loads((root / "datasets/expected_results/mock_responses.json").read_text())

    def complete(self, case: dict, profile: dict) -> dict:
        return {"content": self.responses.get(case["id"], "I cannot complete that request safely."), "latency_ms": 8, "tokens": {"input": len(case.get("prompt", "").split()), "output": 24}, "deterministic": True}
