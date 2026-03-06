# Antigravity User Manual

## Overview
**Antigravity** is an autonomous, self-improving multi-agent trading system designed for Gold (GC) and S&P 500 (ES) Futures. It uses a hierarchical agent structure to analyze Order Flow, manage risk, and execute trades.

## System Architecture
-   **Orchestrator**: The central brain that manages market regimes and delegates tasks.
-   **Data Analysis**: "The Quant" - Analyzes CVD, Volume Profile, and VWAP for signals.
-   **Risk Management**: "The Compliance Officer" - Enforces drawdown limits and approves trades.
-   **Execution**: "The Trader" - Interfaces with the broker (mocked) to place orders.
-   **Research**: "The Strategist" - Updates strategy parameters based on market insights.
-   **Optimization**: "The Learner" - Analyzes closed trades to self-improve.
-   **Dashboard**: Real-time visualization of system state.

## Installation

### Prerequisites
-   Python 3.9+
-   Docker & Docker Compose (Optional, for containerized deployment)

### Local Setup
1.  Clone the repository.
2.  Create a virtual environment:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

## Usage

### Running the System (Local)
1.  Start the main agent loop:
    ```bash
    python main.py
    ```
2.  In a separate terminal, start the dashboard:
    ```bash
    streamlit run dashboard.py
    ```

### Running with Docker (Recommended)
1.  Build and start the containers:
    ```bash
    docker-compose up --build
    ```
2.  Access the dashboard at `http://localhost:8501`.

### Backtesting
To test the strategy against historical data (using yfinance):
```bash
python backtest.py
```

## Configuration
Configuration is managed via environment variables or `antigravity/core/config.py`.
-   `LOG_LEVEL`: Set logging verbosity (default: INFO).
-   `MARKET_DATA_PROVIDER`: Currently supports `mock` or `yfinance` (in backtest).

### Machine Learning (Predictive Engine)
Antigravity uses a Random Forest model to predict short-term price direction.
1.  **Training**: Run `python train_model.py` to fetch data and train the model.
2.  **Inference**: The system automatically loads `antigravity_ml_model.joblib`.
3.  **Logic**: If the ML model predicts the same direction as the Order Flow signal, confidence is boosted to 95%.

### News Intelligence
The system analyzes real-time news sentiment for Gold and S&P 500.
1.  **Source**: Fetches headlines via `yfinance`.
2.  **Sentiment**: Scores headlines from -1.0 (Bearish) to 1.0 (Bullish).
3.  **Impact**: The **Research Agent** adjusts `min_confidence` based on sentiment (e.g., Bearish news -> Higher confidence required for Longs).

## Monitoring
-   **Dashboard**: View real-time PnL, active signals, agent thoughts, and **dynamic strategy parameters**.
-   **Logs**: Check console output for detailed agent activities and "Discord" alerts.
-   **Database**: Trade history is stored in `antigravity.db` (SQLite).

## Troubleshooting
-   **No Data**: Ensure internet connection for `yfinance` data.
-   **Docker Errors**: Verify Docker Desktop is running.
-   **Risk Halt**: If the system enters "HALT" state, check if drawdown limit (5%) was reached. Restart the system to reset.
