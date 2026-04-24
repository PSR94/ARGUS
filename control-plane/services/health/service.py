from __future__ import annotations
from sqlalchemy import text
from sqlalchemy.orm import Session

class HealthService:
    def __init__(self, db: Session):
        self.db = db

    def dependencies(self) -> dict:
        database = "ok"
        try:
            self.db.execute(text("select 1"))
        except Exception as exc:
            database = f"unavailable:{exc.__class__.__name__}"
        return {"database": database, "provider_default": "mock", "deterministic_mode": True}
