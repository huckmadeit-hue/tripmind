from typing import Dict, Any, List, Optional

def detect_cvd_divergence(price_history: List[float], cvd_history: List[float]) -> str:
    """
    Detects divergence between Price and Cumulative Volume Delta (CVD).
    
    Bullish Divergence: Price making Lower Lows, CVD making Higher Lows.
    Bearish Divergence: Price making Higher Highs, CVD making Lower Highs.
    """
    if len(price_history) < 10 or len(cvd_history) < 10:
        return "NONE"
        
    # Simplified logic for demonstration: Compare recent trend vs older trend
    # In production, use peak/trough detection
    
    recent_price_change = price_history[-1] - price_history[-5]
    recent_cvd_change = cvd_history[-1] - cvd_history[-5]
    
    if recent_price_change < 0 and recent_cvd_change > 0:
        return "BULLISH_DIVERGENCE"
    elif recent_price_change > 0 and recent_cvd_change < 0:
        return "BEARISH_DIVERGENCE"
        
    return "NONE"

def analyze_volume_profile(price: float, volume_profile: Dict[float, float]) -> str:
    """
    Analyzes current price relative to Volume Profile nodes.
    
    HVN (High Volume Node): Price acceptance / Support / Resistance.
    LVN (Low Volume Node): Price rejection / Fast move zone.
    """
    if not volume_profile:
        return "UNKNOWN"
        
    # Find nearest price level in profile
    nearest_level = min(volume_profile.keys(), key=lambda x: abs(x - price))
    volume_at_level = volume_profile[nearest_level]
    
    # Calculate average volume
    avg_volume = sum(volume_profile.values()) / len(volume_profile)
    
    if volume_at_level > avg_volume * 1.5:
        return "IN_HVN" # Value area
    elif volume_at_level < avg_volume * 0.5:
        return "IN_LVN" # Rejection area
        
    return "NORMAL"

def check_vwap_rotation(price: float, vwap: float, bands: Dict[str, float]) -> str:
    """
    Checks if price is extended or rotating around VWAP.
    """
    if price > bands['upper']:
        return "OVERBOUGHT"
    elif price < bands['lower']:
        return "OVERSOLD"
    elif abs(price - vwap) < (vwap * 0.0005):
        return "AT_VWAP"
        
    return "ROTATING"
