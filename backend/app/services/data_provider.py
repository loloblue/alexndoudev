from abc import ABC, abstractmethod
from typing import Dict

class MarketDataProvider(ABC):
    @abstractmethod
    async def get_price(self, symbol: str) -> float:
        raise NotImplementedError

class DummyProvider(MarketDataProvider):
    async def get_price(self, symbol: str) -> float:
        return 1.2345
