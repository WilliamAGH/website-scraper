from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Application settings."""

    model_config = SettingsConfigDict(case_sensitive=True)

    APP_NAME: str = "mini-api-v2"
    DEBUG: bool = True
    API_PREFIX: str = "/api"
    DATABASE_URL: str | None = None


settings = Settings()
