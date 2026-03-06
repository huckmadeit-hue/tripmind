from antigravity.tools.ib_connection import get_ib_client
from ib_insync import Future, Stock, TickData
import asyncio
from typing import Dict, Any

class IBDataProvider:
    _instance = None
    
    def __init__(self):
        self.tickers = {}
        
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = IBDataProvider()
        return cls._instance
        
    async def subscribe(self, symbol: str):
        ib = await get_ib_client()
        if not ib.isConnected():
            return None
            
        if symbol in self.tickers:
            return self.tickers[symbol]
            
        # Define Contract
        if symbol == "GC":
            contract = Future('GC', '202402', 'COMEX')
        elif symbol == "ES":
            contract = Future('ES', '202403', 'GLOBEX')
        else:
            contract = Stock(symbol, 'SMART', 'USD')
            
        # Qualify contract to get conId
        await ib.qualifyContractsAsync(contract)
        
        # Request Market Data
        ticker = ib.reqMktData(contract, '', False, False)
        self.tickers[symbol] = ticker
        return ticker
        
    async def get_snapshot(self, symbol: str) -> Dict[str, Any]:
        ticker = await self.subscribe(symbol)
        if not ticker:
            return {"symbol": symbol, "price": 0.0, "regime": "DISCONNECTED"}
            
        # Wait a brief moment for data if it's new
        if ticker.last != ticker.last: # Check for NaN
            await asyncio.sleep(0.1)
            
        price = ticker.last if ticker.last == ticker.last else ticker.close
        volume = ticker.volume if ticker.volume else 0
        
        # Calculate Mock VWAP/CVD since IBKR snapshot doesn't give full history easily
        # In production, we'd build this from tick history
        vwap = price # Simplified
        
        return {
            "symbol": symbol,
            "price": price,
            "volume": volume,
            "vwap": vwap,
            "vwap_bands": {"upper": vwap * 1.002, "lower": vwap * 0.998},
            "order_flow_imbalance": 0.0, # Needs tick-by-tick aggregation
            "cvd_value": 0.0,
            "cvd_trend": "FLAT",
            "regime": "UNKNOWN"
        }
