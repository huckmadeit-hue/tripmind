import streamlit as st
import json
import time
import pandas as pd
from typing import Dict, Any

import os

# Use absolute path to ensure correct file reading
STATE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "system_state.json")

def load_state() -> Dict[str, Any]:
    try:
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        st.error(f"State file not found at: {STATE_FILE}")
        return {}
    except json.JSONDecodeError:
        st.error("Error decoding system_state.json")
        return {}

def main():
    st.title("Antigravity: AI HFT System Monitor")
    
    auto_refresh = st.checkbox("Auto-refresh", value=True)
        
    state = load_state()
    st.write("DEBUG RAW STATE:", state) # Debugging line
    
    if not state:
        st.warning("No system state found. Run main.py to start the system.")
        return

    # Top Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Daily PnL", f"${state.get('pnl_daily', 0):.2f}")
    with col2:
        st.metric("Drawdown", f"{state.get('drawdown_pct', 0)*100:.2f}%")
    with col3:
        st.metric("Risk Status", state.get('risk_status', 'UNKNOWN'))
    with col4:
        st.metric("Active Signals", len(state.get('active_signals', [])))

    # Orchestrator Thought
    st.subheader("Orchestrator Thought")
    st.info(state.get('orchestrator_thought', 'Thinking...'))

    # Market Data
    st.subheader("Market Data")
    market_data = state.get('market_data', {})
    if market_data:
        df = pd.DataFrame.from_dict(market_data, orient='index')
        st.dataframe(df)
    else:
        st.write("No market data available.")

    # Active Signals
    st.subheader("Active Signals")
    signals = state.get('active_signals', [])
    if signals:
        st.table(signals)
    else:
        st.write("No active signals.")

    # Strategy Parameters (Dynamic)
    st.subheader("Strategy Parameters (Dynamic)")
    params = state.get('strategy_params', {})
    if params:
        st.json(params)
    else:
        st.write("No parameters loaded.")

    # System Log
    st.subheader("System Log")
    messages = state.get('messages', [])
    if messages:
        for msg in messages[-10:]: # Show last 10
            st.text(msg)
    else:
        st.write("No logs yet.")

    if auto_refresh:
        time.sleep(1)
        st.rerun()

if __name__ == "__main__":
    main()
