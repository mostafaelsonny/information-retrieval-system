@echo off
title IR Test Suite
cd /d "%~dp0"
set "PATH=C:\Users\user\AppData\Local\Programs\Python\Python312;C:\Users\user\AppData\Local\Programs\Python\Python312\Scripts;%PATH%"
echo ======================================================================
echo    Running All Automated Unit Tests (Pytest)
echo ======================================================================
pytest tests/ -v
echo.
echo ======================================================================
pause
