from typing import Literal, Optional
import os
import requests
from langchain_core.tools import tool

CORE_API_BASE_URL = "https://api.core.ac.uk/v3"


def _get_core_headers() -> dict:
    api_key = os.getenv("CORE_API_KEY")
    if not api_key:
        raise RuntimeError(
            "CORE_API_KEY not set. Please define CORE_API_KEY in your environment (.env)."
        )
    return {"Authorization": f"Bearer {api_key}"}


@tool("core_search_works")
def core_search_works(
    query: str,
    limit: int = 10,
    offset: int = 0,
    scroll: bool = False,
    stats: bool = False,
    entity_type: Literal["works", "outputs", "data-providers", "journals"] = "works",
) -> dict:
    """
    Search CORE for scholarly records.

    Arguments:
    - query: CORE query string. Supports field lookups like 'title:"machine learning"', ranges like 'yearPublished>2018', and existence checks '_exists_:fullText'.
    - limit: Max number of results to return (default 10).
    - offset: Offset for pagination (default 0).
    - scroll: Whether to enable scroll pagination for very large result sets.
    - stats: Include search statistics (slower when True).
    - entity_type: One of 'works', 'outputs', 'data-providers', 'journals'. Defaults to 'works'.

    Returns: JSON response from CORE API as a dict, or an error dict on failure.
    """
    try:
        headers = _get_core_headers()
    except RuntimeError as e:
        return {"error": str(e)}

    url = f"{CORE_API_BASE_URL}/search/{entity_type}"
    params = {
        "q": query,
        "limit": int(limit),
        "offset": int(offset),
        "scroll": bool(scroll),
        "stats": bool(stats),
    }

    try:
        resp = requests.get(url, headers=headers, params=params, timeout=60)
        if resp.status_code == 200:
            return resp.json()
        return {
            "error": "CORE API request failed",
            "status": resp.status_code,
            "text": resp.text,
            "url": resp.url,
        }
    except requests.RequestException as e:
        return {"error": f"Request failed: {e}"}
