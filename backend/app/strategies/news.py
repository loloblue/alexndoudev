from .base import Strategy, StrategySignal
from ..services.news_ff import fetch_calendar
from typing import Optional

class NewsStrategy(Strategy):
    name = "news"

    async def generate(self, symbol: str, timeframe: str) -> Optional[StrategySignal]:
        # Placeholder: check there is any high-impact item now, then flip a coin-like decision
        items = await fetch_calendar()
        if not items:
            return None
        return StrategySignal(symbol=symbol, side="buy", confidence=0.52)
