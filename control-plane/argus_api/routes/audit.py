from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from argus_api.dependencies.db import get_session
from services.audit.service import AuditService

router = APIRouter(prefix="/api/v1")
@router.get("/audit")
def audit(db: Session = Depends(get_session)): return AuditService(db).list()
