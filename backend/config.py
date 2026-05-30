from pydantic import (
    AliasChoices,
    Field,
    PostgresDsn,
    RedisDsn,
)

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    debug: bool = False
    redis_dsn: RedisDsn = Field(
        'redis://user:pass@localhost:6379/1',
        validation_alias=AliasChoices('service_redis_dsn', 'redis_url'),
    )
    database_url: PostgresDsn | None = None

    model_config = SettingsConfigDict(env_prefix="my_prefix_", env_file=".env")


settings = Settings()
