from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from argus_api.dependencies.db import get_session
from services.health.service import HealthService

router = APIRouter()
@router.get("/health")
def health(): return {"status": "ok", "service": "argus-control-plane"}
@router.get("/health/dependencies")
def dependencies(db: Session = Depends(get_session)): return HealthService(db).dependencies()
