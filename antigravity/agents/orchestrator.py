from typing import Dict, Any
from antigravity.core.state import SystemState

def determine_regime(market_data: Dict[str, Any]) -> str:
    # Placeholder logic for regime detection
    # In real implementation, this would use volatility, trend strength, etc.
    return "RANGING"

def orchestrator_node(state: SystemState) -> Dict[str, Any]:
    """
    The Brain: Manages system state and delegates tasks.
    """
    print("--- Orchestrator Node ---")
    
    # 1. Analyze Market Regime
    # For simplicity, we just look at the first symbol's data if available
    regime = "UNKNOWN"
    if state.get('market_data'):
        regime = determine_regime(state['market_data'])
    
    # 2. Aggregate Signals
    valid_signals = []
    min_confidence = state.get('strategy_params', {}).get('min_confidence', 0.7)
    
    for signal in state.get('active_signals', []):
        if signal['confidence'] > min_confidence:
            valid_signals.append(signal)
            
    # 3. Decision Logic
    next_action = "WAIT"
    target_trade = None
    thought = f"Regime is {regime}. Processing {len(valid_signals)} signals."
    
    if valid_signals:
        # Simple consensus or highest confidence logic
        best_signal = max(valid_signals, key=lambda x: x['confidence'])
        # In a real system, we would create a TradeRequest object here
        thought += f" Best signal: {best_signal['action']} on {best_signal['source']}."
        next_action = "REQUEST_RISK_CHECK"
        
    return {
        "orchestrator_thought": thought,
        # We don't update market_data here, that comes from the data feed
    }
