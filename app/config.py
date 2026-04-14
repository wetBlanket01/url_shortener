import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    BASE_DIR: str = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    DATABASE_URL: str = f"sqlite+aiosqlite:///{BASE_DIR}/data/db.sqlite3"
    SHORT_CODE_LENGTH: int = 6

    model_config = SettingsConfigDict(env_file=f"{BASE_DIR}/.env")


settings = Settings()
database_url = settings.DATABASE_URL
