from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict
BASE_DIR = Path(__file__).resolve().parent.parent

class Settings(BaseSettings):
    app_name: str = "Mini Shop API"
    secret_key : str
    access_token_expire_minutes: int = 30
    database_url: str = f"sqlite:///{BASE_DIR / 'shop_api.db'}"
    model_config = SettingsConfigDict(env_file=BASE_DIR / ".env")

settings = Settings()
