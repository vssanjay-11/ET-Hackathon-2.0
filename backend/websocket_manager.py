"""
SAFE-SHIELD AI X — WebSocket Connection Manager
Handles real-time bidirectional communication with frontend clients.
"""

import json
import asyncio
from datetime import datetime
from typing import List, Dict, Any
from fastapi import WebSocket


class WebSocketManager:
    """
    Manages WebSocket connections for real-time data streaming.
    Supports multiple concurrent clients with broadcast capability.
    """

    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        """Accept and register a new WebSocket connection."""
        await websocket.accept()
        self.active_connections.append(websocket)
        print(f"[WS] Client connected. Total: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        """Remove a disconnected WebSocket."""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
        print(f"[WS] Client disconnected. Total: {len(self.active_connections)}")

    async def broadcast(self, message: Dict[str, Any]):
        """Send a message to all connected clients."""
        if not self.active_connections:
            return

        data = json.dumps(message, default=str)
        disconnected = []

        for connection in self.active_connections:
            try:
                await connection.send_text(data)
            except Exception:
                disconnected.append(connection)

        # Clean up dead connections
        for conn in disconnected:
            self.disconnect(conn)

    async def send_personal(self, websocket: WebSocket, message: Dict[str, Any]):
        """Send a message to a specific client."""
        try:
            data = json.dumps(message, default=str)
            await websocket.send_text(data)
        except Exception:
            self.disconnect(websocket)


# Singleton
ws_manager = WebSocketManager()
