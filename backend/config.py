from pydantic import EmailStr, Field, PostgresDsn, RedisDsn
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    debug: bool = False
    sql_echo: bool = False

    redis_url: RedisDsn | None = None
    database_url: PostgresDsn | None = None
    admin_emails:  EmailStr = Field(...)

    model_config = SettingsConfigDict(env_file=".env", extra='ignore', env_prefix="")


settings = Settings()
