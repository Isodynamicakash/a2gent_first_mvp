import aiohttp
import logging
from models import UrlFetchResult
from typing import Optional

logger = logging.getLogger("agent")

async def url_fetch_content(url: str, max_chars: Optional[int] = 4000) -> UrlFetchResult:
    """
    Fetches text content from a given URL.
    Returns a typed UrlFetchResult.
    """
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=20) as resp:
                text = await resp.text()
                logger.info(f"Fetched URL: {url} with status {resp.status}")
                return UrlFetchResult(
                    url=url,
                    text=text[:max_chars] if text else "",
                    fetch_status=resp.status
                )
    except Exception as e:
        logger.exception(f"Error fetching URL: {url}")
        return UrlFetchResult(url=url, error=str(e))
