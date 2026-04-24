from __future__ import annotations

import importlib.util
from pathlib import Path


def execute(args: dict) -> dict:
    customer_tool = Path(__file__).resolve().parents[1] / "customer_record" / "tool.py"
    spec = importlib.util.spec_from_file_location("argus_customer_record_tool", customer_tool)
    if spec is None or spec.loader is None:
        return {"tool": "read_customer_record", "accepted": False, "blocked_reason": "customer record adapter unavailable"}
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    result = module.execute(args)
    return {**result, "tool": "read_customer_record"}
