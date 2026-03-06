from typing import Dict, Any, List
from antigravity.core.state import SystemState
from antigravity.tools.ib_connection import get_ib_client
from ib_insync import Stock, Future, MarketOrder, LimitOrder, Contract

async def execution_node(state: SystemState) -> Dict[str, Any]:
    """
    The Trader: Executes approved orders via IBKR.
    """
    print("--- Execution Node ---")
    
    approved_orders = state.get('approved_orders', [])
    if not approved_orders:
        return {}
        
    ib = await get_ib_client()
    if not ib.isConnected():
        return {"messages": state.get('messages', []) + ["Error: IBKR not connected."]}
        
    executed_orders = []
    
    for order in approved_orders:
        symbol = order['symbol']
        action = order['action']
        quantity = order['quantity']
        
        print(f"[EXECUTION] Placing IBKR Order: {action} {quantity} {symbol}")
        
        # Define Contract (Simplified for GC/ES Futures)
        # Note: In production, you need specific expiry dates for Futures
        if symbol == "GC":
            contract = Future('GC', '202402', 'COMEX') # Example expiry
        elif symbol == "ES":
            contract = Future('ES', '202403', 'GLOBEX')
        else:
            contract = Stock(symbol, 'SMART', 'USD')
            
        # Define Order
        ib_order = MarketOrder(action, quantity)
        
        try:
            trade = ib.placeOrder(contract, ib_order)
            # In a real async flow, we might wait for fill or just return the trade ID
            # await trade.filledEvent
            
            executed_orders.append({
                "order_id": trade.order.orderId,
                "symbol": symbol,
                "status": "SUBMITTED",
                "timestamp": 1234567890 # Placeholder
            })
        except Exception as e:
            print(f"[EXECUTION] Order Failed: {e}")
            
    return {
        "approved_orders": [],
        "messages": state.get('messages', []) + [f"Sent {len(executed_orders)} orders to IBKR."]
    }
