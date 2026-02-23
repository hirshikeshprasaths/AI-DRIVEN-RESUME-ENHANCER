@echo off
echo ========================================
echo  AI Resume Enhancer - Starting Servers
echo ========================================
echo.

REM Check if Node.js is installed
where node >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Node.js is not found in PATH
    echo Please restart your computer after installing Node.js
    echo Then run this file again
    pause
    exit /b 1
)

echo [1/4] Node.js found! Version:
node --version
echo.

echo [2/4] Starting Backend Server...
cd /d "%~dp0backend"
start "AI Resume Enhancer - Backend" cmd /k "python run.py"
timeout /t 3 /nobreak >nul
echo Backend started on http://localhost:5000
echo.

echo [3/4] Installing Frontend Dependencies...
cd /d "%~dp0frontend"
call npm install
echo.

echo [4/4] Starting Frontend Server...
start "AI Resume Enhancer - Frontend" cmd /k "npm start"
echo.

echo ========================================
echo  SERVERS STARTED SUCCESSFULLY!
echo ========================================
echo.
echo Backend:  http://localhost:5000
echo Frontend: http://localhost:3000
echo.
echo The frontend will open automatically in your browser.
echo.
echo Press any key to close this window...
echo (The servers will keep running in separate windows)
pause >nul
