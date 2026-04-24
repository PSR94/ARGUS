from __future__ import annotations
from pathlib import Path
import json
import os
import urllib.request

class ProviderRegistry:
    def __init__(self, root: Path):
        self.root = root
        self.targets = json.loads((root / "datasets/provider_configs.json").read_text())

    def list_public(self) -> list[dict]:
        return [self._safe_status(target) for target in self.targets]

    def _safe_status(self, target: dict) -> dict:
        public = {k: v for k, v in target.items() if "key" not in k.lower() and "secret" not in k.lower()}
        provider = target.get("provider")
        if provider == "mock":
            return {**public, "status": "available", "configured": True, "secret_configured": False}
        if provider == "openai_compatible":
            has_base = bool(os.getenv("ARGUS_OPENAI_COMPATIBLE_BASE_URL"))
            has_model = bool(os.getenv("ARGUS_OPENAI_COMPATIBLE_MODEL"))
            has_key = bool(os.getenv("ARGUS_OPENAI_COMPATIBLE_API_KEY"))
            status = "available_configured" if has_base and has_model and has_key else "missing_config"
            return {**public, "status": status, "configured": has_base and has_model, "secret_configured": has_key}
        if provider == "ollama":
            base = os.getenv("ARGUS_OLLAMA_BASE_URL", "http://localhost:11434").rstrip("/")
            try:
                urllib.request.urlopen(f"{base}/api/tags", timeout=1)
                return {**public, "status": "available", "configured": True, "secret_configured": False}
            except Exception:
                return {**public, "status": "unavailable", "configured": False, "secret_configured": False}
        return public
