#!/bin/bash

echo "🚀 Setting up AI Translation Backend..."

# Create virtual environment
python3 -m venv venv
echo "✅ Virtual environment created"

# Activate virtual environment
source venv/bin/activate
echo "✅ Virtual environment activated"

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
echo "✅ Dependencies installed"

# Download NLTK data
python3 -c "import nltk; nltk.download('punkt', quiet=True); nltk.download('averaged_perceptron_tagger', quiet=True); nltk.download('maxent_ne_chunker', quiet=True); nltk.download('words', quiet=True)"
echo "✅ NLTK data downloaded"

# Try to download spaCy model (optional)
python3 -m spacy download en_core_web_sm 2>/dev/null || echo "⚠️ spaCy model download skipped (optional)"

# Copy environment file
if [ ! -f .env ]; then
    cp .env.example .env
    echo "✅ Environment file created (.env)"
    echo "⚠️  Please edit .env file with your configuration"
fi

echo ""
echo "🎉 Backend setup complete!"
echo ""
echo "To start the backend:"
echo "  1. source venv/bin/activate"
echo "  2. uvicorn app.main:app --reload"
echo ""
