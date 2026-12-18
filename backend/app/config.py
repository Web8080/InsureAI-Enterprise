import os
from functools import lru_cache


class Settings:
    def __init__(self):
        self.database_url = os.getenv("DATABASE_URL", "sqlite:///./insureai.db")
        self.jwt_secret = os.getenv("JWT_SECRET", "dev-only-change-me-insureai-secret")
        self.jwt_algorithm = "HS256"
        self.access_minutes = int(os.getenv("ACCESS_TOKEN_MINUTES", "30"))
        self.refresh_days = int(os.getenv("REFRESH_TOKEN_DAYS", "7"))
        self.seed_demo = os.getenv("SEED_DEMO_DATA", "true").lower() == "true"
        self.seed_password = os.getenv("SEED_PASSWORD", "ChangeMe123!")
        self.storage_dir = os.getenv("OBJECT_STORAGE_DIR", "./storage")
        self.max_upload_mb = int(os.getenv("MAX_UPLOAD_MB", "10"))
        self.redis_url = os.getenv("REDIS_URL", "")
        self.environment = os.getenv("ENVIRONMENT", "development")
        self.ai_provider = os.getenv("AI_PROVIDER", "local")
        self.openai_api_key = os.getenv("OPENAI_API_KEY", "")
        self.anthropic_api_key = os.getenv("ANTHROPIC_API_KEY", "")
        self.azure_openai_key = os.getenv("AZURE_OPENAI_API_KEY", "")
        self.self_hosted_url = os.getenv("SELF_HOSTED_MODEL_URL", "")


@lru_cache
def get_settings():
    return Settings()
