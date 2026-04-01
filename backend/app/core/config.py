from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Use Field(default=...) to satisfy Error diagnostics
    SQLITE_DB: str = Field(default="app/db/database.db")

    @property
    def DATABASE_URL(self) -> str:
        return f"sqlite:///{self.SQLITE_DB}"

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()
