@echo off
echo ========================================
echo  Quick Start - Frontend Only
echo ========================================
echo.
echo Starting Frontend Development Server...
echo.

cd /d "%~dp0frontend"

REM Check if node_modules exists
if not exist "node_modules\" (
    echo Installing dependencies first...
    call npm install
    echo.
)

echo Starting React app...
call npm start

pause
