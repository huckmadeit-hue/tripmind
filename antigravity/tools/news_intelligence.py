import yfinance as yf
from textblob import TextBlob
from typing import List, Dict, Any

class NewsIntelligence:
    _instance = None
    
    def __init__(self):
        self.tickers = ["GC=F", "ES=F"]
        
    @classmethod
    def get_instance(cls):
        if cls._instance is None:
            cls._instance = NewsIntelligence()
        return cls._instance
        
    def fetch_news(self) -> List[Dict[str, Any]]:
        """
        Fetches recent news from yfinance for tracked tickers.
        """
        all_news = []
        for symbol in self.tickers:
            try:
                ticker = yf.Ticker(symbol)
                news = ticker.news
                if news:
                    for item in news:
                        all_news.append({
                            "title": item.get('title', ''),
                            "link": item.get('link', ''),
                            "publisher": item.get('publisher', ''),
                            "symbol": symbol
                        })
            except Exception as e:
                print(f"[NEWS] Error fetching news for {symbol}: {e}")
        return all_news

    def analyze_sentiment(self) -> Dict[str, Any]:
        """
        Analyzes sentiment of recent news headlines.
        Returns a score from -1.0 (Bearish) to 1.0 (Bullish).
        """
        news_items = self.fetch_news()
        if not news_items:
            return {"score": 0.0, "label": "NEUTRAL", "summary": "No news found."}
            
        total_polarity = 0.0
        count = 0
        
        for item in news_items:
            blob = TextBlob(item['title'])
            total_polarity += blob.sentiment.polarity
            count += 1
            
        avg_polarity = total_polarity / count if count > 0 else 0.0
        
        label = "NEUTRAL"
        if avg_polarity > 0.1:
            label = "BULLISH"
        elif avg_polarity < -0.1:
            label = "BEARISH"
            
        return {
            "score": avg_polarity,
            "label": label,
            "summary": f"Analyzed {count} headlines. Sentiment is {label} ({avg_polarity:.2f})."
        }
