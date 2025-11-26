#!/bin/bash

# Start GlitterAI Backend Server

echo "Starting GlitterAI Backend..."
cd backend

# Activate virtual environment
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Creating..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing dependencies..."
    pip install -r requirements.txt
else
    source venv/bin/activate
fi

# Check if database exists
if [ ! -f "glitterai.db" ]; then
    echo "Database not found. Initializing..."
    python3 init_db.py
fi

# Start the server
echo "Backend server starting on http://localhost:8000"
echo "API documentation available at http://localhost:8000/docs"
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
