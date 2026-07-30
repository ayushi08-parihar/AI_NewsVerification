from __future__ import annotations

import asyncio
import ipaddress
import socket
from dataclasses import dataclass
from datetime import datetime
from urllib.parse import urljoin, urlparse

import httpx
from bs4 import BeautifulSoup


class ArticleFetchError(ValueError):
    pass


@dataclass(slots=True)
class IngestedArticle:
    title: str
    content: str
    source: str
    url: str | None = None
    author: str | None = None
    published_at: datetime | None = None


async def validate_public_url(url: str) -> None:
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise ArticleFetchError("Only public HTTP and HTTPS URLs are supported.")
    if parsed.username or parsed.password:
        raise ArticleFetchError("URLs containing credentials are not allowed.")
    if parsed.port not in {None, 80, 443}:
        raise ArticleFetchError("Only standard HTTP and HTTPS ports are allowed.")

    try:
        addresses = await asyncio.to_thread(
            socket.getaddrinfo,
            parsed.hostname,
            parsed.port or 443,
            type=socket.SOCK_STREAM,
        )
    except socket.gaierror as exc:
        raise ArticleFetchError("The article hostname could not be resolved.") from exc

    if not addresses:
        raise ArticleFetchError("The article hostname could not be resolved.")
    for address in addresses:
        ip = ipaddress.ip_address(address[4][0])
        if not ip.is_global:
            raise ArticleFetchError(
                "Private or non-public network addresses are not allowed."
            )


async def fetch_article(
    url: str,
    *,
    timeout_seconds: float,
    max_download_bytes: int,
    max_characters: int,
) -> IngestedArticle:
    current_url = url
    headers = {
        "User-Agent": "VeriNewsBot/1.0 (+news verification; contact site administrator)",
        "Accept": "text/html, text/plain;q=0.9",
    }
    async with httpx.AsyncClient(timeout=timeout_seconds, headers=headers) as client:
        for _ in range(4):
            await validate_public_url(current_url)
            async with client.stream(
                "GET", current_url, follow_redirects=False
            ) as response:
                if response.status_code in {301, 302, 303, 307, 308}:
                    location = response.headers.get("location")
                    if not location:
                        raise ArticleFetchError(
                            "The article redirect did not include a location."
                        )
                    current_url = urljoin(current_url, location)
                    continue
                response.raise_for_status()
                content_type = response.headers.get("content-type", "").lower()
                if "text/html" not in content_type and "text/plain" not in content_type:
                    raise ArticleFetchError(
                        "The URL did not return an HTML or plain-text article."
                    )
                chunks: list[bytes] = []
                downloaded = 0
                async for chunk in response.aiter_bytes():
                    downloaded += len(chunk)
                    if downloaded > max_download_bytes:
                        raise ArticleFetchError(
                            "The downloaded article exceeds the size limit."
                        )
                    chunks.append(chunk)
                body = b"".join(chunks).decode(
                    response.encoding or "utf-8", errors="replace"
                )
                return parse_article(body, str(response.url), max_characters)
    raise ArticleFetchError("The article redirected too many times.")


def parse_article(html: str, url: str, max_characters: int) -> IngestedArticle:
    soup = BeautifulSoup(html, "html.parser")
    for node in soup(["script", "style", "noscript", "svg", "nav", "footer", "aside"]):
        node.decompose()

    title = _meta(soup, "property", "og:title") or _meta(soup, "name", "twitter:title")
    if not title and soup.title:
        title = soup.title.get_text(" ", strip=True)
    title = title or "Untitled article"

    author = _meta(soup, "name", "author") or _meta(soup, "property", "article:author")
    published_raw = (
        _meta(soup, "property", "article:published_time")
        or _meta(soup, "name", "date")
        or _time_value(soup)
    )
    published_at = _parse_datetime(published_raw)

    article_node = soup.find("article") or soup.find("main") or soup.body or soup
    paragraphs = [
        paragraph.get_text(" ", strip=True)
        for paragraph in article_node.find_all("p")
        if len(paragraph.get_text(" ", strip=True)) >= 30
    ]
    content = "\n\n".join(paragraphs)
    if len(content) < 80:
        content = article_node.get_text(" ", strip=True)
    content = " ".join(content.split())[:max_characters]
    if len(content) < 80:
        raise ArticleFetchError(
            "The page did not contain enough readable article text."
        )

    return IngestedArticle(
        title=title[:500],
        content=content,
        source=urlparse(url).hostname or "Submitted URL",
        url=url,
        author=author,
        published_at=published_at,
    )


def _meta(soup: BeautifulSoup, attribute: str, value: str) -> str | None:
    node = soup.find("meta", attrs={attribute: value})
    content = node.get("content") if node else None
    return str(content).strip() if content else None


def _time_value(soup: BeautifulSoup) -> str | None:
    node = soup.find("time")
    if not node:
        return None
    value = node.get("datetime") or node.get_text(" ", strip=True)
    return str(value).strip() if value else None


def _parse_datetime(value: str | None) -> datetime | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
