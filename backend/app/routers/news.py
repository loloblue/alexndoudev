from fastapi import APIRouter
from typing import List, Optional
from pydantic import BaseModel
from ..services.news_ff import fetch_calendar

router = APIRouter(prefix="/news", tags=["news"])

class CalendarItem(BaseModel):
    time: str
    currency: str
    title: str
    forecast: Optional[str]
    actual: Optional[str]
    impact: Optional[str]

# Placeholder; implement RSS parsing later
@router.get("/calendar", response_model=List[CalendarItem])
async def get_calendar():
    items = await fetch_calendar()
    return [
        CalendarItem(
            time=i.time,
            currency=i.currency,
            title=i.title,
            forecast=i.forecast,
            actual=i.actual,
            impact=i.impact,
        )
        for i in items
    ]