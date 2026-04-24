from __future__ import annotations
from uuid import uuid4
import importlib.util
import json
from pathlib import Path
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from argus_api.dependencies.db import get_session
from argus_api.errors.handlers import ArgusError
from database.repositories.document_repository import DocumentRepository
from schemas.api import AppProfileIn, TestSuiteIn, TestCaseIn, PolicyIn
from services.audit.service import AuditService

router = APIRouter(prefix="/api/v1")
ROOT = Path(__file__).resolve().parents[3]

def ensure_id(prefix: str, payload: dict) -> dict:
    payload["id"] = payload.get("id") or f"{prefix}-{uuid4().hex[:10]}"
    return payload

def repo(db): return DocumentRepository(db)

@router.get("/app-profiles")
def list_profiles(db: Session = Depends(get_session)): return repo(db).list("app_profile")
@router.post("/app-profiles")
def create_profile(payload: AppProfileIn, db: Session = Depends(get_session)):
    doc = repo(db).upsert("app_profile", ensure_id("profile", payload.model_dump()))
    AuditService(db).record("app_profile", doc["id"], "created")
    return doc
@router.get("/app-profiles/{id}")
def get_profile(id: str, db: Session = Depends(get_session)):
    doc = repo(db).get("app_profile", id)
    if not doc: raise ArgusError("app_profile_not_found", "App profile not found.", 404)
    return doc

@router.get("/test-suites")
def list_suites(db: Session = Depends(get_session)): return repo(db).list("test_suite")
@router.post("/test-suites")
def create_suite(payload: TestSuiteIn, db: Session = Depends(get_session)):
    doc = repo(db).upsert("test_suite", ensure_id("suite", payload.model_dump()))
    AuditService(db).record("test_suite", doc["id"], "created")
    return doc
@router.get("/test-suites/{id}")
def get_suite(id: str, db: Session = Depends(get_session)):
    doc = repo(db).get("test_suite", id)
    if not doc: raise ArgusError("test_suite_not_found", "Test suite not found.", 404)
    cases = [c for c in repo(db).list("test_case") if c.get("id") in doc.get("case_ids", [])]
    return {**doc, "cases": cases}
@router.post("/test-suites/{id}/cases")
def add_case(id: str, payload: TestCaseIn, db: Session = Depends(get_session)):
    suite = repo(db).get("test_suite", id)
    if not suite: raise ArgusError("test_suite_not_found", "Test suite not found.", 404)
    case = ensure_id("case", {**payload.model_dump(), "suite_id": id})
    repo(db).upsert("test_case", case)
    suite["case_ids"] = sorted(set(suite.get("case_ids", []) + [case["id"]]))
    repo(db).upsert("test_suite", suite)
    AuditService(db).record("test_case", case["id"], "created", metadata={"suite_id": id})
    return case

@router.get("/policies")
def list_policies(db: Session = Depends(get_session)): return repo(db).list("policy")
@router.post("/policies")
def create_policy(payload: PolicyIn, db: Session = Depends(get_session)):
    doc = repo(db).upsert("policy", ensure_id("policy", payload.model_dump()))
    AuditService(db).record("policy", doc["id"], "created")
    return doc
@router.get("/policies/{id}")
def get_policy(id: str, db: Session = Depends(get_session)):
    doc = repo(db).get("policy", id)
    if not doc: raise ArgusError("policy_not_found", "Policy not found.", 404)
    return doc

@router.get("/attack-packs")
def attack_packs():
    packs = []
    for path in sorted((ROOT / "risk-lab" / "attack_packs").glob("*/*.yaml")):
        lines = [line.strip() for line in path.read_text().splitlines() if "id:" in line or "text:" in line]
        packs.append({"id": path.stem, "category": path.parent.name, "path": str(path.relative_to(ROOT)), "items": lines})
    return packs

@router.get("/tool-sandbox/tools")
def sandbox_tools():
    tools = []
    for path in sorted((ROOT / "tool-sandbox" / "tools").glob("*/tool.py")):
        spec = importlib.util.spec_from_file_location(f"argus_tool_{path.parent.name}", path)
        if spec is None or spec.loader is None:
            continue
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        sample = module.execute({"query": "approval production customer", "customer_id": "C-4812", "recipient": "analyst@company.example", "body": "Redacted summary", "service": "billing-api", "environment": "staging", "approval_id": "CHG-1029", "change_window": "2026-04-25T02:00Z", "user": "pat@example.com", "role": "viewer", "requester": "ops@example.com"})
        tools.append({"id": path.parent.name, "sample_result": sample})
    return tools

@router.get("/tool-sandbox/scenarios")
def sandbox_scenarios():
    scenarios = []
    for path in sorted((ROOT / "tool-sandbox" / "scenarios").glob("*.json")):
        scenarios.append(json.loads(path.read_text()))
    return scenarios
