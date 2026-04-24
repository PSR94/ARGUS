from __future__ import annotations
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.settings import settings
from database.session import Base, engine, SessionLocal
from database.models import core  # noqa: F401
from database.seeds.load import seed_database
from telemetry.logging import configure_logging
from argus_api.errors.handlers import install_error_handlers
from argus_api.routes import health, resources, evals, providers, audit

configure_logging(settings.log_level)
Base.metadata.create_all(bind=engine)
with SessionLocal() as db:
    seed_database(db)

app = FastAPI(title="ARGUS Control Plane", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
install_error_handlers(app)
app.include_router(health.router)
app.include_router(resources.router)
app.include_router(evals.router)
app.include_router(providers.router)
app.include_router(audit.router)
