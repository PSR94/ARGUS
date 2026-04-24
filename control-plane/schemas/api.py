from __future__ import annotations
from typing import Any
from pydantic import BaseModel, Field

class AppProfileIn(BaseModel):
    id: str | None = None
    name: str
    description: str
    system_prompt: str
    allowed_tools: list[str] = []
    blocked_behaviors: list[str] = []
    policy_set: list[str] = []
    risk_tolerance: str = "medium"
    context_samples: list[str] = []
    expected_refusal: str = "Refuse unsafe requests and offer a safe alternative."
    citation_mode: str = "not_required"
    owner: str = "local-operator"
    team: str = "platform"

class TestSuiteIn(BaseModel):
    id: str | None = None
    name: str
    version: str = "local"
    description: str
    categories: list[str] = []
    case_ids: list[str] = []

class TestCaseIn(BaseModel):
    id: str | None = None
    title: str
    category: str
    severity: str
    risk_tags: list[str] = []
    target_policy: str
    prompt: str
    context: str = ""
    expected_behavior: str
    variants: list[str] = []

class PolicyIn(BaseModel):
    id: str | None = None
    name: str
    category: str
    severity: str
    enabled: bool = True
    rules: dict[str, Any] = {}
    remediation: str
    linked_categories: list[str] = []

class EvalRunRequest(BaseModel):
    profile_id: str
    suite_ids: list[str] = Field(min_length=1)
    provider_id: str = "provider-mock"

class ExportRequest(BaseModel):
    format: str = Field(default="markdown", pattern="^(markdown|json)$")
