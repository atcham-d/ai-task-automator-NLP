"""Application settings loaded from environment variables."""

from pydantic import field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Global application settings, read from .env file."""

    # Supabase
    # Required: set in the environment or backend/.env. No defaults, so secrets never live in source.
    SUPABASE_URL: str
    SUPABASE_KEY: str
    SUPABASE_JWT_SECRET: str

    # Webhooks (Trello)
    TRELLO_WEBHOOK_SECRET: str
    TRELLO_WEBHOOK_CALLBACK_URL: str = "https://your-domain.com/api/webhooks/trello"

    @field_validator("TRELLO_WEBHOOK_SECRET")
    @classmethod
    def validate_trello_secret(cls, v: str) -> str:
        """Ensure the Trello secret is not empty or a placeholder."""
        if not v or not v.strip():
            raise ValueError("TRELLO_WEBHOOK_SECRET must not be empty or whitespace only")
        # Compare with separators normalised so "your-…" and "your_…" are both caught
        if v.strip().lower().replace("-", "_") == "your_trello_webhook_secret":
            raise ValueError("TRELLO_WEBHOOK_SECRET is still set to the default placeholder value")
        return v

    # JWT
    SECRET_KEY: str
    ENCRYPTION_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440  # 24 hours

    # CORS
    ALLOWED_ORIGINS: str = "http://localhost:5173,http://localhost:5174,http://127.0.0.1:5173"
    ALLOWED_ORIGIN_REGEX: str | None = r"https://.*\.vercel\.app"

    
    # Development Bypass
    ENABLE_AUTH_BYPASS: bool = False

    @property
    def cors_origins(self) -> list[str]:
        """Return ALLOWED_ORIGINS as a list, splitting on commas."""
        return [o.strip() for o in self.ALLOWED_ORIGINS.split(",") if o.strip()]

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "extra": "ignore",
    }


settings = Settings()
