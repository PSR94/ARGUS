from dataclasses import dataclass

@dataclass(frozen=True)
class SuiteRef:
    id: str
    version: str
