"""
Tests for translation functionality
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_root_endpoint():
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code == 200
    assert "AI-Assisted Language Translation" in response.json()["message"]


def test_health_check():
    """Test health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_languages():
    """Test getting supported languages"""
    response = client.get("/api/languages")
    assert response.status_code == 200
    assert "languages" in response.json()
    assert len(response.json()["languages"]) > 0


def test_translate_simple():
    """Test simple translation"""
    response = client.post(
        "/api/translate",
        json={
            "text": "Hello world",
            "source_lang": "en",
            "target_lang": "hi",
            "use_grammar_check": False
        }
    )
    assert response.status_code == 200
    assert "translated_text" in response.json()
    assert "original_text" in response.json()
    assert response.json()["source_lang"] == "en"
    assert response.json()["target_lang"] == "hi"


def test_translate_same_language():
    """Test translation with same source and target language"""
    response = client.post(
        "/api/translate",
        json={
            "text": "Hello world",
            "source_lang": "en",
            "target_lang": "en",
            "use_grammar_check": False
        }
    )
    assert response.status_code == 200
    assert response.json()["translated_text"] == response.json()["original_text"]


def test_translate_empty_text():
    """Test translation with empty text"""
    response = client.post(
        "/api/translate",
        json={
            "text": "",
            "source_lang": "en",
            "target_lang": "hi",
            "use_grammar_check": False
        }
    )
    # Should either return 200 with empty translation or 400
    assert response.status_code in [200, 400]


def test_translate_invalid_language():
    """Test translation with invalid language"""
    response = client.post(
        "/api/translate",
        json={
            "text": "Hello",
            "source_lang": "invalid",
            "target_lang": "hi",
            "use_grammar_check": False
        }
    )
    assert response.status_code == 400


def test_translate_with_grammar_check():
    """Test translation with grammar check enabled"""
    response = client.post(
        "/api/translate",
        json={
            "text": "This is a test sentence.",
            "source_lang": "en",
            "target_lang": "hi",
            "use_grammar_check": True
        }
    )
    assert response.status_code == 200
    assert "translated_text" in response.json()
    assert "grammar_validated" in response.json()


def test_translate_long_text():
    """Test translation with long text"""
    long_text = "Hello. " * 1000
    response = client.post(
        "/api/translate",
        json={
            "text": long_text,
            "source_lang": "en",
            "target_lang": "hi",
            "use_grammar_check": False
        }
    )
    # Should handle long text or return appropriate error
    assert response.status_code in [200, 400]
