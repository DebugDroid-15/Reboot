@echo off
echo ========================================================
echo       RE:BOOT - AUTONOMOUS ELECTRONICS RESURRECTION
echo ========================================================
echo Starting Backend (FastAPI on http://127.0.0.1:8000)...
start "RE:BOOT Backend" cmd /k "cd backend && python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload"

echo Starting Frontend (Vite on http://localhost:5173)...
start "RE:BOOT Frontend" cmd /k "cd frontend && npm run dev"

echo.
echo Both services launched in dedicated consoles.
echo Open http://localhost:5173 in your browser to access RE:BOOT.
echo ========================================================
