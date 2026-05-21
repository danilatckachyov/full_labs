import os
from dataclasses import dataclass

from dotenv import load_dotenv


load_dotenv()


@dataclass(frozen=True)
class Settings:
    database_url: str = os.getenv("DATABASE_URL", "sqlite:///./bookdb.sqlite3")
    cors_origins: list[str] = None

    def __post_init__(self):
        origins = os.getenv("CORS_ORIGINS", "http://localhost:3000")
        object.__setattr__(self, "cors_origins", [origin.strip() for origin in origins.split(",")])


settings = Settings()

