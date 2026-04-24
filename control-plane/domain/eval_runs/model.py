from dataclasses import dataclass

@dataclass(frozen=True)
class RunRef:
    id: str
    provider_id: str
