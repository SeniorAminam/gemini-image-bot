@echo off
REM Gemini Image Bot - Windows Run Script
REM Project: Gemini Image Bot (Nano Banana)
REM Author: Amin Davodian (Mohammadamin Davodian)
REM Date: 2025-10-25

echo ========================================
echo Gemini Image Bot
echo Developed by Amin Davodian
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo [ERROR] Virtual environment not found!
    echo Please run setup.bat first.
    pause
    exit /b 1
)

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Check if .env exists
if not exist ".env" (
    echo [ERROR] .env file not found!
    echo Please copy .env.example to .env and configure it.
    pause
    exit /b 1
)

REM Run the bot
echo [INFO] Starting bot...
python main.py

REM If bot exits, pause
pause
