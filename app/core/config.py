from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict

# centralized settings
class Settings(BaseSettings):
    # application defaults to these settings if env file is absent
    database_url: str = "sqlite:///./task_api.db"
    secret_key: str = "change-me-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    cors_origins: str = "http://localhost:5173"

    # env variable loading
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    @property
    def cors_origins_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
