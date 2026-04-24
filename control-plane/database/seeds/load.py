from __future__ import annotations
import json
from pathlib import Path
from sqlalchemy.orm import Session
from database.models.core import ProviderTarget
from database.repositories.document_repository import DocumentRepository
from services.audit.service import AuditService

ROOT = Path(__file__).resolve().parents[3]
MAPPING = [("datasets/app_profiles/profiles.json", "app_profile"), ("datasets/policies/policies.json", "policy"), ("datasets/test_suites/suites.json", "test_suite"), ("datasets/red_team_cases/cases.json", "test_case"), ("datasets/seed_runs/run_smoke.json", "eval_run")]

def seed_database(db: Session) -> None:
    repo = DocumentRepository(db)
    for rel, kind in MAPPING:
        data = json.loads((ROOT / rel).read_text())
        rows = data if isinstance(data, list) else [data]
        for row in rows:
            repo.upsert(kind, row)
    for provider in json.loads((ROOT / "datasets/provider_configs.json").read_text()):
        existing = db.get(ProviderTarget, provider["id"])
        if existing:
            for key, value in provider.items(): setattr(existing, key, value)
        else:
            db.add(ProviderTarget(**provider))
    db.commit()
    for event in json.loads((ROOT / "datasets/audit_events/events.json").read_text()):
        AuditService(db).record(event["object_type"], event["object_id"], event["action"], actor=event["actor"], rationale=event.get("rationale"), metadata=event.get("metadata"))
    AuditService(db).record("seed", "datasets", "loaded", metadata={"source": "datasets"})
