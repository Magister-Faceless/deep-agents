# 🚀 Deep Agents Startup Guide

This guide explains how to start both the backend and frontend services for Deep Agents.

## 📋 Prerequisites

- Python 3.11+ (for backend)
- Node.js and npm (for frontend)
- API Keys in `.env` file (already configured)

## 🏃‍♂️ Quick Start

### Option 1: PowerShell Script (Recommended)
```powershell
.\start.ps1
```
**Note**: Make sure to type `.\start.ps1` (not `.\start.psl`)

### Option 2: Batch File (Windows Command Prompt)
```cmd
start.bat
```

## 🔧 What the Scripts Do

The startup scripts will:
1. **Backend Setup**: 
   - Navigate to the deepagents directory
   - Activate the Python virtual environment
   - Change to the src/deepagents directory (where langgraph.json is located)
   - Start the LangGraph server
2. **Frontend Setup**: 
   - Navigate to the deep-agents-ui directory
   - Install Node.js dependencies (if needed) 
   - Start the Next.js development server
3. **Open Services**: Both services will start in separate terminal windows

## 🌐 Service URLs

- **Backend**: http://127.0.0.1:2024 (LangGraph API server)
- **Frontend**: http://localhost:3000 (Next.js UI)

## 🔧 Manual Setup (if scripts don't work)

### Backend (Manual Start)
1. Open PowerShell/Command Prompt
2. Navigate to the deepagents directory: `cd deepagents`
3. Activate virtual environment: `.\venv\Scripts\Activate.ps1` (PowerShell) or `.\venv\Scripts\activate.bat` (CMD)
4. Navigate to langgraph config: `cd src\deepagents`
5. Start server: `langgraph dev`

### Frontend (Manual Start)
1. Open another PowerShell/Command Prompt
2. Navigate to frontend: `cd deep-agents-ui`
3. Install dependencies (if needed): `npm install`
4. Start development server: `npm run dev`

## ⚙️ Services Overview

### Backend (deepagents)
- **Location:** `deepagents/` directory
- **Framework:** LangGraph + Python
- **Features:**
  - Main agent with planning capabilities
  - Research subagent with web and academic search
  - File system tools for organization
  - Todo management for complex tasks

### Frontend (deep-agents-ui)
- **Location:** `deep-agents-ui/` directory
- **Framework:** Next.js + React
- **Features:**
  - Modern web interface
  - Real-time agent interaction
  - Chat interface with streaming responses

## 🔍 Available Tools

### Main Agent Tools:
- **internet_search**: Web search using Tavily API
- **core_search_works**: Academic search using CORE API
- **File System**: read, write, edit files
- **Planning**: todo management for complex tasks

### Research Subagent:
- Specialized for research tasks
- Has access to both search tools
- Optimized for information gathering and synthesis

## 🛠️ Environment Variables

The `.env` file contains all necessary API keys:
- `OPENROUTER_API_KEY`: LLM model access
- `TAVILY_API_KEY`: Web search functionality
- `PERPLEXITY_API_KEY`: Additional model access
- `CORE_API_KEY`: Academic search functionality

## 🛑 Stopping Services

- Close the PowerShell/Command Prompt windows
- Or press `Ctrl+C` in each window to stop individual services

## 🔧 Troubleshooting

### Backend Issues:
- Ensure Python 3.11+ is installed
- Check that the virtual environment is activated
- Verify API keys are set in `.env` file

### Frontend Issues:
- Ensure Node.js and npm are installed
- Check that dependencies are installed (`npm install`)
- Verify the backend is running on port 2024

### Connection Issues:
- The frontend connects to `http://127.0.0.1:2024`
- Ensure no firewall is blocking the connection
- Check that both services are running
