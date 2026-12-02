import json
import urllib.request
import urllib.parse
import urllib.error
import os

from dotenv import load_dotenv


class WebSearchError(Exception):
    pass


def search_web(query: str, max_results: int = 5, country: str = "FR", search_lang: str = "fr", freshness: str|None = None) -> dict:

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty")

    max_results = max(1, min(max_results, 20))

    load_dotenv()
    base_url = os.getenv("SEARCH_ENDPOINT") + "/search"

    freshness_mapping = {
        "pd": "day",
        "pw": "week",
        "pm": "month",
        "py": "year"
    }

    params = {
        "q": query,
        "format": "json",
        "language": search_lang,
        "safesearch": 1
    }

    if freshness:
        if freshness not in freshness_mapping:
            raise ValueError("Invalid freshness filter")

        params["time_range"] = freshness_mapping[freshness]

    url = base_url + "?" + urllib.parse.urlencode(params)
    print(url)

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Accept": "application/json"
        }
    )

    try:
        with urllib.request.urlopen(request, timeout=15) as response:

            raw = response.read().decode("utf-8", errors="replace")

            content_type = response.headers.get("Content-Type", "")

            if "json" not in content_type.lower():
                raise WebSearchError(
                    f"Expected JSON but received {content_type}. "
                    f"Response preview: {raw[:300]}"
                )

            try:
                data = json.loads(raw)
            except json.JSONDecodeError:
                raise WebSearchError(
                    f"Invalid JSON response: {raw[:300]}"
                )


    except urllib.error.HTTPError as e:
        raise WebSearchError(f"Search HTTP error: {e.code}")

    except urllib.error.URLError as e:
        raise WebSearchError(f"Search connection error: {e.reason}")

    except TimeoutError:
        raise WebSearchError("Search request timed out")

    except json.JSONDecodeError:
        raise WebSearchError("Invalid JSON response from search engine")

    results = []

    for item in data.get("results", [])[:max_results]:

        results.append({
            "title": item.get("title"),
            "url": item.get("url"),
            "description": item.get("content"),
            "published": item.get("publishedDate")
        })


    print(results)

    return {
        "query": query,
        "total_results": len(results),
        "results": results
    }
