@echo off
echo Starting Frontend on Port 3001...
echo.

cd /d "%~dp0frontend"

REM Add Node.js to PATH
set "PATH=D:\Program Files\nodejs;%PATH%"

REM Set port to 3001
set PORT=3001

REM Start the development server
call npm start

pause
