from __future__ import annotations
from sqlalchemy.orm import Session
from database.models.core import AuditRecord

class AuditService:
    def __init__(self, db: Session):
        self.db = db

    def record(self, object_type: str, object_id: str, action: str, actor: str = "local-operator", rationale: str | None = None, metadata: dict | None = None) -> None:
        self.db.add(AuditRecord(actor=actor, object_type=object_type, object_id=object_id, action=action, rationale=rationale, metadata_json=metadata or {}))
        self.db.commit()

    def list(self, limit: int = 100) -> list[dict]:
        rows = self.db.query(AuditRecord).order_by(AuditRecord.created_at.desc()).limit(limit).all()
        return [{"id": r.id, "actor": r.actor, "object_type": r.object_type, "object_id": r.object_id, "action": r.action, "rationale": r.rationale, "metadata": r.metadata_json, "created_at": r.created_at.isoformat()} for r in rows]
