#!/bin/bash

# Gemini Image Bot - Linux/Mac Run Script
# Project: Gemini Image Bot (Nano Banana)
# Author: Amin Davodian (Mohammadamin Davodian)
# Date: 2025-10-25

echo "========================================"
echo "Gemini Image Bot"
echo "Developed by Amin Davodian"
echo "========================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "[ERROR] Virtual environment not found!"
    echo "Please run: python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "[ERROR] .env file not found!"
    echo "Please copy .env.example to .env and configure it."
    exit 1
fi

# Run the bot
echo "[INFO] Starting bot..."
python main.py
