"""
Multi-Language Voice Recognition System
Supports 10+ languages for universal voice control
"""

SUPPORTED_LANGUAGES = {
    "en": {"name": "English", "google_code": "en-US", "display": "🇬🇧 English"},
    "es": {"name": "Spanish", "google_code": "es-ES", "display": "🇪🇸 Spanish"},
    "fr": {"name": "French", "google_code": "fr-FR", "display": "🇫🇷 French"},
    "de": {"name": "German", "google_code": "de-DE", "display": "🇩🇪 German"},
    "hi": {"name": "Hindi", "google_code": "hi-IN", "display": "🇮🇳 Hindi"},
    "pt": {"name": "Portuguese", "google_code": "pt-BR", "display": "🇧🇷 Portuguese"},
    "ja": {"name": "Japanese", "google_code": "ja-JP", "display": "🇯🇵 Japanese"},
    "zh": {"name": "Chinese", "google_code": "zh-CN", "display": "🇨🇳 Chinese"},
    "ko": {"name": "Korean", "google_code": "ko-KR", "display": "🇰🇷 Korean"},
    "ru": {"name": "Russian", "google_code": "ru-RU", "display": "🇷🇺 Russian"},
    "ar": {"name": "Arabic", "google_code": "ar-SA", "display": "🇸🇦 Arabic"},
    "it": {"name": "Italian", "google_code": "it-IT", "display": "🇮🇹 Italian"},
}

# Common commands in different languages
UNIVERSAL_COMMANDS = {
    "en": {
        "what_do_you_see": ["what do you see", "tell me what you see", "describe the scene"],
        "where_is": ["where is", "can you find", "do you see"],
        "how_many": ["how many", "count the", "how many objects"],
        "can_you_see": ["can you see", "do you see"],
    },
    "es": {
        "what_do_you_see": ["que ves", "describe la escena", "dime que ves"],
        "where_is": ["donde esta", "puedes encontrar", "ves"],
        "how_many": ["cuantos", "cuenta los", "cuantos objetos"],
        "can_you_see": ["puedes ver", "ves"],
    },
    "fr": {
        "what_do_you_see": ["que vois-tu", "decris la scene", "dis-moi ce que tu vois"],
        "where_is": ["ou est", "peux-tu trouver", "vois-tu"],
        "how_many": ["combien", "compte les", "combien d'objets"],
        "can_you_see": ["peux-tu voir", "vois-tu"],
    },
    "de": {
        "what_do_you_see": ["was siehst du", "beschreib die szene", "sag mir was du siehst"],
        "where_is": ["wo ist", "kannst du finden", "siehst du"],
        "how_many": ["wie viele", "zahle die", "wie viele objekte"],
        "can_you_see": ["kannst du sehen", "siehst du"],
    },
    "hi": {
        "what_do_you_see": ["tum kya dekh rahe ho", "nazara batao", "mujhe batao kya dekha"],
        "where_is": ["kahan hai", "kya dekh rahe ho", "dhundh sakte ho"],
        "how_many": ["kitne", "ginooo", "kitne object"],
        "can_you_see": ["dekh sakte ho", "kya dekh rahe ho"],
    },
}

# Responses in different languages
UNIVERSAL_RESPONSES = {
    "en": {
        "detected": "I can see a {object}.",
        "multiple": "I see {count} objects: {objects}.",
        "not_found": "I don't see a {object} right now.",
        "question": "What would you like to know?",
        "listening": "Listening...",
        "processing": "Processing...",
    },
    "es": {
        "detected": "Puedo ver un {object}.",
        "multiple": "Veo {count} objetos: {objects}.",
        "not_found": "No veo un {object} ahora.",
        "question": "¿Qué te gustaría saber?",
        "listening": "Escuchando...",
        "processing": "Procesando...",
    },
    "fr": {
        "detected": "Je peux voir un {object}.",
        "multiple": "Je vois {count} objets: {objects}.",
        "not_found": "Je ne vois pas un {object} en ce moment.",
        "question": "Que voulez-vous savoir?",
        "listening": "Écoute...",
        "processing": "Traitement...",
    },
    "de": {
        "detected": "Ich kann ein {object} sehen.",
        "multiple": "Ich sehe {count} Objekte: {objects}.",
        "not_found": "Ich sehe kein {object} gerade.",
        "question": "Was möchtest du wissen?",
        "listening": "Höre zu...",
        "processing": "Wird verarbeitet...",
    },
    "hi": {
        "detected": "Mujhe {object} dikha.",
        "multiple": "Mujhe {count} cheezen dikhin: {objects}.",
        "not_found": "Mujhe {object} nahi dikha.",
        "question": "Aap kya janana chahte ho?",
        "listening": "Sun rahe hain...",
        "processing": "Samhal rahe hain...",
    },
}

class MultiLanguageVoiceAssistant:
    def __init__(self, language_code="en"):
        self.language_code = language_code
        self.language_name = SUPPORTED_LANGUAGES.get(language_code, {}).get("name", "English")
        
    def set_language(self, language_code):
        """Change language"""
        if language_code in SUPPORTED_LANGUAGES:
            self.language_code = language_code
            self.language_name = SUPPORTED_LANGUAGES[language_code]["name"]
            return True
        return False
    
    def get_response(self, response_type, **kwargs):
        """Get response in current language"""
        responses = UNIVERSAL_RESPONSES.get(self.language_code, UNIVERSAL_RESPONSES["en"])
        template = responses.get(response_type, "...")
        return template.format(**kwargs)
    
    def detect_command(self, text):
        """Detect command type from voice input"""
        text_lower = text.lower()
        commands = UNIVERSAL_COMMANDS.get(self.language_code, {})
        
        for command_type, patterns in commands.items():
            for pattern in patterns:
                if pattern in text_lower:
                    return command_type
        
        return "unknown"

def get_language_display():
    """Get display string for all supported languages"""
    langs = []
    for code, info in SUPPORTED_LANGUAGES.items():
        langs.append(f"{info['display']} ({code})")
    return " | ".join(langs)

if __name__ == "__main__":
    print("=== MULTI-LANGUAGE VOICE ASSISTANT ===\n")
    print(f"Supported Languages: {len(SUPPORTED_LANGUAGES)}")
    print(get_language_display())
    
    print("\n=== TEST: English ===")
    assistant_en = MultiLanguageVoiceAssistant("en")
    print(f"Language: {assistant_en.language_name}")
    print(f"Response (detected): {assistant_en.get_response('detected', object='dog')}")
    print(f"Response (not found): {assistant_en.get_response('not_found', object='elephant')}")
    print(f"Command detection: {assistant_en.detect_command('can you see my phone')}")
    
    print("\n=== TEST: Spanish ===")
    assistant_es = MultiLanguageVoiceAssistant("es")
    print(f"Language: {assistant_es.language_name}")
    print(f"Response (detected): {assistant_es.get_response('detected', object='gato')}")
    print(f"Command detection: {assistant_es.detect_command('puedes ver mi telefono')}")
    
    print("\n=== TEST: Hindi ===")
    assistant_hi = MultiLanguageVoiceAssistant("hi")
    print(f"Language: {assistant_hi.language_name}")
    print(f"Response (detected): {assistant_hi.get_response('detected', object='kutta')}")
    print(f"Command detection: {assistant_hi.detect_command('mujhe dekh sakte ho')}")
