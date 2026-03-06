import yfinance as yf
import random
import time
from typing import Dict, Any

from antigravity.tools.ib_data import IBDataProvider
import os

async def get_market_data(symbol: str) -> Dict[str, Any]:
    """
    Fetches market data based on configured provider.
    """
    provider = os.getenv("MARKET_DATA_PROVIDER", "mock")
    
    if provider == "ibkr":
        ib_data = IBDataProvider.get_instance()
        # Map generic symbols to IBKR format if needed
        ib_symbol = "GC" if "GC" in symbol else "ES" if "ES" in symbol else symbol
        return await ib_data.get_snapshot(ib_symbol)
        
    elif provider == "yfinance":
        # ... existing yfinance logic ...
        try:
            ticker = yf.Ticker(symbol)
            # fast_info is faster than history for current price
            price = ticker.fast_info.last_price
            volume = ticker.fast_info.last_volume
            
            # Calculate VWAP (approximate from daily)
            hist = ticker.history(period="1d", interval="1m")
            if not hist.empty:
                vwap = (hist['Close'] * hist['Volume']).sum() / hist['Volume'].sum()
            else:
                vwap = price
                
            return {
                "symbol": symbol,
                "price": price,
                "volume": volume,
                "vwap": vwap,
                "vwap_bands": {"upper": vwap * 1.002, "lower": vwap * 0.998},
                "order_flow_imbalance": random.uniform(-0.5, 0.5),
                "cvd_value": random.uniform(-1000, 1000),
                "cvd_trend": "UP" if price > vwap else "DOWN",
                "regime": "TRENDING" if abs(price - vwap) > (price * 0.001) else "RANGING"
            }
        except Exception as e:
            print(f"Error fetching data for {symbol}: {e}")
            return {
                "symbol": symbol,
                "price": 0.0,
                "regime": "ERROR"
            }
    else:
        # Mock Data
        return {
            "symbol": symbol,
            "price": 2000.0 + random.uniform(-10, 10),
            "volume": 1000,
            "vwap": 2000.0,
            "vwap_bands": {"upper": 2004.0, "lower": 1996.0},
            "order_flow_imbalance": random.uniform(-0.5, 0.5),
            "cvd_value": random.uniform(-1000, 1000),
            "cvd_trend": random.choice(["UP", "DOWN", "FLAT"]),
            "regime": random.choice(["TRENDING", "RANGING", "VOLATILE"])
        }

async def get_mock_market_data() -> Dict[str, Any]:
    """
    Wrapper to get data for multiple symbols.
    """
    # GC=F is Gold Futures, ES=F is S&P 500 Futures
    # Note: get_market_data is now async, so we need to await it
    gc_data = await get_market_data("GC=F")
    es_data = await get_market_data("ES=F")
    
    return {
        "GC": gc_data,
        "ES": es_data
    }
