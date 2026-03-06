import pandas as pd
import numpy as np
import joblib
import os
from typing import Dict, Any, List
from sklearn.ensemble import RandomForestClassifier

MODEL_PATH = "antigravity_ml_model.joblib"

class MLPredictor:
    _instance = None
    
    def __init__(self):
        self.model = None
        self.load_model()
        
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = MLPredictor()
        return cls._instance
        
    def load_model(self):
        if os.path.exists(MODEL_PATH):
            try:
                self.model = joblib.load(MODEL_PATH)
                print(f"[ML] Model loaded from {MODEL_PATH}")
            except Exception as e:
                print(f"[ML] Failed to load model: {e}")
        else:
            print("[ML] No model found. Please run train_model.py")
            
    def engineer_features(self, market_data: Dict[str, Any]) -> pd.DataFrame:
        """
        Converts raw market data snapshot into a feature vector.
        Note: In production, this needs a sliding window of history.
        For this prototype, we use instantaneous features + mock history.
        """
        # Mock features based on what we have
        price = market_data.get('price', 0)
        vwap = market_data.get('vwap', price)
        
        features = {
            'dist_from_vwap': (price - vwap) / vwap if vwap else 0,
            'cvd_trend': 1 if market_data.get('cvd_trend') == 'UP' else -1,
            'order_flow_imbalance': market_data.get('order_flow_imbalance', 0),
            'volume_ratio': 1.0, # Placeholder
            'rsi': 50.0 # Placeholder
        }
        
        return pd.DataFrame([features])
        
    def predict(self, market_data: Dict[str, Any]) -> float:
        """
        Returns probability of UP move (0.0 to 1.0).
        """
        if not self.model:
            return 0.5 # Neutral if no model
            
        try:
            X = self.engineer_features(market_data)
            # Ensure columns match training
            # For robustness, we should align columns, but let's assume consistency for now
            prob = self.model.predict_proba(X)[0][1] # Probability of class 1 (UP)
            return prob
        except Exception as e:
            print(f"[ML] Prediction error: {e}")
            return 0.5
