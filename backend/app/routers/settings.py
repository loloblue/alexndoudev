from fastapi import APIRouter, Depends
from pydantic import BaseModel
from ..services.db import get_db
from ..services.risk import RiskSettings, upsert_risk_settings, get_risk_settings

router = APIRouter(prefix="/settings", tags=["settings"])

class RiskUpdate(BaseModel):
    max_risk_per_trade_pct: float
    max_daily_loss_pct: float
    equity_protection_pct: float

@router.get("/risk", response_model=RiskSettings)
async def read_risk(db = Depends(get_db)):
    # TODO: replace with authenticated user id
    return await get_risk_settings(db, user_id="default")

@router.put("/risk", response_model=RiskSettings)
async def write_risk(body: RiskUpdate, db = Depends(get_db)):
    settings = RiskSettings(**body.model_dump())
    return await upsert_risk_settings(db, user_id="default", settings=settings)
