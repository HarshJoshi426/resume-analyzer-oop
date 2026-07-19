import os
from pathlib import Path

from dotenv import load_dotenv


env_path = Path(__file__).parent / ".env"
load_dotenv(env_path)


class Settings:
    def __init__(self):
        self.gemini_api_key = self._get_env("GEMINI_API_KEY")
        self.gemini_model = self._get_env("GEMINI_MODEL")

    @staticmethod
    def _get_env(key: str) -> str:
        value = os.getenv(key)

        if value is None:
            raise ValueError(f"Missing environment variable: {key}")

        return value


settings = Settings()