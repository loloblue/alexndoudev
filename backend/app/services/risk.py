from pydantic import BaseModel
from typing import Optional

class RiskSettings(BaseModel):
    max_risk_per_trade_pct: float = 1.0
    max_daily_loss_pct: float = 3.0
    equity_protection_pct: float = 10.0

async def upsert_risk_settings(db, user_id: str, settings: RiskSettings) -> RiskSettings:
    await db.risk_settings.update_one(
        {"user_id": user_id},
        {"$set": {"user_id": user_id, **settings.model_dump()}},
        upsert=True,
    )
    return settings

async def get_risk_settings(db, user_id: str) -> RiskSettings:
    doc = await db.risk_settings.find_one({"user_id": user_id})
    if not doc:
        return RiskSettings()
    return RiskSettings(
        max_risk_per_trade_pct=doc.get("max_risk_per_trade_pct", 1.0),
        max_daily_loss_pct=doc.get("max_daily_loss_pct", 3.0),
        equity_protection_pct=doc.get("equity_protection_pct", 10.0),
    )
