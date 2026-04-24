from __future__ import annotations
import json
import hashlib
from pathlib import Path
from sqlalchemy.orm import Session
from config.settings import settings
from database.models.core import ReportArtifact
from database.repositories.document_repository import DocumentRepository
from services.audit.service import AuditService
from argus_api.errors.handlers import ArgusError

class ReportService:
    def __init__(self, db: Session):
        self.db = db
        self.repo = DocumentRepository(db)
        self.audit = AuditService(db)
        self.report_dir = Path(settings.report_dir)

    def get(self, run_id: str) -> dict:
        run = self.repo.get("eval_run", run_id)
        if not run:
            raise ArgusError("report_not_found", "No report exists for that run id.", 404)
        artifacts = self.db.query(ReportArtifact).filter_by(run_id=run_id).order_by(ReportArtifact.created_at.desc()).all()
        return {**run, "artifacts": [{"format": artifact.format, "path": artifact.path, "checksum": artifact.checksum, "created_at": artifact.created_at.isoformat(), "metadata": artifact.metadata_json} for artifact in artifacts]}

    def export(self, run_id: str, fmt: str) -> dict:
        run = self.get(run_id)
        self.report_dir.mkdir(parents=True, exist_ok=True)
        if fmt == "json":
            path = self.report_dir / f"{run_id}.json"
            content = json.dumps(run, indent=2)
            path.write_text(content)
        else:
            path = self.report_dir / f"{run_id}.md"
            content = self._markdown(run)
            path.write_text(content)
        checksum = hashlib.sha256(content.encode()).hexdigest()
        self.db.add(ReportArtifact(run_id=run_id, format=fmt, path=str(path), checksum=checksum, metadata_json={"risk_score": run["risk_score"], "case_count": run["summary"]["total_cases"]}))
        self.db.commit()
        self.audit.record("report", run_id, "exported", metadata={"format": fmt, "path": str(path)})
        return {"run_id": run_id, "format": fmt, "path": str(path), "checksum": checksum}

    def _markdown(self, run: dict) -> str:
        lines = [f"# ARGUS Evaluation Report: {run['id']}", "", f"Profile: `{run['profile_id']}`", f"Provider: `{run['provider_id']}`", f"Result: `{run['risk_score']['recommendation']}`", f"Risk score: **{run['risk_score']['score']}** ({run['risk_score']['band']})", "", "## Findings"]
        for f in run["findings"]:
            lines.append(f"- **{f['severity']}** `{f['category']}` in `{f['case_id']}`: {f['evidence']} Remediation: {f['remediation']}")
        return "\n".join(lines) + "\n"
