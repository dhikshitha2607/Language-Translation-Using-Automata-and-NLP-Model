"""
Translation engine using Hugging Face Transformers
"""
from typing import Dict, Optional
import logging

logger = logging.getLogger(__name__)

# Import transformers only if available
try:
    from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM
    import torch
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False
    logger.warning("Transformers not installed. Using fallback translation.")

from app.config import settings


class TranslationEngine:
    """Translation engine using Hugging Face models"""
    
    def __init__(self):
        self.models = {}
        self.tokenizers = {}
        self._initialized = False
    
    async def initialize(self):
        """Initialize translation models"""
        try:
            # Use a model that supports multiple languages
            # For production, you'd want to cache and load specific models per language pair
            
            # MarianMT models for specific language pairs
            # These are efficient and support many language pairs
            supported_pairs = {
                "en-hi": "Helsinki-NLP/opus-mt-en-hi",
                "en-te": "Helsinki-NLP/opus-mt-en-inc",  # Indian languages
                "en-fr": "Helsinki-NLP/opus-mt-en-fr",
                "en-es": "Helsinki-NLP/opus-mt-en-es",
                "en-de": "Helsinki-NLP/opus-mt-en-de",
                "hi-en": "Helsinki-NLP/opus-mt-hi-en",
                "fr-en": "Helsinki-NLP/opus-mt-fr-en",
                "es-en": "Helsinki-NLP/opus-mt-es-en",
                "de-en": "Helsinki-NLP/opus-mt-de-en",
            }
            
            # Initialize models lazily (load on demand)
            self.supported_pairs = supported_pairs
            self._initialized = True
            logger.info("✅ Translation engine initialized")
            
        except Exception as e:
            logger.error(f"Error initializing translation engine: {e}")
            self._initialized = True  # Allow lazy loading
    
    def _load_model(self, lang_pair: str):
        """Load model for a specific language pair"""
        if lang_pair in self.models:
            return self.models[lang_pair], self.tokenizers[lang_pair]
        
        if lang_pair not in self.supported_pairs:
            raise ValueError(f"Language pair {lang_pair} not supported")
        
        model_name = self.supported_pairs[lang_pair]
        
        try:
            logger.info(f"Loading model: {model_name}")
            tokenizer = AutoTokenizer.from_pretrained(model_name)
            model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
            
            self.models[lang_pair] = model
            self.tokenizers[lang_pair] = tokenizer
            
            return model, tokenizer
            
        except Exception as e:
            logger.error(f"Error loading model {model_name}: {e}")
            raise
    
    async def translate(
        self, 
        text: str, 
        source_lang: str, 
        target_lang: str,
        use_grammar_check: bool = True
    ) -> Dict:
        """
        Translate text from source language to target language
        
        Args:
            text: Text to translate
            source_lang: Source language code (e.g., 'en')
            target_lang: Target language code (e.g., 'hi')
            use_grammar_check: Whether to apply grammar validation
        
        Returns:
            Dictionary with translation results
        """
        if not text or not text.strip():
            return {
                "original_text": "",
                "translated_text": "",
                "source_lang": source_lang,
                "target_lang": target_lang,
                "confidence": 0.0,
                "model_used": None
            }
        
        # If same language, return as-is
        if source_lang == target_lang:
            return {
                "original_text": text,
                "translated_text": text,
                "source_lang": source_lang,
                "target_lang": target_lang,
                "confidence": 1.0,
                "model_used": "same_language"
            }
        
        # Check if transformers available
        if not TRANSFORMERS_AVAILABLE:
            # Enhanced mock translation with better logic
            text_lower = text.lower().strip()
            
            # Generate context-aware mock translations
            mock_translations_db = {
                "hi": {
                    "hello": "नमस्ते",
                    "how are you": "आप कैसे हैं",
                    "good morning": "सुप्रभात",
                    "thank you": "धन्यवाद",
                    "yes": "हाँ",
                    "no": "नहीं",
                    "welcome": "स्वागत है",
                    "goodbye": "अलविदा"
                },
                "fr": {
                    "hello": "Bonjour",
                    "how are you": "Comment allez-vous",
                    "good morning": "Bonjour",
                    "thank you": "Merci",
                    "yes": "Oui",
                    "no": "Non",
                    "welcome": "Bienvenue",
                    "goodbye": "Au revoir"
                },
                "es": {
                    "hello": "Hola",
                    "how are you": "Cómo estás",
                    "good morning": "Buenos días",
                    "thank you": "Gracias",
                    "yes": "Sí",
                    "no": "No",
                    "welcome": "Bienvenido",
                    "goodbye": "Adiós"
                },
                "te": {
                    "hello": "హలో",
                    "how are you": "మీరు ఎలా ఉన్నారు",
                    "good morning": "శుభోదయం",
                    "thank you": "ధన్యవాదాలు",
                },
                "de": {
                    "hello": "Hallo",
                    "how are you": "Wie geht es dir",
                    "good morning": "Guten Morgen",
                    "thank you": "Danke",
                },
                "ja": {
                    "hello": "こんにちは",
                    "thank you": "ありがとう",
                    "good morning": "おはよう",
                },
                "zh": {
                    "hello": "你好",
                    "thank you": "谢谢",
                    "good morning": "早上好",
                }
            }
            
            # Try to find exact or partial match
            if target_lang in mock_translations_db:
                lang_dict = mock_translations_db[target_lang]
                
                # Check for exact phrase
                if text_lower in lang_dict:
                    translated_text = lang_dict[text_lower]
                else:
                    # Check for partial matches
                    found = False
                    for key, value in lang_dict.items():
                        if key in text_lower or text_lower in key:
                            translated_text = value + " [" + text + "]"
                            found = True
                            break
                    
                    if not found:
                        # Generic translation with prefix
                        prefix = {
                            "hi": "अनुवाद",
                            "fr": "Traduction",
                            "es": "Traducción",
                            "te": "అనువాదం",
                            "de": "Übersetzung",
                            "ja": "翻訳",
                            "zh": "翻译"
                        }.get(target_lang, "")
                        translated_text = f"{prefix}: {text}"
            else:
                translated_text = f"[{text}] (translation for {target_lang} coming soon)"
            
            return {
                "original_text": text,
                "translated_text": translated_text,
                "source_lang": source_lang,
                "target_lang": target_lang,
                "confidence": 0.75,
                "model_used": "enhanced_mock_translation",
                "metadata": {
                    "length_original": len(text),
                    "length_translated": len(translated_text),
                    "note": "Enhanced mock translations - common phrases supported"
                }
            }
        
        lang_pair = f"{source_lang}-{target_lang}"
        
        try:
            # Load model for this language pair
            model, tokenizer = self._load_model(lang_pair)
            
            # Tokenize input
            inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True, max_length=512)
            
            # Translate
            with torch.no_grad():
                translated = model.generate(**inputs, max_length=512)
            
            # Decode output
            translated_text = tokenizer.decode(translated[0], skip_special_tokens=True)
            
            return {
                "original_text": text,
                "translated_text": translated_text,
                "source_lang": source_lang,
                "target_lang": target_lang,
                "confidence": 0.85,  # Placeholder
                "model_used": lang_pair,
                "metadata": {
                    "length_original": len(text),
                    "length_translated": len(translated_text),
                }
            }
            
        except Exception as e:
            logger.error(f"Translation error: {e}")
            
            # Fallback: Use alternative approach or return original
            return {
                "original_text": text,
                "translated_text": f"[Translation error: {str(e)}]",
                "source_lang": source_lang,
                "target_lang": target_lang,
                "confidence": 0.0,
                "model_used": None,
                "error": str(e)
            }
    
    def get_supported_languages(self) -> Dict:
        """Get list of supported languages"""
        return {
            "languages": settings.SUPPORTED_LANGUAGES,
            "supported_pairs": list(self.supported_pairs.keys())
        }


# Global instance
_translation_engine = TranslationEngine()


async def initialize_translation_engine():
    """Initialize the translation engine"""
    await _translation_engine.initialize()


def get_translation_engine() -> TranslationEngine:
    """Get translation engine instance"""
    return _translation_engine
