from __future__ import annotations

from contextlib import asynccontextmanager
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import router
from app.core.config import Settings, get_settings
from app.database import Database


def create_app(settings: Settings | None = None) -> FastAPI:
    configured = settings or get_settings()
    if (
        configured.environment == "production"
        and configured.jwt_secret.get_secret_value() == "change-me-before-production"
    ):
        raise RuntimeError("JWT_SECRET must be changed in production.")

    database = Database(configured.database_path)

    @asynccontextmanager
    async def lifespan(_: FastAPI):
        database.initialize()
        yield

    application = FastAPI(
        title=configured.app_name,
        version="1.0.0",
        description="Evidence-first article and claim verification API.",
        lifespan=lifespan,
    )
    application.state.settings = configured
    application.state.database = database
    application.add_middleware(
        CORSMiddleware,
        allow_origins=configured.allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @application.middleware("http")
    async def request_id_header(request: Request, call_next):
        request_id = request.headers.get("x-request-id", str(uuid4()))
        response = await call_next(request)
        response.headers["x-request-id"] = request_id
        return response

    application.include_router(router, prefix=configured.api_prefix)
    return application


app = create_app()
