"""
Configuration settings for the application
"""
from pydantic_settings import BaseSettings
from typing import Optional, ClassVar, Dict


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "AI-Assisted Language Translation"
    VERSION: str = "1.0.0"
    API_PREFIX: str = "/api"
    DEBUG: bool = True
    
    # SQL Database
    DATABASE_URL: str = "sqlite+aiosqlite:///translation.db"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production-use-env-variable"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24  # 24 hours
    
    # Hugging Face
    HUGGINGFACE_API_KEY: Optional[str] = None
    MODEL_CACHE_DIR: str = "./models"
    
    # Translation Settings
    MAX_TEXT_LENGTH: int = 5000
    DEFAULT_BATCH_SIZE: int = 10
    TIMEOUT: int = 30
    
    # Languages supported
    SUPPORTED_LANGUAGES: ClassVar[Dict[str, str]] = {
        "en": "English",
        "hi": "Hindi",
        "te": "Telugu",
        "fr": "French",
        "es": "Spanish",
        "de": "German",
        "ja": "Japanese",
        "zh": "Chinese"
    }
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Create settings instance
settings = Settings()
