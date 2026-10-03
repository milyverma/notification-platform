from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url:str = "sqlite:///./notification.db"
    log_level:str = "DEBUG"
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()