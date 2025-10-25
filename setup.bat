@echo off
REM Gemini Image Bot - Windows Setup Script
REM Project: Gemini Image Bot (Nano Banana)
REM Author: Amin Davodian (Mohammadamin Davodian)
REM Date: 2025-10-25

echo ========================================
echo Gemini Image Bot Setup
echo Developed by Amin Davodian
echo ========================================
echo.

REM Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo Please install Python 3.10 or higher from python.org
    pause
    exit /b 1
)

echo [INFO] Creating virtual environment...
python -m venv venv

echo [INFO] Activating virtual environment...
call venv\Scripts\activate.bat

echo [INFO] Upgrading pip...
python -m pip install --upgrade pip

echo [INFO] Installing dependencies...
pip install -r requirements.txt

echo [INFO] Creating .env file from template...
if not exist ".env" (
    copy .env.example .env
    echo [INFO] .env file created. Please edit it with your credentials.
) else (
    echo [WARN] .env file already exists. Skipping...
)

echo [INFO] Creating necessary directories...
if not exist "logs" mkdir logs
if not exist "generated_images" mkdir generated_images

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Next steps:
echo 1. Edit .env file with your bot token and API key
echo 2. Run: run.bat
echo.
pause
