import os
from functools import lru_cache
from dotenv import load_dotenv

load_dotenv()

@lru_cache
def settings():
    return {
        "api_key": os.getenv("OPENAI_API_KEY", ""),
        "model": os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        "api_base": os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1"),
        "origins": [x.strip() for x in os.getenv("CORS_ORIGINS", "http://localhost:5173").split(",") if x.strip()],
    }
