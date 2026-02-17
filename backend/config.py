import os

class Config:
    PORT = int(os.getenv("PORT", "5000"))

    # Comma-separated list of allowed origins
    ALLOWED_ORIGINS = [
        o.strip() for o in os.getenv("ALLOWED_ORIGINS", "").split(",") if o.strip()
    ]

    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
    OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL", "").strip() or None
    google_api_key = os.getenv('GOOGLE_API_KEY')
    

    # Keep prompts bounded
    MAX_KNOWLEDGE_CHARS = int(os.getenv("MAX_KNOWLEDGE_CHARS", "14000"))
    MAX_MESSAGES = int(os.getenv("MAX_MESSAGES", "20"))
