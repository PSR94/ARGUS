from dataclasses import dataclass

@dataclass(frozen=True)
class FindingRef:
    severity: str
    category: str
    policy_id: str
