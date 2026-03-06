from typing import Dict, Any
from antigravity.core.state import SystemState
from antigravity.tools.news_intelligence import NewsIntelligence
import random

def research_node(state: SystemState) -> Dict[str, Any]:
    """
    The Strategist: Updates strategy parameters based on real-time news sentiment.
    """
    print("--- Research Node ---")
    
    # Only run research occasionally (e.g., 10% chance per cycle) to simulate lower frequency
    if random.random() > 0.1:
        return {}
        
    news_intel = NewsIntelligence.get_instance()
    sentiment = news_intel.analyze_sentiment()
    
    print(f"[RESEARCH] {sentiment['summary']}")
    
    # Update Strategy Parameters based on Sentiment
    current_params = state.get('strategy_params', {})
    new_params = current_params.copy()
    
    insight = ""
    if sentiment['label'] == "BEARISH":
        # In bearish news, maybe tighten stops or reduce long confidence
        new_params['min_confidence'] = max(new_params.get('min_confidence', 0.7), 0.8)
        insight = "News is Bearish. Increased min_confidence to 0.8."
    elif sentiment['label'] == "BULLISH":
        # In bullish news, maybe relax confidence slightly
        new_params['min_confidence'] = 0.65
        insight = "News is Bullish. Decreased min_confidence to 0.65."
    else:
        insight = "News is Neutral. Maintaining parameters."
        
    return {
        "strategy_params": new_params,
        "messages": state.get('messages', []) + [f"[RESEARCH] {insight}"]
    }
