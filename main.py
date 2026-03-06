import asyncio
from typing import Dict, Any
from langgraph.graph import StateGraph, END
from antigravity.core.config import load_config
from antigravity.core.state import SystemState
from antigravity.agents.orchestrator import orchestrator_node
from antigravity.agents.data_analysis import data_analysis_node
from antigravity.agents.risk_manager import risk_management_node
from antigravity.tools.market_data import get_mock_market_data

from antigravity.agents.communication import communication_node
from antigravity.agents.research import research_node
from antigravity.agents.optimization import optimization_node
from antigravity.agents.execution import execution_node
from antigravity.core.database import init_db

async def main():
    print("Starting Antigravity System...")
    init_db()
    config = load_config()
    
    # Initialize State
    market_data = await get_mock_market_data()
    initial_state: SystemState = {
        "market_data": market_data,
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
        "strategy_params": config['strategy_params']
    }
    
    # Define Graph
    workflow = StateGraph(SystemState)
    
    # Add Nodes
    workflow.add_node("research", research_node)
    workflow.add_node("optimization", optimization_node)
    workflow.add_node("data_analysis", data_analysis_node)
    workflow.add_node("orchestrator", orchestrator_node)
    workflow.add_node("risk_management", risk_management_node)
    workflow.add_node("execution", execution_node)
    workflow.add_node("communication", communication_node)
    
    # Define Edges
    workflow.set_entry_point("research")
    workflow.add_edge("research", "optimization")
    workflow.add_edge("optimization", "data_analysis")
    workflow.add_edge("data_analysis", "orchestrator")
    workflow.add_edge("orchestrator", "risk_management")
    workflow.add_edge("risk_management", "execution")
    workflow.add_edge("execution", "communication")
    workflow.add_edge("communication", END)
    
    # Compile
    app = workflow.compile()
    
    print("Running Antigravity Loop... Press Ctrl+C to stop.")
    import json
    import time
    
    current_state = initial_state
    
    try:
        while True:
            # Run one step of the graph
            # Note: In a real LangGraph, we'd likely use a recursive graph or a runner.
            # For this architecture, we invoke the graph with the current state.
            # Since our graph currently ends, we re-invoke it.
            # In a persistent graph, we would just stream events.
            
            result = await app.ainvoke(current_state)
            
            # Update current state for next iteration (carry over portfolio/params)
            # But refresh market data (simulated by re-running the graph which calls mock data)
            # Actually, our nodes generate new data.
            current_state = result
            
            # Save state for Dashboard
            with open("system_state.json", "w") as f:
                json.dump(current_state, f, indent=2)
            
            print(f"Cycle Complete. Regime: {result.get('market_data', {}).get('GC', {}).get('regime')} | Signals: {len(result.get('active_signals', []))}")
            
            time.sleep(2) # Simulate tick interval
            
    except KeyboardInterrupt:
        print("System stopped by user.")

if __name__ == "__main__":
    asyncio.run(main())
