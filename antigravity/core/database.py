import sqlite3
import json
from typing import List, Dict, Any
from datetime import datetime

DB_FILE = "antigravity.db"

def init_db():
    """Initialize the SQLite database."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    
    # Trades Table
    c.execute('''CREATE TABLE IF NOT EXISTS trades
                 (id TEXT PRIMARY KEY, symbol TEXT, action TEXT, quantity INTEGER, 
                  entry_price REAL, exit_price REAL, pnl REAL, 
                  entry_time REAL, exit_time REAL, strategy TEXT, reason TEXT)''')
                  
    # Signals Table
    c.execute('''CREATE TABLE IF NOT EXISTS signals
                 (id TEXT PRIMARY KEY, source TEXT, action TEXT, confidence REAL, 
                  reasoning TEXT, timestamp REAL)''')
                  
    conn.commit()
    conn.close()

def save_trade(trade: Dict[str, Any]):
    """Save a closed trade to the DB."""
    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()
    c.execute('''INSERT OR REPLACE INTO trades VALUES (?,?,?,?,?,?,?,?,?,?,?)''',
              (trade['id'], trade['symbol'], trade['action'], trade['quantity'],
               trade.get('entry_price'), trade.get('exit_price'), trade.get('pnl'),
               trade.get('entry_time'), trade.get('exit_time'), 
               trade.get('strategy', 'unknown'), trade.get('reason', '')))
    conn.commit()
    conn.close()

def get_recent_trades(limit: int = 50) -> List[Dict[str, Any]]:
    """Retrieve recent trades."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM trades ORDER BY exit_time DESC LIMIT ?", (limit,))
    rows = c.fetchall()
    conn.close()
    return [dict(row) for row in rows]
