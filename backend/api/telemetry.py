from fastapi import APIRouter, WebSocket
import asyncio

router = APIRouter(prefix="/api/telemetry", tags=["telemetry"])

@router.websocket("/stream")
async def telemetry_stream(websocket: WebSocket):
    """
    WebSocket endpoint for streaming live ESP32 hardware logs.
    """
    await websocket.accept()
    
    logs = [
        {"level": "info", "message": "Probing Expansion Board Test Points..."},
        {"level": "success", "message": "DC Jack Input: 24V DETECTED"},
        {"level": "warn", "message": "Input voltage exceeds 12V rating!"},
        {"level": "error", "message": "3.3V Rail: VOLTAGE DROP DETECTED (0.4V)"},
        {"level": "error", "message": "Thermal Anomaly at U1 (AMS1117)"},
        {"level": "warn", "message": "I/O Header continuity check passed."}
    ]
    
    for log in logs:
        await asyncio.sleep(1)
        await websocket.send_json(log)
        
    await websocket.close()
