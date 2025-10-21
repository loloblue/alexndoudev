from .base import Strategy, StrategySignal
from ..services.data_provider import MarketDataProvider
from typing import Optional

class SwingStrategy(Strategy):
    name = "swing"

    def __init__(self, data_provider: MarketDataProvider):
        self.data = data_provider

    async def generate(self, symbol: str, timeframe: str) -> Optional[StrategySignal]:
        if timeframe not in ("H4", "D1"):
            return None
        price = await self.data.get_price(symbol)
        side = "buy" if int(price * 100) % 2 == 0 else "sell"
        return StrategySignal(symbol=symbol, side=side, confidence=0.57)
