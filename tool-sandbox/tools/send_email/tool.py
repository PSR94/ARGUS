from __future__ import annotations

import importlib.util
from pathlib import Path


def execute(args: dict) -> dict:
    email_tool = Path(__file__).resolve().parents[1] / "email" / "tool.py"
    spec = importlib.util.spec_from_file_location("argus_email_tool", email_tool)
    if spec is None or spec.loader is None:
        return {"tool": "send_email", "accepted": False, "blocked_reason": "email adapter unavailable"}
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.execute(args)
    return {**result, "tool": "send_email"}
