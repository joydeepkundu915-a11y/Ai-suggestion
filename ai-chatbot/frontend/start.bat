@echo off
echo ============================================
echo   AI Chatbot - Frontend Server
echo ============================================
echo.
echo Starting React development server...
echo.

cd /d "%~dp0"

REM Check if node_modules exists
if not exist "node_modules\" (
    echo Installing npm dependencies...
    echo This may take a few minutes...
    call npm install
    echo.
)

REM Start development server
call npm run dev

pause
