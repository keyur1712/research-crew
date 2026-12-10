import requests
from bs4 import BeautifulSoup
from crewai.tools import tool


@tool("web_search")
def web_search(query: str) -> str:
    """Search the web and return the top results (title, url, snippet)."""
    try:
        from ddgs import DDGS
        results = DDGS().text(query, max_results=6)
        return "\n\n".join(f"{r['title']}\n{r['href']}\n{r['body']}" for r in results) or "No results."
    except Exception as e:  # keep the agent alive on tool failure
        return f"Search failed: {e}"


@tool("read_webpage")
def read_webpage(url: str) -> str:
    """Download a web page and return its readable text (first 6000 characters)."""
    try:
        r = requests.get(url, timeout=15, headers={"User-Agent": "Mozilla/5.0 ResearchCrew"})
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        for t in soup(["script", "style", "nav", "footer", "header"]):
            t.decompose()
        text = " ".join(soup.get_text(" ").split())
        return text[:6000] or "Page had no readable text."
    except Exception as e:
        return f"Could not read {url}: {e}"
