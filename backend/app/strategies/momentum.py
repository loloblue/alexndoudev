from .base import Strategy, StrategySignal
from ..services.data_provider import MarketDataProvider
from typing import Optional

class MomentumStrategy(Strategy):
    name = "momentum"

    def __init__(self, data_provider: MarketDataProvider):
        self.data = data_provider

    async def generate(self, symbol: str, timeframe: str) -> Optional[StrategySignal]:
        if timeframe not in ("M15", "H1"):
            return None
        price = await self.data.get_price(symbol)
        side = "buy" if int(price * 1000) % 3 == 0 else "sell"
        return StrategySignal(symbol=symbol, side=side, confidence=0.6)
