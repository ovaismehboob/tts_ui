#!/bin/bash

# Quick Setup Script for Azure TTS UI
# This script automates the local development setup

echo "🎤 Azure Text-to-Speech UI - Quick Setup"
echo "========================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7+ first."
    echo "   Download from: https://www.python.org/downloads/"
    exit 1
fi

echo "✅ Python found: $(python3 --version)"

# Check if pip is available
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip first."
    exit 1
fi

echo "✅ pip3 found: $(pip3 --version)"

# Create virtual environment
echo ""
echo "📦 Creating virtual environment..."
python3 -m venv .venv

if [ $? -ne 0 ]; then
    echo "❌ Failed to create virtual environment"
    exit 1
fi

# Activate virtual environment
echo "🔄 Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""
echo "✅ Setup completed successfully!"
echo ""
echo "📝 Next steps:"
echo "1. Edit app.py and update your Azure credentials:"
echo "   - speech_key = 'YOUR_AZURE_SPEECH_KEY'"
echo "   - endpoint_url = 'YOUR_AZURE_ENDPOINT_URL'"
echo ""
echo "2. Run the application:"
echo "   source .venv/bin/activate"
echo "   python app.py"
echo ""
echo "3. Open your browser to: http://localhost:5000"
echo ""
echo "🎉 Happy coding!"
