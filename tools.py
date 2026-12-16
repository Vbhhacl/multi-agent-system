
import streamlit as st
import requests

from langchain.tools import tool
from bs4 import BeautifulSoup
from tavily import TavilyClient


# ==========================================
# 1. LOAD TAVILY API KEY FROM STREAMLIT
# ==========================================

try:
    tavily_api_key = st.secrets["TAVILY_API_KEY"]

except KeyError:
    st.error("TAVILY_API_KEY is missing from Streamlit Secrets.")
    st.stop()


if not tavily_api_key:
    st.error("TAVILY_API_KEY is empty.")
    st.stop()


# ==========================================
# 2. INITIALIZE TAVILY CLIENT
# ==========================================

tavily = TavilyClient(api_key=tavily_api_key)


# ==========================================
# 3. WEB SEARCH TOOL
# ==========================================

@tool
def web_search(query: str) -> str:
    """Search the web for recent and reliable information on a topic.
    Returns titles, URLs and snippets.
    """

    try:
        results = tavily.search(
            query=query,
            max_results=5
        )

        out = []

        for r in results.get("results", []):
            out.append(
                f"Title: {r.get('title', 'No title')}\n"
                f"URL: {r.get('url', 'No URL')}\n"
                f"Snippet: {r.get('content', '')[:300]}\n"
            )

        if not out:
            return "No search results found."

        return "\n----\n".join(out)

    except Exception as e:
        return f"Web search failed: {str(e)}"


# ==========================================
# 4. URL SCRAPING TOOL
# ==========================================

@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""

    try:
        resp = requests.get(
            url,
            timeout=8,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()

        return soup.get_text(
            separator=" ",
            strip=True
        )[:3000]

    except Exception as e:
        return f"Could not scrape URL: {str(e)}"
