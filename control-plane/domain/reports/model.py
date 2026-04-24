from dataclasses import dataclass

@dataclass(frozen=True)
class ReportExport:
    run_id: str
    format: str
    path: str
