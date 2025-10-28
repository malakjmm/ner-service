import os
from typing import List

from dotenv import load_dotenv


load_dotenv()


class Config:
    # General Configuration
    APP_NAME = os.getenv("APP_NAME", "fastapi-example-app")
    FASTAPI_ENV = os.getenv("FASTAPI_ENV", "development")
    FASTAPI_DEBUG = os.getenv("FASTAPI_DEBUG", "True").lower() == "true"
    PORT = int(os.getenv("PORT", "8000"))
    OPEN_AI_API_KEY = os.getenv("OPEN_AI_API_KEY", "key")

    # CORS (comma-separated or "*")
    CORS_ALLOW_ORIGINS = os.getenv("CORS_ALLOW_ORIGINS", "*")

    # Analytics
    ANALYTICS_DB_PATH = os.getenv("ANALYTICS_DB_PATH", "analytics.db")

    # Admin
    ADMIN_API_KEY = os.getenv("ADMIN_API_KEY", "")

    @classmethod
    def cors_allow_origins_list(cls) -> List[str]:
        raw = (cls.CORS_ALLOW_ORIGINS or "").strip()
        if raw == "*" or raw == "":
            return ["*"]
        return [o.strip() for o in raw.split(",") if o.strip()]


