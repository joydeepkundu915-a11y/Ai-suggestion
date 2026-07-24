@echo off
echo ============================================
echo   AI Chatbot - Complete Setup
echo ============================================
echo.
echo This script will set up both backend and frontend.
echo.

cd /d "%~dp0"

echo [1/4] Setting up Python backend...
cd backend
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
)
call venv\Scripts\activate.bat
echo Installing Python dependencies...
pip install -r requirements.txt
cd ..

echo.
echo [2/4] Setting up Node.js frontend...
cd frontend
if not exist "node_modules\" (
    echo Installing npm dependencies...
    call npm install
)
cd ..

echo.
echo ============================================
echo   Setup Complete!
echo ============================================
echo.
echo To run the chatbot:
echo   1. Run backend\start.bat (in first terminal)
echo   2. Run frontend\start.bat (in second terminal)
echo   3. Open http://localhost:3000 in browser
echo.

pause
