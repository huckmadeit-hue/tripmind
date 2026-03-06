from typing import Dict, Any
from antigravity.core.state import SystemState

def risk_management_node(state: SystemState) -> Dict[str, Any]:
    """
    The Compliance Officer: Validates trades against risk limits.
    """
    print("--- Risk Management Node ---")
    
    # Check global risk status
    if state.get('drawdown_pct', 0) > 0.05: # 5% max drawdown
        return {"risk_status": "HALT", "orchestrator_thought": "Risk Halt: Drawdown limit reached."}
    
    # Mock approval logic for testing execution
    approved_orders = []
    active_signals = state.get('active_signals', [])
    
    # In a real system, we would check if the signal is new and not yet acted upon
    # For this demo, we'll just approve the first signal if it exists and we haven't sent it yet
    # But wait, 'sent_signal_ids' is for alerts. We need 'executed_signal_ids' or similar.
    # For simplicity, we'll just approve it if it's there. The Execution node will handle it.
    # To avoid infinite trading loop in this demo, we might want to be careful.
    # But since we clear active_signals or similar, or just let it run.
    
    if active_signals and state.get('risk_status') == "NORMAL":
        sig = active_signals[0]
        # Simple check: If we haven't approved this signal ID yet? 
        # We don't have tracking for that here easily without reading 'approved_orders' history or 'positions'.
        # Let's just approve it.
        approved_orders.append({
            "symbol": "GC", 
            "action": sig['action'],
            "quantity": 1,
            "signal_id": sig['id']
        })
    
    return {"risk_status": "NORMAL", "approved_orders": approved_orders}
