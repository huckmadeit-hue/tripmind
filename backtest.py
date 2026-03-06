import asyncio
import yfinance as yf
import pandas as pd
from antigravity.core.config import load_config
from antigravity.core.state import SystemState
from antigravity.agents.orchestrator import orchestrator_node
from antigravity.agents.data_analysis import data_analysis_node
from antigravity.agents.risk_manager import risk_management_node
from antigravity.agents.execution import execution_node
from antigravity.agents.research import research_node
from antigravity.agents.optimization import optimization_node
from antigravity.core.database import init_db
from langgraph.graph import StateGraph, END

# Mock Communication for Backtest (Silence)
def mock_communication_node(state: SystemState):
    return {}

async def run_backtest(symbol: str = "GC=F", period: str = "5d"):
    print(f"Starting Backtest for {symbol} over {period}...")
    init_db()
    
    # Fetch Historical Data
    ticker = yf.Ticker(symbol)
    history = ticker.history(period=period, interval="1h") # 1h for speed
    
    if history.empty:
        print("No data found.")
        return

    print(f"Loaded {len(history)} bars.")
    
    # Setup Graph
    workflow = StateGraph(SystemState)
    workflow.add_node("research", research_node)
    workflow.add_node("optimization", optimization_node)
    workflow.add_node("data_analysis", data_analysis_node)
    workflow.add_node("orchestrator", orchestrator_node)
    workflow.add_node("risk_management", risk_management_node)
    workflow.add_node("execution", execution_node)
    workflow.add_node("communication", mock_communication_node)
    
    workflow.set_entry_point("research")
    workflow.add_edge("research", "optimization")
    workflow.add_edge("optimization", "data_analysis")
    workflow.add_edge("data_analysis", "orchestrator")
    workflow.add_edge("orchestrator", "risk_management")
    workflow.add_edge("risk_management", "execution")
    workflow.add_edge("execution", "communication")
    workflow.add_edge("communication", END)
    
    app = workflow.compile()
    
    # Initial State
    state = {
        "market_data": {},
        "active_signals": [],
        "positions": {},
        "closed_trades": [],
        "approved_orders": [],
        "pnl_daily": 0.0,
        "drawdown_pct": 0.0,
        "orchestrator_thought": "",
        "risk_status": "NORMAL",
        "messages": [],
        "alerts": [],
        "sent_signal_ids": [],
        "strategy_params": {"min_confidence": 0.7}
    }
    
    # Replay Loop
    for index, row in history.iterrows():
        # Inject Historical Data as "Current" Market Data
        vwap = row['Close'] # Simplified
        state['market_data'] = {
            "GC": {
                "symbol": "GC",
                "price": row['Close'],
                "volume": row['Volume'],
                "vwap": vwap,
                "vwap_bands": {"upper": vwap*1.002, "lower": vwap*0.998},
                "cvd_value": 0, # No order flow in daily data
                "cvd_trend": "FLAT",
                "regime": "UNKNOWN"
            }
        }
        
        # Run Graph
        state = await app.ainvoke(state)
        
        # Track PnL (Mock)
        if state.get('approved_orders'):
            print(f"[{index}] Order Approved: {state['approved_orders']}")
            
    print("Backtest Complete.")

if __name__ == "__main__":
    asyncio.run(run_backtest())
