from pydantic import EmailStr, Field, PostgresDsn, RedisDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    debug: bool = False
    sql_echo: bool = False

    redis_url: RedisDsn | None = None
    database_url: PostgresDsn | None = None
    admin_emails: EmailStr = Field(...)

    secret_key: str = Field(min_length=32)
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    refresh_token_expire_days: int = 7

    model_config = SettingsConfigDict(env_file=".env", extra="ignore", env_prefix="")


settings = Settings()
