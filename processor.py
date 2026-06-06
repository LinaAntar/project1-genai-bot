# processor.py
from knowledge import responses

def clean_input(user_input):
    """
    Sanitizes and normalizes raw user input.
    Converts to lowercase, strips outer whitespace, and removes common punctuation.
    """
    # 1. Lowercase & strip edge spaces
    cleaned = user_input.lower().strip()
    
    # 2. Remove common trailing punctuation that breaks exact matching
    for char in ["?", "!", "."]:
        cleaned = cleaned.replace(char, "")
        
    # 3. Final strip in case punctuation removal left trailing spaces
    return cleaned.strip()

def get_response(cleaned_text):
    # Fallback response if intent isn't found in the knowledge base
    return responses.get(cleaned_text, "I do not understand. Please try again.")