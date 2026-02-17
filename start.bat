@echo off
REM BrightSteps Application Startup Script for Windows
REM This script starts both backend and frontend servers

echo 🚀 Starting BrightSteps Application...
echo.

REM Start Backend
echo 📦 Starting Backend Server...
cd backend

REM Check if virtual environment exists
if not exist "venv" (
    echo ❌ Virtual environment not found. Please run setup first:
    echo    cd backend ^&^& python -m venv venv ^&^& venv\Scripts\activate ^&^& pip install -r requirements.txt
    pause
    exit /b 1
)

REM Check if .env exists
if not exist ".env" (
    echo ⚠️  .env file not found. Creating from example...
    copy env.example .env
    echo    Please edit backend\.env with your database credentials
)

REM Start backend in new window
start "BrightSteps Backend" cmd /k "venv\Scripts\activate && python app.py"
echo    Backend starting in new window
echo    Backend URL: http://localhost:5000
echo.

REM Wait a moment
timeout /t 3 /nobreak >nul

REM Start Frontend
echo 🎨 Starting Frontend Server...
cd ..\frontend

REM Check if node_modules exists
if not exist "node_modules" (
    echo 📦 Installing frontend dependencies...
    call npm install
)

REM Start frontend in new window
start "BrightSteps Frontend" cmd /k "npm run dev"
echo    Frontend starting in new window
echo    Frontend URL: http://localhost:3000
echo.

echo ✅ Both servers are starting!
echo.
echo 📝 Sample Login Credentials:
echo    Teacher: teacher1 / password123
echo    Student: student1 / password123
echo    Parent: parent1 / password123
echo.
echo Close the command windows to stop the servers
pause


