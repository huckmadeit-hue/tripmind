from typing import TypedDict, List, Optional, Dict, Any

class MarketState(TypedDict):
    symbol: str
    price: float
    volume: float
    order_flow_imbalance: float
    vwap: float
    vwap_bands: Dict[str, float]
    cvd_value: float
    cvd_trend: str
    regime: str  # "TRENDING_UP", "RANGING", "VOLATILE", etc.

class TradeSignal(TypedDict):
    id: str
    source: str
    action: str  # "BUY", "SELL", "FLATTEN"
    confidence: float
    reasoning: str
    timestamp: float

class SystemState(TypedDict):
    # Global State
    market_data: Dict[str, MarketState]
    active_signals: List[TradeSignal]
    
    # Portfolio State
    positions: Dict[str, float]
    closed_trades: List[Dict[str, Any]]
    approved_orders: List[Dict[str, Any]]
    pnl_daily: float
    drawdown_pct: float
    
    # Agent States
    orchestrator_thought: str
    risk_status: str  # "NORMAL", "CAUTION", "HALT"
    
    # Messages/Communication
    messages: List[str]
    alerts: List[str]
    sent_signal_ids: List[str]
    
    # Learning Parameters (Dynamic)
    strategy_params: Dict[str, Any]
