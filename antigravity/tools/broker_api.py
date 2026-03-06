import random
from typing import Dict, Any

def place_order(symbol: str, action: str, quantity: int, order_type: str = "MARKET") -> Dict[str, Any]:
    """
    Mock Broker: Places an order.
    """
    order_id = f"ord_{random.randint(10000, 99999)}"
    print(f"[BROKER] Placing {order_type} {action} {quantity} {symbol} (ID: {order_id})")
    
    return {
        "order_id": order_id,
        "status": "FILLED",
        "fill_price": 2050.50 if symbol == "GC" else 4800.25,
        "timestamp": 1234567890
    }
