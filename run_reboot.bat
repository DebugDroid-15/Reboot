@echo off
setlocal
echo ========================================================
echo       RE:BOOT - AUTONOMOUS ELECTRONICS RESURRECTION
echo ========================================================

set "PY_CMD=python"
if exist ".venv\Scripts\python.exe" (
    set "PY_CMD=%CD%\.venv\Scripts\python.exe"
    echo Using project virtual environment: %PY_CMD%
)

echo Starting Backend (FastAPI on http://127.0.0.1:8000)...
start "RE:BOOT Backend" cmd /k "cd /d "%CD%\backend" && "%PY_CMD%" -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload"

echo Starting Frontend (Vite on http://localhost:5173)...
start "RE:BOOT Frontend" cmd /k "cd /d "%CD%\frontend" && npm run dev"

echo.
echo Waiting 4 seconds for servers to warm up...
timeout /t 4 /nobreak >nul
start "" "http://localhost:5173"

echo.
echo Both services launched in dedicated consoles.
echo Application URL: http://localhost:5173
echo API Docs URL:    http://127.0.0.1:8000/docs
echo ========================================================
endlocal
