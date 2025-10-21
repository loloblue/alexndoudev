from fastapi import APIRouter
from pydantic import BaseModel
from typing import Dict

router = APIRouter(prefix="/strategies", tags=["strategies"])

class StrategyToggles(BaseModel):
    scalping: bool = True
    momentum: bool = True
    breakout: bool = True
    news: bool = True
    swing: bool = True
    trend: bool = True
    mean_reversion: bool = True

# In-memory default (later persist in DB)
STATE = StrategyToggles()

@router.get("/toggles", response_model=StrategyToggles)
def get_toggles():
    return STATE

@router.put("/toggles", response_model=StrategyToggles)
def set_toggles(toggles: StrategyToggles):
    global STATE
    STATE = toggles
    return STATE