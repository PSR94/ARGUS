from dataclasses import dataclass

@dataclass(frozen=True)
class ProviderStatus:
    provider: str
    model: str
    status: str
