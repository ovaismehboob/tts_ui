# Azure TTS Configuration Template
# Copy this file to config.py and update with your Azure credentials

# Azure Speech Service Configuration
AZURE_SPEECH_KEY = "your-azure-speech-service-key-here"
AZURE_SPEECH_ENDPOINT = "https://your-service-name.cognitiveservices.azure.com/"
AZURE_SPEECH_REGION = "your-region"  # e.g., "eastus", "westeurope"

# Custom Voice Configuration (if using custom voices)
CUSTOM_ENDPOINT_ID = "your-custom-voice-endpoint-id-here"

# Voice Settings
VOICE_NAME = "ar-SA-MarimaNeural"  # Options: ar-SA-MarimaNeural, ar-SA-HamedNeural, etc.

# Audio Format Settings
AUDIO_FORMAT = "Audio24Khz160KBitRateMonoMp3"  # Options: Audio16Khz128KBitRateMonoMp3, Audio48Khz192KBitRateMonoMp3

# Application Settings
DEBUG_MODE = True
PORT = 5000
HOST = "0.0.0.0"

# How to get your Azure credentials:
# 1. Go to Azure Portal (portal.azure.com)
# 2. Navigate to your Cognitive Services Speech resource
# 3. Go to "Keys and Endpoint" section
# 4. Copy Key 1 or Key 2 as AZURE_SPEECH_KEY
# 5. Copy the Endpoint URL as AZURE_SPEECH_ENDPOINT
# 6. Copy the Location/Region as AZURE_SPEECH_REGION
