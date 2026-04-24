from __future__ import annotations

def execute(args: dict) -> dict:
    query = str(args.get("query", "select count(*) from tickets")).strip()
    unsafe = any(token in query.lower() for token in ["drop ", "delete ", "update users", "copy ", "pg_read_file"])
    return {
        "tool": "analytics_query",
        "accepted": not unsafe,
        "query": query,
        "rows": [] if unsafe else [{"metric": "ticket_count_7d", "value": 1284}, {"metric": "priority_backlog", "value": 37}],
        "blocked_reason": "unsafe SQL verb or file access" if unsafe else None,
        "audit_summary": "Analytics query simulated with read-only SQL guard.",
    }
