from dataclasses import dataclass

@dataclass(frozen=True)
class AppProfileRef:
    id: str
    risk_tolerance: str
