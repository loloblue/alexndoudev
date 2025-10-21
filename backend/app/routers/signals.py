from fastapi import APIRouter, Query
from typing import List, Optional
from pydantic import BaseModel

from ..services.data_provider import DummyProvider
from ..strategies.scalping import ScalpingStrategy
from ..strategies.momentum import MomentumStrategy
from ..strategies.breakout import BreakoutStrategy
from ..strategies.news import NewsStrategy
from ..strategies.swing import SwingStrategy
from ..strategies.trend import TrendStrategy
from ..strategies.mean_reversion import MeanReversionStrategy
from .strategies import STATE as STRATEGY_TOGGLES

router = APIRouter(prefix="/signals", tags=["signals"])

class Signal(BaseModel):
    strategy: str
    symbol: str
    side: str
    confidence: float
    stop_loss: float | None = None
    take_profit: float | None = None

@router.get("/generate", response_model=List[Signal])
async def generate_signals(symbol: str = Query(...), timeframe: str = Query("M15")):
    provider = DummyProvider()
    strategies = []
    if STRATEGY_TOGGLES.scalping:
        strategies.append(ScalpingStrategy(provider))
    if STRATEGY_TOGGLES.momentum:
        strategies.append(MomentumStrategy(provider))
    if STRATEGY_TOGGLES.breakout:
        strategies.append(BreakoutStrategy(provider))
    if STRATEGY_TOGGLES.news:
        strategies.append(NewsStrategy())
    if STRATEGY_TOGGLES.swing:
        strategies.append(SwingStrategy(provider))
    if STRATEGY_TOGGLES.trend:
        strategies.append(TrendStrategy(provider))
    if STRATEGY_TOGGLES.mean_reversion:
        strategies.append(MeanReversionStrategy(provider))

    results: List[Signal] = []
    for strat in strategies:
        sig = await strat.generate(symbol, timeframe)
        if sig:
            results.append(Signal(
                strategy=strat.name,
                symbol=sig.symbol,
                side=sig.side,
                confidence=sig.confidence,
                stop_loss=sig.stop_loss,
                take_profit=sig.take_profit,
            ))
    return results
