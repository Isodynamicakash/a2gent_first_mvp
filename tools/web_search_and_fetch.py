import os
import aiohttp
import logging
from typing import List
from models import WebSearchResult
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger("agent")

SERPAPI_KEY = os.environ.get("SERPAPI_KEY")

async def fetch_serpapi_results(query: str, num_results: int = 5) -> List[WebSearchResult]:
    results: List[WebSearchResult] = []
    if not SERPAPI_KEY:
        raise ValueError("SERPAPI_KEY missing")
    url = f"https://serpapi.com/search.json?q={query}&num={num_results}&api_key={SERPAPI_KEY}"
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=20) as resp:
                data = await resp.json()
                for idx, r in enumerate(data.get("organic_results", [])[:num_results], 1):
                    results.append(WebSearchResult(
                        url=r.get("link"),
                        title=r.get("title"),
                        snippet=r.get("snippet"),
                        rank=idx,
                        source="SERPAPI",
                        fetch_status=resp.status
                    ))
    except Exception as e:
        logger.exception("Error fetching SERP results")
    return results

async def fetch_url_content(urls: List[str]) -> List[WebSearchResult]:
    results: List[WebSearchResult] = []
    async with aiohttp.ClientSession() as session:
        for url in urls:
            try:
                async with session.get(url, timeout=20) as resp:
                    text = await resp.text()
                    results.append(WebSearchResult(
                        url=url,
                        fetch_status=resp.status,
                        snippet=text[:300]
                    ))
            except Exception as e:
                results.append(WebSearchResult(url=url, error=str(e)))
    return results

async def web_search_and_fetch(query_or_url: str, num_results: int = 5):
    if query_or_url.startswith("http"):
        return await fetch_url_content([query_or_url])
    else:
        return await fetch_serpapi_results(query_or_url, num_results=num_results)
