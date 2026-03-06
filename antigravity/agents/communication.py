from typing import Dict, Any, List
from antigravity.core.state import SystemState

def communication_node(state: SystemState) -> Dict[str, Any]:
    """
    The Reporter: Sends alerts for new signals or critical events.
    """
    print("--- Communication Node ---")
    
    active_signals = state.get('active_signals', [])
    sent_ids = state.get('sent_signal_ids', [])
    new_sent_ids = list(sent_ids)
    
    alerts_sent = []
    
    for signal in active_signals:
        if signal['id'] not in sent_ids:
            # Send Alert (Mock)
            alert_msg = f"🚨 ALERT: {signal['action']} {signal['source']} | Conf: {signal['confidence']}"
            print(f"\n[DISCORD MOCK] Sending: {alert_msg}\n")
            
            alerts_sent.append(alert_msg)
            new_sent_ids.append(signal['id'])
            
    return {
        "sent_signal_ids": new_sent_ids,
        "alerts": state.get('alerts', []) + alerts_sent
    }
