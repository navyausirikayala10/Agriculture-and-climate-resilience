@echo off
title Build AgriResilience AI Executable (.exe)
color 0B

echo ========================================================
echo   🔨 Compiling AgriResilience AI into Windows .EXE Tool
echo ========================================================
echo.

cd /d "%~dp0"

python build_exe.py

echo.
echo Press any key to exit...
pause >nul
