import yfinance as yf
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib

MODEL_PATH = "antigravity_ml_model.joblib"

def prepare_data(symbol="GC=F", period="1mo"):
    print(f"Fetching data for {symbol}...")
    df = yf.Ticker(symbol).history(period=period, interval="1h")
    
    if df.empty:
        print("No data found.")
        return None
        
    # Feature Engineering
    df['vwap'] = (df['Close'] * df['Volume']).cumsum() / df['Volume'].cumsum()
    df['dist_from_vwap'] = (df['Close'] - df['vwap']) / df['vwap']
    
    # Mock Order Flow features (since yfinance doesn't have them)
    # In production, use real tick data
    df['cvd_trend'] = np.where(df['Close'] > df['Open'], 1, -1)
    df['order_flow_imbalance'] = np.random.uniform(-1, 1, size=len(df))
    df['volume_ratio'] = df['Volume'] / df['Volume'].rolling(20).mean()
    df['rsi'] = 50 # Simplified
    
    # Target: Next Close > Current Close
    df['Target'] = (df['Close'].shift(-1) > df['Close']).astype(int)
    
    # Drop NaNs
    df.dropna(inplace=True)
    
    features = ['dist_from_vwap', 'cvd_trend', 'order_flow_imbalance', 'volume_ratio', 'rsi']
    return df[features], df['Target']

def train():
    print("Preparing training data...")
    X, y = prepare_data()
    
    if X is None:
        return
        
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Random Forest...")
    model = RandomForestClassifier(n_estimators=100, max_depth=5, random_state=42)
    model.fit(X_train, y_train)
    
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"Model Accuracy: {acc:.2f}")
    
    joblib.dump(model, MODEL_PATH)
    print(f"Model saved to {MODEL_PATH}")

if __name__ == "__main__":
    train()
