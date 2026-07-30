from __future__ import annotations

from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field, HttpUrl, model_validator
from pydantic.alias_generators import to_camel

AnalysisStatus = Literal["pending", "processing", "completed", "failed"]
ClaimVerdict = Literal[
    "Supported", "Partially supported", "Contradicted", "Insufficient evidence"
]
EvidenceRelationship = Literal["supporting", "contradicting", "neutral"]


class ApiModel(BaseModel):
    model_config = ConfigDict(
        alias_generator=to_camel,
        populate_by_name=True,
        serialize_by_alias=True,
        str_strip_whitespace=True,
    )


class ArticleTextRequest(ApiModel):
    title: str = Field(min_length=5, max_length=500)
    content: str = Field(min_length=80, max_length=50_000)


class ArticleUrlRequest(ApiModel):
    url: HttpUrl


class ClaimVerifyRequest(ApiModel):
    claim: str = Field(min_length=10, max_length=2_000)


class AnalysisJob(ApiModel):
    analysis_id: str
    status: AnalysisStatus
    error: str | None = None


class Article(ApiModel):
    id: str
    title: str
    source: str
    author: str | None = None
    published_at: datetime | None = None
    url: HttpUrl | None = None
    excerpt: str | None = None
    topic: str | None = None


class Evidence(ApiModel):
    id: str
    source: str
    title: str
    passage: str
    url: HttpUrl
    published_at: datetime | None = None
    relationship: EvidenceRelationship
    reliability_score: int = Field(ge=0, le=100)
    semantic_similarity: float = Field(ge=0, le=1)


class Claim(ApiModel):
    id: str
    text: str
    verdict: ClaimVerdict
    score: int = Field(ge=0, le=100)
    confidence: float = Field(ge=0, le=1)
    importance: float = Field(ge=0, le=1)
    explanation: str
    entities: list[str]
    evidence: list[Evidence]


class Credibility(ApiModel):
    score: int = Field(ge=0, le=100)
    label: str
    confidence: Literal["Low", "Medium", "High"]


class ScoreBreakdownItem(ApiModel):
    label: str
    score: int = Field(ge=0, le=100)
    weight: int = Field(ge=0, le=100)


class VerificationReport(ApiModel):
    analysis_id: str
    status: Literal["completed"] = "completed"
    created_at: datetime
    article: Article
    credibility: Credibility
    summary: str
    warnings: list[str]
    score_breakdown: list[ScoreBreakdownItem]
    claims: list[Claim]


class AnalysisResponse(ApiModel):
    analysis_id: str
    status: AnalysisStatus
    error: str | None = None
    report: VerificationReport | None = None


class DashboardStatistics(ApiModel):
    total_analyses: int
    supported_claims: int
    contradicted_claims: int
    uncertain_claims: int
    average_credibility: int
    credibility_distribution: list[dict[str, str | int]]
    topic_distribution: list[dict[str, str | int]]


class RegisterRequest(ApiModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class LoginRequest(ApiModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class User(ApiModel):
    id: str
    name: str
    email: EmailStr


class AuthResponse(ApiModel):
    access_token: str
    user: User


class HealthResponse(ApiModel):
    status: Literal["ok"] = "ok"
    provider: Literal["openai", "local"]


# Models consumed directly by the structured-output verifier.
class EvidenceDraft(BaseModel):
    source: str
    title: str
    passage: str
    url: str
    published_at: str
    relationship: EvidenceRelationship
    reliability_score: int = Field(ge=0, le=100)
    semantic_similarity: float = Field(ge=0, le=1)


class ClaimDraft(BaseModel):
    text: str
    verdict: ClaimVerdict
    score: int = Field(ge=0, le=100)
    confidence: float = Field(ge=0, le=1)
    importance: float = Field(ge=0, le=1)
    explanation: str
    entities: list[str]
    evidence: list[EvidenceDraft]


class ExtractedClaimDraft(BaseModel):
    text: str
    importance: float = Field(ge=0, le=1)
    entities: list[str]


class ArticleExtractionDraft(BaseModel):
    article_title: str
    source: str
    author: str
    published_at: str
    topic: str
    claims: list[ExtractedClaimDraft] = Field(min_length=1, max_length=8)


class ClaimAssessmentDraft(BaseModel):
    verdict: ClaimVerdict
    score: int = Field(ge=0, le=100)
    confidence: float = Field(ge=0, le=1)
    explanation: str
    warnings: list[str]
    evidence: list[EvidenceDraft] = Field(max_length=6)


class VerificationDraft(BaseModel):
    article_title: str
    source: str
    author: str
    published_at: str
    topic: str
    summary: str
    warnings: list[str]
    claims: list[ClaimDraft] = Field(min_length=1, max_length=8)

    @model_validator(mode="after")
    def citations_required_for_firm_verdicts(self) -> VerificationDraft:
        for claim in self.claims:
            if claim.verdict != "Insufficient evidence" and not claim.evidence:
                claim.verdict = "Insufficient evidence"
                claim.score = min(claim.score, 49)
                claim.confidence = min(claim.confidence, 0.5)
                claim.explanation = "No usable source citation was returned, so this claim cannot be verified."
        return self
