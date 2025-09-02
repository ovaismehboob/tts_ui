#!/bin/bash

# Build and run TTS UI Docker container

echo "Building TTS UI Docker image..."
docker build -t tts-ui:latest .

if [ $? -eq 0 ]; then
    echo "✅ Docker image built successfully!"
    echo ""
    echo "To run the container:"
    echo "  docker run -p 5000:5000 tts-ui:latest"
    echo ""
    echo "Or use docker-compose:"
    echo "  docker-compose up -d"
    echo ""
    echo "Access the application at: http://localhost:5000"
else
    echo "❌ Docker build failed!"
    exit 1
fi
