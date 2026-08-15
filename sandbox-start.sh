#!/bin/sh
set -e

# Change to the application directory
cd /app

echo "========================================="
echo "🛠️  Setting up Dev Sandbox Runtime"
echo "========================================="
echo "Working Directory: /app"

echo "📦 Installing dependencies..."
pip install -r requirements.txt watchdog

echo "🚀 Starting application..."
FLASK_APP=back.py flask run --host=0.0.0.0 --port=8000 --reload
