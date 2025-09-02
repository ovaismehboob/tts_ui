# Azure Text-to-Speech UI

Convert text to speech using Azure's AI voices through a simple web interface.

## What You Need Before Starting

1. **Python 3.7+** installed on your computer
   - Download from: [python.org](https://www.python.org/downloads/)
   - Make sure to check "Add Python to PATH" during installation

2. **Azure Speech Service** subscription
   - You need an Azure account with Speech Service enabled
   - You'll need: Speech Key and Endpoint URL

## How to Run the App

### Step 1: Download the Project
- Download all files to a folder (e.g., `C:\tts_ui` or `~/tts_ui`)

### Step 2: Set Up Python Environment
Open Command Prompt/Terminal in your project folder and run:

**Windows:**
```cmd
python -m venv .venv
.venv\Scripts\activate
pip install flask azure-cognitiveservices-speech
```

**Mac/Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install flask azure-cognitiveservices-speech
```

### Step 3: Add Your Azure Credentials

**Option A: Using Environment File (Recommended for Security)**
1. Copy `.env.template` to `.env`
2. Open `.env` file in any text editor
3. Update with your Azure credentials:
   ```
   AZURE_SPEECH_KEY=your-azure-speech-key-here
   AZURE_SPEECH_ENDPOINT=your-azure-endpoint-here
   AZURE_ENDPOINT_ID=your-endpoint-id-here
   ```

**Option B: Edit app.py Directly (Less Secure)**
1. Open `app.py` in any text editor (Notepad, VS Code, etc.)
2. Find lines with `os.environ.get` and update the default values:
   ```python
   speech_key = os.environ.get('AZURE_SPEECH_KEY', 'your-key-here')
   endpoint_url = os.environ.get('AZURE_SPEECH_ENDPOINT', 'your-endpoint-here')
   ```

### Step 4: Run the Application
**Windows:**
```cmd
.venv\Scripts\activate
.venv\Scripts\python.exe app.py
```

**Mac/Linux:**
```bash
source .venv/bin/activate
python app.py
```

### Step 5: Use the App
1. Open your web browser
2. Go to: `http://localhost:5000`
3. Type text and click "Generate Speech"
4. Play the audio!

## Where to Get Azure Credentials

1. Go to [Azure Portal](https://portal.azure.com)
2. Create or find your **Speech Service** resource
3. Go to **"Keys and Endpoint"** section
4. Copy **Key 1** → Use as `speech_key`
5. Copy **Endpoint** → Use as `endpoint_url`

## Common Problems & Solutions

**Problem:** "python is not recognized"
- **Solution:** Install Python and make sure "Add to PATH" was checked

**Problem:** "ModuleNotFoundError"
- **Solution:** Make sure virtual environment is activated before running

**Problem:** "Audio not playing"
- **Solution:** Check your Azure credentials are correct

**Problem:** "Port 5000 in use"
- **Solution:** Close other applications using port 5000 or change port in app.py

## Need Help?

If something doesn't work:
1. Make sure Python is installed correctly
2. Check that your Azure credentials are valid
3. Ensure virtual environment is activated
4. Try restarting your computer and running again

---

**That's it!** Your text-to-speech app should now be running at `http://localhost:5000`
