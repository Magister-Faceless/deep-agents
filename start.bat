@echo off
REM Deep Agents Startup Script (Windows Batch)
REM This script starts both the backend and frontend services

echo Starting Deep Agents...
echo.

REM Get the current directory
set "SCRIPT_DIR=%~dp0"
set "DEEPAGENTS_DIR=%SCRIPT_DIR%deepagents"
set "FRONTEND_DIR=%SCRIPT_DIR%deep-agents-ui"

echo Starting Backend (deepagents)...
echo    - Activating virtual environment...
echo    - Starting LangGraph server...
echo.

REM Start backend in new command prompt
start "Deep Agents Backend" cmd /k "cd /d "%DEEPAGENTS_DIR%" && .\venv\Scripts\activate.bat && echo Backend: Virtual environment activated && cd src\deepagents && echo Backend: Changed to src\deepagents directory && langgraph dev"

REM Wait a moment for backend to start
timeout /t 3 /nobreak > nul

echo.
echo Starting Frontend (deep-agents-ui)...
echo    - Installing dependencies (if needed)...
echo    - Starting Next.js development server...
echo.

REM Start frontend in new command prompt
start "Deep Agents Frontend" cmd /k "cd /d "%FRONTEND_DIR%" && if not exist node_modules\ ( echo Installing dependencies... && npm install ) && echo Frontend: Dependencies ready && npm run dev"

echo.
echo Services are starting...
echo.
echo Status:
echo    Backend: http://127.0.0.1:2024 (LangGraph server)
echo    Frontend: http://localhost:3000 (Next.js UI)
echo.
echo Instructions:
echo    1. Wait for both services to fully start
echo    2. Open http://localhost:3000 in your browser
echo    3. The UI will connect to the backend automatically
echo.
echo To stop services, close the command prompt windows
echo.
echo Setup complete! Both services are starting in separate windows.
pause
