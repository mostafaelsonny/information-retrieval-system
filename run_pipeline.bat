@echo off
title IR Pipeline Orchestrator
cd /d "%~dp0"
set "PATH=C:\Users\user\AppData\Local\Programs\Python\Python312;C:\Users\user\AppData\Local\Programs\Python\Python312\Scripts;%PATH%"
echo ======================================================================
echo    Running Information Retrieval (IR) System Pipeline
echo ======================================================================
python src/main.py
echo.
echo ======================================================================
echo Pipeline completed successfully! Outputs are in results/ directory.
echo ======================================================================
pause
