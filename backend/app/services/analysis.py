from __future__ import annotations

import logging

from app.core.config import Settings
from app.database import Database
from app.services.article_fetcher import (
    ArticleFetchError,
    IngestedArticle,
    fetch_article,
)
from app.services.verifier import VerificationError, Verifier

logger = logging.getLogger(__name__)


async def process_analysis(
    analysis_id: str, database: Database, settings: Settings
) -> None:
    database.set_processing(analysis_id)
    record = database.get_analysis(analysis_id)
    if record is None:
        return

    try:
        payload = record["input"]
        if payload["kind"] == "url":
            article = await fetch_article(
                payload["url"],
                timeout_seconds=settings.request_timeout_seconds,
                max_download_bytes=settings.max_download_bytes,
                max_characters=settings.max_article_characters,
            )
        else:
            article = IngestedArticle(
                title=payload["title"],
                content=payload["content"][: settings.max_article_characters],
                source="Submitted article",
            )
        report = await Verifier(settings).verify(article, analysis_id)
        database.complete_analysis(analysis_id, report)
    except (ArticleFetchError, VerificationError) as exc:
        database.fail_analysis(analysis_id, str(exc))
    except Exception:
        logger.exception(
            "Unexpected analysis failure", extra={"analysis_id": analysis_id}
        )
        database.fail_analysis(
            analysis_id,
            "Analysis failed unexpectedly. Check the backend logs and provider configuration.",
        )
