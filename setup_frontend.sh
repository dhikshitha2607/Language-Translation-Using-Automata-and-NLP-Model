#!/bin/bash

echo "🎨 Setting up AI Translation Frontend..."

# Install dependencies
npm install
echo "✅ Dependencies installed"

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "REACT_APP_API_URL=http://localhost:8000/api" > .env
    echo "✅ Environment file created"
fi

echo ""
echo "🎉 Frontend setup complete!"
echo ""
echo "To start the frontend:"
echo "  npm start"
echo ""
