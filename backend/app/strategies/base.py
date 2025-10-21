from abc import ABC, abstractmethod
from typing import Optional

class StrategySignal:
    def __init__(self, symbol: str, side: str, confidence: float, stop_loss: Optional[float] = None, take_profit: Optional[float] = None):
        self.symbol = symbol
        self.side = side
        self.confidence = confidence
        self.stop_loss = stop_loss
        self.take_profit = take_profit

class Strategy(ABC):
    name: str

    @abstractmethod
    async def generate(self, symbol: str, timeframe: str) -> Optional[StrategySignal]:
        raise NotImplementedError
