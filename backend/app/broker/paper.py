from typing import Optional, List
from pydantic import BaseModel

class PaperPosition(BaseModel):
    id: str
    symbol: str
    side: str
    lot: float
    entry_price: float
    stop_loss: Optional[float]
    take_profit: Optional[float]
    status: str

class PaperBroker:
    def __init__(self):
        self.positions: List[PaperPosition] = []

    def open(self, symbol: str, side: str, lot: float, entry_price: float, stop_loss: Optional[float], take_profit: Optional[float]) -> PaperPosition:
        pos = PaperPosition(
            id=str(len(self.positions) + 1),
            symbol=symbol,
            side=side,
            lot=lot,
            entry_price=entry_price,
            stop_loss=stop_loss,
            take_profit=take_profit,
            status="open",
        )
        self.positions.append(pos)
        return pos

    def close(self, pos_id: str) -> Optional[PaperPosition]:
        for p in self.positions:
            if p.id == pos_id and p.status == "open":
                p.status = "closed"
                return p
        return None

    def active(self) -> List[PaperPosition]:
        return [p for p in self.positions if p.status == "open"]
