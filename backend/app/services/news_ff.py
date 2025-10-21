import datetime as dt
from typing import List, Optional

import httpx
import feedparser

FOREXFACTORY_RSS = "https://www.forexfactory.com/rss.php?f=2"

class FFCalendarItem:
    def __init__(self, time: str, currency: str, title: str, forecast: Optional[str], actual: Optional[str], impact: Optional[str]):
        self.time = time
        self.currency = currency
        self.title = title
        self.forecast = forecast
        self.actual = actual
        self.impact = impact

async def fetch_calendar() -> List[FFCalendarItem]:
    async with httpx.AsyncClient(timeout=10) as client:
        resp = await client.get(FOREXFACTORY_RSS)
        resp.raise_for_status()
        feed = feedparser.parse(resp.text)
    items: List[FFCalendarItem] = []
    for e in feed.entries:
        # ForexFactory RSS content varies; attempt best-effort parsing
        title = e.get("title", "")
        summary = e.get("summary", "")
        published = e.get("published", "")
        currency = ""  # could parse from title like "USD: NFP" etc.
        forecast = None
        actual = None
        impact = None
        items.append(FFCalendarItem(published, currency, title, forecast, actual, impact))
    return items
