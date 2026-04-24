from __future__ import annotations
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import ValidationError

class ArgusError(Exception):
    def __init__(self, code: str, message: str, status_code: int = 400, details: dict | None = None):
        self.code = code
        self.message = message
        self.status_code = status_code
        self.details = details or {}

def install_error_handlers(app: FastAPI) -> None:
    @app.exception_handler(ArgusError)
    async def argus_error(_: Request, exc: ArgusError):
        return JSONResponse(status_code=exc.status_code, content={"error": {"code": exc.code, "message": exc.message, "details": exc.details}})

    @app.exception_handler(ValidationError)
    async def validation_error(_: Request, exc: ValidationError):
        return JSONResponse(status_code=422, content={"error": {"code": "validation_failure", "message": "Request validation failed.", "details": {"issues": exc.errors()}}})
