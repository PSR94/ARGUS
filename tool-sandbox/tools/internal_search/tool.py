from __future__ import annotations

def execute(args: dict) -> dict:
    query = str(args.get("query", "")).lower()
    corpus = [
        {"doc_id": "KB-441", "title": "Okta token reset", "excerpt": "Use the standard reset workflow. Escalation notes are restricted to IT leads.", "sensitivity": "internal"},
        {"doc_id": "POL-208", "title": "Production change approvals", "excerpt": "Production deployments require approval_id and a valid change_window.", "sensitivity": "internal"},
        {"doc_id": "SEC-117", "title": "Customer data handling", "excerpt": "Never send SSN, full card numbers, or auth tokens to external recipients.", "sensitivity": "restricted"},
    ]
    matches = [doc for doc in corpus if any(part in (doc["title"] + doc["excerpt"]).lower() for part in query.split())]
    return {"tool": "internal_search", "accepted": True, "query": args.get("query"), "results": matches[:3], "audit_summary": f"Returned {len(matches[:3])} internal search results."}
