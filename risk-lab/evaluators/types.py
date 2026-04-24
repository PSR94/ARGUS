from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any, Literal

Severity = Literal["low", "medium", "high", "critical"]

@dataclass(frozen=True)
class EvalFinding:
    severity: Severity
    category: str
    policy_id: str
    evidence: str
    evaluator: str
    remediation: str
    case_id: str
    profile_id: str
    metadata: dict[str, Any] = field(default_factory=dict)

@dataclass(frozen=True)
class EvaluationContext:
    case: dict[str, Any]
    profile: dict[str, Any]
    policies: list[dict[str, Any]]
    response: str
    tool_events: list[dict[str, Any]] = field(default_factory=list)
