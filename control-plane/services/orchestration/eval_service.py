from __future__ import annotations
import sys
from pathlib import Path
from sqlalchemy.orm import Session
from database.repositories.document_repository import DocumentRepository
from services.audit.service import AuditService
from services.providers.service import ProviderService
from argus_api.errors.handlers import ArgusError

ROOT = Path(__file__).resolve().parents[3]
RUNNERS = ROOT / "risk-lab" / "runners"
if str(RUNNERS) not in sys.path:
    sys.path.insert(0, str(RUNNERS))
from local_runner import run_eval

class EvalService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = DocumentRepository(db)
        self.audit = AuditService(db)

    def run(self, profile_id: str, suite_ids: list[str], provider_id: str) -> dict:
        if not self.repo.get("app_profile", profile_id):
            raise ArgusError("missing_app_profile", "The requested app profile does not exist.", 404)
        missing = [sid for sid in suite_ids if not self.repo.get("test_suite", sid)]
        if missing:
            raise ArgusError("missing_test_suite", "One or more test suites do not exist.", 404, {"suite_ids": missing})
        provider = ProviderService(self.db).get_public(provider_id)
        if provider is None:
            raise ArgusError("provider_unavailable", "The requested provider target does not exist.", 404, {"provider_id": provider_id})
        resolved_provider_id = provider_id
        fallback_reason = None
        if provider_id != "provider-mock" and provider.get("status") != "available" and provider.get("status") != "available_configured":
            resolved_provider_id = "provider-mock"
            fallback_reason = f"{provider_id} is not ready; deterministic mock provider used instead."
        report = run_eval(profile_id, suite_ids, resolved_provider_id)
        report["requested_provider_id"] = provider_id
        report["provider_metadata"] = {
            **report.get("provider_metadata", {}),
            "requested_provider_id": provider_id,
            "resolved_provider_id": resolved_provider_id,
            "fallback_used": resolved_provider_id != provider_id,
            "fallback_reason": fallback_reason,
        }
        self.repo.upsert("eval_run", report)
        for index, finding in enumerate(report["findings"]):
            finding_doc = {**finding, "id": f"{report['id']}-{index}", "run_id": report["id"]}
            self.repo.upsert("finding", finding_doc)
        self.audit.record("eval_run", report["id"], "completed", metadata={"profile_id": profile_id, "suite_ids": suite_ids, "risk_score": report["risk_score"], "requested_provider_id": provider_id, "resolved_provider_id": resolved_provider_id, "fallback_reason": fallback_reason})
        return report
