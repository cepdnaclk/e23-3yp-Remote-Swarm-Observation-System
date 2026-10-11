"""
FastAPI Central Service for Dual-Arm Observation Platform
Provides REST endpoints and WebSocket channels for telemetry & teleoperation.
"""
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from typing import List

app = FastAPI(title="Dual-Arm Swarm Tracker API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health_check():
    return {"status": "ok", "system": "Dual-Arm CPS Online"}

@app.websocket("/ws/telemetry")
async def telemetry_websocket(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            # Broadcast telemetry to connected dashboards
            await websocket.send_text(f"Echo: {data}")
    except WebSocketDisconnect:
        pass
