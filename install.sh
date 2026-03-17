#!/bin/bash
echo "Installing backend dependencies..."
cd backend && pip install -r requirements.txt

echo "Initializing database migration..."
alembic init alembic
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head

echo "Starting backend..."
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
