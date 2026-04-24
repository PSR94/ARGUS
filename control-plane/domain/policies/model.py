from dataclasses import dataclass

@dataclass(frozen=True)
class PolicyRef:
    id: str
    severity: str
    enabled: bool = True
