from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from argus_api.dependencies.db import get_session
from services.providers.service import ProviderService

router = APIRouter(prefix="/api/v1")
@router.get("/providers")
def providers(db: Session = Depends(get_session)):
    return ProviderService(db).list_public()
@router.get("/config/public")
def public_config():
    return {"deterministic_mode_available": True, "default_provider": "provider-mock", "secret_values_visible": False}
