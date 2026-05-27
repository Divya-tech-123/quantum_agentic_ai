#!/bin/bash
# Quantum AI Agent - Quick Start Script

echo "⚛️ Quantum AI Agent - Quick Start"
echo "=================================="

# Check Python version
python_version=$(python3 --version 2>&1 | awk '{print $2}')
echo "Python version: $python_version"

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
pip install -r requirements.txt

# Run the demo
echo ""
echo "🚀 Starting Quantum AI Agent Demo..."
python quantum_ai_agent.py --demo

echo ""
echo "✅ Installation complete!"
echo ""
echo "To start the web server, run:"
echo "  python quantum_ai_web_app.py"
echo ""
echo "To use interactively, run:"
echo "  python quantum_ai_agent.py"
