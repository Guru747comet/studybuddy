"""Lightweight DuckDuckGo web search helpers."""

import logging
import re
from typing import Any
from urllib.parse import urljoin

from ddgs import DDGS

logger = logging.getLogger(__name__)

_GREETINGS = {
    "hi",
    "hello",
    "hey",
    "hey there",
    "good morning",
    "good afternoon",
    "good evening",
    "how are you",
    "thanks",
    "thank you",
}
_SEARCH_CUES = re.compile(
    r"\b(latest|current|currently|today|now|recent|recently|news|weather|"
    r"price|stock|score|this week|this month|this year|"
    r"how many|who won|who is the (?:current|present))\b",
    re.IGNORECASE,
)


def should_search_web(text: str) -> bool:
    """Return whether a normal chat message likely needs up-to-date facts."""
    query = text.strip()
    if not query or query.startswith("/"):
        return False

    normalized = re.sub(r"[.!?]+$", "", query.lower()).strip()
    if normalized in _GREETINGS:
        return False
    return _SEARCH_CUES.search(query) is not None


def search_web(query: str, max_results: int = 4) -> list[dict[str, Any]]:
    """Search the web, returning an empty list and logging if search fails."""
    if max_results < 1:
        raise ValueError("max_results must be at least 1")

    try:
        results = list(DDGS().text(query, max_results=max_results))
    except Exception as error:
        logger.info(
            "Default web search backend failed (%s); retrying with Google.",
            type(error).__name__,
        )
        results = []

    if results:
        return results

    try:
        return list(DDGS().text(query, max_results=max_results, backend="google"))
    except Exception as error:
        logger.warning("Web search failed (%s).", type(error).__name__)
        return []


def format_search_context(query: str, results: list[dict[str, Any]]) -> str:
    """Format search results for the model without adding them to saved history."""
    lines = [f"Web search results for: {query}"]
    for index, result in enumerate(results, start=1):
        title = str(result.get("title") or "Untitled result")
        url = str(result.get("href") or result.get("url") or "")
        if url.startswith("/"):
            url = urljoin("https://duckduckgo.com", url)
        snippet = str(result.get("body") or result.get("snippet") or "")
        lines.append(f"{index}. {title}\n   URL: {url}\n   {snippet}")
    return "\n".join(lines)
