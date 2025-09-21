# Deep Agents Startup Script
# This script starts both the backend and frontend services

Write-Host "Starting Deep Agents..." -ForegroundColor Green
Write-Host ""

# Start Backend (deepagents)
Write-Host "Starting Backend (deepagents)..." -ForegroundColor Cyan
Write-Host "   - Activating virtual environment..." -ForegroundColor Gray
Write-Host "   - Starting LangGraph server..." -ForegroundColor Gray
Write-Host ""

# Start backend in new PowerShell window
$backendScript = "Set-Location 'C:\Users\netfl\OneDrive\Desktop\deep-agents\deepagents'; Write-Host 'Backend: Located in deepagents directory' -ForegroundColor Green; & '.\venv\Scripts\Activate.ps1'; Write-Host 'Backend: Virtual environment activated' -ForegroundColor Green; Set-Location 'src\deepagents'; Write-Host 'Backend: Changed to src\deepagents directory' -ForegroundColor Green; Write-Host 'Backend: Starting LangGraph server...' -ForegroundColor Green; langgraph dev"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $backendScript -WindowStyle Normal

# Wait a moment for backend to start
Start-Sleep -Seconds 3

# Start Frontend (deep-agents-ui)
Write-Host ""
Write-Host "Starting Frontend (deep-agents-ui)..." -ForegroundColor Cyan
Write-Host "   - Installing dependencies (if needed)..." -ForegroundColor Gray
Write-Host "   - Starting Next.js development server..." -ForegroundColor Gray
Write-Host ""

# Start frontend in new PowerShell window
$frontendScript = "Set-Location 'C:\Users\netfl\OneDrive\Desktop\deep-agents\deep-agents-ui'; Write-Host 'Frontend: Located in deep-agents-ui directory' -ForegroundColor Green; if (-not (Test-Path 'node_modules')) { Write-Host 'Frontend: Installing dependencies...' -ForegroundColor Yellow; npm install }; Write-Host 'Frontend: Dependencies ready' -ForegroundColor Green; Write-Host 'Frontend: Starting Next.js development server...' -ForegroundColor Green; npm run dev"
Start-Process powershell -ArgumentList "-NoExit", "-Command", $frontendScript -WindowStyle Normal

Write-Host ""
Write-Host "Services are starting..." -ForegroundColor Green
Write-Host ""
Write-Host "Status:" -ForegroundColor White
Write-Host "   Backend: http://127.0.0.1:2024 (LangGraph server)" -ForegroundColor Gray
Write-Host "   Frontend: http://localhost:3000 (Next.js UI)" -ForegroundColor Gray
Write-Host ""
Write-Host "Instructions:" -ForegroundColor White
Write-Host "   1. Wait for both services to fully start" -ForegroundColor Gray
Write-Host "   2. Open http://localhost:3000 in your browser" -ForegroundColor Gray
Write-Host "   3. The UI will connect to the backend automatically" -ForegroundColor Gray
Write-Host ""
Write-Host "To stop services, close the PowerShell windows" -ForegroundColor Yellow
Write-Host ""
Write-Host "Setup complete! Both services are starting in separate windows." -ForegroundColor Green
