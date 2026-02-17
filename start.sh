#!/bin/bash

# BrightSteps Application Startup Script
# This script starts both backend and frontend servers

echo "🚀 Starting BrightSteps Application..."
echo ""

# Check if PostgreSQL is running
if ! pg_isready -q; then
    echo "⚠️  Warning: PostgreSQL doesn't appear to be running"
    echo "   Please start PostgreSQL before continuing"
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Start Backend
echo "📦 Starting Backend Server..."
cd backend

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first:"
    echo "   cd backend && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Activate virtual environment
source venv/bin/activate

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "⚠️  .env file not found. Creating from example..."
    cp env.example .env
    echo "   Please edit backend/.env with your database credentials"
fi

# Start backend in background
python app.py &
BACKEND_PID=$!
echo "   Backend started (PID: $BACKEND_PID)"
echo "   Backend URL: http://localhost:5000"
echo ""

# Wait a moment for backend to start
sleep 3

# Start Frontend
echo "🎨 Starting Frontend Server..."
cd ../frontend

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "📦 Installing frontend dependencies..."
    npm install
fi

# Start frontend
npm run dev &
FRONTEND_PID=$!
echo "   Frontend started (PID: $FRONTEND_PID)"
echo "   Frontend URL: http://localhost:3000"
echo ""

echo "✅ Both servers are running!"
echo ""
echo "📝 Sample Login Credentials:"
echo "   Teacher: teacher1 / password123"
echo "   Student: student1 / password123"
echo "   Parent: parent1 / password123"
echo ""
echo "Press Ctrl+C to stop both servers"

# Wait for user interrupt
trap "echo ''; echo '🛑 Stopping servers...'; kill $BACKEND_PID $FRONTEND_PID 2>/dev/null; exit" INT

# Wait for processes
wait


