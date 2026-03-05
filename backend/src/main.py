import os
from pathlib import Path
from typing import List, Dict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_tavily import TavilySearch

# Load environment variables from keys/.env
BASE_DIR = Path(__file__).resolve().parents[2]
load_dotenv(BASE_DIR / "keys" / ".env")

# Tavily web search setup
os.environ["TAVILY_API_KEY"] = os.getenv("TAVILY_API_KEY", "")

tavily_search = TavilySearch(
    max_results=5,
    search_depth="advanced",
    include_answer=True,
)


def search_web_results(insurance_name: str, state: str, network_type: str) -> List[Dict]:
    """
    Uses Tavily to fetch real-time web results for timely filing limits.

    Returns:
        List of dicts with keys: title, url, content.
    """
    query = (
        f"{insurance_name} timely filing limit {state} "
        f"{network_type} insurance claim deadline"
    )
    raw = tavily_search.invoke(query)
    # raw may be a dict {"answer": ..., "results": [...]} or already a list
    if isinstance(raw, dict):
        items = raw.get("results", [])
    else:
        items = raw if isinstance(raw, list) else []
    results = []
    for item in items:
        if isinstance(item, dict):
            results.append({
                "title":   item.get("title", "No title"),
                "url":     item.get("url", ""),
                "content": item.get("content", ""),
            })
    return results

# LLM setup
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.2,
    openai_api_key=os.getenv("OPENAI_API_KEY"),
)

# Prompt — web context injected so the LLM grounds its answer in live data
SYSTEM_PROMPT = """You are an expert medical billing and coding specialist with deep knowledge
of insurance timely filing limits across all US states and payer types.

You will receive real-time web search results as supporting context. Use them to strengthen
your answer, but rely on your own expertise when the web results are incomplete or contradictory.
Always advise the user to verify deadlines directly with the payer.

Structure your response in the following sections:
1. **Timely Filing Limit** – The specific deadline (e.g., 90 days, 1 year from DOS).
2. **Clock Start Date** – When the filing window begins (Date of Service, Discharge, EOB, etc.).
3. **Key Rules & Exceptions** – Any special conditions, re-filing rules, or exceptions.
4. **Late Filing Denial Handling** – What to do if a claim is denied for timely filing.
5. **Verification Tip** – How to confirm the limit directly with the payer.
"""

HUMAN_PROMPT = """Provide the timely filing limit details for the following:

- **Insurance / Payer:** {insurance_name}
- **State:** {state}
- **Network Type:** {network_type}

--- Real-Time Web Search Context ---
{web_context}
-------------------------------------

Give a comprehensive explanation covering deadlines, exceptions, and best practices."""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),
    ("human", HUMAN_PROMPT),
])

chain = prompt | llm | StrOutputParser()


def _build_web_context(web_results: List[Dict]) -> str:
    """Format Tavily results into a concise text block for the LLM prompt."""
    if not web_results:
        return "No web results available."
    lines = []
    for i, r in enumerate(web_results, 1):
        lines.append(f"[{i}] {r['title']}\nURL: {r['url']}\n{r['content'][:400]}")
    return "\n\n".join(lines)


def stream_filing_limit(insurance_name: str, state: str, network_type: str,
                        web_results: List[Dict] = None):
    """
    Streams the AI timely filing limit explanation token-by-token,
    using Tavily web results as grounding context.

    Yields string chunks suitable for Streamlit's st.write_stream().
    """
    web_context = _build_web_context(web_results or [])
    yield from chain.stream({
        "insurance_name": insurance_name,
        "state":          state,
        "network_type":   network_type,
        "web_context":    web_context,
    })
