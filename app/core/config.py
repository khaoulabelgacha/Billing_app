from functools import lru_cache
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    app_name: str = Field(default="Billing App")
    app_env: str = Field(default="development")
    debug: bool = Field(default=False)
    description: str = Field(default="Logiciel de facturation conforme à la loi française")

    secret_key: str

    database_url: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


@lru_cache
def get_settings() -> Settings:
    return Settings()
