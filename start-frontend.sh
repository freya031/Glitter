#!/bin/bash

# Start GlitterAI Frontend

echo "Starting GlitterAI Frontend..."
cd frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Dependencies not found. Installing..."
    npm install
fi

# Start the development server
echo "Frontend server starting..."
echo "Open http://localhost:3000 in your browser"
npm run dev
