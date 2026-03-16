# Complete Installation Guide

## System Requirements

### Minimum Requirements
- **CPU**: Dual-core processor
- **RAM**: 4GB (8GB recommended)
- **Storage**: 5GB free space
- **OS**: macOS, Linux, or Windows 10/11
- **Internet**: Required for first-time model download

### Software Requirements
- Python 3.9 or higher
- Node.js 16 or higher
- MongoDB 4.4 or higher (or Docker)
- pip (Python package manager)
- npm or yarn (Node.js package manager)

## Step-by-Step Installation

### 1. Clone or Extract Project

```bash
cd "/Users/ramakotirk/Downloads/AI-Assisted Language Translation"
```

### 2. Backend Setup

#### Option A: Using Setup Script

```bash
cd backend
bash ../setup_backend.sh
```

#### Option B: Manual Setup

```bash
cd backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate

# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Download NLTK data
python -c "import nltk; nltk.download('punkt'); nltk.download('averaged_perceptron_tagger'); nltk.download('maxent_ne_chunker'); nltk.download('words')"

# Download spaCy model (optional but recommended)
python -m spacy download en_core_web_sm

# Create environment file
cp .env.example .env
# Edit .env file if needed
```

### 3. Frontend Setup

#### Option A: Using Setup Script

```bash
cd frontend
bash ../setup_frontend.sh
```

#### Option B: Manual Setup

```bash
cd frontend

# Install dependencies
npm install

# Create environment file
echo "REACT_APP_API_URL=http://localhost:8000/api" > .env
```

### 4. MongoDB Setup

#### Option A: Using Docker (Recommended)

```bash
docker run -d --name translation_mongodb \
  -p 27017:27017 \
  -v mongodb_data:/data/db \
  mongo:latest
```

#### Option B: Local MongoDB Installation

**macOS (using Homebrew):**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install -y mongodb
sudo systemctl start mongod
sudo systemctl enable mongod
```

**Windows:**
1. Download MongoDB from https://www.mongodb.com/try/download/community
2. Run installer
3. Add to PATH
4. Start MongoDB service from Services panel

## Running the Application

### Terminal 1: Backend

```bash
cd backend
source venv/bin/activate  # Windows: venv\Scripts\activate
uvicorn app.main:app --reload
```

Backend will be available at: `http://localhost:8000`
API Docs at: `http://localhost:8000/docs`

### Terminal 2: Frontend

```bash
cd frontend
npm start
```

Frontend will open automatically at: `http://localhost:3000`

### Terminal 3: MongoDB (if using Docker)

```bash
# Check if running
docker ps | grep mongodb

# Start if stopped
docker start translation_mongodb
```

## Verification

### 1. Backend Health Check

```bash
curl http://localhost:8000/health
# Should return: {"status": "healthy"}
```

### 2. Frontend Check

Open browser: `http://localhost:3000`

You should see the translation interface.

### 3. First Translation

1. Enter text: "Hello, how are you?"
2. Select target language: Hindi
3. Click Translate
4. Wait 3-5 seconds
5. See translated text

## Troubleshooting

### Common Issues

#### 1. Port Already in Use

**Error**: `Address already in use`

**Solution**:
```bash
# Kill process on port 8000 (backend)
lsof -ti:8000 | xargs kill -9

# Kill process on port 3000 (frontend)
lsof -ti:3000 | xargs kill -9
```

#### 2. Module Not Found

**Error**: `ModuleNotFoundError: No module named 'app'`

**Solution**:
```bash
cd backend
source venv/bin/activate
pip install -r requirements.txt
```

#### 3. NLTK Data Not Found

**Error**: `NLTK error`

**Solution**:
```bash
python -c "import nltk; nltk.download('all')"
```

#### 4. spaCy Model Not Found

**Error**: `Can't find model 'en_core_web_sm'`

**Solution**:
```bash
python -m spacy download en_core_web_sm
```

#### 5. MongoDB Connection Error

**Error**: `pymongo.errors.ServerSelectionTimeoutError`

**Solution**:
```bash
# Check if MongoDB is running
ps aux | grep mongod

# Start MongoDB
brew services start mongodb-community  # macOS
sudo systemctl start mongod  # Linux
```

#### 6. Frontend Build Errors

**Error**: `npm ERR! peer dep missing`

**Solution**:
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

#### 7. Model Download Stuck

**Error**: Models taking forever to download

**Solution**:
```bash
# The first run downloads models (~1-2 GB)
# This is normal and takes 5-10 minutes
# Subsequent runs will be much faster
```

#### 8. Out of Memory

**Error**: `CUDA out of memory` or process killed

**Solution**:
- Close other applications
- Use CPU-only mode
- Reduce model size in settings

## Production Deployment

### Using Docker Compose

```bash
# Build and start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

### Manual Deployment

1. **Backend**: Deploy to Heroku/AWS/GCP
   ```bash
   # Example: Heroku
   heroku create
   git push heroku main
   ```

2. **Frontend**: Build and deploy
   ```bash
   cd frontend
   npm run build
   # Deploy build/ folder to static hosting
   ```

## Next Steps

After successful installation:

1. ✅ Create user account
2. ✅ Test translation
3. ✅ Explore different languages
4. ✅ Check translation history
5. ✅ Review API docs at /docs

## Getting Help

- **Documentation**: See README.md, SETUP.md, ARCHITECTURE.md
- **API Docs**: http://localhost:8000/docs
- **Tests**: Run `pytest` in backend directory
- **Logs**: Check terminal output for errors

## Updates and Maintenance

### Update Dependencies

```bash
# Backend
cd backend
source venv/bin/activate
pip install --upgrade -r requirements.txt

# Frontend
cd frontend
npm update
```

### Clear Cache

```bash
# Python cache
find . -type d -name __pycache__ -exec rm -r {} +

# Node modules
cd frontend && rm -rf node_modules && npm install
```

Happy Translating! 🌐
