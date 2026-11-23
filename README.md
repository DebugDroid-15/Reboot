# RE:BOOT — AI-Powered Electronic Resurrection & Circular Intelligence

"Treat every circuit like a patient: Diagnose it before you declare it dead. Give it a heart transplant, put it on a ventilator, revive what still works — because not every dead board needs a funeral."

## Architecture

RE:BOOT is a full-stack Circular Intelligence platform consisting of four major layers:

1. **Frontend (React + Vite)**: Located in `frontend/`. A highly interactive, 100vh locked dashboard acting as the "Electronic ICU" for the board.
2. **Backend (FastAPI)**: Located in `backend/`. Handles API routing, WebSocket telemetry, and database orchestration.
3. **AI Intelligence Engine**: Located in `ai_engine/`. Comprises the Vision models (YOLO), Digital Twin Generation, Health Scoring, and Second-life recommendation algorithms.
4. **Hardware (ESP32)**: Located in `hardware/`. The physical diagnostic nodes and telemetry senders probing the patient board.

## Running the Application

### Frontend
```bash
cd frontend
npm install
npm run dev
```

### Backend (Future)
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```
