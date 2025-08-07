# chatbot.py
import spacy

# Load the NLP model
nlp = spacy.load("en_core_web_sm")

def analyze_text(user_input):
    """
    Analyzes user text for mental health intents
    Returns: intent (str) - 'emergency', 'anxiety', 'depression', or 'general'
    """
    doc = nlp(user_input.lower())
    
    # Emergency keywords
    emergency_terms = ["suicide", "kill myself", "end it all", "want to die"]
    if any(term in user_input.lower() for term in emergency_terms):
        return "emergency"
    
    # Anxiety detection
    anxiety_terms = ["anxious", "panic", "overwhelmed", "stressed"]
    if any(token.text in anxiety_terms for token in doc):
        return "anxiety"
    
    # Depression detection
    depression_terms = ["depressed", "hopeless", "worthless", "empty"]
    if any(token.text in depression_terms for token in doc):
        return "depression"
    
    return "general"

# Test the function (optional)
if __name__ == "__main__":
    print(analyze_text("I'm feeling anxious"))  # Should return "anxiety"