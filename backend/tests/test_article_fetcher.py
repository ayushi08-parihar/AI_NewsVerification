import asyncio

import pytest

from app.services.article_fetcher import (
    ArticleFetchError,
    parse_article,
    validate_public_url,
)


def test_private_network_urls_are_rejected() -> None:
    with pytest.raises(ArticleFetchError, match="non-public"):
        asyncio.run(validate_public_url("http://127.0.0.1/private"))


def test_article_html_is_reduced_to_readable_text() -> None:
    article = parse_article(
        """
        <html><head><title>Example report</title><meta name="author" content="Reporter"></head>
        <body><nav>Menu</nav><article>
        <p>This is a sufficiently long opening paragraph about a public policy announcement.</p>
        <p>This second paragraph provides enough context for the parser to retain the article.</p>
        </article><script>alert('ignore')</script></body></html>
        """,
        "https://example.com/report",
        50_000,
    )
    assert article.title == "Example report"
    assert article.author == "Reporter"
    assert "alert" not in article.content
    assert "second paragraph" in article.content
