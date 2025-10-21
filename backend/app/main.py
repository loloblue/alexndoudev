from fastapi import FastAPI, WebSocket
import os
from .routers import strategies, trades, news, signals, settings
from fastapi.middleware.cors import CORSMiddleware
from .services.ws import hub

app = FastAPI(title="Yungvra Pro AI", version="0.1.0")

origins_env = os.getenv("CORS_ORIGINS", "*")
allow_origins = [o.strip() for o in origins_env.split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check
@app.get("/health")
def health():
    return {"status": "ok"}

# WebSocket (live signals)
@app.websocket("/ws/signals")
async def ws_signals(ws: WebSocket):
    await hub.connect(ws)
    try:
        await ws.send_json({"event": "connected", "service": "signals"})
        while True:
            await ws.receive_text()
    except Exception:
        pass
    finally:
        await hub.disconnect(ws)

# Routers
app.include_router(strategies.router)
app.include_router(trades.router)
app.include_router(news.router)
app.include_router(signals.router)
app.include_router(settings.router)