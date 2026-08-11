#!/bin/bash

echo "======================================================================="
echo "                DISEASE PREDICTION SYSTEM - MAC/LINUX LAUNCHER         "
echo "======================================================================="
echo ""

# Navigate to script directory
cd "$(dirname "$0")"

# Check Python 3
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 could not be found. Please install Python 3."
    exit 1
fi

echo "[OK] Python 3 is installed."

# Create virtual environment if missing or broken
if [ ! -d "venv" ] || [ ! -f "venv/bin/activate" ]; then
    echo "[1/3] Setting up Python virtual environment..."
    rm -rf venv
    python3 -m venv venv
    if [ $? -ne 0 ]; then
        echo "[ERROR] Failed to create virtual environment."
        exit 1
    fi
    echo "[OK] Virtual environment created successfully."
else
    echo "[1/3] Virtual environment found."
fi

# Activate environment and install requirements
echo "[2/3] Checking and installing required packages..."
source venv/bin/activate

pip install -r requirements.txt --quiet

echo "[OK] Dependencies are ready."

# Launch application
echo "[3/3] Launching Disease Prediction System..."
echo ""
echo "-----------------------------------------------------------------------"
echo " Web app running at: http://127.0.0.1:5000/"
echo " Your web browser should open automatically."
echo " Press Ctrl+C in this terminal window to stop the server."
echo "-----------------------------------------------------------------------"
echo ""

python3 app.py
