from pydantic import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Gwent API"
    debug: bool = True
    gwent_base_url: str = "https://www.playgwent.com"
    request_timeout: float = 10.0

    class Config:
        env_file = ".env"


settings = Settings()