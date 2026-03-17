#!/bin/bash
set -euo pipefail

if [ ! -d ".venv" ]; then
    python3 -m venv .venv
    echo "[SETUP] Virtual environment created at .venv/"
else
    echo "[SETUP] Virtual environment already exists"
fi

source .venv/bin/activate
pip install --upgrade pip

# Install backend requirements
if [ -f "backend/requirements.txt" ]; then
    pip install -r backend/requirements.txt
    echo "[SETUP] Backend requirements installed"
else
    echo "[SETUP] WARNING: backend/requirements.txt not found"
fi

echo "[SETUP] Virtual environment ready. Activate with: source .venv/bin/activate"
