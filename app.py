"""
Flask web application for Azure Text-to-Speech
For more samples please visit https://github.com/Azure-Samples/cognitive-services-speech-sdk 
"""

import os
import uuid
from flask import Flask, render_template, request, jsonify, send_file
import azure.cognitiveservices.speech as speechsdk
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Azure Speech Service configuration
speech_key = os.environ.get('AZURE_SPEECH_KEY', 'your-key-here')
endpoint_url = os.environ.get('AZURE_SPEECH_ENDPOINT', 'your-endpoint-here')

# Configure speech service
speech_config = speechsdk.SpeechConfig(subscription=speech_key, endpoint=endpoint_url)
speech_config.endpoint_id = os.environ.get('AZURE_ENDPOINT_ID', 'your-endpoint-id-here')
speech_config.speech_synthesis_voice_name = "ar-SA-MarimaNeural"
speech_config.set_speech_synthesis_output_format(speechsdk.SpeechSynthesisOutputFormat.Audio24Khz160KBitRateMonoMp3)

# Create output directory for audio files
output_dir = "audio_output"
if not os.path.exists(output_dir):
    os.makedirs(output_dir)

@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')

@app.route('/synthesize', methods=['POST'])
def synthesize_speech():
    """Generate speech from text"""
    try:
        data = request.get_json()
        text = data.get('text', '').strip()
        
        if not text:
            return jsonify({'error': 'No text provided'}), 400
        
        # Generate unique filename
        file_name = f"speech_{uuid.uuid4().hex}.wav"
        file_path = os.path.join(output_dir, file_name)
        
        # Configure audio output to file
        file_config = speechsdk.audio.AudioOutputConfig(filename=file_path)
        speech_synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=file_config)
        
        # Synthesize speech
        result = speech_synthesizer.speak_text_async(text).get()
        
        # Check result
        if result.reason == speechsdk.ResultReason.SynthesizingAudioCompleted:
            return jsonify({
                'success': True,
                'message': f'Speech synthesized successfully',
                'audio_file': f'audio_output/{file_name}',
                'text': text
            })
        elif result.reason == speechsdk.ResultReason.Canceled:
            cancellation_details = result.cancellation_details
            error_msg = f"Speech synthesis canceled: {cancellation_details.reason}"
            if cancellation_details.reason == speechsdk.CancellationReason.Error:
                error_msg += f" - Error details: {cancellation_details.error_details}"
            return jsonify({'error': error_msg}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/audio_output/<filename>')
def serve_audio(filename):
    """Serve audio files"""
    try:
        file_path = os.path.join(output_dir, filename)
        return send_file(file_path, as_attachment=False)
    except Exception as e:
        return jsonify({'error': str(e)}), 404

if __name__ == '__main__':
    # Get port from environment variable or use default
    port = int(os.environ.get('PORT', 5000))
    # In production, set debug=False
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    app.run(debug=debug_mode, host='0.0.0.0', port=port)
