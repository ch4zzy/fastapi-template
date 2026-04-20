from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    SECRET_KEY: str = ""
    ALGORITHM: str = "HS256"
    APP_KEY: str = ""
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 10080
    ENVTYPE: str
    HOST: str
    PORT: int
    DEBUG: bool
    LOG_LEVEL: str

    # postgres
    POSTGRES_HOST: str
    POSTGRES_PORT: int
    POSTGRES_DB: str
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str

    class Config:
        env_file = ".env.local"
        env_file_encoding = "utf-8"


settings = Settings()  # noqa
