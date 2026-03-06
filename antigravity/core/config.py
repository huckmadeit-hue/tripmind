import os
from typing import Dict, Any

def load_config() -> Dict[str, Any]:
    """
    Load configuration from environment variables or default values.
    """
    return {
        "system_name": "Antigravity",
        "version": "0.1.0",
        "market_data_provider": os.getenv("MARKET_DATA_PROVIDER", "mock"),
        "broker_provider": os.getenv("BROKER_PROVIDER", "mock"),
        "log_level": os.getenv("LOG_LEVEL", "INFO"),
        "strategy_params": {
            "min_confidence": 0.7,
            "stop_loss_multiplier": 1.0,
        }
    }
