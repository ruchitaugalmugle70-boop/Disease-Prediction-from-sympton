@echo off
title Disease Prediction App - Windows Launcher
color 0A

echo =======================================================================
echo               DISEASE PREDICTION SYSTEM - WINDOWS LAUNCHER
echo =======================================================================
echo.

:: 1. Navigate to directory where this script is located
cd /d "%~dp0"

:: 2. Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not found on your system!
    echo.
    echo Please install Python 3.9 or higher from: https://www.python.org/downloads/
    echo IMPORTANT: Make sure to check the box "Add Python to PATH" during setup!
    echo.
    pause
    exit /b
)

echo [OK] Python is installed.

:: 3. Check / Create Virtual Environment
if not exist "venv\Scripts\activate.bat" (
    echo [1/3] Setting up Python virtual environment (this only happens once)...
    python -m venv venv
    if %errorlevel% neq 0 (
        echo [ERROR] Failed to create virtual environment.
        echo Please ensure you have permission to write to this folder.
        pause
        exit /b
    )
    echo [OK] Virtual environment created successfully.
) else (
    echo [1/3] Virtual environment found.
)

:: 4. Activate virtual environment and install packages
echo [2/3] Checking and installing required packages...
call venv\Scripts\activate.bat

python -m pip install --upgrade pip --quiet
pip install -r requirements.txt --quiet
if %errorlevel% neq 0 (
    echo [NOTICE] Installing dependencies...
    pip install -r requirements.txt
)

echo [OK] Dependencies are ready.

:: 5. Launch the Web Application
echo [3/3] Launching Disease Prediction System...
echo.
echo -----------------------------------------------------------------------
echo  Web app running at: http://127.0.0.1:5000/
echo  Your web browser should open automatically in a few seconds.
echo  To close the application, simply close this window or press Ctrl+C.
echo -----------------------------------------------------------------------
echo.

python app.py

if %errorlevel% neq 0 (
    echo.
    echo [ERROR] Application closed unexpectedly.
    pause
)
