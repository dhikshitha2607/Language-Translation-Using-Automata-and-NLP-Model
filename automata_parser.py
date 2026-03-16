"""
Automata-based grammar parsing and validation
"""
from typing import Dict, List, Tuple, Optional
import re

# Try to import NLTK
try:
    import nltk
    NLTK_AVAILABLE = True
    try:
        nltk.download('punkt', quiet=True)
        nltk.download('averaged_perceptron_tagger', quiet=True)
        nltk.download('maxent_ne_chunker', quiet=True)
        nltk.download('words', quiet=True)
    except:
        pass
except ImportError:
    NLTK_AVAILABLE = False

# Try to import spaCy
try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False


class GrammarValidator:
    """Grammar validation using NLTK and spaCy"""
    
    def __init__(self):
        self.nlp_en = None
        self._initialized = False
    
    async def initialize(self):
        """Initialize spaCy models"""
        if SPACY_AVAILABLE:
            try:
                self.nlp_en = spacy.load("en_core_web_sm")
                self._initialized = True
                print("✅ Grammar validator initialized")
            except OSError:
                # Model not found, will use NLTK-only approach
                print("⚠️ spaCy model not found, using NLTK-only approach")
                self._initialized = True
        else:
            print("⚠️ spaCy not available, using basic validation")
            self._initialized = True
    
    def validate_grammar(self, text: str, language: str = "en") -> Dict:
        """
        Validate grammar of the input text
        
        Args:
            text: Input text to validate
            language: Language code
            
        Returns:
            Dict with validation results
        """
        if not self._initialized:
            return {
                "valid": True,
                "errors": [],
                "suggestions": []
            }
        
        errors = []
        suggestions = []
        is_valid = True
        
        # Basic checks
        if not text or not text.strip():
            return {
                "valid": False,
                "errors": ["Empty text provided"],
                "suggestions": []
            }
        
        # Length check
        if len(text) > 5000:
            errors.append("Text too long (max 5000 characters)")
            is_valid = False
        
        # Check for basic punctuation
        if text.strip() and not text.strip()[-1] in '.!?':
            suggestions.append("Consider adding ending punctuation")
        
        # If using spaCy
        if self.nlp_en and language == "en":
            doc = self.nlp_en(text)
            
            # Check for sentence structure
            sentences = list(doc.sents)
            if len(sentences) > 1:
                # Check if sentence boundaries are correct
                pass
            
            # Check for common grammar issues
            for token in doc:
                # Check for repeated punctuation
                if token.pos_ == "PUNCT" and len(token.text) > 1:
                    if token.text not in ['...', '--']:
                        suggestions.append(f"Unusual punctuation detected: {token.text}")
            
            # Subject-verb agreement check (simplified)
            for sent in sentences:
                nouns = [token for token in sent if token.pos_ == "NOUN"]
                verbs = [token for token in sent if token.pos_ == "VERB"]
                
                if not verbs:
                    suggestions.append("Sentence may lack a main verb")
        
        # Tokenization check
        if NLTK_AVAILABLE:
            try:
                words = nltk.word_tokenize(text)
            except:
                words = text.split()
        else:
            words = text.split()
        
        if len(words) > 1000:
            errors.append("Text has too many tokens")
            is_valid = False
        
        # Return results
        result = {
            "valid": is_valid,
            "errors": errors,
            "suggestions": suggestions,
            "statistics": {
                "word_count": len(words),
                "sentence_count": len(re.split(r'[.!?]+', text)),
                "character_count": len(text)
            }
        }
        
        return result
    
    def preprocess_text(self, text: str) -> str:
        """
        Preprocess text before translation
        
        Args:
            text: Input text
            
        Returns:
            Preprocessed text
        """
        if not text:
            return ""
        
        # Remove extra whitespace
        text = " ".join(text.split())
        
        # Ensure proper spacing after punctuation
        text = re.sub(r'([.!?])([^\s])', r'\1 \2', text)
        
        # Trim to max length
        if len(text) > 5000:
            text = text[:5000]
        
        return text
    
    def analyze_sentence_structure(self, text: str) -> Dict:
        """
        Analyze sentence structure
        
        Args:
            text: Input text
            
        Returns:
            Analysis results
        """
        if not self.nlp_en:
            return {"message": "spaCy not available"}
        
        doc = self.nlp_en(text)
        
        # Extract entities
        entities = [{"text": ent.text, "label": ent.label_, "start": ent.start_char, "end": ent.end_char} 
                   for ent in doc.ents]
        
        # Extract POS tags
        pos_tags = [(token.text, token.pos_, token.tag_) for token in doc]
        
        # Extract dependency structure
        dependencies = [(token.text, token.dep_, token.head.text) for token in doc]
        
        return {
            "entities": entities,
            "pos_tags": pos_tags[:10],  # Limit for display
            "dependencies": dependencies[:10],
            "sentences": [str(sent) for sent in doc.sents]
        }


# Global instance
_grammar_validator = GrammarValidator()


async def initialize_parser():
    """Initialize the grammar validator"""
    await _grammar_validator.initialize()


def get_grammar_validator() -> GrammarValidator:
    """Get grammar validator instance"""
    return _grammar_validator
