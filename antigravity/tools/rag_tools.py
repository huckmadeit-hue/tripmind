import random
from typing import List, Dict

def query_knowledge_base(query: str) -> str:
    """
    Mock RAG: Queries the vector database/NotebookLM.
    """
    responses = [
        "Recent papers suggest increasing stop loss in high volatility.",
        "Market structure indicates a shift to mean reversion.",
        "No significant strategic shifts detected.",
        "Liquidity analysis suggests aggressive entry on VWAP retests."
    ]
    return random.choice(responses)

def get_latest_news() -> List[str]:
    """
    Mock News Feed.
    """
    return [
        "Fed Chair Powell speaks at 2PM.",
        "Gold futures volume spiking.",
        "S&P 500 approaching all-time high."
    ]
