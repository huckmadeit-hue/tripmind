from typing import Dict, Any, List
from antigravity.core.state import SystemState, TradeSignal
from antigravity.strategies.order_flow import detect_cvd_divergence, analyze_volume_profile, check_vwap_rotation
import time
import random

from antigravity.strategies.ml_predictor import MLPredictor

def data_analysis_node(state: SystemState) -> Dict[str, Any]:
    """
    The Quant: Analyzes market data for trading signals using Order Flow + ML.
    """
    print("--- Data Analysis Node ---")
    
    new_signals: List[TradeSignal] = []
    market_data = state.get('market_data', {})
    ml_predictor = MLPredictor.get_instance()
    
    for symbol, data in market_data.items():
        # Extract data for analysis
        price = data.get('price', 0)
        vwap = data.get('vwap', 0)
        bands = data.get('vwap_bands', {'upper': vwap*1.01, 'lower': vwap*0.99})
        
        # Mock history for divergence check
        mock_price_hist = [price * (1 + random.uniform(-0.001, 0.001)) for _ in range(10)]
        mock_cvd_hist = [random.uniform(-100, 100) for _ in range(10)]
        if random.random() > 0.8:
            mock_price_hist[-1] = price - 5
            mock_cvd_hist[-1] = 100
            
        mock_profile = {price: 1000, price+1: 500, price-1: 500}
        
        # Run Strategy Logic
        divergence = detect_cvd_divergence(mock_price_hist, mock_cvd_hist)
        vp_status = analyze_volume_profile(price, mock_profile)
        vwap_status = check_vwap_rotation(price, vwap, bands)
        
        # Run ML Prediction
        ml_prob = ml_predictor.predict(data)
        ml_signal = "BULLISH" if ml_prob > 0.6 else "BEARISH" if ml_prob < 0.4 else "NEUTRAL"
        
        print(f"[{symbol}] Div: {divergence} | VP: {vp_status} | VWAP: {vwap_status} | ML: {ml_prob:.2f} ({ml_signal})")
        
        # Signal Generation Logic
        signal_action = "NONE"
        confidence = 0.0
        reason = ""
        
        # Heuristic Logic
        if divergence == "BULLISH_DIVERGENCE" and vwap_status == "OVERSOLD":
            signal_action = "BUY"
            confidence = 0.70
            reason = "Bullish CVD Div + Oversold VWAP"
        elif divergence == "BEARISH_DIVERGENCE" and vwap_status == "OVERBOUGHT":
            signal_action = "SELL"
            confidence = 0.70
            reason = "Bearish CVD Div + Overbought VWAP"
            
        # ML Confirmation
        if signal_action == "BUY" and ml_signal == "BULLISH":
            confidence = 0.95
            reason += " + ML Confirmation"
        elif signal_action == "SELL" and ml_signal == "BEARISH":
            confidence = 0.95
            reason += " + ML Confirmation"
            
        if signal_action != "NONE":
            signal: TradeSignal = {
                "id": f"sig_{int(time.time())}_{symbol}",
                "source": "OrderFlow_Quant_ML",
                "action": signal_action,
                "confidence": confidence,
                "reasoning": reason,
                "timestamp": time.time()
            }
            new_signals.append(signal)
            
    return {
        "active_signals": new_signals
    }
