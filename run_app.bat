@echo off
title AgriResilience AI Launcher
color 0A

echo ========================================================
echo    🌱 AgriResilience AI - Climate-Smart Advisory
echo ========================================================
echo.
echo Starting Python Backend Server...
echo.

cd /d "%~dp0"

:: Start browser after 2 seconds in the background
start "" cmd /c "timeout /t 2 /nobreak >nul & start http://localhost:8080"

:: Run the application
python app.py

pause
