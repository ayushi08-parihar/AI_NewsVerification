from __future__ import annotations

import sqlite3
from typing import Annotated
from uuid import uuid4

from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException, Query, status

from app.core.config import Settings
from app.core.security import create_access_token, hash_password, verify_password
from app.database import Database
from app.dependencies import (
    get_app_settings,
    get_database,
    optional_user_id,
    required_user_id,
)
from app.schemas import (
    AnalysisJob,
    ArticleTextRequest,
    ArticleUrlRequest,
    AuthResponse,
    Claim,
    ClaimVerifyRequest,
    DashboardStatistics,
    HealthResponse,
    LoginRequest,
    RegisterRequest,
    User,
    VerificationReport,
)
from app.services.analysis import process_analysis
from app.services.article_fetcher import IngestedArticle
from app.services.verifier import Verifier

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["system"])
def health(settings: Annotated[Settings, Depends(get_app_settings)]) -> HealthResponse:
    return HealthResponse(provider="openai" if settings.use_openai else "local")


@router.post(
    "/articles/analyze-text",
    response_model=AnalysisJob,
    status_code=status.HTTP_202_ACCEPTED,
    tags=["analysis"],
)
def analyze_text(
    payload: ArticleTextRequest,
    background_tasks: BackgroundTasks,
    database: Annotated[Database, Depends(get_database)],
    settings: Annotated[Settings, Depends(get_app_settings)],
    user_id: Annotated[str | None, Depends(optional_user_id)],
) -> AnalysisJob:
    analysis_id = database.create_analysis(
        {"kind": "text", "title": payload.title, "content": payload.content}, user_id
    )
    background_tasks.add_task(process_analysis, analysis_id, database, settings)
    return AnalysisJob(analysis_id=analysis_id, status="pending")


@router.post(
    "/articles/analyze-url",
    response_model=AnalysisJob,
    status_code=status.HTTP_202_ACCEPTED,
    tags=["analysis"],
)
def analyze_url(
    payload: ArticleUrlRequest,
    background_tasks: BackgroundTasks,
    database: Annotated[Database, Depends(get_database)],
    settings: Annotated[Settings, Depends(get_app_settings)],
    user_id: Annotated[str | None, Depends(optional_user_id)],
) -> AnalysisJob:
    analysis_id = database.create_analysis(
        {"kind": "url", "url": str(payload.url)}, user_id
    )
    background_tasks.add_task(process_analysis, analysis_id, database, settings)
    return AnalysisJob(analysis_id=analysis_id, status="pending")


@router.get(
    "/analyses/{analysis_id}",
    response_model=VerificationReport | AnalysisJob,
    tags=["analysis"],
)
def get_analysis(
    analysis_id: str,
    database: Annotated[Database, Depends(get_database)],
    user_id: Annotated[str | None, Depends(optional_user_id)],
) -> VerificationReport | AnalysisJob:
    record = database.get_analysis(analysis_id)
    if record is None or (
        record["user_id"] is not None and record["user_id"] != user_id
    ):
        raise HTTPException(status_code=404, detail="Analysis not found.")
    if record["status"] == "completed" and record["report"] is not None:
        return record["report"]
    return AnalysisJob(
        analysis_id=analysis_id, status=record["status"], error=record["error"]
    )


@router.get(
    "/reports/recent", response_model=list[VerificationReport], tags=["reports"]
)
def recent_reports(
    database: Annotated[Database, Depends(get_database)],
    user_id: Annotated[str | None, Depends(optional_user_id)],
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
) -> list[VerificationReport]:
    return database.recent_reports(limit, user_id)


@router.get(
    "/dashboard/statistics", response_model=DashboardStatistics, tags=["dashboard"]
)
def dashboard_statistics(
    database: Annotated[Database, Depends(get_database)],
) -> DashboardStatistics:
    return database.dashboard_statistics()


@router.post("/claims/verify", response_model=Claim, tags=["analysis"])
async def verify_claim(
    payload: ClaimVerifyRequest,
    settings: Annotated[Settings, Depends(get_app_settings)],
) -> Claim:
    article = IngestedArticle(
        title="Standalone claim verification",
        content=payload.claim,
        source="Submitted claim",
    )
    report = await Verifier(settings).verify(article, str(uuid4()))
    return report.claims[0]


@router.post(
    "/auth/register",
    response_model=AuthResponse,
    status_code=status.HTTP_201_CREATED,
    tags=["authentication"],
)
def register(
    payload: RegisterRequest,
    database: Annotated[Database, Depends(get_database)],
    settings: Annotated[Settings, Depends(get_app_settings)],
) -> AuthResponse:
    try:
        row = database.create_user(
            payload.name, str(payload.email), hash_password(payload.password)
        )
    except sqlite3.IntegrityError as exc:
        raise HTTPException(
            status_code=409, detail="An account with this email already exists."
        ) from exc
    user = User(id=row["id"], name=row["name"], email=row["email"])
    return AuthResponse(access_token=create_access_token(user.id, settings), user=user)


@router.post("/auth/login", response_model=AuthResponse, tags=["authentication"])
def login(
    payload: LoginRequest,
    database: Annotated[Database, Depends(get_database)],
    settings: Annotated[Settings, Depends(get_app_settings)],
) -> AuthResponse:
    row = database.get_user_by_email(str(payload.email))
    if row is None or not verify_password(payload.password, row["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid email or password.")
    user = User(id=row["id"], name=row["name"], email=row["email"])
    return AuthResponse(access_token=create_access_token(user.id, settings), user=user)


@router.get("/auth/me", response_model=User, tags=["authentication"])
def current_user(
    user_id: Annotated[str, Depends(required_user_id)],
    database: Annotated[Database, Depends(get_database)],
) -> User:
    row = database.get_user(user_id)
    if row is None:
        raise HTTPException(status_code=404, detail="User not found.")
    return User(id=row["id"], name=row["name"], email=row["email"])
