from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    SQLITE_DB: str = Field(default="app/db/database.db")

    @property
    def DATABASE_URL(self) -> str:
        return f"sqlite:///{self.SQLITE_DB}"

    JWT_SECRET_KEY: str = Field(default="None")
    JWT_ALGORITHM: str = Field(default="None")

    model_config = SettingsConfigDict(env_file_encoding="utf-8", extra="ignore")


settings = Settings()
