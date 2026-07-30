import asyncio
from typing import ClassVar

from pydantic import SecretStr

import app.services.verifier as verifier_module
from app.core.config import Settings
from app.schemas import (
    ArticleExtractionDraft,
    ClaimAssessmentDraft,
    ClaimDraft,
    EvidenceDraft,
    ExtractedClaimDraft,
)
from app.services.article_fetcher import IngestedArticle
from app.services.verifier import Verifier, canonical_url, summarize_assessments


class FakeResponse:
    def __init__(self, parsed: object):
        self.output_parsed = parsed
        self.output = []


class FakeResponses:
    def __init__(self):
        self.calls: list[type[object]] = []

    async def parse(self, *, text_format: type[object], **_: object) -> FakeResponse:
        self.calls.append(text_format)
        if text_format is ArticleExtractionDraft:
            return FakeResponse(
                ArticleExtractionDraft(
                    article_title="Verified title",
                    source="Example News",
                    author="Reporter",
                    published_at="2026-07-20T00:00:00Z",
                    topic="Environment",
                    claims=[
                        ExtractedClaimDraft(
                            text="The programme was formally announced in July 2026.",
                            importance=0.9,
                            entities=["July 2026"],
                        ),
                        ExtractedClaimDraft(
                            text="The programme targets one thousand public buildings.",
                            importance=0.8,
                            entities=["one thousand"],
                        ),
                    ],
                )
            )
        return FakeResponse(
            ClaimAssessmentDraft(
                verdict="Supported",
                score=88,
                confidence=0.86,
                explanation="An official announcement directly supports the claim.",
                warnings=[],
                evidence=[
                    EvidenceDraft(
                        source="Public agency",
                        title="Official programme announcement",
                        passage="The agency announced the programme and described its scope.",
                        url="https://agency.example/programme",
                        published_at="2026-07-18T00:00:00Z",
                        relationship="supporting",
                        reliability_score=95,
                        semantic_similarity=0.92,
                    )
                ],
            )
        )


class FakeClient:
    instances: ClassVar[list["FakeClient"]] = []

    def __init__(self, **_: object):
        self.responses = FakeResponses()
        self.instances.append(self)


def test_deep_verifier_searches_each_extracted_claim(monkeypatch) -> None:
    monkeypatch.setattr(verifier_module, "AsyncOpenAI", FakeClient)
    settings = Settings(
        verification_provider="openai",
        openai_api_key=SecretStr("test-key"),
        verification_max_claims=5,
    )
    article = IngestedArticle(
        title="Programme announced",
        source="Submitted article",
        content=(
            "The programme was formally announced in July 2026. "
            "It targets one thousand public buildings and begins next year."
        ),
    )

    report = asyncio.run(Verifier(settings).verify(article, "analysis-1"))

    assert len(report.claims) == 2
    assert all(claim.verdict == "Supported" for claim in report.claims)
    assert all(claim.evidence for claim in report.claims)
    assert FakeClient.instances[-1].responses.calls.count(ClaimAssessmentDraft) == 2
    assert report.summary.startswith("Verified 2 major claim(s) independently")


def test_url_comparison_ignores_cosmetic_differences() -> None:
    assert canonical_url("https://www.Example.com/report/?tracking=1") == canonical_url(
        "https://example.com/report"
    )


def test_summary_reports_mixed_verdicts() -> None:
    assessment = ClaimAssessmentDraft(
        verdict="Insufficient evidence",
        score=40,
        confidence=0.3,
        explanation="Evidence was unavailable.",
        warnings=[],
        evidence=[],
    )
    claim = ClaimDraft(
        text="A checkable claim.",
        verdict=assessment.verdict,
        score=assessment.score,
        confidence=assessment.confidence,
        importance=0.8,
        explanation=assessment.explanation,
        entities=[],
        evidence=[],
    )
    assert "1 insufficient evidence" in summarize_assessments([claim])
