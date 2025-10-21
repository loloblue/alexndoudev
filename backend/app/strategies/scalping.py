from .base import Strategy, StrategySignal
from ..services.data_provider import MarketDataProvider
from typing import Optional

class ScalpingStrategy(Strategy):
    name = "scalping"

    def __init__(self, data_provider: MarketDataProvider):
        self.data = data_provider

    async def generate(self, symbol: str, timeframe: str) -> Optional[StrategySignal]:
        if timeframe not in ("M1", "M5"):
            return None
        price = await self.data.get_price(symbol)
        # Placeholder logic; real MA/Bollinger calc later
        side = "buy" if int(price * 10000) % 2 == 0 else "sell"
        return StrategySignal(symbol=symbol, side=side, confidence=0.55)
