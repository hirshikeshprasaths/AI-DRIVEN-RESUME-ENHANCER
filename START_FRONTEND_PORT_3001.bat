@echo off
cd /d "%~dp0frontend"
set "PATH=D:\Program Files\nodejs;%PATH%"
set PORT=3001
set BROWSER=none
start "AI Resume Enhancer - Frontend (Port 3001)" cmd /k "npm start"
