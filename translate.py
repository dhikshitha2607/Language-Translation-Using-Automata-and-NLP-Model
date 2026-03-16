"""
Translation routes - SQL version
"""
from fastapi import APIRouter, HTTPException, Depends, status
from typing import Optional
from datetime import datetime
import logging
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.translation import TranslationRequest, TranslationResponse, TranslationModel
from app.services.translation_engine import get_translation_engine
from app.services.automata_parser import get_grammar_validator
from app.security.auth import get_current_user_optional
from app.config import settings
from app.database import get_session

router = APIRouter()
logger = logging.getLogger(__name__)


@router.post("/translate", response_model=TranslationResponse, status_code=status.HTTP_200_OK)
async def translate_text(
    request: TranslationRequest
):
    """
    Translate text from source language to target language
    
    Args:
        request: Translation request
        current_user: Optional current user (for saving history)
        session: Database session
        
    Returns:
        Translated text with metadata
    """
    # Validate languages
    if request.source_lang not in settings.SUPPORTED_LANGUAGES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported source language: {request.source_lang}"
        )
    
    if request.target_lang not in settings.SUPPORTED_LANGUAGES:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Unsupported target language: {request.target_lang}"
        )
    
    # Grammar validation if requested
    grammar_validated = False
    if request.use_grammar_check:
        grammar_validator = get_grammar_validator()
        validation_result = grammar_validator.validate_grammar(request.text, request.source_lang)
        grammar_validated = validation_result.get("valid", True)
        
        # Log warnings if any
        if validation_result.get("errors"):
            logger.warning(f"Grammar errors: {validation_result['errors']}")
        if validation_result.get("suggestions"):
            logger.info(f"Grammar suggestions: {validation_result['suggestions']}")
        
        # Preprocess text
        request.text = grammar_validator.preprocess_text(request.text)
    
    # Get translation engine
    translation_engine = get_translation_engine()
    
    # Translate
    try:
        result = await translation_engine.translate(
            text=request.text,
            source_lang=request.source_lang,
            target_lang=request.target_lang,
            use_grammar_check=request.use_grammar_check
        )
        
        # Add grammar validation flag
        result["grammar_validated"] = grammar_validated
        result["created_at"] = datetime.now()
        
        # Note: Database saving can be added back when implementing full auth flow
        
        return TranslationResponse(**result)
        
    except Exception as e:
        logger.error(f"Translation error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Translation failed: {str(e)}"
        )


@router.get("/languages")
async def get_supported_languages():
    """
    Get list of supported languages
    
    Returns:
        Dictionary of supported languages
    """
    return {
        "languages": settings.SUPPORTED_LANGUAGES,
        "total": len(settings.SUPPORTED_LANGUAGES)
    }