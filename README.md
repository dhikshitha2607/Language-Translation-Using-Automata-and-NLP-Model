# AI-Assisted Language Translation System

A hybrid language translation system that combines automata theory for grammar validation and modern NLP models for semantic translation.

## 🎯 Project Overview

This project builds a web-based translation system that ensures grammatically correct and contextually accurate translations between multiple languages by integrating:

- **Automata-based parsing** for grammar validation
- **Transformer-based NLP models** (mBART, MarianMT) for semantic translation
- **Modern web interface** for real-time translation

## 🏗️ Architecture

```
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── main.py         # FastAPI application
│   │   ├── services/       # Translation and parsing services
│   │   ├── models/         # Database models
│   │   ├── security/       # Authentication and security
│   │   └── config.py       # Configuration
├── frontend/                # React + Tailwind CSS
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── services/       # API service layer
│   │   └── App.js
├── database/                # MongoDB setup
└── requirements.txt        # Python dependencies
```

## 🚀 Features

- ✅ Multi-language translation (English, Hindi, Telugu, French, Spanish, German)
- ✅ Automata-based grammar validation before translation
- ✅ Real-time translation with history tracking
- ✅ Secure API with authentication
- ✅ Beautiful, responsive UI with Tailwind CSS
- ✅ MongoDB for storing translation history

## 📋 Requirements

- Python 3.9+
- Node.js 16+
- MongoDB
- npm or yarn

## 🛠️ Installation

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

### Database Setup

Ensure MongoDB is running on your system:
```bash
mongod
```

## 🌐 Usage

1. Start MongoDB
2. Start backend: `uvicorn backend.app.main:app --reload`
3. Start frontend: `cd frontend && npm start`
4. Open browser: `http://localhost:3000`
5. Select source and target languages
6. Enter text and translate!

## 🔧 Technology Stack

- **Frontend**: React.js, Tailwind CSS, Axios
- **Backend**: FastAPI, Python
- **Automata Parsing**: NLTK, spaCy
- **Translation**: Hugging Face Transformers (mBART, MarianMT)
- **Database**: MongoDB
- **Security**: JWT authentication

## 📝 API Endpoints

- `POST /api/translate` - Translate text
- `GET /api/history` - Get translation history
- `POST /api/auth/register` - Register user
- `POST /api/auth/login` - Login user

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest tests/

# Frontend tests
cd frontend
npm test
```

## 📊 Evaluation Metrics

- BLEU Score for translation quality
- METEOR Score for fluency
- Response time metrics
- User accuracy ratings

## 📄 License

MIT License

## 👥 Contributors

AI-Assisted Language Translation Project
