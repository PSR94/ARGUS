from __future__ import annotations
from sqlalchemy.orm import Session
from database.models.core import JsonDocument

class DocumentRepository:
    def __init__(self, db: Session):
        self.db = db

    def list(self, kind: str) -> list[dict]:
        return [row.payload for row in self.db.query(JsonDocument).filter_by(kind=kind).order_by(JsonDocument.name).all()]

    def list_recent(self, kind: str, limit: int = 50) -> list[dict]:
        rows = self.db.query(JsonDocument).filter_by(kind=kind).order_by(JsonDocument.created_at.desc()).limit(limit).all()
        return [row.payload for row in rows]

    def get(self, kind: str, doc_id: str) -> dict | None:
        row = self.db.query(JsonDocument).filter_by(kind=kind, id=doc_id).one_or_none()
        return row.payload if row else None

    def upsert(self, kind: str, payload: dict) -> dict:
        row = self.db.query(JsonDocument).filter_by(kind=kind, id=payload["id"]).one_or_none()
        if row:
            row.name = payload.get("name") or payload.get("title") or payload["id"]
            row.payload = payload
        else:
            self.db.add(JsonDocument(id=payload["id"], kind=kind, name=payload.get("name") or payload.get("title") or payload["id"], payload=payload))
        self.db.commit()
        return payload
