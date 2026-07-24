@echo off
echo ============================================
echo   AI Chatbot - Backend Server
echo ============================================
echo.
echo Starting Python backend server...
echo The AI model will download on first run (~1.5GB)
echo.

cd /d "%~dp0"

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
    echo Installing dependencies...
    call venv\Scripts\activate.bat
    pip install -r requirements.txt
    echo.
)

REM Activate virtual environment and start server
call venv\Scripts\activate.bat
python main.py

pause
