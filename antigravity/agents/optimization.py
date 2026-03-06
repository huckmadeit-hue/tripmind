from typing import Dict, Any, List
from antigravity.core.state import SystemState
import random

def optimization_node(state: SystemState) -> Dict[str, Any]:
    """
    The Learner: Analyzes closed trades and tunes parameters.
    """
    print("--- Optimization Node ---")
    
    closed_trades = state.get('closed_trades', [])
    if not closed_trades:
        # Simulate a closed trade occasionally for testing
        if random.random() > 0.95:
            mock_trade = {
                "id": f"trade_{random.randint(1000,9999)}",
                "pnl": -50.0, # Loss
                "reason": "Stop Loss Hit"
            }
            print(f"[OPTIMIZATION] Analyzing new closed trade: {mock_trade}")
            return {"closed_trades": [mock_trade]}
        return {}
        
    # Analyze trades
    updates = {}
    current_params = state.get('strategy_params', {})
    
    for trade in closed_trades:
        if trade['pnl'] < 0:
            print(f"[OPTIMIZATION] Detected loss in {trade['id']}. Analyzing...")
            # Mock analysis: If loss, tighten confidence threshold
            new_conf = min(0.95, current_params.get('min_confidence', 0.7) + 0.01)
            updates['min_confidence'] = new_conf
            print(f"[OPTIMIZATION] Increasing min_confidence to {new_conf:.2f}")
            
    # Clear processed trades (in a real system we'd mark them as analyzed)
    # For this state implementation, we'll just keep them but maybe filter in the loop
    # To avoid infinite loops, we return empty closed_trades to "consume" them
    
    if updates:
        return {
            "strategy_params": {**current_params, **updates},
            "closed_trades": [] # Clear queue
        }
        
    return {"closed_trades": []} # Clear queue if no updates
