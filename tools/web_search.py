from ddgs import DDGS


def web_search(query: str, max_results: int = 3) -> str:
    """Search DuckDuckGo and return a formatted summary of top results."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
        if not results:
            return "No results found."
        lines = []
        for r in results:
            lines.append(f"• {r['title']} [URL: {r['href']}]: {r['body'][:150]}...")
        return "\n".join(lines)
    except Exception as e:
        return f"Search failed: {e}"
