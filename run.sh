#!/bin/bash

# Start FastAPI server in the background
echo "Starting FastAPI server..."
uvicorn app.main:app --host 0.0.0.0 --port 8000 &
FASTAPI_PID=$!

# Wait for FastAPI to start
sleep 2

# Start Streamlit app
echo "Starting Streamlit app..."
streamlit run streamlitapp/health_test.py

# Cleanup on exit
trap "kill $FASTAPI_PID" EXIT
