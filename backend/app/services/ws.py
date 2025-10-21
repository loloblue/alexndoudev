from typing import Set
from fastapi import WebSocket

class SignalHub:
    def __init__(self) -> None:
        self.connections: Set[WebSocket] = set()

    async def connect(self, ws: WebSocket) -> None:
        await ws.accept()
        self.connections.add(ws)

    async def disconnect(self, ws: WebSocket) -> None:
        try:
            self.connections.remove(ws)
        except KeyError:
            pass

    async def broadcast(self, message: dict) -> None:
        stale: list[WebSocket] = []
        for ws in self.connections:
            try:
                await ws.send_json(message)
            except Exception:
                stale.append(ws)
        for s in stale:
            await self.disconnect(s)

hub = SignalHub()
