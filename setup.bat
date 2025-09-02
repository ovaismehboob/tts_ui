@echo off
REM Quick Setup Script for Azure TTS UI (Windows)
REM This script automates the local development setup

echo 🎤 Azure Text-to-Speech UI - Quick Setup
echo ========================================

REM Check if Python is installed
python --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ Python is not installed. Please install Python 3.7+ first.
    echo    Download from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python found
python --version

REM Check if pip is available
pip --version >nul 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo ❌ pip is not installed. Please install pip first.
    pause
    exit /b 1
)

echo ✅ pip found
pip --version

REM Create virtual environment
echo.
echo 📦 Creating virtual environment...
python -m venv .venv

if %ERRORLEVEL% NEQ 0 (
    echo ❌ Failed to create virtual environment
    pause
    exit /b 1
)

REM Activate virtual environment
echo 🔄 Activating virtual environment...
call .venv\Scripts\activate.bat

REM Install dependencies
echo 📥 Installing dependencies...
pip install -r requirements.txt

if %ERRORLEVEL% NEQ 0 (
    echo ❌ Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ✅ Setup completed successfully!
echo.
echo 📝 Next steps:
echo 1. Edit app.py and update your Azure credentials:
echo    - speech_key = 'YOUR_AZURE_SPEECH_KEY'
echo    - endpoint_url = 'YOUR_AZURE_ENDPOINT_URL'
echo.
echo 2. Run the application:
echo    .venv\Scripts\activate
echo    python app.py
echo.
echo 3. Open your browser to: http://localhost:5000
echo.
echo 🎉 Happy coding!
pause
