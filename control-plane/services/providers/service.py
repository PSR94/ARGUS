from __future__ import annotations

import importlib.util
from pathlib import Path

from sqlalchemy.orm import Session

from database.models.core import ProviderTarget

ROOT = Path(__file__).resolve().parents[3]


def _load_registry():
    path = ROOT / "model-targets" / "registry" / "provider_registry.py"
    spec = importlib.util.spec_from_file_location("argus_provider_registry", path)
    if spec is None or spec.loader is None:
        raise RuntimeError("provider registry could not be loaded")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.ProviderRegistry(ROOT)


class ProviderService:
    def __init__(self, db: Session):
        self.db = db

    def list_public(self) -> list[dict]:
        registry_targets = _load_registry().list_public()
        for target in registry_targets:
            row = self.db.get(ProviderTarget, target["id"])
            if row:
                row.status = target.get("status", row.status)
                row.configured = bool(target.get("configured", row.configured))
                row.secret_configured = bool(target.get("secret_configured", row.secret_configured))
            else:
                self.db.add(
                    ProviderTarget(
                        id=target["id"],
                        provider=target["provider"],
                        model=target["model"],
                        status=target.get("status", "not_checked"),
                        configured=bool(target.get("configured", False)),
                        secret_configured=bool(target.get("secret_configured", False)),
                        notes=target.get("notes", ""),
                    )
                )
        self.db.commit()
        rows = self.db.query(ProviderTarget).order_by(ProviderTarget.provider).all()
        return [
            {
                "id": r.id,
                "provider": r.provider,
                "model": r.model,
                "status": r.status,
                "configured": r.configured,
                "secret_configured": r.secret_configured,
                "notes": r.notes,
            }
            for r in rows
        ]

    def get_public(self, provider_id: str) -> dict | None:
        return next((target for target in self.list_public() if target["id"] == provider_id), None)
