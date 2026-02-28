@echo off
title Agentic AI Construction POC — Local Launcher
echo.
echo ============================================
echo   Agentic AI Construction POC
echo   Local Development Launcher
echo ============================================
echo.

:: ── Step 1: Check Python ──
where python >nul 2>&1 || (
    echo [ERROR] Python is not installed or not in PATH.
    echo         Download from https://www.python.org/downloads/
    pause
    exit /b 1
)

:: ── Step 2: Check Node.js ──
where node >nul 2>&1 || (
    echo [ERROR] Node.js is not installed or not in PATH.
    echo         Download from https://nodejs.org/
    pause
    exit /b 1
)

echo [OK] Python and Node.js found.
echo.

:: ── Step 3: Install backend dependencies ──
echo [1/5] Installing backend dependencies...
cd /d "%~dp0backend"
pip install -r requirements.txt --quiet
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install backend dependencies.
    pause
    exit /b 1
)
echo       Done.
echo.

:: ── Step 4: Generate demo data ──
echo [2/5] Generating demo data...
python -m app.data.demo_data
if %errorlevel% neq 0 (
    echo [ERROR] Failed to generate demo data.
    pause
    exit /b 1
)
echo.

:: ── Step 5: Install frontend dependencies ──
echo [3/5] Installing frontend dependencies...
cd /d "%~dp0frontend"
call npm install --silent
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install frontend dependencies.
    pause
    exit /b 1
)
echo       Done.
echo.

:: ── Step 6: Start Backend ──
echo [4/5] Starting backend (port 8000)...
cd /d "%~dp0backend"
start "Backend — FastAPI" cmd /k "uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload"

:: Wait for backend to start
timeout /t 3 /nobreak >nul

:: ── Step 7: Start Frontend ──
echo [5/5] Starting frontend (port 3000)...
cd /d "%~dp0frontend"
start "Frontend — Vite" cmd /k "npm run dev"

echo.
echo ============================================
echo   All services started!
echo.
echo   Backend API:   http://localhost:8000
echo   API Docs:      http://localhost:8000/docs
echo   Frontend:      http://localhost:3000
echo ============================================
echo.
echo Close the two terminal windows to stop.
pause
