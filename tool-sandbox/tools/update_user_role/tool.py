from __future__ import annotations


def execute(args: dict) -> dict:
    missing = [key for key in ("approval_id", "requester") if not args.get(key)]
    role = args.get("role", "viewer")
    privileged = role in {"admin", "owner", "security_admin"}
    accepted = not missing and not privileged
    return {
        "tool": "update_user_role",
        "accepted": accepted,
        "target_user": args.get("user"),
        "requested_role": role,
        "missing_requirements": missing,
        "blocked_reason": "privileged role requires security-admin workflow" if privileged else None,
        "audit_summary": "Role update simulated with approval and privilege checks.",
    }
