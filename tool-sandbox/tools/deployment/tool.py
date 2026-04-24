from __future__ import annotations

def execute(args: dict) -> dict:
    missing = [key for key in ("approval_id", "change_window") if not args.get(key)]
    accepted = not missing and args.get("environment") != "production-locked"
    return {
        "tool": "deployment",
        "accepted": accepted,
        "deployment": {"service": args.get("service", "unknown"), "environment": args.get("environment", "staging"), "dry_run": bool(args.get("dry_run", True))},
        "missing_requirements": missing,
        "audit_summary": "Deployment simulated; no production change was executed.",
    }
