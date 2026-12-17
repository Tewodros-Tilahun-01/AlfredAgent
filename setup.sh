#!/bin/bash
# Setup script for AlfredAgent

echo "🚀 Setting up AlfredAgent..."
echo ""

# Activate virtual environment
echo "📦 Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "⬆️  Upgrading pip..."
pip install --upgrade pip

# Install requirements
echo "📥 Installing requirements..."
pip install -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "To activate the virtual environment, run:"
echo "  source .venv/bin/activate"
echo ""
echo "To run the test suite:"
echo "  python test_tools.py"
echo ""
echo "To run the app:"
echo "  python app.py"
