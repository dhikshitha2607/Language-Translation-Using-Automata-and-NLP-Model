"""
Translation model and schemas - SQL version
"""
from pydantic import BaseModel, Field
from typing import Optional, Dict
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base


class TranslationModel(Base):
    """Translation SQL model"""
    __tablename__ = "translations"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, nullable=True, index=True)
    original_text = Column(String(5000), nullable=False)
    translated_text = Column(String(5000), nullable=False)
    source_lang = Column(String(10), nullable=False)
    target_lang = Column(String(10), nullable=False)
    confidence = Column(Float, default=0.0)
    grammar_validated = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    meta_data = Column(JSON, nullable=True)


class TranslationRequest(BaseModel):
    """Translation request schema"""
    text: str = Field(..., min_length=1, max_length=5000)
    source_lang: str
    target_lang: str
    use_grammar_check: bool = True


class TranslationResponse(BaseModel):
    """Translation response schema"""
    id: Optional[int] = None
    original_text: str
    translated_text: str
    source_lang: str
    target_lang: str
    confidence: float
    grammar_validated: bool
    created_at: datetime
    
    class Config:
        from_attributes = True