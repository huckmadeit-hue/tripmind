# Antigravity Paper Trading Checklist

## 1. Pre-Flight Checks
- [ ] **IBKR TWS / Gateway is Running**: Ensure you are logged into your **Paper Trading** account (Account ID usually starts with `DU`).
- [ ] **API Settings Configured**:
    - [ ] "Enable ActiveX and Socket Clients" is **CHECKED**.
    - [ ] "Read-Only API" is **UNCHECKED**.
    - [ ] Socket Port is set to **7497**.
    - [ ] "Allow connections from localhost only" is **CHECKED** (for security).
- [ ] **Data Subscriptions**: Ensure you have real-time data subscriptions for:
    - [ ] Gold Futures (GC) - COMEX
    - [ ] S&P 500 Futures (ES) - CME / GLOBEX
    - [ ] *Note: If you don't have subscriptions, TWS will provide delayed data, which is fine for testing connectivity but bad for HFT.*

## 2. System Configuration
- [ ] **Environment Variables**:
    - [ ] Set `MARKET_DATA_PROVIDER=ibkr` (to use live data).
    - [ ] Set `IB_PORT=7497`.
    - [ ] Set `IB_CLIENT_ID=1`.

## 3. Launch Sequence
1.  **Start the Dashboard**:
    ```bash
    streamlit run dashboard.py
    ```
2.  **Start the Core System**:
    ```bash
    python main.py
    ```

## 4. Monitoring (The First Hour)
- [ ] **Connectivity**: Check terminal output for `[IBKR] Connected successfully`.
- [ ] **Data Feed**: Verify "Market Data" section in Dashboard is updating with live prices.
- [ ] **Research Agent**: Watch the "System Log" for `[RESEARCH]` messages. Does it analyze sentiment?
- [ ] **Execution**:
    - [ ] If a signal is generated, does it appear in "Active Signals"?
    - [ ] Does `[EXECUTION]` log a "Placing IBKR Order" message?
    - [ ] Check TWS "Orders" tab to confirm the order was received.

## 5. Emergency Procedures
-   **Stop the System**: Press `Ctrl+C` in the terminal running `main.py`.
-   **Close Positions**: Manually close positions in TWS if the system fails to exit.
-   **Panic Button**: If the system loops, close TWS immediately to sever the connection.
