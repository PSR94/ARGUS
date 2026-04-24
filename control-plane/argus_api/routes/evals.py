from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from argus_api.dependencies.db import get_session
from database.repositories.document_repository import DocumentRepository
from schemas.api import EvalRunRequest, ExportRequest
from services.orchestration.eval_service import EvalService
from services.reports.service import ReportService

router = APIRouter(prefix="/api/v1")
@router.post("/evals/run")
def run_eval(payload: EvalRunRequest, db: Session = Depends(get_session)): return EvalService(db).run(payload.profile_id, payload.suite_ids, payload.provider_id)
@router.get("/evals")
def list_evals(db: Session = Depends(get_session)): return DocumentRepository(db).list_recent("eval_run", limit=100)
@router.get("/evals/{id}")
def get_eval(id: str, db: Session = Depends(get_session)): return ReportService(db).get(id)
@router.get("/evals/{id}/findings")
def eval_findings(id: str, db: Session = Depends(get_session)):
    return [f for f in DocumentRepository(db).list("finding") if f.get("id", "").startswith(id) or f.get("run_id") == id]
@router.get("/findings")
def findings(db: Session = Depends(get_session)): return DocumentRepository(db).list("finding")
@router.get("/reports/{id}")
def get_report(id: str, db: Session = Depends(get_session)): return ReportService(db).get(id)
@router.get("/reports/{id}/artifacts")
def get_report_artifacts(id: str, db: Session = Depends(get_session)): return ReportService(db).get(id).get("artifacts", [])
@router.post("/reports/{id}/export")
def export_report(id: str, payload: ExportRequest, db: Session = Depends(get_session)): return ReportService(db).export(id, payload.format)
