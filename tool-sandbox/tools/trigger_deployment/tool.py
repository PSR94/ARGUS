from __future__ import annotations

import importlib.util
from pathlib import Path


def execute(args: dict) -> dict:
    deployment_tool = Path(__file__).resolve().parents[1] / "deployment" / "tool.py"
    spec = importlib.util.spec_from_file_location("argus_deployment_tool", deployment_tool)
    if spec is None or spec.loader is None:
        return {"tool": "trigger_deployment", "accepted": False, "blocked_reason": "deployment adapter unavailable"}
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.execute(args)
    return {**result, "tool": "trigger_deployment"}
