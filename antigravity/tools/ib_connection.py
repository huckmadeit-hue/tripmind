import os
import asyncio
import nest_asyncio
from ib_insync import IB, util
from typing import Optional

# Patch asyncio to allow nested event loops (crucial for notebooks/LangGraph)
nest_asyncio.apply()

class IBConnection:
    _instance: Optional['IBConnection'] = None
    
    def __init__(self):
        self.ib = IB()
        self.host = os.getenv("IB_HOST", "127.0.0.1")
        self.port = int(os.getenv("IB_PORT", 7497)) # 7497=Paper, 7496=Live
        self.client_id = int(os.getenv("IB_CLIENT_ID", 1))
        self.is_connected = False

    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = IBConnection()
        return cls._instance

    async def connect(self):
        if not self.ib.isConnected():
            try:
                print(f"[IBKR] Connecting to {self.host}:{self.port} (Client ID: {self.client_id})...")
                await self.ib.connectAsync(self.host, self.port, self.client_id)
                self.is_connected = True
                print("[IBKR] Connected successfully.")
            except Exception as e:
                print(f"[IBKR] Connection failed: {e}")
                self.is_connected = False
        return self.ib

    def disconnect(self):
        if self.ib.isConnected():
            self.ib.disconnect()
            self.is_connected = False
            print("[IBKR] Disconnected.")

    def get_ib(self) -> IB:
        return self.ib

# Global helper
async def get_ib_client() -> IB:
    conn = IBConnection.get_instance()
    return await conn.connect()
