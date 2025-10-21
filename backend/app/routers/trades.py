from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional, List
from enum import Enum

router = APIRouter(prefix="/trades", tags=["trades"])

class Side(str, Enum):
    buy = "buy"
    sell = "sell"

class TradeRequest(BaseModel):
    symbol: str
    side: Side
    lot: float
    stop_loss: Optional[float]
    take_profit: Optional[float]
    strategy: Optional[str]

class Trade(BaseModel):
    id: str
    symbol: str
    side: Side
    lot: float
    entry_price: float
    stop_loss: Optional[float]
    take_profit: Optional[float]
    strategy: Optional[str]
    status: str

# In-memory book for now
TRADES: List[Trade] = []

from ..services.data_provider import DummyProvider
from ..broker.paper import PaperBroker
from ..services.ws import hub

provider = DummyProvider()
broker = PaperBroker()

@router.post("/open", response_model=Trade)
def open_trade(req: TradeRequest):
    # In paper mode, use current price from provider
    import anyio
    entry_price = anyio.run(provider.get_price, req.symbol)
    pos = broker.open(req.symbol, req.side, req.lot, entry_price, req.stop_loss, req.take_profit)
    trade = Trade(**pos.model_dump(), strategy=req.strategy)
    TRADES.append(trade)
    # notify
    import anyio
    anyio.from_thread.run(async_fn=hub.broadcast, message={
        "type": "trade_open",
        "trade": trade.model_dump(),
    })
    return trade

@router.get("/active", response_model=List[Trade])
def active_trades():
    return [t for t in TRADES if t.status == "open"]

@router.post("/{trade_id}/close", response_model=Trade)
def close_trade(trade_id: str):
    from ..broker.paper import PaperPosition
    pos = broker.close(trade_id)
    if pos:
        for t in TRADES:
            if t.id == trade_id:
                t.status = "closed"
                # notify
                import anyio
                anyio.from_thread.run(async_fn=hub.broadcast, message={
                    "type": "trade_close",
                    "trade": t.model_dump(),
                })
                return t
    raise HTTPException(status_code=404, detail="trade not found or already closed")