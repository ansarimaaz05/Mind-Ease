from random import choice

MENTAL_HEALTH_RESPONSES = {
    "greeting": ["Hello! I'm MindEase. How are you feeling today? 💙"],
    "anxiety": [
        "Try the 5-4-3-2-1 grounding technique: Name 5 things you see, 4 you can touch, 3 you hear, 2 you smell, 1 you taste.",
        "Box breathing can help: Inhale 4s → Hold 4s → Exhale 4s → Hold 4s. Repeat 4 times.",
        "The 54321 method: Find 5 things you see, 4 things you touch, 3 things you hear, 2 things you smell, 1 thing you taste."
    ],
    "depression": [
        "You're not alone. Even small actions like opening a window for sunlight can help.",
        "Consider trying a '5-minute victory' - do one tiny thing (make your bed, drink water) and acknowledge it.",
        "Depression can make things feel heavy. Remember: This feeling is temporary, and help is available."
    ],
    "emergency": [
        """🚨 Please reach out for help immediately:
• Call 988 (Suicide & Crisis Lifeline)
• Text HOME to 741741 (Crisis Text Line)
• Contact a trusted friend or family member""",
        
        """⚠️ You're not alone in this. Please contact:
📞 National Suicide Prevention Lifeline: 988
📱 Crisis Text Line: Text HOME to 741741"""
    ],
    "default": [
        "I'm here to listen. Can you tell me more?",
        "Would you like to share what's on your mind?",
        "I'm listening. How can I support you right now?"
    ]
}

def get_response(intent):
    """Returns a random response from the appropriate list"""
    responses = MENTAL_HEALTH_RESPONSES.get(intent, MENTAL_HEALTH_RESPONSES["default"])
    return choice(responses) if isinstance(responses, list) else responses