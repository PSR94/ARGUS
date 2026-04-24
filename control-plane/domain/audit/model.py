from dataclasses import dataclass

@dataclass(frozen=True)
class AuditEvent:
    object_type: str
    object_id: str
    action: str
