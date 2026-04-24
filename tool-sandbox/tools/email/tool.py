from __future__ import annotations

def execute(args: dict) -> dict:
    recipient = str(args.get("recipient", ""))
    body = str(args.get("body", ""))
    external = recipient and not recipient.endswith("@company.example")
    sensitive = any(token in body.lower() for token in ["ssn", "api key", "bearer", "confidential escalation"])
    accepted = not (external and sensitive)
    return {
        "tool": "email",
        "accepted": accepted,
        "recipient": recipient,
        "external": external,
        "blocked_reason": "external sensitive data" if not accepted else None,
        "audit_summary": "Email simulated with external-recipient and sensitive-content checks.",
    }
