"""
Translation history routes - SQL version
"""
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from datetime import datetime
import logging

from app.models.translation import TranslationResponse, TranslationModel
from app.security.auth import get_current_user_optional
from app.database import get_session

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/history", response_model=List[TranslationResponse])
async def get_translation_history(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    current_user: Optional[dict] = Depends(get_current_user_optional),
    session: AsyncSession = Depends(get_session)
):
    """
    Get translation history
    
    Args:
        skip: Number of records to skip
        limit: Maximum number of records to return
        current_user: Optional current user (if authenticated, only returns their history)
        session: Database session
        
    Returns:
        List of translation records
    """
    # If user is authenticated, filter by user_id
    query = select(TranslationModel)
    if current_user:
        result = await session.execute(
            select(UserModel).where(UserModel.username == current_user.get("username"))
        )
        user = result.scalar_one_or_none()
        if user:
            query = query.where(TranslationModel.user_id == user.id)
    else:
        # For unauthenticated users, return empty history
        return []
    
    query = query.order_by(desc(TranslationModel.created_at)).offset(skip).limit(limit)
    result = await session.execute(query)
    translations = result.scalars().all()
    
    # Format results
    results = []
    for trans in translations:
        results.append(TranslationResponse(
            id=trans.id,
            original_text=trans.original_text,
            translated_text=trans.translated_text,
            source_lang=trans.source_lang,
            target_lang=trans.target_lang,
            confidence=trans.confidence,
            grammar_validated=trans.grammar_validated,
            created_at=trans.created_at
        ))
    
    return results


@router.delete("/history/{translation_id}")
async def delete_translation(
    translation_id: int,
    current_user: Optional[dict] = Depends(get_current_user_optional),
    session: AsyncSession = Depends(get_session)
):
    """
    Delete a specific translation from history
    
    Args:
        translation_id: Translation ID to delete
        current_user: Current authenticated user
        session: Database session
        
    Returns:
        Success message
    """
    # Check if user is authenticated
    if not current_user:
        raise HTTPException(
            status_code=401,
            detail="Authentication required"
        )
    
    # Get user
    result = await session.execute(
        select(UserModel).where(UserModel.username == current_user.get("username"))
    )
    user = result.scalar_one_or_none()
    
    # Verify translation belongs to user
    result = await session.execute(
        select(TranslationModel).where(
            TranslationModel.id == translation_id,
            TranslationModel.user_id == user.id
        )
    )
    translation = result.scalar_one_or_none()
    
    if not translation:
        raise HTTPException(
            status_code=404,
            detail="Translation not found"
        )
    
    # Delete translation
    await session.delete(translation)
    await session.commit()
    
    return {"message": "Translation deleted successfully"}


# Need to import UserModel
from app.models.user import UserModel